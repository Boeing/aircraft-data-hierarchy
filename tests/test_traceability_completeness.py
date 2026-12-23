"""WP-6 Automated Traceability Gate (Test Categories B, C, D): verifies 100% schema coverage."""

import json
import re
from pathlib import Path

from lxml import etree

from aircraft_data_hierarchy.schemas import cpacs as cpacs_pkg
from aircraft_data_hierarchy.schemas import daveml as daveml_pkg

REPO_ROOT = Path(__file__).resolve().parents[1]
TRACEABILITY_PATH = REPO_ROOT / "docs" / "architecture_plan" / "traceability_matrix.json"
CPACS_XSD_PATH = REPO_ROOT / "CPACS-3.5.1" / "schema" / "cpacs_schema.xsd"
DAVEML_DTD_PATH = REPO_ROOT / "DaveML" / "DAVEfunc.dtd"

XS = "{http://www.w3.org/2001/XMLSchema}"


def test_traceability_matrix_zero_unresolved_and_complete_against_live_schemas():
    entries = json.loads(TRACEABILITY_PATH.read_text(encoding="utf-8"))
    assert len(entries) == 1173

    # 1. Zero unresolved dispositions
    unresolved = [e for e in entries if "Unresolved" in e["adh_disposition"]]
    assert not unresolved, f"Unresolved traceability entries remain: {unresolved[:5]}"

    # 2. Live CPACS 3.5.1 XSD diff (1,108 declarations)
    root = etree.parse(str(CPACS_XSD_PATH)).getroot()
    live_cpacs = set()
    for ge in root.findall(f"{XS}element"):
        if ge.get("name"):
            live_cpacs.add(ge.get("name"))
    for ct in root.findall(f"{XS}complexType"):
        if ct.get("name"):
            live_cpacs.add(ct.get("name"))
    for st in root.findall(f"{XS}simpleType"):
        if st.get("name"):
            live_cpacs.add(st.get("name"))

    traced_cpacs = {e["source_identifier"] for e in entries if e["source_standard"] == "CPACS"}
    assert live_cpacs == traced_cpacs, f"CPACS traceability mismatch: diff={live_cpacs ^ traced_cpacs}"

    # Verify every CPACS named type exists in schemas.cpacs
    for ident in live_cpacs:
        if ident == "cpacs":
            assert hasattr(cpacs_pkg, "CPACSDocument")
        else:
            py_name = ident[0].upper() + ident[1:]
            assert hasattr(cpacs_pkg, py_name), f"Missing CPACS model for {ident} ({py_name})"

    # 3. Live DaveML 2.0.2 DTD diff (64 elements + %mathml2; = 65 declarations)
    dtd_text = DAVEML_DTD_PATH.read_text(encoding="utf-8")
    live_daveml = set(re.findall(r"<!ELEMENT\s+(\S+)\s+", dtd_text))
    live_daveml.add("%mathml2;")

    traced_daveml = {e["source_identifier"] for e in entries if e["source_standard"] == "DaveML"}
    assert live_daveml == traced_daveml, f"DaveML traceability mismatch: diff={live_daveml ^ traced_daveml}"

    # Verify core DaveML Layer-1 document model exists
    assert hasattr(daveml_pkg, "DaveMLDocument")
    assert hasattr(daveml_pkg, "VariableDef")
    assert hasattr(daveml_pkg, "Calculation")
    assert hasattr(daveml_pkg, "CheckData")
