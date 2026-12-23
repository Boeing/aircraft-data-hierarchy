"""
Aircraft Vehicle Systems Demo — powered by the reconciled ADH Pydantic v2 implementation.

Replaces the legacy standalone Pydantic v1 models with direct imports from
`aircraft_data_hierarchy.work_breakdown_structure.systems` and integrates them into
the MIL-STD-881F / SAWE RP A-8 `AircraftSystem` hierarchy with first-class JSON/YAML I/O.
"""

from __future__ import annotations

from pathlib import Path
from typing import Tuple

from aircraft_data_hierarchy.io import load_adh_json, save_adh_json, save_adh_yaml
from aircraft_data_hierarchy.work_breakdown_structure import AircraftSystem
from aircraft_data_hierarchy.work_breakdown_structure.systems import (
    CoolingRequirements,
    DataSignal,
    FluidFlowCharacteristics,
    FunctionalBlock,
    PhysicalCharacteristics,
    PowerRequirements,
    SignalDirection,
    SignalType,
    SystemAttributes,
    VehicleSystem,
    create_system_attribute_tables,
    create_system_diagram,
)
from aircraft_data_hierarchy.work_breakdown_structure.wbs.air_vehicle import (
    AirVehicle,
    VehicleSubsystems,
)

# Backward-compatible alias for legacy notebook imports
System = VehicleSystem


def build_demo_hydraulic_system() -> VehicleSystem:
    """Construct a validated Aircraft Hydraulic Power System using ADH v2 models."""
    blocks = [
        FunctionalBlock(
            block_id="EDP",
            name="Engine-Driven Pump",
            description="Primary variable-displacement axial piston hydraulic pump.",
            inputs=["Shaft Torque", "Reservoir Suction"],
            outputs=["3000 psi Supply"],
        ),
        FunctionalBlock(
            block_id="ACMP",
            name="AC Motor Pump",
            description="Electric backup hydraulic pump for redundancy and ground ops.",
            inputs=["115V AC Power", "Reservoir Suction"],
            outputs=["3000 psi Backup Supply"],
        ),
        FunctionalBlock(
            block_id="MANIFOLD",
            name="Distribution Manifold",
            description="Routes pressurized hydraulic fluid to primary flight controls and gear.",
            inputs=["3000 psi Supply", "3000 psi Backup Supply"],
            outputs=["Flight Control Pressure", "Landing Gear Pressure"],
        ),
        FunctionalBlock(
            block_id="CTRL",
            name="Hydraulic System Controller",
            description="Monitors pressure/temperature sensors and commands pump staging.",
            inputs=["Pressure Sensor", "Temp Sensor"],
            outputs=["ACMP Command", "Health Status"],
        ),
    ]

    signals = [
        DataSignal(
            name="Pressure Sensor",
            type=SignalType.ANALOG,
            direction=SignalDirection.INPUT,
            source="MANIFOLD",
            destination="CTRL",
            description="Main manifold line pressure transducer (0-4000 psi).",
        ),
        DataSignal(
            name="ACMP Command",
            type=SignalType.DISCRETE,
            direction=SignalDirection.OUTPUT,
            source="CTRL",
            destination="ACMP",
            description="Engage backup electric pump on low pressure.",
        ),
        DataSignal(
            name="Primary Supply",
            type=SignalType.ANALOG,
            direction=SignalDirection.OUTPUT,
            source="EDP",
            destination="MANIFOLD",
            description="Primary hydraulic pressure supply line.",
        ),
        DataSignal(
            name="Backup Supply",
            type=SignalType.ANALOG,
            direction=SignalDirection.OUTPUT,
            source="ACMP",
            destination="MANIFOLD",
            description="Backup hydraulic pressure supply line.",
        ),
    ]

    attributes = SystemAttributes(
        functional_blocks=blocks,
        data_signals=signals,
        physical_characteristics=PhysicalCharacteristics(
            weight=145.0,
            dimensions={"length": 1.2, "width": 0.65, "height": 0.45},
            volume=0.351,
            center_of_gravity={"x": 12.4, "y": 0.0, "z": -0.3},
        ),
        cooling_requirements=CoolingRequirements(
            method="Fuel-Oil Heat Exchanger",
            heat_dissipation=4200.0,
            max_operating_temperature=110.0,
        ),
        power_requirements=PowerRequirements(
            voltage=115.0,
            current=42.0,
            frequency=400.0,
            power_type="AC",
            peak_power=4830.0,
            average_power=1650.0,
        ),
        fluid_flow=FluidFlowCharacteristics(
            fluid_type="Skydrol LD-4",
            flow_rate=85.0,
            max_pressure=20.68e6,
            min_pressure=1.5e6,
            temperature_range=(-40.0, 110.0),
            viscosity=0.011,
            density=995.0,
        ),
    )

    return VehicleSystem(
        wbs_id="1.3.1",
        mil_std_881f_reference="1.3",
        name="Primary Hydraulic Power System",
        attributes=attributes,
        components=["1.3.1.1", "1.3.1.2", "1.3.1.3", "1.3.1.4"],
    )


def build_aircraft_with_systems() -> Tuple[AircraftSystem, VehicleSystem]:
    """Attach the validated hydraulic system into the reconciled MIL-STD-881F AircraftSystem."""
    hyd = build_demo_hydraulic_system()
    aircraft = AircraftSystem(
        air_vehicle=AirVehicle(
            vehicle_subsystems=VehicleSubsystems(
                architecture=hyd,
                mass_kg=hyd.attributes.physical_characteristics.weight,
                sawe_group="SAWE_G12_HYDRAULIC_PNEUMATIC",
            )
        )
    )
    aircraft.record_transaction(
        actor_or_tool="SystemsDemo",
        action="update",
        target_path="AircraftSystem.AirVehicle.VehicleSubsystems",
        summary=f"Attached {hyd.name} ({hyd.attributes.physical_characteristics.weight} kg).",
        source_standard="MIL-STD-881F",
    )
    return aircraft, hyd


def main() -> None:
    out_dir = Path(__file__).resolve().parent
    aircraft, hyd = build_aircraft_with_systems()

    json_path = save_adh_json(aircraft, out_dir / "systems_demo_adh.json")
    yaml_path = save_adh_yaml(aircraft, out_dir / "systems_demo_adh.yaml")
    reloaded = load_adh_json(json_path, AircraftSystem)

    print(f"System: {hyd.name} (WBS {hyd.wbs_id})")
    print(f"Total AircraftSystem Rollup Mass: {reloaded.rollup_mass():.1f} kg")
    print(f"SAWE Group Rollup: {reloaded.rollup_by_sawe_group()}")
    print(f"Persisted deterministic JSON -> {json_path.name}, YAML -> {yaml_path.name}")

    try:
        dot = create_system_diagram(hyd)
        tables = create_system_attribute_tables(hyd)
        print(f"Diagram generated ({len(dot.source)} chars), {len(tables)} HTML attribute tables.")
    except ImportError as exc:
        print(f"Optional [viz] extras not installed (skipped diagram rendering): {exc}")


if __name__ == "__main__":
    main()
