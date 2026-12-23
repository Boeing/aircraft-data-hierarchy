"""
Deterministic CPACS 3.5.1 XSD-to-Pydantic v2 model generator.

Reads:
    CPACS-3.5.1/schema/cpacs_schema.xsd

Writes:
    src/aircraft_data_hierarchy/schemas/cpacs/generated_types.py
    src/aircraft_data_hierarchy/schemas/cpacs/__init__.py
"""

from __future__ import annotations

import keyword
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

from lxml import etree

ROOT = Path(__file__).resolve().parents[1]
XSD_PATH = ROOT / "CPACS-3.5.1" / "schema" / "cpacs_schema.xsd"
CPACS_PKG_DIR = ROOT / "src" / "aircraft_data_hierarchy" / "schemas" / "cpacs"

XS = "{http://www.w3.org/2001/XMLSchema}"

# Types already defined in primitives.py
HANDCRAFTED_TYPES: Set[str] = {
    "complexBaseType",
    "doubleBaseType",
    "posExcl0DoubleBaseType",
    "doubleConstraintBaseType",
    "integerBaseType",
    "posExcl0IntBaseType",
    "booleanBaseType",
    "stringBaseType",
    "stringUIDBaseType",
    "dateBaseType",
    "dateTimeBaseType",
    "timeBaseType",
    "timeConstraintBaseType",
    "doubleVectorBaseType",
    "doubleVectorConstraintBaseType",
    "doubleArrayBaseType",
    "posIntVectorBaseType",
    "stringVectorBaseType",
    "stringArrayBaseType",
    "atmosphericModelType",
    "linkToFileType",
    "requirementClassificationType",
    "speedDesignatorsType",
    # Named simpleTypes
    "ataChapterListType",
    "geometryRepresentationType",
    "individualSystemCategoriesType",
    "loftContinuityType",
    "speciesTypeType",
    "symmetryXyXzYzType",
    "systemTypeType",
    "uncertaintyFunctionType",
}

XSD_BUILTIN_MAP: Dict[str, str] = {
    "xsd:string": "str",
    "xsd:double": "float",
    "xsd:float": "float",
    "xsd:integer": "int",
    "xsd:int": "int",
    "xsd:positiveInteger": "int",
    "xsd:nonNegativeInteger": "int",
    "xsd:boolean": "bool",
    "xsd:date": "Union[DateType, str]",
    "xsd:dateTime": "Union[DateTimeType, str]",
    "xsd:time": "Union[TimeType, str]",
    "xsd:ID": "str",
    "xsd:IDREF": "str",
    "xsd:anyURI": "str",
    "xsd:decimal": "float",
}


def xsd_name_to_cls(xsd_name: str) -> str:
    if not xsd_name:
        return "CPACSBaseModel"
    return xsd_name[0].upper() + xsd_name[1:]


def to_snake(name: str) -> str:
    # camelCase / PascalCase -> snake_case
    s1 = re.sub(r"(.)([A-Z][a-z]+)", r"\1_\2", name)
    s2 = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s1)
    s3 = re.sub(r"[^A-Za-z0-9_]", "_", s2).lower()
    s3 = re.sub(r"_+", "_", s3).strip("_")
    if not s3:
        s3 = "field"
    if s3[0].isdigit():
        s3 = "f_" + s3
    if keyword.iskeyword(s3) or s3 in ("model_fields", "model_config", "model_extra", "schema", "copy", "dict", "json", "validate"):
        s3 = s3 + "_"
    return s3


def get_doc(el: etree._Element) -> str:
    d = el.find(f"{XS}annotation/{XS}documentation")
    if d is not None and d.text:
        txt = " ".join(d.text.split())
        return txt[:180].replace("\\", "\\\\").replace('"', "'")
    return ""


def resolve_type_expr(type_name: Optional[str]) -> str:
    if not type_name:
        return "Any"
    if type_name in XSD_BUILTIN_MAP:
        return XSD_BUILTIN_MAP[type_name]
    return xsd_name_to_cls(type_name)


def resolve_inline_simple_type(st_el: etree._Element) -> str:
    restr = st_el.find(f"{XS}restriction")
    if restr is None:
        return "str"
    enums = [e.get("value") for e in restr.findall(f"{XS}enumeration") if e.get("value") is not None]
    if enums:
        lits = ", ".join(repr(v) for v in enums)
        return f"Literal[{lits}]"
    return resolve_type_expr(restr.get("base"))


def collect_elements(
    container: etree._Element,
    parent_cls_name: str,
    inline_models: List[Tuple[str, etree._Element]],
    in_choice: bool = False,
    inherited_min_zero: bool = False,
    inherited_unbounded: bool = False,
) -> List[Dict[str, Any]]:
    """Recursively collect child xs:element declarations from sequence/all/choice."""
    results: List[Dict[str, Any]] = []
    for child in container:
        tag = child.tag
        if tag in (f"{XS}annotation", f"{XS}attribute", f"{XS}anyAttribute"):
            continue
        if tag == f"{XS}any":
            results.append(
                {
                    "kind": "any",
                    "xml_name": "_any",
                    "py_name": "raw_xml",
                    "type_expr": "List[str]",
                    "optional": True,
                    "is_list": True,
                    "default": None,
                }
            )
            continue
        if tag in (f"{XS}sequence", f"{XS}all", f"{XS}choice"):
            c_min = child.get("minOccurs", "1")
            c_max = child.get("maxOccurs", "1")
            child_in_choice = in_choice or (tag == f"{XS}choice")
            child_min_zero = inherited_min_zero or (c_min == "0") or child_in_choice
            child_unbounded = inherited_unbounded or (c_max == "unbounded") or (c_max.isdigit() and int(c_max) > 1)
            results.extend(
                collect_elements(
                    child,
                    parent_cls_name,
                    inline_models,
                    in_choice=child_in_choice,
                    inherited_min_zero=child_min_zero,
                    inherited_unbounded=child_unbounded,
                )
            )
        elif tag == f"{XS}element":
            xml_name = child.get("name") or child.get("ref") or "item"
            min_o = child.get("minOccurs", "1")
            max_o = child.get("maxOccurs", "1")
            is_list = inherited_unbounded or (max_o == "unbounded") or (max_o.isdigit() and int(max_o) > 1)
            optional = inherited_min_zero or (min_o == "0") or is_list

            t_attr = child.get("type")
            if t_attr:
                type_expr = resolve_type_expr(t_attr)
            else:
                inline_ct = child.find(f"{XS}complexType")
                inline_st = child.find(f"{XS}simpleType")
                if inline_ct is not None:
                    inline_cls = f"{parent_cls_name}{xsd_name_to_cls(xml_name)}Inline"
                    inline_models.append((inline_cls, inline_ct))
                    type_expr = inline_cls
                elif inline_st is not None:
                    type_expr = resolve_inline_simple_type(inline_st)
                else:
                    type_expr = "Any"

            results.append(
                {
                    "kind": "element",
                    "xml_name": xml_name,
                    "py_name": to_snake(xml_name),
                    "type_expr": type_expr,
                    "optional": optional,
                    "is_list": is_list,
                    "default": child.get("default"),
                    "in_choice": in_choice,
                }
            )
    return results


def collect_attributes(container: etree._Element) -> List[Dict[str, Any]]:
    attrs: List[Dict[str, Any]] = []
    for a in container.findall(f"{XS}attribute"):
        xml_name = a.get("name") or a.get("ref") or "attr"
        use = a.get("use", "optional")
        t_attr = a.get("type")
        if t_attr:
            type_expr = resolve_type_expr(t_attr)
        else:
            inline_st = a.find(f"{XS}simpleType")
            type_expr = resolve_inline_simple_type(inline_st) if inline_st is not None else "str"
        attrs.append(
            {
                "kind": "attribute",
                "xml_name": xml_name,
                "py_name": to_snake(xml_name),
                "type_expr": type_expr,
                "optional": use != "required",
                "default": a.get("default") or a.get("fixed"),
            }
        )
    return attrs


def emit_class(
    cls_name: str,
    ct_el: etree._Element,
    inline_models: List[Tuple[str, etree._Element]],
    xsd_name: Optional[str] = None,
) -> List[str]:
    base_cls = "CPACSBaseModel"
    body_container = ct_el

    cc = ct_el.find(f"{XS}complexContent")
    sc = ct_el.find(f"{XS}simpleContent")
    simple_builtin_type: Optional[str] = None
    if cc is not None:
        ext = cc.find(f"{XS}extension")
        restr = cc.find(f"{XS}restriction")
        deriv = ext if ext is not None else restr
        if deriv is not None:
            base_name = deriv.get("base")
            if base_name:
                base_cls = resolve_type_expr(base_name)
            body_container = deriv
    elif sc is not None:
        ext = sc.find(f"{XS}extension")
        restr = sc.find(f"{XS}restriction")
        deriv = ext if ext is not None else restr
        if deriv is not None:
            base_name = deriv.get("base")
            if base_name and base_name not in XSD_BUILTIN_MAP:
                base_cls = resolve_type_expr(base_name)
            elif base_name in XSD_BUILTIN_MAP:
                simple_builtin_type = XSD_BUILTIN_MAP[base_name]
            body_container = deriv

    attrs = collect_attributes(body_container)
    elems = collect_elements(body_container, cls_name, inline_models)

    # Deduplicate same xml_name within a single class (can occur across xs:choice branches)
    dedup_elems: Dict[str, Dict[str, Any]] = {}
    for e in elems:
        xn = e["xml_name"]
        if xn not in dedup_elems:
            dedup_elems[xn] = e
        else:
            dedup_elems[xn]["optional"] = True
            if e["is_list"]:
                dedup_elems[xn]["is_list"] = True
            if dedup_elems[xn]["type_expr"] != e["type_expr"]:
                dedup_elems[xn]["type_expr"] = f"Union[{dedup_elems[xn]['type_expr']}, {e['type_expr']}]"

    lines: List[str] = [f"class {cls_name}({base_cls}):"]
    doc = get_doc(ct_el)
    if xsd_name:
        lines.append(f'    """CPACS 3.5.1 {xsd_name}. {doc}"""'.replace('""" ', '"""'))
    elif doc:
        lines.append(f'    """{doc}"""')

    used_py_names: Set[str] = {"source_provenance"}
    emitted_fields = 0

    if simple_builtin_type is not None:
        used_py_names.add("value")
        lines.append(
            f'    value: {simple_builtin_type} = Field(..., json_schema_extra={{"xml_kind": "text"}})'
        )
        emitted_fields += 1

    enum_types = {
        "AtaChapterListType",
        "GeometryRepresentationType",
        "IndividualSystemCategoriesType",
        "LoftContinuityType",
        "SpeciesTypeType",
        "SymmetryXyXzYzType",
        "UncertaintyFunctionType",
    }

    for a in attrs:
        py_name = a["py_name"]
        if py_name in used_py_names:
            py_name = f"{py_name}_attr"
        used_py_names.add(py_name)
        t_expr = a["type_expr"]
        raw_def = a["default"]
        if raw_def is None:
            default_val = "None"
        elif t_expr == "bool":
            default_val = "True" if raw_def.strip().lower() in ("true", "1") else "False"
        elif t_expr == "int":
            default_val = str(int(raw_def))
        elif t_expr == "float":
            default_val = repr(float(raw_def))
        elif t_expr in enum_types:
            default_val = f"{t_expr}({raw_def!r})"
        else:
            default_val = repr(raw_def)
        if a["optional"] or raw_def is not None:
            ann = f"Optional[{t_expr}]"
            default_arg = f"default={default_val}"
        else:
            ann = t_expr
            default_arg = "..."
        lines.append(
            f'    {py_name}: {ann} = Field({default_arg}, alias={a["xml_name"]!r}, '
            f'json_schema_extra={{"xml_kind": "attribute", "xml_name": {a["xml_name"]!r}}})'
        )
        emitted_fields += 1

    for e in dedup_elems.values():
        py_name = e["py_name"]
        if py_name in used_py_names:
            py_name = f"{py_name}_elem"
        used_py_names.add(py_name)
        if e["kind"] == "any":
            lines.append(
                '    raw_xml: List[str] = Field(default_factory=list, '
                'json_schema_extra={"xml_kind": "any", "xml_name": "_any"})'
            )
            emitted_fields += 1
            continue

        t_expr = e["type_expr"]
        if e["is_list"]:
            ann = f"List[{t_expr}]"
            default_arg = "default_factory=list"
        elif e["optional"]:
            ann = f"Optional[{t_expr}]"
            default_arg = "default=None"
        else:
            # Make non-optional elements Optional[T] = None ONLY if needed?
            # Keep exact XSD optionality for required elements unless in choice!
            ann = f"Optional[{t_expr}]" if e.get("in_choice") else t_expr
            default_arg = "default=None" if e.get("in_choice") else "..."

        lines.append(
            f'    {py_name}: {ann} = Field({default_arg}, alias={e["xml_name"]!r}, '
            f'json_schema_extra={{"xml_kind": "element", "xml_name": {e["xml_name"]!r}}})'
        )
        emitted_fields += 1

    if emitted_fields == 0:
        lines.append("    pass")

    lines.append("")
    return lines


def main() -> None:
    root = etree.parse(str(XSD_PATH)).getroot()
    cts = [ct for ct in root.findall(f"{XS}complexType") if ct.get("name") and ct.get("name") not in HANDCRAFTED_TYPES]

    # Topologically sort by inheritance base so subclasses always follow superclasses
    ct_by_name = {ct.get("name"): ct for ct in cts}
    ordered: List[etree._Element] = []
    visited: Set[str] = set()

    def visit(name: str) -> None:
        if name in visited or name not in ct_by_name:
            return
        ct = ct_by_name[name]
        base = None
        for tag in (
            f"{XS}complexContent/{XS}extension",
            f"{XS}complexContent/{XS}restriction",
            f"{XS}simpleContent/{XS}extension",
            f"{XS}simpleContent/{XS}restriction",
        ):
            node = ct.find(tag)
            if node is not None:
                base = node.get("base")
                break
        if base and base in ct_by_name:
            visit(base)
        visited.add(name)
        ordered.append(ct)

    for ct in sorted(cts, key=lambda c: c.get("name", "")):
        visit(ct.get("name", ""))

    header = [
        f'"""Auto-generated CPACS 3.5.1 Pydantic v2 Layer-1 models ({len(ordered)} complexTypes + inline types). Do not edit manually; regenerate via scripts/generate_cpacs_models.py."""',
        "",
        "from __future__ import annotations",
        "",
        "from datetime import date as DateType, datetime as DateTimeType, time as TimeType  # noqa: F401",
        "from typing import Any, List, Literal, Optional, Union  # noqa: F401",
        "from pydantic import Field",
        "",
        "from .base import CPACSBaseModel",
        "from .primitives import (",
        "    AtaChapterListType,",
        "    AtmosphericModelType,",
        "    BooleanBaseType,",
        "    ComplexBaseType,",
        "    DateBaseType,",
        "    DateTimeBaseType,",
        "    DoubleArrayBaseType,",
        "    DoubleBaseType,",
        "    DoubleConstraintBaseType,",
        "    DoubleVectorBaseType,",
        "    DoubleVectorConstraintBaseType,",
        "    GeometryRepresentationType,",
        "    IndividualSystemCategoriesType,  # noqa: F401",
        "    IntegerBaseType,",
        "    LinkToFileType,",
        "    LoftContinuityType,",
        "    PosExcl0DoubleBaseType,",
        "    PosExcl0IntBaseType,",
        "    PosIntVectorBaseType,",
        "    RequirementClassificationType,",
        "    SpeciesTypeType,",
        "    SpeedDesignatorsType,",
        "    StringArrayBaseType,",
        "    StringBaseType,",
        "    StringUIDBaseType,",
        "    StringVectorBaseType,",
        "    SymmetryXyXzYzType,",
        "    SystemTypeType,",
        "    TimeBaseType,",
        "    TimeConstraintBaseType,",
        "    UncertaintyFunctionType,  # noqa: F401",
        ")",
        "",
    ]

    body_lines: List[str] = []
    inline_queue: List[Tuple[str, etree._Element]] = []
    all_generated_classes: List[str] = []

    for ct in ordered:
        xsd_name = ct.get("name", "")
        cls_name = xsd_name_to_cls(xsd_name)
        all_generated_classes.append(cls_name)
        body_lines.extend(emit_class(cls_name, ct, inline_queue, xsd_name=xsd_name))

    # Emit inline anonymous complexTypes (and any nested inlines)
    emitted_inlines: Set[str] = set()
    idx = 0
    while idx < len(inline_queue):
        icls, iel = inline_queue[idx]
        idx += 1
        if icls in emitted_inlines:
            continue
        emitted_inlines.add(icls)
        all_generated_classes.append(icls)
        body_lines.extend(emit_class(icls, iel, inline_queue, xsd_name=None))

    footer = [
        "# Root CPACS 3.5.1 document alias",
        "CPACSDocument = CpacsType",
        "",
        "# Rebuild forward references across all generated CPACS models",
        "def rebuild_cpacs_models() -> None:",
        "    ns = globals()",
        "    for _name in _ALL_GENERATED:",
        "        _cls = ns.get(_name)",
        "        if isinstance(_cls, type) and issubclass(_cls, CPACSBaseModel):",
        "            _cls.model_rebuild(_types_namespace=ns)",
        "",
        f"_ALL_GENERATED = {sorted(all_generated_classes)!r}",
        "rebuild_cpacs_models()",
        "",
    ]

    out_path = CPACS_PKG_DIR / "generated_types.py"
    out_path.write_text("\n".join(header + body_lines + footer), encoding="utf-8")

    # Write lazy PEP 562 schemas/cpacs/__init__.py
    init_code = '''"""CPACS 3.5.1 Layer-1 Pydantic v2 source-schema package (PEP 562 lazy loading)."""

from __future__ import annotations

import importlib
from typing import Any

from .base import CPACSBaseModel, SourceProvenance
from .primitives import (
    CPACSBool,
    CPACSDouble,
    CPACSInt,
    CPACSString,
    CPACSStringUID,
    CPACSVector,
)

__all__ = [
    "CPACSBaseModel",
    "CPACSBool",
    "CPACSDocument",
    "CPACSDouble",
    "CPACSInt",
    "CPACSString",
    "CPACSStringUID",
    "CPACSVector",
    "SourceProvenance",
]


def __getattr__(name: str) -> Any:
    prim = importlib.import_module(".primitives", __name__)
    if hasattr(prim, name):
        val = getattr(prim, name)
        globals()[name] = val
        return val
    gen = importlib.import_module(".generated_types", __name__)
    if hasattr(gen, name):
        val = getattr(gen, name)
        globals()[name] = val
        return val
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
'''
    (CPACS_PKG_DIR / "__init__.py").write_text(init_code, encoding="utf-8")

    print(
        f"Generated {len(ordered)} named CPACS complexTypes + {len(emitted_inlines)} inline types "
        f"(+ {len(HANDCRAFTED_TYPES)} handcrafted primitives/simpleTypes = {len(ordered) + len(HANDCRAFTED_TYPES)} named XSD types)."
    )


if __name__ == "__main__":
    main()
