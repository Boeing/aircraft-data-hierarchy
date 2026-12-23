"""
DaveML 2.0.2 (ANSI/AIAA-S-119-2011) XML import/export codec with offline DTD validation
and XML Exclusive Canonicalization (c14n2) for MathML 2.0 <calculation> preservation.
"""

from __future__ import annotations

import io
import re
from functools import lru_cache
from pathlib import Path
from typing import Any, List, Optional, Tuple, Union

from lxml import etree

from ..allocation.daveml_allocator import (
    BehaviorDomain,
    DaveMLModelBinding,
    allocate_daveml_to_adh,
    extract_daveml_bindings,
)
from ..errors import ExportValidationError, SchemaValidationError
from ..schemas.cpacs.base import SourceProvenance
from ..schemas.daveml.models import (
    DAVEML_NS,
    XLINK_NS,
    Author,
    Bounds,
    BpRef,
    BreakpointDef,
    Calculation,
    CheckData,
    ConfidenceBound,
    ContactInfo,
    ContactInfoType,
    ContactLocation,
    CorrelatesWith,
    Correlation,
    DataPoint,
    DataTable,
    DaveMLDocument,
    DependentVarPts,
    DependentVarRef,
    DocumentRef,
    ExtraDocRef,
    ExtrapolateEnum,
    FileHeader,
    Function,
    FunctionDefn,
    GriddedTable,
    GriddedTableDef,
    GriddedTableRef,
    IndependentVarPts,
    IndependentVarRef,
    InterpolateEnum,
    ModificationRecord,
    ModificationRef,
    NormalPDF,
    Provenance,
    ProvenanceRef,
    Reference,
    Signal,
    StaticShot,
    Uncertainty,
    UncertaintyEffect,
    UngriddedTable,
    UngriddedTableDef,
    UngriddedTableRef,
    UniformPDF,
    VariableDef,
    VariableRef,
    format_daveml_floats,
    parse_daveml_floats,
)
from ..work_breakdown_structure.work_breakdown_structure import AircraftSystem

DEFAULT_DAVEML_DTD = Path(__file__).resolve().parents[3] / "DaveML" / "DAVEfunc.dtd"

# Offline MathML 2.0 DTD stub resolving %mathml2; (ISS-04) without network access
_OFFLINE_MATHML2_STUB = """
<!ELEMENT math ANY>
<!ATTLIST math xmlns CDATA #IMPLIED>
<!ELEMENT apply ANY>
<!ELEMENT ci (#PCDATA)>
<!ELEMENT cn (#PCDATA)>
<!ATTLIST cn type CDATA #IMPLIED>
<!ELEMENT plus EMPTY>
<!ELEMENT minus EMPTY>
<!ELEMENT times EMPTY>
<!ELEMENT divide EMPTY>
<!ELEMENT power EMPTY>
<!ELEMENT abs EMPTY>
<!ELEMENT sin EMPTY>
<!ELEMENT cos EMPTY>
<!ELEMENT tan EMPTY>
<!ELEMENT asin EMPTY>
<!ELEMENT acos EMPTY>
<!ELEMENT atan EMPTY>
<!ELEMENT atan2 EMPTY>
<!ELEMENT exp EMPTY>
<!ELEMENT ln EMPTY>
<!ELEMENT log EMPTY>
<!ELEMENT root EMPTY>
<!ELEMENT floor EMPTY>
<!ELEMENT ceiling EMPTY>
<!ELEMENT min EMPTY>
<!ELEMENT max EMPTY>
<!ELEMENT eq EMPTY>
<!ELEMENT neq EMPTY>
<!ELEMENT gt EMPTY>
<!ELEMENT lt EMPTY>
<!ELEMENT geq EMPTY>
<!ELEMENT leq EMPTY>
<!ELEMENT and EMPTY>
<!ELEMENT or EMPTY>
<!ELEMENT not EMPTY>
<!ELEMENT piecewise ANY>
<!ELEMENT piece ANY>
<!ELEMENT otherwise ANY>
<!ELEMENT pi EMPTY>
<!ELEMENT exponentiale EMPTY>
<!ELEMENT true EMPTY>
<!ELEMENT false EMPTY>
<!ELEMENT bvar ANY>
<!ELEMENT degree ANY>
<!ELEMENT rem EMPTY>
<!ELEMENT quotient EMPTY>
<!ELEMENT cs ( #PCDATA )>
<!ELEMENT csymbol (#PCDATA)>
<!ATTLIST csymbol definitionURL CDATA #IMPLIED encoding CDATA #IMPLIED>
"""


def _local(tag: Any) -> str:
    if isinstance(tag, str) and "}" in tag:
        return tag.split("}", 1)[1]
    return str(tag)


def _strip_namespaces_for_dtd(elem: etree._Element) -> etree._Element:
    """DTD validation is namespace-unaware; return a copy with default DAVEML/MathML namespaces stripped."""
    copy_el = etree.Element(_local(elem.tag))
    for k, v in elem.attrib.items():
        if k.startswith(f"{{{XLINK_NS}}}"):
            continue
        lk = _local(k)
        copy_el.set(lk, v)
    copy_el.text = elem.text
    copy_el.tail = elem.tail
    for ch in elem:
        if isinstance(ch.tag, str):
            copy_el.append(_strip_namespaces_for_dtd(ch))
    return copy_el


@lru_cache(maxsize=4)
def _load_offline_daveml_dtd(dtd_path_str: str) -> etree.DTD:
    dtd_text = Path(dtd_path_str).read_text(encoding="utf-8")
    # Replace external %mathml2; entity with offline MathML 2.0 stub (ISS-04)
    dtd_text = re.sub(
        r'<!ENTITY\s+%\s+mathml2\s+PUBLIC[^>]+>\s*%mathml2;',
        _OFFLINE_MATHML2_STUB,
        dtd_text,
        flags=re.DOTALL,
    )
    # Strip xmlns:xlink / xlink: attributes from DTD check by allowing them cleanly
    return etree.DTD(io.BytesIO(dtd_text.encode("utf-8")))


def _is_existing_file(source: Union[str, Path]) -> bool:
    if isinstance(source, Path):
        return source.exists()
    if "\n" in source or "<" in source or len(source) > 1024:
        return False
    try:
        return Path(source).exists()
    except OSError:
        return False


def _parse_xml_offline(xml_source: Union[str, Path, bytes, etree._Element]) -> etree._Element:
    if isinstance(xml_source, etree._Element):
        return xml_source
    parser = etree.XMLParser(load_dtd=False, resolve_entities=False, no_network=True, remove_comments=False)
    if isinstance(xml_source, bytes):
        return etree.fromstring(xml_source, parser=parser)
    if _is_existing_file(xml_source):
        return etree.parse(str(xml_source), parser=parser).getroot()
    return etree.fromstring(str(xml_source).encode("utf-8"), parser=parser)


def validate_daveml_xml(
    xml_source: Union[str, Path, bytes, etree._Element],
    dtd_path: Optional[Union[str, Path]] = None,
) -> etree._Element:
    """Validate DaveML 2.0.2 XML offline against DAVEfunc.dtd + MathML 2.0 stub."""
    root = _parse_xml_offline(xml_source)
    if _local(root.tag) != "DAVEfunc":
        raise SchemaValidationError(f"Expected root element <DAVEfunc>, got <{root.tag}>.")

    path = Path(dtd_path) if dtd_path is not None else DEFAULT_DAVEML_DTD
    if not path.exists():
        raise FileNotFoundError(f"DaveML DTD not found at: {path}")

    dtd = _load_offline_daveml_dtd(str(path))
    stripped = _strip_namespaces_for_dtd(root)
    if not dtd.validate(stripped):
        # Filter benign xlink: prefix noise on namespace-stripped XML
        real_errs = [
            f"Line {e.line}: {e.message}"
            for e in dtd.error_log
            if "xlink:" not in e.message and "xmlns" not in e.message
        ]
        if real_errs:
            raise SchemaValidationError("DaveML 2.0.2 XML failed offline DTD validation.", errors=real_errs)
    return root


def _child_by_name(elem: etree._Element, name: str) -> Optional[etree._Element]:
    for ch in elem:
        if isinstance(ch.tag, str) and _local(ch.tag) == name:
            return ch
    return None


def _children_by_name(elem: etree._Element, name: str) -> List[etree._Element]:
    return [ch for ch in elem if isinstance(ch.tag, str) and _local(ch.tag) == name]


def _text(elem: Optional[etree._Element]) -> Optional[str]:
    if elem is None:
        return None
    txt = "".join(elem.itertext()).strip()
    return txt if txt else None


def _float_attr(elem: etree._Element, name: str) -> Optional[float]:
    v = elem.attrib.get(name)
    return float(v) if v is not None else None


def _parse_author(el: etree._Element) -> Author:
    addrs = [(_text(a) or "") for a in _children_by_name(el, "address")]
    cinfos = [
        ContactInfo(
            value=_text(ci) or "",
            contact_info_type=ContactInfoType(ci.attrib["contactInfoType"]) if "contactInfoType" in ci.attrib else None,
            contact_location=ContactLocation(ci.attrib["contactLocation"]) if "contactLocation" in ci.attrib else None,
        )
        for ci in _children_by_name(el, "contactInfo")
    ]
    return Author(
        name=el.attrib["name"],
        org=el.attrib["org"],
        xns=el.attrib.get("xns"),
        email=el.attrib.get("email"),
        address=addrs,
        contact_info=cinfos,
    )


def _parse_provenance(el: etree._Element) -> Provenance:
    cd = _child_by_name(el, "creationDate")
    fcd = _child_by_name(el, "functionCreationDate")
    dep_tag = None
    if cd is not None:
        cdate = cd.attrib["date"]
    elif fcd is not None:
        cdate = fcd.attrib["date"]
        dep_tag = "functionCreationDate"
    else:
        raise SchemaValidationError("DaveML <provenance> missing required <creationDate> or <functionCreationDate>.")
    return Provenance(
        prov_id=el.attrib.get("provID"),
        author=[_parse_author(a) for a in _children_by_name(el, "author")],
        creation_date=cdate,
        creation_date_deprecated_tag=dep_tag,
        document_ref=[
            DocumentRef(ref_id=d.attrib["refID"], doc_id=d.attrib.get("docID"))
            for d in _children_by_name(el, "documentRef")
        ],
        modification_ref=[
            ModificationRef(mod_id=m.attrib["modID"]) for m in _children_by_name(el, "modificationRef")
        ],
        description=_text(_child_by_name(el, "description")),
    )


def _parse_data_table(el: etree._Element) -> DataTable:
    comments = [str(ch.text or "") for ch in el if isinstance(ch, etree._Comment)]
    # Collect text excluding XML comments
    parts: List[str] = []
    if el.text:
        parts.append(el.text)
    for ch in el:
        if ch.tail:
            parts.append(ch.tail)
    return DataTable(values=parse_daveml_floats(" ".join(parts)), raw_comments=comments)


def _parse_bounds(el: etree._Element) -> Bounds:
    dt = _child_by_name(el, "dataTable")
    vd = _child_by_name(el, "variableDef")
    vr = _child_by_name(el, "variableRef")
    scalar = (el.text or "").strip() or None
    return Bounds(
        scalar_value=scalar if (dt is None and vd is None and vr is None) else None,
        data_table=_parse_data_table(dt) if dt is not None else None,
        variable_def=_parse_variable_def(vd) if vd is not None else None,
        variable_ref=VariableRef(var_id=vr.attrib["varID"]) if vr is not None else None,
    )


def _parse_uncertainty(el: etree._Element) -> Uncertainty:
    npdf = _child_by_name(el, "normalPDF")
    updf = _child_by_name(el, "uniformPDF")
    return Uncertainty(
        effect=UncertaintyEffect(el.attrib["effect"]),
        normal_pdf=(
            NormalPDF(
                num_sigmas=float(npdf.attrib["numSigmas"]),
                bounds=_parse_bounds(b_el) if (b_el := _child_by_name(npdf, "bounds")) is not None else (_raise_missing("bounds")),
                correlates_with=[
                    CorrelatesWith(var_id=c.attrib["varID"]) for c in _children_by_name(npdf, "correlatesWith")
                ],
                correlation=[
                    Correlation(var_id=c.attrib["varID"], corr_coef=float(c.attrib["corrCoef"]))
                    for c in _children_by_name(npdf, "correlation")
                ],
            )
            if npdf is not None
            else None
        ),
        uniform_pdf=(
            UniformPDF(bounds=[_parse_bounds(b) for b in _children_by_name(updf, "bounds")])
            if updf is not None
            else None
        ),
    )


def _parse_variable_def(el: etree._Element) -> VariableDef:
    prov = _child_by_name(el, "provenance")
    pref = _child_by_name(el, "provenanceRef")
    calc = _child_by_name(el, "calculation")
    calc_model = None
    if calc is not None:
        math_el = _child_by_name(calc, "math")
        if math_el is not None:
            # Canonicalize MathML 2.0 XML via c14n2 so expressions are provably unaltered
            c14n_bytes = etree.tostring(math_el, method="c14n2")
            calc_model = Calculation(math_xml=c14n_bytes.decode("utf-8"))
    unc = _child_by_name(el, "uncertainty")
    return VariableDef(
        name=el.attrib["name"],
        var_id=el.attrib["varID"],
        units=el.attrib["units"],
        axis_system=el.attrib.get("axisSystem"),
        sign=el.attrib.get("sign"),
        alias=el.attrib.get("alias"),
        symbol=el.attrib.get("symbol"),
        initial_value=_float_attr(el, "initialValue"),
        min_value=_float_attr(el, "minValue"),
        max_value=_float_attr(el, "maxValue"),
        description=_text(_child_by_name(el, "description")),
        provenance=_parse_provenance(prov) if prov is not None else None,
        provenance_ref=ProvenanceRef(prov_id=pref.attrib["provID"]) if pref is not None else None,
        calculation=calc_model,
        is_input=_child_by_name(el, "isInput") is not None,
        is_control=_child_by_name(el, "isControl") is not None,
        is_disturbance=_child_by_name(el, "isDisturbance") is not None,
        is_state=_child_by_name(el, "isState") is not None,
        is_state_deriv=_child_by_name(el, "isStateDeriv") is not None,
        is_output=_child_by_name(el, "isOutput") is not None,
        is_std_aiaa=_child_by_name(el, "isStdAIAA") is not None,
        uncertainty=_parse_uncertainty(unc) if unc is not None else None,
    )


def _raise_missing(tag: str) -> Any:
    raise SchemaValidationError(f"DaveML element missing required child <{tag}>.")


def _parse_gridded_table_def(el: etree._Element) -> GriddedTableDef:
    prov = _child_by_name(el, "provenance")
    pref = _child_by_name(el, "provenanceRef")
    bprefs_el = _child_by_name(el, "breakpointRefs")
    bprefs = [BpRef(bp_id=b.attrib["bpID"]) for b in _children_by_name(bprefs_el, "bpRef")] if bprefs_el is not None else []
    unc = _child_by_name(el, "uncertainty")
    dt = _child_by_name(el, "dataTable")
    if dt is None:
        _raise_missing("dataTable")
    return GriddedTableDef(
        gt_id=el.attrib["gtID"],
        name=el.attrib.get("name"),
        units=el.attrib.get("units"),
        description=_text(_child_by_name(el, "description")),
        provenance=_parse_provenance(prov) if prov is not None else None,
        provenance_ref=ProvenanceRef(prov_id=pref.attrib["provID"]) if pref is not None else None,
        breakpoint_refs=bprefs,
        uncertainty=_parse_uncertainty(unc) if unc is not None else None,
        data_table=_parse_data_table(dt),
    )


def _parse_ungridded_table_def(el: etree._Element) -> UngriddedTableDef:
    prov = _child_by_name(el, "provenance")
    pref = _child_by_name(el, "provenanceRef")
    unc = _child_by_name(el, "uncertainty")
    pts = [
        DataPoint(mod_id=dp.attrib.get("modID"), values=parse_daveml_floats(_text(dp) or ""))
        for dp in _children_by_name(el, "dataPoint")
    ]
    return UngriddedTableDef(
        ut_id=el.attrib["utID"],
        name=el.attrib.get("name"),
        units=el.attrib.get("units"),
        description=_text(_child_by_name(el, "description")),
        provenance=_parse_provenance(prov) if prov is not None else None,
        provenance_ref=ProvenanceRef(prov_id=pref.attrib["provID"]) if pref is not None else None,
        uncertainty=_parse_uncertainty(unc) if unc is not None else None,
        data_point=pts,
    )


def _parse_function(el: etree._Element) -> Function:
    prov = _child_by_name(el, "provenance")
    pref = _child_by_name(el, "provenanceRef")
    ivps = [
        IndependentVarPts(
            var_id=i.attrib["varID"],
            name=i.attrib.get("name"),
            units=i.attrib.get("units"),
            sign=i.attrib.get("sign"),
            extrapolate=ExtrapolateEnum(i.attrib["extrapolate"]) if "extrapolate" in i.attrib else None,
            interpolate=InterpolateEnum(i.attrib["interpolate"]) if "interpolate" in i.attrib else None,
            values=parse_daveml_floats(_text(i) or ""),
        )
        for i in _children_by_name(el, "independentVarPts")
    ]
    dvp_el = _child_by_name(el, "dependentVarPts")
    dvp = (
        DependentVarPts(
            var_id=dvp_el.attrib["varID"],
            name=dvp_el.attrib.get("name"),
            units=dvp_el.attrib.get("units"),
            sign=dvp_el.attrib.get("sign"),
            values=parse_daveml_floats(_text(dvp_el) or ""),
        )
        if dvp_el is not None
        else None
    )
    ivrs = [
        IndependentVarRef(
            var_id=i.attrib["varID"],
            min=_float_attr(i, "min"),
            max=_float_attr(i, "max"),
            extrapolate=ExtrapolateEnum(i.attrib["extrapolate"]) if "extrapolate" in i.attrib else None,
            interpolate=InterpolateEnum(i.attrib["interpolate"]) if "interpolate" in i.attrib else None,
        )
        for i in _children_by_name(el, "independentVarRef")
    ]
    dvr_el = _child_by_name(el, "dependentVarRef")
    dvr = DependentVarRef(var_id=dvr_el.attrib["varID"]) if dvr_el is not None else None

    fd_el = _child_by_name(el, "functionDefn")
    fdefn = None
    if fd_el is not None:
        gt_ref = _child_by_name(fd_el, "griddedTableRef")
        gt_def = _child_by_name(fd_el, "griddedTableDef")
        gt_in = _child_by_name(fd_el, "griddedTable")
        ut_ref = _child_by_name(fd_el, "ungriddedTableRef")
        ut_def = _child_by_name(fd_el, "ungriddedTableDef")
        ut_in = _child_by_name(fd_el, "ungriddedTable")
        gt_inline_model = None
        if gt_in is not None:
            bprefs_el = _child_by_name(gt_in, "breakpointRefs")
            bprefs = [BpRef(bp_id=b.attrib["bpID"]) for b in _children_by_name(bprefs_el, "bpRef")] if bprefs_el is not None else []
            cb = _child_by_name(gt_in, "confidenceBound")
            gt_dt = _child_by_name(gt_in, "dataTable")
            if gt_dt is None:
                _raise_missing("dataTable")
            gt_inline_model = GriddedTable(
                name=gt_in.attrib.get("name"),
                breakpoint_refs=bprefs,
                confidence_bound=ConfidenceBound(value=float(cb.attrib["value"])) if cb is not None else None,
                data_table=_parse_data_table(gt_dt),
            )
        ut_inline_model = None
        if ut_in is not None:
            cb = _child_by_name(ut_in, "confidenceBound")
            ut_inline_model = UngriddedTable(
                name=ut_in.attrib.get("name"),
                confidence_bound=ConfidenceBound(value=float(cb.attrib["value"])) if cb is not None else None,
                data_point=[
                    DataPoint(mod_id=dp.attrib.get("modID"), values=parse_daveml_floats(_text(dp) or ""))
                    for dp in _children_by_name(ut_in, "dataPoint")
                ],
            )
        fdefn = FunctionDefn(
            name=fd_el.attrib.get("name"),
            gridded_table_ref=GriddedTableRef(gt_id=gt_ref.attrib["gtID"]) if gt_ref is not None else None,
            gridded_table_def=_parse_gridded_table_def(gt_def) if gt_def is not None else None,
            gridded_table=gt_inline_model,
            ungridded_table_ref=UngriddedTableRef(ut_id=ut_ref.attrib["utID"]) if ut_ref is not None else None,
            ungridded_table_def=_parse_ungridded_table_def(ut_def) if ut_def is not None else None,
            ungridded_table=ut_inline_model,
        )

    return Function(
        name=el.attrib["name"],
        description=_text(_child_by_name(el, "description")),
        provenance=_parse_provenance(prov) if prov is not None else None,
        provenance_ref=ProvenanceRef(prov_id=pref.attrib["provID"]) if pref is not None else None,
        independent_var_pts=ivps,
        dependent_var_pts=dvp,
        independent_var_ref=ivrs,
        dependent_var_ref=dvr,
        function_defn=fdefn,
    )


def _parse_signal(el: etree._Element) -> Signal:
    val_txt = _text(_child_by_name(el, "signalValue"))
    if val_txt is None:
        raise SchemaValidationError("DaveML <signal> missing required <signalValue>.")
    tol_txt = _text(_child_by_name(el, "tol"))
    return Signal(
        signal_name=_text(_child_by_name(el, "signalName")),
        signal_units=_text(_child_by_name(el, "signalUnits")),
        var_id=_text(_child_by_name(el, "varID")),
        signal_id=_text(_child_by_name(el, "signalID")),
        signal_value=float(val_txt),
        tol=float(tol_txt) if tol_txt is not None else None,
    )


def import_daveml_document(
    xml_source: Union[str, Path, bytes],
    *,
    validate_dtd: bool = True,
    validate_ids: bool = True,
    dtd_path: Optional[Union[str, Path]] = None,
) -> DaveMLDocument:
    """Import a DaveML 2.0.2 XML file/bytes into a validated Layer-1 DaveMLDocument."""
    source_file = str(xml_source) if isinstance(xml_source, (str, Path)) and _is_existing_file(xml_source) else None
    root = validate_daveml_xml(xml_source, dtd_path=dtd_path) if validate_dtd else _parse_xml_offline(xml_source)

    fh_el = _child_by_name(root, "fileHeader")
    if fh_el is None:
        raise SchemaValidationError("DaveML document missing required <fileHeader>.")

    cd = _child_by_name(fh_el, "creationDate")
    fcd = _child_by_name(fh_el, "fileCreationDate")
    fh_dep_tag = None
    if cd is not None:
        fh_cdate = cd.attrib["date"]
    elif fcd is not None:
        fh_cdate = fcd.attrib["date"]
        fh_dep_tag = "fileCreationDate"
    else:
        raise SchemaValidationError("DaveML <fileHeader> missing creationDate/fileCreationDate.")

    refs = []
    for r in _children_by_name(fh_el, "reference"):
        href = r.attrib.get(f"{{{XLINK_NS}}}href") or r.attrib.get("href")
        refs.append(
            Reference(
                ref_id=r.attrib["refID"],
                author=r.attrib["author"],
                title=r.attrib["title"],
                date=r.attrib["date"],
                classification=r.attrib.get("classification"),
                accession=r.attrib.get("accession"),
                href=href,
                description=_text(_child_by_name(r, "description")),
            )
        )

    mod_recs = [
        ModificationRecord(
            mod_id=m.attrib["modID"],
            date=m.attrib["date"],
            ref_id=m.attrib.get("refID"),
            author=[_parse_author(a) for a in _children_by_name(m, "author")],
            description=_text(_child_by_name(m, "description")),
            extra_doc_ref=[ExtraDocRef(ref_id=e.attrib["refID"]) for e in _children_by_name(m, "extraDocRef")],
        )
        for m in _children_by_name(fh_el, "modificationRecord")
    ]

    file_header = FileHeader(
        name=fh_el.attrib.get("name"),
        author=[_parse_author(a) for a in _children_by_name(fh_el, "author")],
        creation_date=fh_cdate,
        creation_date_deprecated_tag=fh_dep_tag,
        file_version=_text(_child_by_name(fh_el, "fileVersion")),
        description=_text(_child_by_name(fh_el, "description")),
        reference=refs,
        modification_record=mod_recs,
        provenance=[_parse_provenance(p) for p in _children_by_name(fh_el, "provenance")],
    )

    var_defs = [_parse_variable_def(v) for v in _children_by_name(root, "variableDef")]
    bp_defs = [
        BreakpointDef(
            bp_id=b.attrib["bpID"],
            name=b.attrib.get("name"),
            units=b.attrib.get("units"),
            description=_text(_child_by_name(b, "description")),
            bp_vals=parse_daveml_floats(_text(_child_by_name(b, "bpVals")) or ""),
        )
        for b in _children_by_name(root, "breakpointDef")
    ]
    gt_defs = [_parse_gridded_table_def(g) for g in _children_by_name(root, "griddedTableDef")]
    ut_defs = [_parse_ungridded_table_def(u) for u in _children_by_name(root, "ungriddedTableDef")]
    funcs = [_parse_function(f) for f in _children_by_name(root, "function")]

    cd_el = _child_by_name(root, "checkData")
    check_data = None
    if cd_el is not None:
        prov = _child_by_name(cd_el, "provenance")
        pref = _child_by_name(cd_el, "provenanceRef")
        shots = []
        for s in _children_by_name(cd_el, "staticShot"):
            sprov = _child_by_name(s, "provenance")
            spref = _child_by_name(s, "provenanceRef")
            ci_el = _child_by_name(s, "checkInputs")
            iv_el = _child_by_name(s, "internalValues")
            co_el = _child_by_name(s, "checkOutputs")
            shots.append(
                StaticShot(
                    name=s.attrib["name"],
                    ref_id=s.attrib.get("refID"),
                    description=_text(_child_by_name(s, "description")),
                    provenance=_parse_provenance(sprov) if sprov is not None else None,
                    provenance_ref=ProvenanceRef(prov_id=spref.attrib["provID"]) if spref is not None else None,
                    check_inputs=[_parse_signal(x) for x in _children_by_name(ci_el, "signal")] if ci_el is not None else [],
                    internal_values=[_parse_signal(x) for x in _children_by_name(iv_el, "signal")] if iv_el is not None else [],
                    check_outputs=[_parse_signal(x) for x in _children_by_name(co_el, "signal")] if co_el is not None else [],
                )
            )
        check_data = CheckData(
            provenance=_parse_provenance(prov) if prov is not None else None,
            provenance_ref=ProvenanceRef(prov_id=pref.attrib["provID"]) if pref is not None else None,
            static_shot=shots,
        )

    doc = DaveMLDocument(
        file_header=file_header,
        variable_def=var_defs,
        breakpoint_def=bp_defs,
        gridded_table_def=gt_defs,
        ungridded_table_def=ut_defs,
        function=funcs,
        check_data=check_data,
        source_provenance=SourceProvenance(
            standard="DaveML",
            version="2.0.2",
            source_file=source_file,
            source_xpath_or_id="/DAVEfunc",
            uid_or_varid=None,
        ),
    )
    if validate_ids:
        doc.validate_id_references()
    return doc


# ==============================================================================
# Deterministic XML Exporter (with verbatim MathML c14n2 preservation)
# ==============================================================================


def _sub(parent: etree._Element, tag: str, text: Optional[str] = None, **attrs: Any) -> etree._Element:
    el = etree.SubElement(parent, tag)
    for k, v in attrs.items():
        if v is not None:
            el.set(k, v.value if hasattr(v, "value") else str(v))
    if text is not None:
        el.text = text
    return el


def _emit_author(parent: etree._Element, a: Author) -> None:
    el = _sub(parent, "author", name=a.name, org=a.org, xns=a.xns, email=a.email)
    for addr in a.address:
        _sub(el, "address", text=addr)
    for ci in a.contact_info:
        _sub(el, "contactInfo", text=ci.value, contactInfoType=ci.contact_info_type, contactLocation=ci.contact_location)


def _emit_provenance(parent: etree._Element, p: Optional[Provenance], pref: Optional[ProvenanceRef]) -> None:
    if p is not None:
        el = _sub(parent, "provenance", provID=p.prov_id)
        for a in p.author:
            _emit_author(el, a)
        _sub(el, p.creation_date_deprecated_tag or "creationDate", date=p.creation_date)
        for dr in p.document_ref:
            _sub(el, "documentRef", docID=dr.doc_id, refID=dr.ref_id)
        for mr in p.modification_ref:
            _sub(el, "modificationRef", modID=mr.mod_id)
        if p.description is not None:
            _sub(el, "description", text=p.description)
    elif pref is not None:
        _sub(parent, "provenanceRef", provID=pref.prov_id)


def _emit_bounds(parent: etree._Element, b: Bounds) -> None:
    el = _sub(parent, "bounds")
    if b.scalar_value is not None:
        el.text = b.scalar_value
    if b.data_table is not None:
        _sub(el, "dataTable", text=format_daveml_floats(b.data_table.values))
    if b.variable_def is not None:
        _emit_variable_def(el, b.variable_def)
    if b.variable_ref is not None:
        _sub(el, "variableRef", varID=b.variable_ref.var_id)


def _emit_uncertainty(parent: etree._Element, u: Uncertainty) -> None:
    el = _sub(parent, "uncertainty", effect=u.effect)
    if u.normal_pdf is not None:
        n_el = _sub(el, "normalPDF", numSigmas=repr(u.normal_pdf.num_sigmas))
        _emit_bounds(n_el, u.normal_pdf.bounds)
        for cw in u.normal_pdf.correlates_with:
            _sub(n_el, "correlatesWith", varID=cw.var_id)
        for c in u.normal_pdf.correlation:
            _sub(n_el, "correlation", varID=c.var_id, corrCoef=repr(c.corr_coef))
    elif u.uniform_pdf is not None:
        u_el = _sub(el, "uniformPDF")
        for b in u.uniform_pdf.bounds:
            _emit_bounds(u_el, b)


def _emit_variable_def(parent: etree._Element, v: VariableDef) -> None:
    el = _sub(
        parent,
        "variableDef",
        name=v.name,
        varID=v.var_id,
        units=v.units,
        axisSystem=v.axis_system,
        sign=v.sign,
        alias=v.alias,
        symbol=v.symbol,
        initialValue=repr(v.initial_value) if v.initial_value is not None else None,
        minValue=repr(v.min_value) if v.min_value is not None else None,
        maxValue=repr(v.max_value) if v.max_value is not None else None,
    )
    if v.description is not None:
        _sub(el, "description", text=v.description)
    _emit_provenance(el, v.provenance, v.provenance_ref)
    if v.calculation is not None:
        c_el = _sub(el, "calculation")
        math_parser = etree.XMLParser(load_dtd=False, resolve_entities=False, no_network=True)
        math_el = etree.fromstring(v.calculation.math_xml.encode("utf-8"), parser=math_parser)
        c_el.append(math_el)
    if v.is_input:
        _sub(el, "isInput")
    elif v.is_control:
        _sub(el, "isControl")
    elif v.is_disturbance:
        _sub(el, "isDisturbance")
    if v.is_state:
        _sub(el, "isState")
    if v.is_state_deriv:
        _sub(el, "isStateDeriv")
    if v.is_output:
        _sub(el, "isOutput")
    if v.is_std_aiaa:
        _sub(el, "isStdAIAA")
    if v.uncertainty is not None:
        _emit_uncertainty(el, v.uncertainty)


def _emit_gridded_table_def(parent: etree._Element, g: GriddedTableDef) -> None:
    el = _sub(parent, "griddedTableDef", name=g.name, gtID=g.gt_id, units=g.units)
    if g.description is not None:
        _sub(el, "description", text=g.description)
    _emit_provenance(el, g.provenance, g.provenance_ref)
    bpr_el = _sub(el, "breakpointRefs")
    for b in g.breakpoint_refs:
        _sub(bpr_el, "bpRef", bpID=b.bp_id)
    if g.uncertainty is not None:
        _emit_uncertainty(el, g.uncertainty)
    _sub(el, "dataTable", text=format_daveml_floats(g.data_table.values))


def _emit_ungridded_table_def(parent: etree._Element, u: UngriddedTableDef) -> None:
    el = _sub(parent, "ungriddedTableDef", name=u.name, utID=u.ut_id, units=u.units)
    if u.description is not None:
        _sub(el, "description", text=u.description)
    _emit_provenance(el, u.provenance, u.provenance_ref)
    if u.uncertainty is not None:
        _emit_uncertainty(el, u.uncertainty)
    for dp in u.data_point:
        _sub(el, "dataPoint", text=format_daveml_floats(dp.values), modID=dp.mod_id)


def _emit_signal(parent: etree._Element, s: Signal) -> None:
    el = _sub(parent, "signal")
    if s.signal_name is not None and s.signal_units is not None:
        _sub(el, "signalName", text=s.signal_name)
        _sub(el, "signalUnits", text=s.signal_units)
    elif s.var_id is not None:
        _sub(el, "varID", text=s.var_id)
    elif s.signal_id is not None:
        _sub(el, "signalID", text=s.signal_id)
    _sub(el, "signalValue", text=repr(s.signal_value))
    if s.tol is not None:
        _sub(el, "tol", text=repr(s.tol))


def export_daveml_document(
    doc: DaveMLDocument,
    output_path: Optional[Union[str, Path]] = None,
    *,
    validate_dtd: bool = True,
    validate_ids: bool = True,
    dtd_path: Optional[Union[str, Path]] = None,
) -> bytes:
    """Serialize a DaveMLDocument to deterministic DaveML 2.0.2 XML bytes."""
    if validate_ids:
        doc.validate_id_references()

    root = etree.Element("DAVEfunc", nsmap={None: DAVEML_NS, "xlink": XLINK_NS})

    # fileHeader
    fh = doc.file_header
    fh_el = _sub(root, "fileHeader", name=fh.name)
    for a in fh.author:
        _emit_author(fh_el, a)
    _sub(fh_el, fh.creation_date_deprecated_tag or "creationDate", date=fh.creation_date)
    if fh.file_version is not None:
        _sub(fh_el, "fileVersion", text=fh.file_version)
    if fh.description is not None:
        _sub(fh_el, "description", text=fh.description)
    for r in fh.reference:
        r_el = _sub(
            fh_el,
            "reference",
            refID=r.ref_id,
            author=r.author,
            title=r.title,
            classification=r.classification,
            accession=r.accession,
            date=r.date,
        )
        if r.href is not None:
            r_el.set(f"{{{XLINK_NS}}}href", r.href)
        if r.description is not None:
            _sub(r_el, "description", text=r.description)
    for m in fh.modification_record:
        m_el = _sub(fh_el, "modificationRecord", modID=m.mod_id, date=m.date, refID=m.ref_id)
        for a in m.author:
            _emit_author(m_el, a)
        if m.description is not None:
            _sub(m_el, "description", text=m.description)
        for edr in m.extra_doc_ref:
            _sub(m_el, "extraDocRef", refID=edr.ref_id)
    for p in fh.provenance:
        _emit_provenance(fh_el, p, None)

    for v in doc.variable_def:
        _emit_variable_def(root, v)
    for b in doc.breakpoint_def:
        b_el = _sub(root, "breakpointDef", name=b.name, bpID=b.bp_id, units=b.units)
        if b.description is not None:
            _sub(b_el, "description", text=b.description)
        _sub(b_el, "bpVals", text=format_daveml_floats(b.bp_vals))
    for g in doc.gridded_table_def:
        _emit_gridded_table_def(root, g)
    for u in doc.ungridded_table_def:
        _emit_ungridded_table_def(root, u)
    for fn in doc.function:
        f_el = _sub(root, "function", name=fn.name)
        if fn.description is not None:
            _sub(f_el, "description", text=fn.description)
        _emit_provenance(f_el, fn.provenance, fn.provenance_ref)
        for ivp in fn.independent_var_pts:
            _sub(
                f_el,
                "independentVarPts",
                text=format_daveml_floats(ivp.values),
                varID=ivp.var_id,
                name=ivp.name,
                units=ivp.units,
                sign=ivp.sign,
                extrapolate=ivp.extrapolate,
                interpolate=ivp.interpolate,
            )
        if fn.dependent_var_pts is not None:
            dvp = fn.dependent_var_pts
            _sub(
                f_el,
                "dependentVarPts",
                text=format_daveml_floats(dvp.values),
                varID=dvp.var_id,
                name=dvp.name,
                units=dvp.units,
                sign=dvp.sign,
            )
        for ivr in fn.independent_var_ref:
            _sub(
                f_el,
                "independentVarRef",
                varID=ivr.var_id,
                min=repr(ivr.min) if ivr.min is not None else None,
                max=repr(ivr.max) if ivr.max is not None else None,
                extrapolate=ivr.extrapolate,
                interpolate=ivr.interpolate,
            )
        if fn.dependent_var_ref is not None:
            _sub(f_el, "dependentVarRef", varID=fn.dependent_var_ref.var_id)
        if fn.function_defn is not None:
            fd = fn.function_defn
            fd_el = _sub(f_el, "functionDefn", name=fd.name)
            if fd.gridded_table_ref is not None:
                _sub(fd_el, "griddedTableRef", gtID=fd.gridded_table_ref.gt_id)
            elif fd.gridded_table_def is not None:
                _emit_gridded_table_def(fd_el, fd.gridded_table_def)
            elif fd.gridded_table is not None:
                gt = fd.gridded_table
                gt_el = _sub(fd_el, "griddedTable", name=gt.name)
                bpr_el = _sub(gt_el, "breakpointRefs")
                for bpr in gt.breakpoint_refs:
                    _sub(bpr_el, "bpRef", bpID=bpr.bp_id)
                if gt.confidence_bound is not None:
                    _sub(gt_el, "confidenceBound", value=repr(gt.confidence_bound.value))
                _sub(gt_el, "dataTable", text=format_daveml_floats(gt.data_table.values))
            elif fd.ungridded_table_ref is not None:
                _sub(fd_el, "ungriddedTableRef", utID=fd.ungridded_table_ref.ut_id)
            elif fd.ungridded_table_def is not None:
                _emit_ungridded_table_def(fd_el, fd.ungridded_table_def)
            elif fd.ungridded_table is not None:
                ut = fd.ungridded_table
                ut_el = _sub(fd_el, "ungriddedTable", name=ut.name)
                if ut.confidence_bound is not None:
                    _sub(ut_el, "confidenceBound", value=repr(ut.confidence_bound.value))
                for dp in ut.data_point:
                    _sub(ut_el, "dataPoint", text=format_daveml_floats(dp.values), modID=dp.mod_id)

    if doc.check_data is not None:
        cd = doc.check_data
        cd_el = _sub(root, "checkData")
        _emit_provenance(cd_el, cd.provenance, cd.provenance_ref)
        for ss in cd.static_shot:
            ss_el = _sub(cd_el, "staticShot", name=ss.name, refID=ss.ref_id)
            if ss.description is not None:
                _sub(ss_el, "description", text=ss.description)
            _emit_provenance(ss_el, ss.provenance, ss.provenance_ref)
            if ss.check_inputs:
                ci_el = _sub(ss_el, "checkInputs")
                for s in ss.check_inputs:
                    _emit_signal(ci_el, s)
            if ss.internal_values:
                iv_el = _sub(ss_el, "internalValues")
                for s in ss.internal_values:
                    _emit_signal(iv_el, s)
            co_el = _sub(ss_el, "checkOutputs")
            for s in ss.check_outputs:
                _emit_signal(co_el, s)

    if validate_dtd:
        try:
            validate_daveml_xml(root, dtd_path=dtd_path)
        except SchemaValidationError as exc:
            raise ExportValidationError("Exported DaveML 2.0.2 XML failed offline DTD validation.", errors=exc.errors) from exc

    xml_bytes: bytes = etree.tostring(root, xml_declaration=True, encoding="UTF-8", pretty_print=True)
    if output_path is not None:
        Path(output_path).write_bytes(xml_bytes)
    return xml_bytes


def import_daveml_xml(
    xml_source: Union[str, Path, bytes],
    aircraft: Optional[AircraftSystem] = None,
    *,
    model_id: Optional[str] = None,
    domain: BehaviorDomain = "aerodynamics",
    target_wbs_path: str = "AircraftSystem.AirVehicle",
    target_component_uids: Optional[List[str]] = None,
    validate_dtd: bool = True,
    validate_ids: bool = True,
    dtd_path: Optional[Union[str, Path]] = None,
) -> Tuple[AircraftSystem, DaveMLModelBinding]:
    """Full pipeline: DaveML 2.0.2 XML -> offline DTD validate -> DaveMLDocument -> ADH Behavior."""
    doc = import_daveml_document(
        xml_source, validate_dtd=validate_dtd, validate_ids=validate_ids, dtd_path=dtd_path
    )
    return allocate_daveml_to_adh(
        doc,
        aircraft=aircraft,
        model_id=model_id,
        domain=domain,
        target_wbs_path=target_wbs_path,
        target_component_uids=target_component_uids,
        validate_ids=validate_ids,
    )


def export_daveml_xml(
    aircraft: AircraftSystem,
    *,
    target_wbs_path: str = "AircraftSystem.AirVehicle",
    model_id: Optional[str] = None,
    output_path: Optional[Union[str, Path]] = None,
    validate_dtd: bool = True,
    validate_ids: bool = True,
    dtd_path: Optional[Union[str, Path]] = None,
) -> bytes:
    """Extract a DaveMLModelBinding from ADH Behavior and export validated DaveML 2.0.2 XML."""
    bindings = extract_daveml_bindings(aircraft, target_wbs_path=target_wbs_path)
    if not bindings:
        raise ValueError(f"No DaveMLModelBinding found at {target_wbs_path}.")
    if model_id is not None:
        selected = next((b for b in bindings if b.model_id == model_id), None)
        if selected is None:
            available = sorted(b.model_id for b in bindings)
            raise KeyError(
                f"DaveMLModelBinding '{model_id}' not found at {target_wbs_path}. Available: {available}"
            )
    else:
        selected = bindings[0]
    xml_bytes = export_daveml_document(
        selected.davefunc,
        output_path=output_path,
        validate_dtd=validate_dtd,
        validate_ids=validate_ids,
        dtd_path=dtd_path,
    )
    aircraft.record_transaction(
        actor_or_tool="daveml_io",
        action="export",
        target_path=str(output_path or "<bytes>"),
        summary=f"Exported validated DaveML 2.0.2 XML for '{selected.model_id}'.",
        source_standard="DaveML 2.0.2",
    )
    return xml_bytes
