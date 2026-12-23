"""WP-6 Cross-Schema Interoperability, Provenance & Partial Dataset V&V Tests (Categories L, M, O)."""

from pathlib import Path

import pytest

from aircraft_data_hierarchy.allocation import (
    CrossSchemaLink,
    CrossSchemaLinkRegistry,
    UnitMapping,
)
from aircraft_data_hierarchy.io import (
    ReferenceIntegrityError,
    export_cpacs_xml,
    import_cpacs_xml,
    import_daveml_xml,
    load_adh_json,
    save_adh_json,
)
from aircraft_data_hierarchy.schemas.cpacs.base import SourceProvenance
from aircraft_data_hierarchy.work_breakdown_structure import AircraftSystem
from aircraft_data_hierarchy.work_breakdown_structure.wbs.air_vehicle import (
    Airframe,
    AirVehicle,
    Wing,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
CPACS_SIMPLE = REPO_ROOT / "CPACS-3.5.1" / "examples" / "simpleAircraft.xml"
DAVEML_F16 = REPO_ROOT / "DaveML" / "examples" / "F16_aero.dml"


def test_cross_schema_cpacs_and_daveml_unified_aircraft_system():
    # 1. Load CPACS Architecture into AircraftSystem
    aircraft, uid_reg = import_cpacs_xml(CPACS_SIMPLE, validate_xsd=True)

    # 2. Attach DaveML Behavior into the SAME AircraftSystem
    aircraft, binding = import_daveml_xml(
        DAVEML_F16,
        aircraft=aircraft,
        model_id="f16_aero_model",
        domain="aerodynamics",
        target_wbs_path="AircraftSystem.AirVehicle",
        validate_dtd=True,
        validate_ids=True,
    )

    # Pick a real CPACS Wing uID and a real DaveML varID
    wing_uid = aircraft.air_vehicle.airframe.wing.architecture[0].u_id
    first_var_id = binding.davefunc.variable_def[0].var_id

    links = CrossSchemaLinkRegistry()
    links.add(
        CrossSchemaLink(
            link_id="LINK-001",
            cpacs_uid=wing_uid,
            daveml_model_id="f16_aero_model",
            daveml_var_id=first_var_id,
            wbs_path="AircraftSystem.AirVehicle.Airframe.Wing",
            relationship_type="describes_aerodynamics",
            unit_mapping=UnitMapping(
                cpacs_unit="m/s",
                daveml_unit=binding.davefunc.variable_def[0].units,
                conversion_note="1 m/s = 3.2808399 ft/s (explicit; no silent conversion)",
            ),
            provenance=SourceProvenance(
                standard="ADH",
                version="1.0.0",
                source_file="test_cross_schema.py",
                source_xpath_or_id="LINK-001",
            ),
        )
    )
    # Valid link passes
    links.validate_all(aircraft, uid_reg)

    # Broken CPACS uID fails explicitly
    bad_cpacs = CrossSchemaLinkRegistry(
        links=[
            CrossSchemaLink(
                link_id="LINK-BAD-CPACS",
                cpacs_uid="nonexistent_uid",
                daveml_model_id="f16_aero_model",
                wbs_path="AircraftSystem.AirVehicle.Airframe.Wing",
                relationship_type="describes_aerodynamics",
            )
        ]
    )
    with pytest.raises(ReferenceIntegrityError):
        bad_cpacs.validate_all(aircraft, uid_reg)

    # Broken DaveML varID fails explicitly
    bad_var = CrossSchemaLinkRegistry(
        links=[
            CrossSchemaLink(
                link_id="LINK-BAD-VAR",
                cpacs_uid=wing_uid,
                daveml_model_id="f16_aero_model",
                daveml_var_id="nonexistent_var_id",
                wbs_path="AircraftSystem.AirVehicle.Airframe.Wing",
                relationship_type="describes_aerodynamics",
            )
        ]
    )
    with pytest.raises(ReferenceIntegrityError):
        bad_var.validate_all(aircraft, uid_reg)


def test_incomplete_adh_dataset_fails_explicitly_without_fabricating_header(tmp_path: Path):
    partial = AircraftSystem(
        air_vehicle=AirVehicle(airframe=Airframe(wing=Wing(mass_kg=1200.0)))
    )
    # Exporting partial ADH without CPACS header must raise ValueError, never fabricate data
    with pytest.raises(ValueError, match="cpacs_context.header"):
        export_cpacs_xml(partial)

    # Persisting partial ADH to JSON preserves data & transaction log cleanly
    partial.record_transaction(
        actor_or_tool="test_partial",
        action="update",
        target_path="AircraftSystem.AirVehicle.Airframe.Wing",
        summary="Set wing mass estimate",
    )
    out = save_adh_json(partial, tmp_path / "partial.json")
    loaded = load_adh_json(out, AircraftSystem)
    assert loaded.rollup_mass() == 1200.0
    assert len(loaded.transaction_log) == 1
