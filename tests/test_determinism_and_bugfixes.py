"""Cross-process determinism and P0/P1 bugfix regression tests."""

from __future__ import annotations

import os
import subprocess
import sys
import uuid
from pathlib import Path
from types import SimpleNamespace

import pytest
from pydantic import ValidationError

from aircraft_data_hierarchy.allocation import (
    CrossSchemaLink,
    CrossSchemaLinkRegistry,
    UIDRegistry,
    UnitMapping,
    assemble_adh_to_cpacs,
    classify_wing_role,
)
from aircraft_data_hierarchy.errors import DuplicateIdentifierError, ReferenceIntegrityError
from aircraft_data_hierarchy.io import (
    export_daveml_xml,
    import_cpacs_xml,
    import_daveml_xml,
    load_adh_json,
    save_adh_json,
)
from aircraft_data_hierarchy.performance import Discipline, ModelDescription
from aircraft_data_hierarchy.schemas.cpacs.generated_types import UIDSequenceType
from aircraft_data_hierarchy.schemas.cpacs.primitives import (
    DoubleBaseType,
    IntegerBaseType,
    StringUIDBaseType,
    SymmetryXyXzYzType,
)
from aircraft_data_hierarchy.schemas.daveml.models import (
    Author,
    CheckData,
    DaveMLDocument,
    FileHeader,
    Signal,
    StaticShot,
    VariableDef,
)
from aircraft_data_hierarchy.work_breakdown_structure.airframe.airframe_geometry import Loft, Point, Spline
from aircraft_data_hierarchy.work_breakdown_structure.airframe.airframe_parameters import AerodynamicsData
from aircraft_data_hierarchy.work_breakdown_structure.propulsion.propulsion_cycle import Inlet, PropulsionCycle
from aircraft_data_hierarchy.work_breakdown_structure.work_breakdown_structure import AircraftSystem

REPO_ROOT = Path(__file__).resolve().parents[1]
SIMPLE_AIRCRAFT = REPO_ROOT / "CPACS-3.5.1" / "examples" / "simpleAircraft.xml"
F16_DML = REPO_ROOT / "DaveML" / "examples" / "F16_aero.dml"


def test_cross_process_pythonhashseed_determinism():
    """CPACS and DaveML export bytes must be bit-for-bit identical across different PYTHONHASHSEED values."""
    code = (
        "import hashlib; "
        "from aircraft_data_hierarchy.io import import_cpacs_xml, export_cpacs_xml, import_daveml_xml, export_daveml_xml; "
        f"ac, _ = import_cpacs_xml(r'{SIMPLE_AIRCRAFT}', validate_xsd=True); "
        "h1 = hashlib.sha256(export_cpacs_xml(ac, validate_xsd=True)).hexdigest(); "
        f"ac2, _ = import_daveml_xml(r'{F16_DML}', validate_dtd=True, validate_ids=True); "
        "h2 = hashlib.sha256(export_daveml_xml(ac2, validate_dtd=True, validate_ids=True)).hexdigest(); "
        "print(h1, h2)"
    )
    digests = []
    for seed in ("0", "42"):
        env = dict(os.environ)
        env["PYTHONHASHSEED"] = seed
        res = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, env=env, check=True)
        digests.append(res.stdout.strip())
    assert digests[0] == digests[1], f"Non-deterministic export across PYTHONHASHSEED: {digests}"


def test_classify_wing_role_enum_and_word_boundary():
    # Python 3.11+ str, Enum pitfall: SymmetryXyXzYzType.NONE + 90 deg X-rotation -> vertical_stabilizer
    vtp = SimpleNamespace(
        u_id="surface_1",
        name=SimpleNamespace(value="MainSurface"),
        symmetry=SymmetryXyXzYzType.NONE,
        transformation=SimpleNamespace(rotation=SimpleNamespace(x=SimpleNamespace(value=90.0))),
    )
    assert classify_wing_role(vtp) == "vertical_stabilizer"

    # Word-boundary check: "refined_wing" / "final_wing" must NOT match "fin"
    refined = SimpleNamespace(
        u_id="refined_wing_1",
        name=SimpleNamespace(value="Final Wing Definition"),
        symmetry=SymmetryXyXzYzType.X_Z_PLANE,
        transformation=None,
    )
    assert classify_wing_role(refined) == "wing"


def test_newly_added_wing_preserved_on_cpacs_export():
    aircraft, _ = import_cpacs_xml(SIMPLE_AIRCRAFT, validate_xsd=True)
    orig_total_wings = len(assemble_adh_to_cpacs(aircraft).vehicles.aircraft.model[0].wings.wing)
    wings = aircraft.air_vehicle.airframe.wing.architecture
    extra_wing = wings[0].model_copy(deep=True)
    extra_wing.u_id = "AddedExtraWing_Test"
    wings.append(extra_wing)

    doc = assemble_adh_to_cpacs(aircraft)
    assert len(doc.vehicles.aircraft.model[0].wings.wing) == orig_total_wings + 1
    assert any(w.u_id == "AddedExtraWing_Test" for w in doc.vehicles.aircraft.model[0].wings.wing)


def test_cpacs_aircraft_system_json_roundtrip_and_reassembly(tmp_path: Path):
    aircraft, _ = import_cpacs_xml(SIMPLE_AIRCRAFT, validate_xsd=True)
    json_path = tmp_path / "simple_aircraft_adh.json"
    save_adh_json(aircraft, json_path)
    reloaded = load_adh_json(json_path, AircraftSystem)
    # Re-assembly must not crash on dict-deserialized cpacs_context / shared_catalogs
    doc = assemble_adh_to_cpacs(reloaded)
    assert doc.header is not None


def test_uid_registry_catches_dangling_uid_sequence_type():
    seq = UIDSequenceType(uID=[StringUIDBaseType(value="missing_target_uid")])
    with pytest.raises(ReferenceIntegrityError) as exc_info:
        UIDRegistry.from_cpacs_document(seq, strict_references=True)
    assert "missing_target_uid" in exc_info.value.missing_refs


def test_daveml_validates_checkdata_signal_varid_and_rejects_missing_model_id():
    doc = DaveMLDocument(
        file_header=FileHeader(
            name="unit_test_dml",
            author=[Author(name="Tester", org="NASA")],
            creation_date="2026-01-01",
        ),
        variable_def=[VariableDef(name="alpha", var_id="alpha", units="deg", is_input=True)],
        check_data=CheckData(
            static_shot=[
                StaticShot(
                    name="shot1",
                    check_outputs=[Signal(var_id="nonexistent_var", signal_value=1.0, tol=0.01)],
                )
            ]
        ),
    )
    with pytest.raises(ReferenceIntegrityError):
        doc.validate_id_references()

    # Valid export_daveml_xml fails loudly if an explicit unknown model_id is requested
    aircraft, _ = import_daveml_xml(F16_DML, model_id="f16_model", validate_dtd=True, validate_ids=True)
    with pytest.raises(KeyError):
        export_daveml_xml(aircraft, model_id="nonexistent_model_id")


def test_inline_cpacs_xml_string_no_windows_oserror():
    inline_xml = (
        "<cpacs><header><name>Inline</name><version>1.0</version>"
        "<versionInfos><versionInfo version='1.0'><cpacsVersion>3.5</cpacsVersion>"
        "<description>test</description><timestamp>2026-01-01T00:00:00</timestamp>"
        "<creator>test</creator></versionInfo></versionInfos></header></cpacs>"
    )
    ac, _ = import_cpacs_xml(inline_xml, validate_xsd=False)
    assert ac.cpacs_context.header.name.value == "Inline"


def test_domain_models_roundtrip_and_strict_validators():
    # PropulsionCycle dict round-trip
    cyc = PropulsionCycle(name="turbofan", elements=[Inlet(name="inlet1", type="Inlet", mn=0.8)])
    cyc_rt = PropulsionCycle.model_validate(cyc.model_dump())
    assert cyc_rt.name == "turbofan" and len(cyc_rt.elements) == 1

    # Loft dict round-trip
    s1 = Spline(points=[Point(x=float(i), y=0.0, z=0.0) for i in range(4)], degree=3)
    s2 = Spline(points=[Point(x=float(i), y=1.0, z=0.0) for i in range(4)], degree=3)
    loft = Loft(splines=[s1, s2], num_samples=5)
    loft_rt = Loft.model_validate(loft.model_dump())
    assert len(loft_rt.splines) == 2

    # AerodynamicsData dict round-trip with empty default lists
    aero = AerodynamicsData(CL_body=[0.1, 0.2], CD_body=[0.01, 0.02])
    aero_rt = AerodynamicsData.model_validate(aero.model_dump())
    assert aero_rt.CL_body == [0.1, 0.2]

    # UUIDv1 rejected (not silently mutated to v4)
    with pytest.raises(ValidationError):
        ModelDescription(guid=str(uuid.uuid1()))

    # Discipline.add_tool works when tools=None
    disc = Discipline(name="Aero", tools=None)
    disc.add_tool(ModelDescription(model_name="AVL"))
    assert len(disc.tools) == 1

    # CPACS primitives reject bools and inf
    with pytest.raises(ValidationError):
        DoubleBaseType.model_validate(True)
    with pytest.raises(ValidationError):
        IntegerBaseType.model_validate(False)
    with pytest.raises(ValidationError):
        DoubleBaseType.model_validate(float("inf"))


def test_cross_schema_duplicate_link_id_and_unit_mismatch():
    aircraft, uid_reg = import_cpacs_xml(SIMPLE_AIRCRAFT, validate_xsd=True)
    aircraft, binding = import_daveml_xml(F16_DML, aircraft=aircraft, model_id="f16", validate_dtd=True)
    wing_uid = aircraft.air_vehicle.airframe.wing.architecture[0].u_id
    first_var = binding.davefunc.variable_def[0]

    # Duplicate link_id rejected
    reg = CrossSchemaLinkRegistry()
    lnk = CrossSchemaLink(
        link_id="dup_1",
        cpacs_uid=wing_uid,
        daveml_model_id="f16",
        daveml_var_id=first_var.var_id,
        wbs_path="AircraftSystem.AirVehicle.Airframe.Wing",
        relationship_type="describes_aerodynamics",
    )
    reg.add(lnk)
    reg.add(lnk)
    with pytest.raises(DuplicateIdentifierError):
        reg.validate_all(aircraft, uid_reg)

    # Unit mismatch against DaveML variableDef.units rejected
    reg2 = CrossSchemaLinkRegistry()
    reg2.add(
        CrossSchemaLink(
            link_id="unit_bad",
            cpacs_uid=wing_uid,
            daveml_model_id="f16",
            daveml_var_id=first_var.var_id,
            wbs_path="AircraftSystem.AirVehicle.Airframe.Wing",
            relationship_type="describes_aerodynamics",
            unit_mapping=UnitMapping(cpacs_unit="rad", daveml_unit="__INVALID_UNIT__"),
        )
    )
    with pytest.raises(ReferenceIntegrityError):
        reg2.validate_all(aircraft, uid_reg)
