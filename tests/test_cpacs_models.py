"""WP-2 verification tests for CPACS 3.5.1 Layer-1 Pydantic v2 models."""

from pathlib import Path

import pytest
from lxml import etree
from pydantic import ValidationError

from aircraft_data_hierarchy.schemas import cpacs as cpacs_pkg
from aircraft_data_hierarchy.schemas.cpacs import (
    CPACSBaseModel,
    CPACSDocument,
    CPACSDouble,
    CPACSStringUID,
    CPACSVector,
    SourceProvenance,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
XSD_PATH = REPO_ROOT / "CPACS-3.5.1" / "schema" / "cpacs_schema.xsd"
XS = "{http://www.w3.org/2001/XMLSchema}"


def test_all_1107_named_cpacs_xsd_types_are_importable():
    root = etree.parse(str(XSD_PATH)).getroot()
    expected_names = []
    for ct in root.findall(f"{XS}complexType"):
        if ct.get("name"):
            expected_names.append(ct.get("name"))
    for st in root.findall(f"{XS}simpleType"):
        if st.get("name"):
            expected_names.append(st.get("name"))

    assert len(expected_names) == 1107
    missing = []
    for xsd_name in expected_names:
        py_name = xsd_name[0].upper() + xsd_name[1:]
        if not hasattr(cpacs_pkg, py_name):
            missing.append((xsd_name, py_name))
    assert not missing, f"Missing generated CPACS types: {missing[:10]}"


def test_cpacs_scalar_and_vector_ergonomics():
    # Plain float shorthand
    d1 = CPACSDouble.model_validate(120.5)
    assert d1.value == 120.5
    assert d1.u_id is None

    # Full XML-attribute dict
    d2 = CPACSDouble.model_validate({"value": 120.5, "uID": "sref_1", "mu": 0.1})
    assert d2.value == 120.5
    assert d2.u_id == "sref_1"
    assert d2.mu == 0.1

    # Non-finite rejected
    with pytest.raises(ValidationError):
        CPACSDouble.model_validate(float("nan"))

    # Semicolon-delimited vector
    v = CPACSVector.model_validate("0.0; 0.5; 1.0")
    assert v.value == [0.0, 0.5, 1.0]
    assert v.to_cpacs_string() == "0.0;0.5;1.0"

    # StringUID with isLink
    uid_ref = CPACSStringUID.model_validate("wing_main_uID")
    assert uid_ref.value == "wing_main_uID"
    assert uid_ref.is_link == "True"


def test_branch_scoped_json_schema_generation_succeeds():
    """Gap #6: Every major domain branch must export a clean, collision-free JSON Schema."""
    branch_types = [
        "HeaderType",
        "WingType",
        "FuselageType",
        "EngineType",
        "LandingGearBaseType",
        "FuelTankType",
        "MassBreakdownType",
        "RotorType",
    ]
    for name in branch_types:
        cls = getattr(cpacs_pkg, name)
        schema = cls.model_json_schema()
        assert "properties" in schema or "$defs" in schema, f"Invalid schema for {name}"


def test_cpacs_document_model_instantiation_and_provenance():
    doc = CPACSDocument.model_validate(
        {
            "header": {
                "name": "TestAircraft",
                "version": "1.0",
                "versionInfos": {
                    "versionInfo": [
                        {
                            "version": "1.0",
                            "cpacsVersion": "3.5",
                            "creator": "ADH Test",
                            "timestamp": "2026-01-01T00:00:00",
                            "description": "Synthetic CPACS 3.5.1 test fixture",
                        }
                    ]
                },
            },
            "source_provenance": SourceProvenance(
                standard="CPACS",
                version="3.5.1",
                source_file="synthetic",
                source_xpath_or_id="/cpacs",
            ),
        }
    )
    assert doc.header.name.value == "TestAircraft"
    assert isinstance(doc, CPACSBaseModel)
    assert doc.source_provenance is not None
    # Provenance excluded from CPACS serialization dump
    dumped = doc.model_dump(by_alias=True, exclude_none=True)
    assert "source_provenance" not in dumped
    assert dumped["header"]["name"]["value"] == "TestAircraft"
