"""Schema-driven CPACS 3.5.1 XML import/export codec with lxml XSD validation."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple, Type, Union, get_args, get_origin

from lxml import etree

from ..allocation.cpacs_allocator import allocate_cpacs_to_adh, assemble_adh_to_cpacs
from ..allocation.uid_registry import UIDRegistry
from ..schemas.cpacs import CPACSDocument
from ..schemas.cpacs.base import CPACSBaseModel, SourceProvenance
from ..work_breakdown_structure.work_breakdown_structure import AircraftSystem
from .errors import ExportValidationError, SchemaValidationError

DEFAULT_CPACS_XSD = (
    Path(__file__).resolve().parents[3] / "CPACS-3.5.1" / "schema" / "cpacs_schema.xsd"
)


def _local_name(tag: str) -> str:
    if isinstance(tag, str) and "}" in tag:
        return tag.split("}", 1)[1]
    return str(tag)


@lru_cache(maxsize=4)
def _load_xsd_schema(xsd_path_str: str) -> etree.XMLSchema:
    xsd_doc = etree.parse(xsd_path_str)
    return etree.XMLSchema(xsd_doc)


def _is_existing_file(source: Union[str, Path]) -> bool:
    if isinstance(source, Path):
        return source.exists()
    if "\n" in source or "<" in source or len(source) > 1024:
        return False
    try:
        return Path(source).exists()
    except OSError:
        return False


def _parse_cpacs_xml(xml_source: Union[str, Path, bytes, etree._Element]) -> etree._Element:
    if isinstance(xml_source, etree._Element):
        return xml_source
    parser = etree.XMLParser(remove_comments=True, load_dtd=False, resolve_entities=False, no_network=True)
    if isinstance(xml_source, bytes):
        return etree.fromstring(xml_source, parser=parser)
    if _is_existing_file(xml_source):
        return etree.parse(str(xml_source), parser=parser).getroot()
    return etree.fromstring(str(xml_source).encode("utf-8"), parser=parser)


def validate_cpacs_xml(
    xml_source: Union[str, Path, bytes, etree._Element],
    xsd_path: Optional[Union[str, Path]] = None,
) -> etree._Element:
    """Parse and validate a CPACS 3.5.1 XML source against cpacs_schema.xsd."""
    schema_path = Path(xsd_path) if xsd_path is not None else DEFAULT_CPACS_XSD
    if not schema_path.exists():
        raise FileNotFoundError(f"CPACS XSD schema not found at: {schema_path}")

    root = _parse_cpacs_xml(xml_source)
    schema = _load_xsd_schema(str(schema_path))
    if not schema.validate(root):
        errs = [f"Line {e.line}: {e.message}" for e in schema.error_log]
        raise SchemaValidationError("CPACS 3.5.1 XML failed XSD validation.", errors=errs)
    return root


def _unwrap_model_type(annotation: Any) -> Tuple[Optional[Type[CPACSBaseModel]], bool]:
    """Return (CPACSBaseModel subclass if any, is_list) from a field annotation."""
    origin = get_origin(annotation)
    if origin is list:
        args = get_args(annotation)
        if args:
            inner, _ = _unwrap_model_type(args[0])
            return inner, True
        return None, True
    if origin is Union:
        for arg in get_args(annotation):
            if arg is type(None):
                continue
            inner, is_lst = _unwrap_model_type(arg)
            if inner is not None:
                return inner, is_lst
        return None, False
    if isinstance(annotation, type) and issubclass(annotation, CPACSBaseModel):
        return annotation, False
    return None, False


def xml_element_to_model(
    elem: etree._Element,
    model_cls: Type[CPACSBaseModel],
    *,
    source_file: Optional[str] = None,
    xpath: str = "/cpacs",
) -> CPACSBaseModel:
    """Recursively deserialize an lxml Element into a Layer-1 CPACSBaseModel."""
    data: Dict[str, Any] = {}

    # 1. XML attributes
    attr_map = {xml_name: py_name for py_name, xml_name in model_cls.xml_attribute_fields()}
    for k, v in elem.attrib.items():
        lk = _local_name(k)
        if lk in attr_map:
            data[lk] = v

    # 2. simpleContent text
    text_field = model_cls.xml_text_field()
    if text_field is not None:
        raw_text = (elem.text or "").strip()
        data[text_field] = raw_text
        if source_file:
            data["source_provenance"] = SourceProvenance(
                standard="CPACS",
                version="3.5.1",
                source_file=source_file,
                source_xpath_or_id=xpath,
                uid_or_varid=elem.attrib.get("uID"),
            )
        return model_cls.model_validate(data)

    # 3. Child XML elements (+ any unmatched children into raw_xml for xs:any types like ToolType)
    has_raw_xml = "raw_xml" in model_cls.model_fields
    elem_field_info: Dict[str, Tuple[str, Any]] = {}
    for py_name, xml_name in model_cls.xml_element_fields():
        elem_field_info[xml_name] = (py_name, model_cls.model_fields[py_name].annotation)

    grouped: Dict[str, List[etree._Element]] = {}
    unmatched_raw: List[str] = []
    for child in elem:
        if not isinstance(child.tag, str):
            continue
        lname = _local_name(child.tag)
        if lname in elem_field_info:
            grouped.setdefault(lname, []).append(child)
        elif has_raw_xml:
            unmatched_raw.append(etree.tostring(child, encoding="unicode"))

    for lname, children in grouped.items():
        py_name, ann = elem_field_info[lname]
        sub_cls, is_list = _unwrap_model_type(ann)
        if is_list:
            parsed_list: List[Any] = []
            for idx, ch in enumerate(children):
                ch_xpath = f"{xpath}/{lname}[{idx + 1}]"
                if sub_cls is not None:
                    parsed_list.append(xml_element_to_model(ch, sub_cls, source_file=source_file, xpath=ch_xpath))
                else:
                    parsed_list.append((ch.text or "").strip())
            data[lname] = parsed_list
        else:
            ch = children[0]
            ch_xpath = f"{xpath}/{lname}"
            if sub_cls is not None:
                data[lname] = xml_element_to_model(ch, sub_cls, source_file=source_file, xpath=ch_xpath)
            else:
                data[lname] = (ch.text or "").strip()

    if has_raw_xml:
        data["raw_xml"] = unmatched_raw

    if source_file:
        data["source_provenance"] = SourceProvenance(
            standard="CPACS",
            version="3.5.1",
            source_file=source_file,
            source_xpath_or_id=xpath,
            uid_or_varid=elem.attrib.get("uID"),
        )
    return model_cls.model_validate(data)


def _format_scalar_text(val: Any, extra: Dict[str, Any]) -> str:
    if isinstance(val, bool):
        return "true" if val else "false"
    if isinstance(val, list):
        sep = str(extra.get("xml_sep", ";"))
        return sep.join(repr(x) if isinstance(x, float) else str(x) for x in val)
    return str(val)


def model_to_xml_element(model: CPACSBaseModel, tag_name: str) -> etree._Element:
    """Deterministically serialize a Layer-1 CPACSBaseModel back to an lxml Element."""
    elem = etree.Element(tag_name)

    # 1. XML attributes (deterministic declaration order)
    for py_name, xml_name in model.__class__.xml_attribute_fields():
        val = getattr(model, py_name, None)
        if val is None:
            continue
        if isinstance(val, bool):
            elem.set(xml_name, "true" if val else "false")
        else:
            elem.set(xml_name, val.value if hasattr(val, "value") else str(val))

    # 2. simpleContent text
    text_field = model.__class__.xml_text_field()
    if text_field is not None:
        val = getattr(model, text_field, None)
        if val is not None:
            extra = model.__class__.model_fields[text_field].json_schema_extra
            elem.text = _format_scalar_text(val, extra if isinstance(extra, dict) else {})
        return elem

    # 3. Child XML elements (deterministic schema declaration order)
    for py_name, xml_name in model.__class__.xml_element_fields():
        val = getattr(model, py_name, None)
        if val is None:
            continue
        if isinstance(val, list):
            for item in val:
                if isinstance(item, CPACSBaseModel):
                    elem.append(model_to_xml_element(item, xml_name))
                else:
                    sub = etree.SubElement(elem, xml_name)
                    sub.text = _format_scalar_text(item, {})
        elif isinstance(val, CPACSBaseModel):
            elem.append(model_to_xml_element(val, xml_name))
        else:
            sub = etree.SubElement(elem, xml_name)
            sub.text = _format_scalar_text(val, {})

    # 4. xs:any trailing elements (toolspecific ToolType)
    if "raw_xml" in model.__class__.model_fields:
        raw_parser = etree.XMLParser(load_dtd=False, resolve_entities=False, no_network=True)
        for snippet in getattr(model, "raw_xml", []) or []:
            elem.append(etree.fromstring(snippet.encode("utf-8"), parser=raw_parser))

    return elem


def import_cpacs_document(
    xml_source: Union[str, Path, bytes],
    *,
    validate_xsd: bool = True,
    xsd_path: Optional[Union[str, Path]] = None,
) -> CPACSDocument:
    """Import a CPACS 3.5.1 XML file or bytes directly into a Layer-1 CPACSDocument."""
    source_file = str(xml_source) if isinstance(xml_source, (str, Path)) and _is_existing_file(xml_source) else None
    if validate_xsd:
        root = validate_cpacs_xml(xml_source, xsd_path=xsd_path)
    else:
        root = _parse_cpacs_xml(xml_source)
    doc = xml_element_to_model(root, CPACSDocument, source_file=source_file, xpath="/cpacs")
    assert isinstance(doc, CPACSDocument)
    return doc


def export_cpacs_document(
    doc: CPACSDocument,
    output_path: Optional[Union[str, Path]] = None,
    *,
    validate_xsd: bool = True,
    xsd_path: Optional[Union[str, Path]] = None,
) -> bytes:
    """Serialize a Layer-1 CPACSDocument to canonical CPACS 3.5.1 XML bytes (and optionally write to disk)."""
    root = model_to_xml_element(doc, "cpacs")
    if validate_xsd:
        try:
            validate_cpacs_xml(root, xsd_path=xsd_path)
        except SchemaValidationError as exc:
            raise ExportValidationError("Exported CPACS 3.5.1 XML failed XSD validation.", errors=exc.errors) from exc

    xml_bytes: bytes = etree.tostring(root, xml_declaration=True, encoding="UTF-8", pretty_print=True)
    if output_path is not None:
        Path(output_path).write_bytes(xml_bytes)
    return xml_bytes


def import_cpacs_xml(
    xml_source: Union[str, Path, bytes],
    *,
    validate_xsd: bool = True,
    strict_duplicates: bool = True,
    strict_references: bool = False,
    xsd_path: Optional[Union[str, Path]] = None,
) -> Tuple[AircraftSystem, UIDRegistry]:
    """Full pipeline: CPACS 3.5.1 XML -> XSD validate -> CPACSDocument -> ADH AircraftSystem."""
    source_file = str(xml_source) if isinstance(xml_source, (str, Path)) and _is_existing_file(xml_source) else None
    doc = import_cpacs_document(xml_source, validate_xsd=validate_xsd, xsd_path=xsd_path)
    return allocate_cpacs_to_adh(
        doc,
        strict_duplicates=strict_duplicates,
        strict_references=strict_references,
        source_file=source_file,
    )


def export_cpacs_xml(
    aircraft: AircraftSystem,
    output_path: Optional[Union[str, Path]] = None,
    *,
    validate_xsd: bool = True,
    xsd_path: Optional[Union[str, Path]] = None,
) -> bytes:
    """Full pipeline: ADH AircraftSystem -> CPACSDocument -> XSD validate -> CPACS 3.5.1 XML."""
    doc = assemble_adh_to_cpacs(aircraft)
    xml_bytes = export_cpacs_document(doc, output_path=output_path, validate_xsd=validate_xsd, xsd_path=xsd_path)
    aircraft.record_transaction(
        actor_or_tool="cpacs_io",
        action="export",
        target_path=str(output_path or "<bytes>"),
        summary="Exported validated CPACS 3.5.1 XML.",
        source_standard="CPACS 3.5.1",
    )
    return xml_bytes
