"""
Nacelle Demo — powered by the new ADH (MIL-STD-881F + SAWE RP A-8 + CPACS 3.5.1) implementation.

Demonstrates:
1. Loading legacy `aircraft_system.json` into typed `MSoSANode` models + `AliasRegistry`.
2. Importing authoritative DLR CPACS 3.5.1 `nacelles.xml` with XSD validation & Single Source of Truth.
3. Uniform axial-body iteration (`iter_axial_bodies`), mass & SAWE RP A-8 rollups.
4. Lossless deterministic export back to XSD-validated CPACS 3.5.1 XML and ADH JSON/YAML.
"""

from __future__ import annotations

from pathlib import Path

from aircraft_data_hierarchy.allocation import iter_axial_bodies
from aircraft_data_hierarchy.io import (
    export_cpacs_xml,
    import_cpacs_xml,
    load_adh_json,
    save_adh_json,
    save_adh_yaml,
)
from aircraft_data_hierarchy.work_breakdown_structure import AircraftSystem

DEMO_DIR = Path(__file__).resolve().parent
REPO_ROOT = DEMO_DIR.parents[1]
LEGACY_JSON = DEMO_DIR / "aircraft_system.json"
CPACS_NACELLES = REPO_ROOT / "CPACS-3.5.1" / "examples" / "nacelles.xml"


def run_nacelle_demo() -> AircraftSystem:
    # 1. Load realigned NacelleDemo aircraft_system.json directly into typed MSoSANode hierarchy
    if LEGACY_JSON.exists():
        realigned_ac = load_adh_json(LEGACY_JSON, AircraftSystem)
        nacelle_node = realigned_ac.get_by_alias("AircraftSystem.AirVehicle.Airframe.NacellesPylons")
        assert nacelle_node is not None and nacelle_node.geometry is not None
        print(f"[Realigned JSON] Loaded AircraftSystem (WBS {realigned_ac.wbs_no}); WBS 1.1.4 -> {type(nacelle_node).__name__} (has geometry)")

    # 2. Import authoritative CPACS 3.5.1 nacelles.xml with strict XSD & uID integrity checks
    aircraft, uid_reg = import_cpacs_xml(CPACS_NACELLES, validate_xsd=True, strict_duplicates=True)
    print(f"[CPACS 3.5.1] Imported {CPACS_NACELLES.name}: {len(uid_reg.definitions)} uIDs, {len(uid_reg.references)} uIDRefs")

    # 3. Single Source of Truth: authoritative engines live in WBS 3.1 (Propulsion.Engine), not duplicated
    assert aircraft.propulsion is not None and aircraft.propulsion.engine is not None
    assert aircraft.air_vehicle.shared_catalogs.engines is None
    engines = aircraft.propulsion.engine.architecture.engine
    print(f"[SSOT WBS 3.1] Authoritative engines in Propulsion.Engine: {[e.u_id for e in engines]}")

    # 4. Uniform domain protocol (NASA CR Sec. 10.5) over axial bodies
    bodies = list(iter_axial_bodies(aircraft))
    print(f"[Protocols] Axial bodies discovered: {[(b.body_kind, b.uid) for b in bodies]}")

    # 5. Assign WBS/SAWE masses and compute deterministic rollups
    if aircraft.air_vehicle.airframe.nacelles_pylons is not None:
        aircraft.air_vehicle.airframe.nacelles_pylons.mass_kg = 620.0
    aircraft.propulsion.engine.mass_kg = 2450.0
    print(f"[SAWE Rollup] Total mass: {aircraft.rollup_mass():.1f} kg | By group: {aircraft.rollup_by_sawe_group()}")

    # 6. Export to XSD-validated CPACS 3.5.1 XML and deterministic ADH JSON/YAML
    exported_xml = export_cpacs_xml(aircraft, validate_xsd=True)
    out_json = save_adh_json(aircraft, DEMO_DIR / "nacelle_demo_adh.json")
    out_yaml = save_adh_yaml(aircraft, DEMO_DIR / "nacelle_demo_adh.yaml")
    print(f"[Export] Validated CPACS XML ({len(exported_xml)} bytes), JSON -> {out_json.name}, YAML -> {out_yaml.name}")
    return aircraft


if __name__ == "__main__":
    run_nacelle_demo()
