"""WP-3 & WP-4 verification tests: CPACS 3.5.1 allocation, XSD validation, and lossless round-trip."""

from pathlib import Path

import pytest

from aircraft_data_hierarchy.allocation import (
    iter_axial_bodies,
    iter_lifting_surfaces,
)
from aircraft_data_hierarchy.io import (
    DuplicateIdentifierError,
    ReferenceIntegrityError,
    SchemaValidationError,
    export_cpacs_xml,
    import_cpacs_xml,
    load_adh_json,
    load_adh_yaml,
    save_adh_json,
    save_adh_yaml,
)
from aircraft_data_hierarchy.work_breakdown_structure import AircraftSystem
from aircraft_data_hierarchy.work_breakdown_structure.wbs.air_vehicle import (
    Airframe,
    AirVehicle,
    Wing,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
EXAMPLES_DIR = REPO_ROOT / "CPACS-3.5.1" / "examples"

ROUNDTRIP_FIXTURES = [
    "simpleAircraft.xml",
    "basicWing.xml",
    "canards.xml",
    "P3-Wing-Model-VT-plus-Rudder.xml",
    "nacelles.xml",
    "landingGears.xml",
    "fuelTanks.xml",
    "simpleSystems.xml",
    "wing_cell_rib_spar.xml",
    "fuselageProfiles.xml",
    "flightEnvelope.xml",
    "wingRib.xml",
    "wings_symmetry.xml",
    "wing_cutOuts.xml",
    "configurationDefinition.xml",
    "flightLoadCases.xml",
    "profileBasedStructuralElement.xml",
    "wing_explicitRibPositioning.xml",
]


def _assert_cpacs_xml_semantic_equivalence(
    xml_a: bytes, xml_b: bytes, *, ignore_root_schema_location: bool = False
) -> None:
    """Verify deep structural, attribute, and numeric (rtol=1e-12) equivalence between two CPACS XML trees."""
    import math
    from lxml import etree

    parser = etree.XMLParser(remove_comments=True, load_dtd=False, resolve_entities=False, no_network=True)
    root_a = etree.fromstring(xml_a, parser=parser)
    root_b = etree.fromstring(xml_b, parser=parser)

    def _local(tag: str) -> str:
        return tag.split("}", 1)[1] if "}" in tag else tag

    def _compare(el_a: etree._Element, el_b: etree._Element, path: str) -> None:
        assert _local(el_a.tag) == _local(el_b.tag), f"Tag mismatch at {path}: {el_a.tag} != {el_b.tag}"
        # Compare attributes (every original attribute must be preserved; schema defaults may be materialized)
        attrs_a = {
            _local(k): v
            for k, v in el_a.attrib.items()
            if not (ignore_root_schema_location and _local(k) == "noNamespaceSchemaLocation")
        }
        attrs_b = {
            _local(k): v
            for k, v in el_b.attrib.items()
            if not (ignore_root_schema_location and _local(k) == "noNamespaceSchemaLocation")
        }
        for k, va in attrs_a.items():
            assert k in attrs_b, f"Attribute @{k} dropped at {path} (orig={va!r})"
            vb = attrs_b[k]
            if va != vb:
                try:
                    assert math.isclose(float(va), float(vb), rel_tol=1e-12, abs_tol=1e-15), (
                        f"Attribute float mismatch at {path}/@{k}: {va!r} != {vb!r}"
                    )
                except ValueError:
                    assert va.lower() == vb.lower(), f"Attribute mismatch at {path}/@{k}: {va!r} != {vb!r}"

        # Compare text content (numeric-aware for floats and semicolon vectors)
        ta = " ".join((el_a.text or "").split())
        tb = " ".join((el_b.text or "").split())
        if ta != tb:
            if ";" in ta and ";" in tb:
                fa = [float(x) for x in ta.split(";") if x.strip()]
                fb = [float(x) for x in tb.split(";") if x.strip()]
                assert len(fa) == len(fb), f"Vector length mismatch at {path}"
                for x, y in zip(fa, fb):
                    assert math.isclose(x, y, rel_tol=1e-12, abs_tol=1e-15), f"Vector value mismatch at {path}: {x} != {y}"
            else:
                try:
                    assert math.isclose(float(ta), float(tb), rel_tol=1e-12, abs_tol=1e-15), (
                        f"Float mismatch at {path}: {ta} != {tb}"
                    )
                except ValueError:
                    assert ta == tb, f"Text mismatch at {path}: {ta!r} != {tb!r}"

        # Compare child elements grouped by local tag (CPACS xs:all allows reordering)
        ch_a: dict[str, list[etree._Element]] = {}
        ch_b: dict[str, list[etree._Element]] = {}
        for c in el_a:
            if isinstance(c.tag, str):
                ch_a.setdefault(_local(c.tag), []).append(c)
        for c in el_b:
            if isinstance(c.tag, str):
                ch_b.setdefault(_local(c.tag), []).append(c)
        assert set(ch_a.keys()) == set(ch_b.keys()), f"Child tag set mismatch at {path}: {set(ch_a)} != {set(ch_b)}"
        for tag in sorted(ch_a.keys()):
            list_a, list_b = ch_a[tag], ch_b[tag]
            assert len(list_a) == len(list_b), f"Child count mismatch for <{tag}> at {path}: {len(list_a)} != {len(list_b)}"
            for i, (ca, cb) in enumerate(zip(list_a, list_b)):
                _compare(ca, cb, f"{path}/{tag}[{i}]")

    _compare(root_a, root_b, "/cpacs")


@pytest.mark.parametrize("filename", ROUNDTRIP_FIXTURES)
def test_authoritative_cpacs_roundtrip_and_xsd_validation(filename: str):
    xml_path = EXAMPLES_DIR / filename
    assert xml_path.exists(), f"Missing CPACS fixture: {xml_path}"
    orig_bytes = xml_path.read_bytes()

    # 1. Import & allocate into ADH AircraftSystem (with XSD validation)
    aircraft, reg1 = import_cpacs_xml(xml_path, validate_xsd=True)
    assert isinstance(aircraft, AircraftSystem)
    assert len(aircraft.transaction_log) >= 1
    assert aircraft.transaction_log[0].action == "allocate"

    # 2. Export back to CPACS 3.5.1 XML (with post-export XSD validation)
    exported_bytes = export_cpacs_xml(aircraft, validate_xsd=True)
    assert exported_bytes.startswith(b"<?xml")

    # 3. Lossless check: compare ORIGINAL source XML directly against exported XML
    _assert_cpacs_xml_semantic_equivalence(orig_bytes, exported_bytes, ignore_root_schema_location=True)

    # 4. Determinism: second export produces byte-identical XML
    exported_bytes_2 = export_cpacs_xml(aircraft, validate_xsd=True)
    assert exported_bytes == exported_bytes_2

    # 5. Re-import exported XML, re-export, and verify exact idempotency + uID equivalence
    aircraft_rt, reg2 = import_cpacs_xml(exported_bytes, validate_xsd=True)
    exported_rt = export_cpacs_xml(aircraft_rt, validate_xsd=True)
    assert exported_bytes == exported_rt
    assert set(reg1.definitions.keys()) == set(reg2.definitions.keys())
    assert sorted(uid for uid, _ in reg1.references) == sorted(uid for uid, _ in reg2.references)


def test_simple_aircraft_semantic_wbs_allocation_and_protocols():
    aircraft, reg = import_cpacs_xml(EXAMPLES_DIR / "simpleAircraft.xml", validate_xsd=True)
    assert len(reg.definitions) > 0
    assert aircraft.air_vehicle is not None
    assert aircraft.air_vehicle.airframe is not None
    assert aircraft.air_vehicle.airframe.fuselage is not None
    assert aircraft.air_vehicle.airframe.wing is not None

    # Shared catalogs populated without duplicating into WBS leaves
    catalogs = aircraft.air_vehicle.shared_catalogs
    assert catalogs.profiles is not None

    # Uniform domain protocols (NASA CR Sec. 10.5)
    surfaces = list(iter_lifting_surfaces(aircraft))
    bodies = list(iter_axial_bodies(aircraft))
    assert len(surfaces) >= 1
    assert len(bodies) >= 1


def test_vtp_classified_under_empennage():
    aircraft, _ = import_cpacs_xml(EXAMPLES_DIR / "P3-Wing-Model-VT-plus-Rudder.xml", validate_xsd=True)
    emp = aircraft.air_vehicle.airframe.empennage
    assert emp is not None
    assert emp.vertical_stabilizer is not None
    assert len(emp.vertical_stabilizer.architecture) >= 1


def test_toolspecific_raw_xml_preserved_verbatim():
    aircraft, _ = import_cpacs_xml(EXAMPLES_DIR / "toolspecific.xml", validate_xsd=False)
    ts = aircraft.cpacs_context.toolspecific
    assert ts is not None
    assert len(ts.tool) == 1
    assert ts.tool[0].name.value == "myToolName"
    assert len(ts.tool[0].raw_xml) == 1
    exported = export_cpacs_xml(aircraft, validate_xsd=False)
    assert b"myToolName" in exported
    assert b"childElement1" in exported


def test_fuel_tanks_allocated_to_propulsion_wbs_3_3_1():
    aircraft, _ = import_cpacs_xml(EXAMPLES_DIR / "fuelTanks.xml", validate_xsd=True)
    assert aircraft.propulsion is not None
    assert aircraft.propulsion.fuel_system is not None
    assert aircraft.propulsion.fuel_system.fuel_tanks is not None
    assert len(aircraft.propulsion.fuel_system.fuel_tanks.architecture) >= 1


def test_landing_gears_allocated_to_airframe_wbs_1_1_5():
    aircraft, _ = import_cpacs_xml(EXAMPLES_DIR / "landingGears.xml", validate_xsd=True)
    assert aircraft.air_vehicle.airframe.landing_gear is not None
    assert len(aircraft.air_vehicle.airframe.landing_gear.architecture) >= 1


def test_cpacs_error_handling_invalid_xml_duplicate_uid_and_dangling_ref():
    # Invalid XML against XSD
    with pytest.raises(SchemaValidationError):
        import_cpacs_xml(b"<cpacs><invalidElement/></cpacs>", validate_xsd=True)

    # Duplicate uID
    dup_xml = b"""<?xml version="1.0" encoding="UTF-8"?>
    <cpacs>
      <header>
        <name>DupTest</name>
        <version>1.0</version>
        <versionInfos>
          <versionInfo version="1.0">
            <cpacsVersion>3.5</cpacsVersion>
            <creator>Test</creator>
            <timestamp>2026-01-01T00:00:00</timestamp>
            <description>Dup</description>
          </versionInfo>
        </versionInfos>
      </header>
      <vehicles>
        <profiles>
          <wingAirfoils>
            <wingAirfoil uID="dup_id"><name>A</name><pointList><x mapType="vector">0;1</x><y mapType="vector">0;0</y><z mapType="vector">0;0</z></pointList></wingAirfoil>
            <wingAirfoil uID="dup_id"><name>B</name><pointList><x mapType="vector">0;1</x><y mapType="vector">0;0</y><z mapType="vector">0;0</z></pointList></wingAirfoil>
          </wingAirfoils>
        </profiles>
      </vehicles>
    </cpacs>"""
    with pytest.raises(DuplicateIdentifierError):
        import_cpacs_xml(dup_xml, validate_xsd=False, strict_duplicates=True)

    # Dangling uIDRef in strict mode
    dangling_xml = b"""<?xml version="1.0" encoding="UTF-8"?>
    <cpacs>
      <header>
        <name>RefTest</name>
        <version>1.0</version>
        <versionInfos>
          <versionInfo version="1.0">
            <cpacsVersion>3.5</cpacsVersion>
            <creator>Test</creator>
            <timestamp>2026-01-01T00:00:00</timestamp>
            <description>Ref</description>
          </versionInfo>
        </versionInfos>
      </header>
      <vehicles>
        <aircraft>
          <model uID="ac1">
            <name>AC</name>
            <engines>
              <engine uID="eng_pos_1">
                <name>Eng1</name>
                <parentUID>ac1</parentUID>
                <transformation/>
                <engineUID>nonexistent_engine_uid</engineUID>
              </engine>
            </engines>
          </model>
        </aircraft>
      </vehicles>
    </cpacs>"""
    with pytest.raises(ReferenceIntegrityError):
        import_cpacs_xml(dangling_xml, validate_xsd=True, strict_references=True)


def test_adh_json_and_yaml_persistence_roundtrip(tmp_path: Path):
    aircraft = AircraftSystem(
        air_vehicle=AirVehicle(airframe=Airframe(wing=Wing(mass_kg=3500.0)))
    )
    jpath = save_adh_json(aircraft, tmp_path / "adh.json")
    loaded_j = load_adh_json(jpath, AircraftSystem)
    assert loaded_j.rollup_mass() == 3500.0

    ypath = save_adh_yaml(aircraft, tmp_path / "adh.yaml")
    loaded_y = load_adh_yaml(ypath, AircraftSystem)
    assert loaded_y.rollup_mass() == 3500.0
