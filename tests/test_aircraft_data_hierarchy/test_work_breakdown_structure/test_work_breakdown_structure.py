"""Unit tests for AircraftSystem, MSoSANode, programmatic WBS branches, and deterministic logging."""

from datetime import datetime, timezone

from aircraft_data_hierarchy.work_breakdown_structure.msosa_node import MSoSANode
from aircraft_data_hierarchy.work_breakdown_structure.wbs.programmatic import (
    Facilities,
    ProductionSystem,
    ProgramManagement,
    SupportEquipment,
    Sustainment,
    SystemsEngineering,
    TestEvaluation as WbsTestEvaluation,
    Training,
)
from aircraft_data_hierarchy.work_breakdown_structure.work_breakdown_structure import AircraftSystem


def test_msosa_node_default_roundtrip():
    node = MSoSANode(wbs_no="1.1.1", mass_kg=42.5, sawe_group="SAWE_G04_FUSELAGE")
    reloaded = MSoSANode.model_validate(node.model_dump())
    assert reloaded.wbs_no == "1.1.1"
    assert reloaded.wbs_name == "WBS Node"
    assert reloaded.mass_kg == 42.5


def test_programmatic_wbs_branches_and_mass_rollup():
    ac = AircraftSystem(
        production_system=ProductionSystem(mass_kg=100.0),
        training=Training(mass_kg=50.0),
        support_equipment=SupportEquipment(mass_kg=25.0),
        facilities=Facilities(),
        program_management=ProgramManagement(),
        systems_engineering=SystemsEngineering(),
        test_evaluation=WbsTestEvaluation(),
        sustainment=Sustainment(),
    )
    assert ac.production_system.wbs_no == "4.0"
    assert ac.training.wbs_no == "5.0"
    assert ac.support_equipment.wbs_no == "6.0"
    assert ac.facilities.wbs_no == "7.0"
    assert ac.program_management.wbs_no == "8.0"
    assert ac.systems_engineering.wbs_no == "9.0"
    assert ac.test_evaluation.wbs_no == "10.0"
    assert ac.sustainment.wbs_no == "11.0"
    assert ac.rollup_mass() == 175.0


def test_deterministic_transaction_timestamp():
    fixed_ts = datetime(2026, 1, 1, 12, 0, 0, tzinfo=timezone.utc)
    ac = AircraftSystem()
    entry = ac.record_transaction(
        actor_or_tool="test_suite",
        action="validate",
        target_path="AircraftSystem",
        summary="Deterministic check",
        timestamp=fixed_ts,
    )
    assert entry.timestamp == fixed_ts
    assert ac.transaction_log[0].timestamp == fixed_ts
