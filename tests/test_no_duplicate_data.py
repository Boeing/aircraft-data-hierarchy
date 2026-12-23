"""Deterministic Single-Source-of-Truth & Zero-Duplicate-Data verification tests."""

from __future__ import annotations

import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, List, Tuple

import pytest
import yaml

from aircraft_data_hierarchy.io import export_cpacs_xml, import_cpacs_xml

REPO_ROOT = Path(__file__).resolve().parents[1]
CPACS_EXAMPLES_DIR = REPO_ROOT / "CPACS-3.5.1" / "examples"
WBS_DIR = REPO_ROOT / "src" / "aircraft_data_hierarchy" / "work_breakdown_structure"
TRACEABILITY_PATH = REPO_ROOT / "docs" / "architecture_plan" / "traceability_matrix.json"

STRICT_CPACS_351_FIXTURES = [
    "basicWing.xml",
    "canards.xml",
    "configurationDefinition.xml",
    "flightEnvelope.xml",
    "flightLoadCases.xml",
    "fuelTanks.xml",
    "fuselageProfiles.xml",
    "landingGears.xml",
    "nacelles.xml",
    "P3-Wing-Model-VT-plus-Rudder.xml",
    "profileBasedStructuralElement.xml",
    "simpleAircraft.xml",
    "simpleSystems.xml",
    "wing_cell_rib_spar.xml",
    "wing_cutOuts.xml",
    "wing_explicitRibPositioning.xml",
    "wingRib.xml",
    "wings_symmetry.xml",
]


def _collect_serialized_uids(obj: Any, path: str = "") -> List[Tuple[str, str]]:
    """Collect every (uID, json_path) definition in a serialized AircraftSystem JSON tree."""
    found: List[Tuple[str, str]] = []
    if isinstance(obj, dict):
        uid = obj.get("uID")
        if isinstance(uid, str):
            found.append((uid, path))
        for k, v in obj.items():
            found.extend(_collect_serialized_uids(v, f"{path}.{k}"))
    elif isinstance(obj, list):
        for i, item in enumerate(obj):
            found.extend(_collect_serialized_uids(item, f"{path}[{i}]"))
    return found


@pytest.mark.parametrize("filename", STRICT_CPACS_351_FIXTURES)
def test_zero_duplicate_uids_in_allocated_adh_repository(filename: str):
    """Every CPACS uID must exist in exactly ONE authoritative place in the serialized AircraftSystem."""
    xml_path = CPACS_EXAMPLES_DIR / filename
    assert xml_path.exists()

    aircraft, _ = import_cpacs_xml(xml_path, validate_xsd=True)
    dumped = json.loads(aircraft.model_dump_json(by_alias=True, exclude_none=True))

    by_uid: Dict[str, List[str]] = defaultdict(list)
    for uid, json_path in _collect_serialized_uids(dumped):
        by_uid[uid].append(json_path)

    duplicates = {uid: paths for uid, paths in by_uid.items() if len(paths) > 1}
    assert not duplicates, f"Duplicate uID data detected in {filename}: {duplicates}"


def test_single_source_of_truth_rotorcraft_and_engine_mutations_propagate():
    """Editing allocated rotorcraft or engine data in ADH must propagate to CPACS export (no shadow copies)."""
    # 1. Rotorcraft in simpleAircraft.xml
    aircraft, _ = import_cpacs_xml(CPACS_EXAMPLES_DIR / "simpleAircraft.xml", validate_xsd=True)
    rotors_node = aircraft.air_vehicle.airframe.rotors
    assert rotors_node is not None
    rotor = rotors_node.architecture["rotors"].rotor[0]
    rotor.name.value = "UpdatedPropellerSSOT"

    exported_rc = export_cpacs_xml(aircraft, validate_xsd=True)
    assert b"UpdatedPropellerSSOT" in exported_rc

    # 2. Authoritative engines in nacelles.xml live only in Propulsion.Engine (not duplicated in SharedCatalogs)
    nac_ac, _ = import_cpacs_xml(CPACS_EXAMPLES_DIR / "nacelles.xml", validate_xsd=True)
    assert nac_ac.air_vehicle.shared_catalogs.engines is None
    assert nac_ac.propulsion is not None and nac_ac.propulsion.engine is not None
    eng = nac_ac.propulsion.engine.architecture.engine[0]
    eng.name.value = "UpdatedEngineSSOT"

    exported_eng = export_cpacs_xml(nac_ac, validate_xsd=True)
    assert b"UpdatedEngineSSOT" in exported_eng


def test_zero_duplicate_entries_in_wbs_sawe_and_traceability_artifacts():
    """Canonical WBS taxonomy, SAWE crosswalk, and traceability matrix must have zero duplicate entries."""
    tax = yaml.safe_load((WBS_DIR / "wbs_taxonomy.yaml").read_text(encoding="utf-8"))
    nodes = tax["nodes"]
    assert [k for k, v in Counter(n["wbs_no"] for n in nodes).items() if v > 1] == []
    assert [k for k, v in Counter((n.get("parent_code"), n.get("wbs_name")) for n in nodes).items() if v > 1] == []

    sawe = yaml.safe_load((WBS_DIR / "sawe_crosswalk.yaml").read_text(encoding="utf-8"))
    seen_codes: Dict[str, List[str]] = defaultdict(list)
    for group_name, info in sawe["groups"].items():
        for code in info.get("wbs_codes", []):
            seen_codes[code].append(group_name)
    overlapping = {c: gs for c, gs in seen_codes.items() if len(gs) > 1}
    assert not overlapping, f"WBS codes assigned to multiple SAWE groups: {overlapping}"

    tm = json.loads(TRACEABILITY_PATH.read_text(encoding="utf-8"))
    entries = tm.get("entries", tm) if isinstance(tm, dict) else tm
    keys = [(e["source_standard"], e["source_identifier"]) for e in entries]
    assert [k for k, v in Counter(keys).items() if v > 1] == []


def test_zero_duplicate_data_files_in_repository_directories():
    """Ensure no accidental byte-identical duplicate data files exist in src/, tests/, docs/architecture_plan/, or CPACS examples."""
    check_dirs = [
        REPO_ROOT / "src",
        REPO_ROOT / "tests",
        REPO_ROOT / "docs" / "architecture_plan",
        CPACS_EXAMPLES_DIR,
    ]
    skip_parts = {"__pycache__", ".pytest_cache"}
    by_hash: Dict[str, List[str]] = defaultdict(list)

    for base in check_dirs:
        for p in sorted(base.rglob("*")):
            if not p.is_file():
                continue
            if any(part in skip_parts or part.endswith(".egg-info") for part in p.parts):
                continue
            if p.stat().st_size == 0 or p.name == "__init__.py":
                continue
            digest = hashlib.sha256(p.read_bytes()).hexdigest()
            by_hash[digest].append(str(p.relative_to(REPO_ROOT)))

    duplicates = {h: paths for h, paths in by_hash.items() if len(paths) > 1}
    assert not duplicates, f"Duplicate files detected: {duplicates}"


def test_zero_duplicate_aliases_in_aliases_txt():
    """Verify demos/NacelleDemo/aircraft_data_hierarchy_aliases.txt has 0 duplicate aliases or target paths."""
    aliases_path = REPO_ROOT / "demos" / "NacelleDemo" / "aircraft_data_hierarchy_aliases.txt"
    assert aliases_path.exists()

    names: List[str] = []
    targets: List[str] = []
    for raw_line in aliases_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        assert "=" in line, f"Malformed alias line: {line}"
        lhs, rhs = [part.strip() for part in line.split("=", 1)]
        target = rhs.strip('"')
        assert lhs.isidentifier(), f"Alias name must be a valid Python identifier: {lhs}"
        names.append(lhs)
        targets.append(target)

    assert len(names) >= 508, f"Expected all 508+ extended WBS paths, got {len(names)}"
    assert [k for k, v in Counter(names).items() if v > 1] == [], "Duplicate alias names found!"
    assert [k for k, v in Counter(targets).items() if v > 1] == [], "Duplicate target paths found!"
    # Legacy prototype paths must not appear
    for legacy in (
        "AircraftSystem.AirVehicle.Propulsion",
        "AircraftSystem.AirVehicle.Avionics",
        "AircraftSystem.AirVehicle.VehicleSubsystems.LandingGear",
        "AircraftSystem.AirVehicle.VehicleSubsystems.FuelSubsystem",
    ):
        assert legacy not in targets, f"Legacy path still present in aliases file: {legacy}"

