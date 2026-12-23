"""WP-5 verification tests: DaveML 2.0.2 DTD compliance, MathML c14n2 preservation, and authoritative round-trip."""

import math
import zipfile
from pathlib import Path

import pytest
from pydantic import ValidationError

from aircraft_data_hierarchy.allocation import extract_daveml_bindings
from aircraft_data_hierarchy.io import (
    DuplicateIdentifierError,
    ReferenceIntegrityError,
    SchemaValidationError,
    export_daveml_xml,
    import_daveml_document,
    import_daveml_xml,
)
from aircraft_data_hierarchy.schemas.daveml import (
    Author,
    ContactInfo,
    Uncertainty,
    UncertaintyEffect,
    VariableDef,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
DAVEML_EXAMPLES = REPO_ROOT / "DaveML" / "examples"


def _extract_source_mathml_by_varid(raw_xml: bytes) -> dict[str, str]:
    """Parse canonical c14n2 MathML directly from source XML to prove import didn't alter AST."""
    from lxml import etree

    parser = etree.XMLParser(load_dtd=False, resolve_entities=False, no_network=True)
    root = etree.fromstring(raw_xml, parser=parser)
    out: dict[str, str] = {}
    for el in root:
        if not isinstance(el.tag, str):
            continue
        local = el.tag.split("}", 1)[1] if "}" in el.tag else el.tag
        if local == "variableDef":
            var_id = el.attrib.get("varID")
            for ch in el:
                if isinstance(ch.tag, str) and (ch.tag.endswith("}calculation") or ch.tag == "calculation"):
                    for m in ch:
                        if isinstance(m.tag, str) and (m.tag.endswith("}math") or m.tag == "math") and var_id:
                            out[var_id] = etree.tostring(m, method="c14n2").decode("utf-8")
    return out


def _assert_daveml_semantic_equivalence(doc1, doc2, source_mathml: dict[str, str] | None = None):
    assert doc1.file_header.name == doc2.file_header.name
    assert len(doc1.variable_def) == len(doc2.variable_def)
    assert len(doc1.breakpoint_def) == len(doc2.breakpoint_def)
    assert len(doc1.gridded_table_def) == len(doc2.gridded_table_def)
    assert len(doc1.ungridded_table_def) == len(doc2.ungridded_table_def)
    assert len(doc1.function) == len(doc2.function)

    # Verify variables, units, flags, and MathML c14n2 expressions (including vs. source XML!)
    for v1, v2 in zip(doc1.variable_def, doc2.variable_def):
        assert v1.var_id == v2.var_id
        assert v1.units == v2.units
        assert v1.is_input == v2.is_input and v1.is_output == v2.is_output
        if v1.calculation is not None:
            assert v2.calculation is not None
            assert v1.calculation.math_xml == v2.calculation.math_xml
            if source_mathml is not None and v1.var_id in source_mathml:
                assert v1.calculation.math_xml == source_mathml[v1.var_id]

    # Verify breakpoint values (rtol=1e-12)
    for b1, b2 in zip(doc1.breakpoint_def, doc2.breakpoint_def):
        assert b1.bp_id == b2.bp_id
        assert len(b1.bp_vals) == len(b2.bp_vals)
        for a, b in zip(b1.bp_vals, b2.bp_vals):
            assert math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-15)

    # Verify gridded table numerical fidelity (rtol=1e-12)
    for g1, g2 in zip(doc1.gridded_table_def, doc2.gridded_table_def):
        assert g1.gt_id == g2.gt_id
        assert [b.bp_id for b in g1.breakpoint_refs] == [b.bp_id for b in g2.breakpoint_refs]
        assert len(g1.data_table.values) == len(g2.data_table.values)
        for a, b in zip(g1.data_table.values, g2.data_table.values):
            assert math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-15)

    # Verify ungridded table points (rtol=1e-12)
    for u1, u2 in zip(doc1.ungridded_table_def, doc2.ungridded_table_def):
        assert u1.ut_id == u2.ut_id
        assert len(u1.data_point) == len(u2.data_point)
        for dp1, dp2 in zip(u1.data_point, u2.data_point):
            assert len(dp1.values) == len(dp2.values)
            for a, b in zip(dp1.values, dp2.values):
                assert math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-15)

    # Verify functions
    for f1, f2 in zip(doc1.function, doc2.function):
        assert f1.name == f2.name
        assert [i.var_id for i in f1.independent_var_ref] == [i.var_id for i in f2.independent_var_ref]
        if f1.dependent_var_ref is not None:
            assert f2.dependent_var_ref is not None
            assert f1.dependent_var_ref.var_id == f2.dependent_var_ref.var_id

    # Verify checkData staticShot signal values & tolerances
    if doc1.check_data is not None:
        assert doc2.check_data is not None
        assert len(doc1.check_data.static_shot) == len(doc2.check_data.static_shot)
        for s1, s2 in zip(doc1.check_data.static_shot, doc2.check_data.static_shot):
            assert s1.name == s2.name
            for sig_list1, sig_list2 in (
                (s1.check_inputs, s2.check_inputs),
                (s1.internal_values, s2.internal_values),
                (s1.check_outputs, s2.check_outputs),
            ):
                assert len(sig_list1) == len(sig_list2)
                for x1, x2 in zip(sig_list1, sig_list2):
                    assert math.isclose(x1.signal_value, x2.signal_value, rel_tol=1e-12, abs_tol=1e-15)
                    if x1.tol is not None:
                        assert x2.tol is not None and math.isclose(x1.tol, x2.tol, rel_tol=1e-12, abs_tol=1e-15)


def _assert_daveml_xml_lossless(orig_xml: bytes, exported_xml: bytes) -> None:
    """Compare raw source DaveML XML tree directly against exported XML tree (0 dropped elements/attrs/values)."""
    from lxml import etree

    parser = etree.XMLParser(remove_comments=True, load_dtd=False, resolve_entities=False, no_network=True)
    root_a = etree.fromstring(orig_xml, parser=parser)
    root_b = etree.fromstring(exported_xml, parser=parser)

    def _local(tag: str) -> str:
        return tag.split("}", 1)[1] if "}" in tag else tag

    def _walk(ea: etree._Element, eb: etree._Element, path: str) -> None:
        assert _local(ea.tag) == _local(eb.tag), f"Tag mismatch at {path}: {ea.tag} != {eb.tag}"
        aa = {_local(k): v for k, v in ea.attrib.items()}
        ab = {_local(k): v for k, v in eb.attrib.items()}
        for k, va in aa.items():
            assert k in ab, f"Attribute @{k} dropped at {path}"
            vb = ab[k]
            if va != vb:
                try:
                    assert math.isclose(float(va), float(vb), rel_tol=1e-12, abs_tol=1e-15), (
                        f"Attr float mismatch at {path}/@{k}: {va} != {vb}"
                    )
                except ValueError:
                    assert va == vb, f"Attr mismatch at {path}/@{k}: {va!r} != {vb!r}"

        ta = " ".join((ea.text or "").split())
        tb = " ".join((eb.text or "").split())
        if ta != tb:
            toks_a = [t for t in ta.replace(",", " ").split() if t]
            toks_b = [t for t in tb.replace(",", " ").split() if t]
            fa = [float(x) for x in toks_a]
            fb = [float(x) for x in toks_b]
            assert len(fa) == len(fb), f"Numeric list length mismatch at {path}: {len(fa)} != {len(fb)}"
            for x, y in zip(fa, fb):
                assert math.isclose(x, y, rel_tol=1e-12, abs_tol=1e-15), f"Float mismatch at {path}: {x} != {y}"

        ca: dict[str, list[etree._Element]] = {}
        cb: dict[str, list[etree._Element]] = {}
        for c in ea:
            if isinstance(c.tag, str):
                ca.setdefault(_local(c.tag), []).append(c)
        for c in eb:
            if isinstance(c.tag, str):
                cb.setdefault(_local(c.tag), []).append(c)
        assert set(ca.keys()) == set(cb.keys()), f"Child tag mismatch at {path}: {set(ca)} != {set(cb)}"
        for tag in sorted(ca.keys()):
            la, lb = ca[tag], cb[tag]
            assert len(la) == len(lb), f"Child count mismatch for <{tag}> at {path}: {len(la)} != {len(lb)}"
            for i, (xa, xb) in enumerate(zip(la, lb)):
                _walk(xa, xb, f"{path}/{tag}[{i}]")

    _walk(root_a, root_b, "/DAVEfunc")


def test_authoritative_f16_aero_dml_roundtrip_and_mathml_preservation():
    f16_path = DAVEML_EXAMPLES / "F16_aero.dml"
    assert f16_path.exists()
    raw_f16 = f16_path.read_bytes()
    source_mathml = _extract_source_mathml_by_varid(raw_f16)

    # 1. Import & attach to ADH AirVehicle Behavior view (with offline DTD + ID/IDREF checks)
    aircraft, binding = import_daveml_xml(
        f16_path,
        domain="aerodynamics",
        target_wbs_path="AircraftSystem.AirVehicle",
        validate_dtd=True,
        validate_ids=True,
    )
    assert len(binding.davefunc.variable_def) > 20
    assert any(v.calculation is not None for v in binding.davefunc.variable_def)
    assert binding.davefunc.check_data is not None
    assert len(extract_daveml_bindings(aircraft)) == 1

    # 2. Export back to DaveML 2.0.2 XML (with offline DTD validation)
    exported1 = export_daveml_xml(aircraft, validate_dtd=True, validate_ids=True)
    exported2 = export_daveml_xml(aircraft, validate_dtd=True, validate_ids=True)
    # Determinism + lossless original-vs-exported XML comparison
    assert exported1 == exported2
    _assert_daveml_xml_lossless(raw_f16, exported1)

    # 3. Re-import and verify semantic & MathML equivalence against both model and raw source XML
    doc_rt = import_daveml_document(exported1, validate_dtd=True, validate_ids=True)
    _assert_daveml_semantic_equivalence(binding.davefunc, doc_rt, source_mathml=source_mathml)


def test_authoritative_hl20_aero_dml_roundtrip():
    hl20_zip = DAVEML_EXAMPLES / "HL20_aero.dml.zip"
    assert hl20_zip.exists()
    with zipfile.ZipFile(hl20_zip, "r") as zf:
        dml_names = [n for n in zf.namelist() if n.endswith(".dml") or n.endswith(".xml")]
        assert dml_names
        raw_bytes = zf.read(dml_names[0])

    source_mathml = _extract_source_mathml_by_varid(raw_bytes)
    aircraft, binding = import_daveml_xml(raw_bytes, validate_dtd=True, validate_ids=True)
    exported1 = export_daveml_xml(aircraft, validate_dtd=True, validate_ids=True)
    exported2 = export_daveml_xml(aircraft, validate_dtd=True, validate_ids=True)
    assert exported1 == exported2
    _assert_daveml_xml_lossless(raw_bytes, exported1)
    doc_rt = import_daveml_document(exported1, validate_dtd=True, validate_ids=True)
    _assert_daveml_semantic_equivalence(binding.davefunc, doc_rt, source_mathml=source_mathml)


def test_daveml_validation_and_error_handling():
    # Invalid XML root
    with pytest.raises(SchemaValidationError):
        import_daveml_document(b"<notDave/>", validate_dtd=True)

    # Author cannot have both address and contactInfo
    with pytest.raises(ValidationError):
        Author(name="A", org="NASA", address=["123 St"], contactInfo=[ContactInfo(value="x@y.z")])

    # VariableDef cannot be both isInput and isControl
    with pytest.raises(ValidationError):
        VariableDef(name="v", varID="v1", units="nd", isInput=True, isControl=True)

    # Uncertainty must specify exactly one PDF
    with pytest.raises(ValidationError):
        Uncertainty(effect=UncertaintyEffect.ADDITIVE)

    # Duplicate varID -> DuplicateIdentifierError
    dup_dml = b"""<?xml version="1.0" encoding="UTF-8"?>
    <DAVEfunc xmlns="http://daveml.org/2010/DAVEML">
      <fileHeader><author name="A" org="NASA"/><creationDate date="2026-01-01"/></fileHeader>
      <variableDef name="v1" varID="dup" units="nd"/>
      <variableDef name="v2" varID="dup" units="nd"/>
    </DAVEfunc>"""
    with pytest.raises(DuplicateIdentifierError):
        import_daveml_document(dup_dml, validate_dtd=False, validate_ids=True)

    # Dangling bpID -> ReferenceIntegrityError
    dangling_dml = b"""<?xml version="1.0" encoding="UTF-8"?>
    <DAVEfunc xmlns="http://daveml.org/2010/DAVEML">
      <fileHeader><author name="A" org="NASA"/><creationDate date="2026-01-01"/></fileHeader>
      <variableDef name="v1" varID="v1" units="nd"/>
      <griddedTableDef gtID="gt1">
        <breakpointRefs><bpRef bpID="missing_bp"/></breakpointRefs>
        <dataTable>1.0 2.0</dataTable>
      </griddedTableDef>
    </DAVEfunc>"""
    with pytest.raises(ReferenceIntegrityError):
        import_daveml_document(dangling_dml, validate_dtd=False, validate_ids=True)
