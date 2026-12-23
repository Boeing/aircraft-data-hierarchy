"""Public API import integrity tests covering legacy and modern ADH packages."""

import pytest


def test_top_level_and_subpackage_imports():
    try:
        from aircraft_data_hierarchy import (
            AircraftSystem,
            Behavior,
            CommonBaseModel,
            DataExchange,
            Requirements,
        )
        from aircraft_data_hierarchy.allocation import (
            CrossSchemaLinkRegistry,
            UIDRegistry,
            allocate_cpacs_to_adh,
            allocate_daveml_to_adh,
        )
        from aircraft_data_hierarchy.io import (
            export_cpacs_xml,
            export_daveml_xml,
            import_cpacs_xml,
            import_daveml_xml,
            load_adh_json,
            save_adh_json,
        )
        from aircraft_data_hierarchy.schemas.cpacs import CPACSDocument
        from aircraft_data_hierarchy.schemas.daveml import DaveMLDocument
        from aircraft_data_hierarchy.work_breakdown_structure import Equipment
        from aircraft_data_hierarchy.work_breakdown_structure.airframe import (
            AerodynamicsData,
            Component,
            Loft,
        )
        from aircraft_data_hierarchy.work_breakdown_structure.propulsion import (
            Propulsion,
            PropulsionCycle,
            PropulsionGeometry,
        )
        from aircraft_data_hierarchy.work_breakdown_structure.systems import (
            System,
            SystemAttributes,
            create_system_diagram,
        )
    except ImportError as exc:
        pytest.fail(f"Failed to import public ADH symbol: {exc}")

    for sym in (
        AircraftSystem,
        Behavior,
        CommonBaseModel,
        DataExchange,
        Requirements,
        CrossSchemaLinkRegistry,
        UIDRegistry,
        allocate_cpacs_to_adh,
        allocate_daveml_to_adh,
        export_cpacs_xml,
        export_daveml_xml,
        import_cpacs_xml,
        import_daveml_xml,
        load_adh_json,
        save_adh_json,
        CPACSDocument,
        DaveMLDocument,
        Equipment,
        AerodynamicsData,
        Component,
        Loft,
        Propulsion,
        PropulsionCycle,
        PropulsionGeometry,
        System,
        SystemAttributes,
        create_system_diagram,
    ):
        assert sym is not None
