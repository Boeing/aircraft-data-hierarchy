"""WP-1 verification tests: WBS reconciliation, SAWE RP A-8 rollups, NacelleDemo loading, and import speed."""

import json
import subprocess
import sys
from pathlib import Path

import openpyxl
import yaml

from aircraft_data_hierarchy.work_breakdown_structure import (
    AircraftSystem,
    AliasRegistry,
    MSoSANode,
)
from aircraft_data_hierarchy.work_breakdown_structure.wbs.air_vehicle import (
    Airframe,
    AirVehicle,
    AvionicsIntegration,
    BasicStructure,
    Fuselage,
    LandingGear,
    NacellesPylons,
    PropulsionIntegration,
    Wing,
)
from aircraft_data_hierarchy.work_breakdown_structure.wbs.avionics import Avionics
from aircraft_data_hierarchy.work_breakdown_structure.wbs.propulsion import (
    Engine,
    FuelSystem,
    FuelTanks,
    Propulsion as PropulsionWBS,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
WORKBOOK_PATH = REPO_ROOT / "WBS" / "Aircraft WBS MIL-STD-881F Level 7.xlsx"
TAXONOMY_PATH = REPO_ROOT / "src" / "aircraft_data_hierarchy" / "work_breakdown_structure" / "wbs_taxonomy.yaml"
CROSSWALK_PATH = REPO_ROOT / "src" / "aircraft_data_hierarchy" / "work_breakdown_structure" / "sawe_crosswalk.yaml"
NACELLE_JSON_PATH = REPO_ROOT / "demos" / "NacelleDemo" / "aircraft_system.json"


def test_wbs_taxonomy_contains_all_498_workbook_nodes():
    wb = openpyxl.load_workbook(WORKBOOK_PATH, data_only=True)
    ws = wb["Master WBS"]
    wb_codes = set()
    for r in range(3, ws.max_row + 1):
        code = ws.cell(r, 1).value
        if code is not None:
            wb_codes.add(str(code).strip())

    taxonomy = yaml.safe_load(TAXONOMY_PATH.read_text(encoding="utf-8"))
    tax_codes = {n["wbs_no"] for n in taxonomy["nodes"]}

    missing = wb_codes - tax_codes
    assert len(wb_codes) == 498
    assert not missing, f"Missing MIL-STD-881F L7 codes in wbs_taxonomy.yaml: {sorted(missing)[:10]}"


def test_sawe_crosswalk_has_all_20_weight_empty_groups():
    crosswalk = yaml.safe_load(CROSSWALK_PATH.read_text(encoding="utf-8"))
    assert crosswalk["standard"] == "SAWE RP A-8:2015a"
    assert len(crosswalk["groups"]) == 20
    assert "1.1.2" in crosswalk["groups"]["SAWE_G01_WING"]["wbs_codes"]
    assert "1.1.5" in crosswalk["groups"]["SAWE_G05_ALIGHTING_GEAR"]["wbs_codes"]
    assert "3.3" in crosswalk["groups"]["SAWE_G08_PROPULSION"]["wbs_codes"]


def test_msosa_views_and_integration_references():
    aircraft = AircraftSystem(
        air_vehicle=AirVehicle(
            airframe=Airframe(
                fuselage=Fuselage(mass_kg=5000.0),
                wing=Wing(mass_kg=4200.0),
                landing_gear=LandingGear(mass_kg=1100.0),
                nacelles_pylons=NacellesPylons(mass_kg=850.0),
            ),
            propulsion_integration=PropulsionIntegration(),
            avionics_integration=AvionicsIntegration(),
        ),
        propulsion=PropulsionWBS(
            engine=Engine(mass_kg=3200.0),
            fuel_system=FuelSystem(fuel_tanks=FuelTanks(mass_kg=450.0)),
        ),
        avionics=Avionics(mass_kg=600.0),
    )

    assert isinstance(aircraft, MSoSANode)
    assert aircraft.air_vehicle.propulsion_integration.propulsion_ref_wbs == "3.0"
    assert aircraft.air_vehicle.avionics_integration.avionics_ref_wbs == "2.0"

    # Recursive mass rollup
    assert aircraft.rollup_mass() == 15400.0

    # SAWE RP A-8 group rollup
    sawe_totals = aircraft.rollup_by_sawe_group()
    assert sawe_totals["SAWE_G04_FUSELAGE"] == 5000.0
    assert sawe_totals["SAWE_G01_WING"] == 4200.0
    assert sawe_totals["SAWE_G05_ALIGHTING_GEAR"] == 1100.0
    assert sawe_totals["SAWE_G06_ENGINE_SECTION_NACELLE"] == 850.0
    assert sawe_totals["SAWE_G08_PROPULSION"] == 3650.0
    assert sawe_totals["SAWE_G14_AVIONICS"] == 600.0


def test_alias_registry_and_legacy_path_resolution():
    aircraft = AircraftSystem(
        air_vehicle=AirVehicle(
            airframe=Airframe(
                wing=Wing(mass_kg=1000.0),
                landing_gear=LandingGear(mass_kg=250.0),
                nacelles_pylons=NacellesPylons(mass_kg=300.0),
            )
        ),
        propulsion=PropulsionWBS(fuel_system=FuelSystem(mass_kg=120.0)),
        avionics=Avionics(mass_kg=80.0),
    )

    reg = AliasRegistry()
    assert aircraft.get_by_alias("Wing", reg).mass_kg == 1000.0
    assert aircraft.get_by_alias("Nacelle", reg).mass_kg == 300.0
    # Legacy prototype ADH paths
    assert aircraft.get_by_alias("AircraftSystem.AirVehicle.Propulsion", reg).wbs_no == "3.0"
    assert aircraft.get_by_alias("AircraftSystem.AirVehicle.Avionics", reg).wbs_no == "2.0"
    assert aircraft.get_by_alias("AircraftSystem.AirVehicle.VehicleSubsystems.LandingGear", reg).mass_kg == 250.0
    assert aircraft.get_by_alias("AircraftSystem.AirVehicle.VehicleSubsystems.FuelSubsystem", reg).mass_kg == 120.0


def test_nacelle_demo_json_validates_into_typed_msosa_nodes():
    raw = json.loads(NACELLE_JSON_PATH.read_text(encoding="utf-8"))
    assert "AircraftSystem" not in raw, "aircraft_system.json must use canonical root without legacy wrapper"
    aircraft = AircraftSystem.model_validate(raw)

    assert aircraft.wbs_no == "0.0"
    assert isinstance(aircraft.air_vehicle, AirVehicle)
    assert aircraft.air_vehicle.wbs_no == "1.0"
    assert isinstance(aircraft.air_vehicle.airframe, Airframe)
    assert aircraft.air_vehicle.airframe.wbs_no == "1.1"
    assert isinstance(aircraft.air_vehicle.airframe.nacelles_pylons, NacellesPylons)
    assert aircraft.air_vehicle.airframe.nacelles_pylons.wbs_no == "1.1.4"
    assert isinstance(aircraft.air_vehicle.airframe.nacelles_pylons.basic_structure, BasicStructure)
    assert aircraft.air_vehicle.airframe.nacelles_pylons.geometry is not None


def test_digital_thread_transaction_log():
    aircraft = AircraftSystem()
    entry = aircraft.record_transaction(
        actor_or_tool="test_suite",
        action="validate",
        target_path="AircraftSystem.AirVehicle.Airframe.Wing",
        summary="Verified WBS 1.1.2 alignment",
        source_standard="MIL-STD-881F",
    )
    assert len(aircraft.transaction_log) == 1
    assert aircraft.transaction_log[0].actor_or_tool == entry.actor_or_tool


def test_import_speed_under_half_second():
    proc = subprocess.run(
        [sys.executable, "-c", "import aircraft_data_hierarchy"],
        capture_output=True,
        text=True,
        check=True,
    )
    assert proc.returncode == 0
    # Subprocess startup + import must stay well under 1.0s; measure pure import inside Python
    proc2 = subprocess.run(
        [
            sys.executable,
            "-c",
            "import time; t0=time.perf_counter(); import aircraft_data_hierarchy; print(time.perf_counter()-t0)",
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    import_secs = float(proc2.stdout.strip())
    assert import_secs < 0.5, f"import aircraft_data_hierarchy took {import_secs:.3f}s (budget: < 0.5s)"
