"""CPACS 3.5.1 extended fixture round-trips, legacy-version rejection, and PropulsionDemo smoke test."""

import importlib.util
import time
from pathlib import Path

import pytest

from aircraft_data_hierarchy.io import SchemaValidationError, export_cpacs_xml, import_cpacs_xml

REPO_ROOT = Path(__file__).resolve().parents[1]
EXAMPLES_DIR = REPO_ROOT / "CPACS-3.5.1" / "examples"
PROP_DEMO_GEN = REPO_ROOT / "demos" / "PropulsionDemo" / "utils" / "generate_demo_adh.py"


def test_propulsion_demo_generate_adh_runs_from_src():
    """Verify PropulsionDemo's generate_test_ADH_propulsion() runs cleanly using promoted src/ models."""
    spec = importlib.util.spec_from_file_location("generate_demo_adh", PROP_DEMO_GEN)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    adh = mod.generate_test_ADH_propulsion()
    assert adh.name == "Engine"
    assert adh.cycle is not None
    assert len(adh.cycle.design_point.elements) == 19
    assert len(adh.cycle.od_points) == 2


@pytest.mark.parametrize(
    "filename",
    [
        "configurationDefinition.xml",
        "flightLoadCases.xml",
        "profileBasedStructuralElement.xml",
        "wing_explicitRibPositioning.xml",
    ],
)
def test_remaining_strict_cpacs_351_fixtures_roundtrip(filename: str):
    """Completes 18/18 coverage of all strictly CPACS 3.5.1-valid examples in CPACS-3.5.1/examples/."""
    xml_path = EXAMPLES_DIR / filename
    assert xml_path.exists()

    t0 = time.perf_counter()
    aircraft, reg1 = import_cpacs_xml(xml_path, validate_xsd=True)
    exported = export_cpacs_xml(aircraft, validate_xsd=True)
    elapsed = time.perf_counter() - t0

    _, reg2 = import_cpacs_xml(exported, validate_xsd=True)
    assert set(reg1.definitions.keys()) == set(reg2.definitions.keys())
    assert len(reg1.references) == len(reg2.references)
    assert elapsed < 10.0, f"{filename} round-trip took {elapsed:.2f}s"


@pytest.mark.slow
@pytest.mark.parametrize(
    "filename",
    [
        "cs23_base.xml",
        "D150-BWB-2035.xml",
        "D250-TF-2040.xml",
    ],
)
def test_legacy_non_351_large_aircraft_xmls_rejected_by_strict_xsd_gate(filename: str):
    """Verify multi-MB legacy CPACS 3.2/3.3/3.4 files are rejected cleanly under strict 3.5.1 XSD mode."""
    xml_path = EXAMPLES_DIR / filename
    assert xml_path.exists()
    with pytest.raises(SchemaValidationError) as exc_info:
        import_cpacs_xml(xml_path, validate_xsd=True)
    assert len(exc_info.value.errors) > 0
