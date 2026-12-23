"""
Propulsion Demo ADH generator — uses promoted `aircraft_data_hierarchy.work_breakdown_structure.propulsion`
and integrates into the reconciled MIL-STD-881F `AircraftSystem` (WBS 3.1 Engine).
"""

from __future__ import annotations

from aircraft_data_hierarchy.common_base_model import Metadata
from aircraft_data_hierarchy.work_breakdown_structure import AircraftSystem
from aircraft_data_hierarchy.work_breakdown_structure.propulsion import (
    Bleed,
    Combustor,
    Compressor,
    Duct,
    Inlet,
    MultiPointCycle,
    Nozzle,
    OffDesignPoint,
    Propulsion,
    PropulsionCycle,
    PropulsionCycleBehavior,
    PropulsionCyclePerformance,
    PropulsionFlightConditions as FlightConditions,
    PropulsionPerformance as Performance,
    Shaft,
    Splitter,
    Turbine,
)
from aircraft_data_hierarchy.work_breakdown_structure.wbs.propulsion import (
    Engine as EngineWBS,
    Propulsion as PropulsionWBS,
)


def generate_test_ADH_propulsion() -> Propulsion:
    """Construct the High-Bypass Turbofan (HBTF) ADH Propulsion instance."""
    metadata = Metadata(key="engine_family", value="HBTF_2040")

    fc = FlightConditions(name="fc", mn=[0.8], alt=[35000])
    inlet = Inlet(name="inlet", type="inlet", mn=0.751, ram_recovery=0.999)
    fan = Compressor(
        name="fan", type="comp", map_data="FanMap", bleed_names=[], map_extrap=True,
        mn=0.4578, pr_des=1.685, eff_des=0.8948,
    )
    splitter = Splitter(name="splitter", type="splitter", bpr=5.105, mn1=0.3104, mn2=0.4518)
    duct4 = Duct(name="duct4", type="duct", mn=0.3121, dPqP=0.0048)
    lpc = Compressor(
        name="lpc", type="comp", map_data="LPCMap", bleed_names=[], map_extrap=True,
        mn=0.3059, pr_des=1.935, eff_des=0.9243,
    )
    duct6 = Duct(name="duct6", type="duct", mn=0.3563, dPqP=0.0101)
    hpc = Compressor(
        name="hpc", type="comp", map_data="HPCMap", bleed_names=["cool1", "cool2", "cust"], map_extrap=True,
        mn=0.2442, pr_des=9.369, eff_des=0.8707,
        frac_W=[0.050708, 0.020274, 0.0445], frac_P=[0.5, 0.55, 0.5], frac_work=[0.5, 0.5, 0.5],
    )
    bld3 = Bleed(name="bld3", type="bleed", bleed_names=["cool3", "cool4"], mn=0.300, frac_W=[0.067214, 0.101256])
    burner = Combustor(name="burner", type="comb", fuel_type="Jet-A(g)", mn=0.1025, dp_qp=0.0540)
    hpt = Turbine(
        name="hpt", type="turb", map_data="HPTMap", bleed_names=["cool3", "cool4"], map_extrap=True,
        mn=0.3650, eff_des=0.8888, frac_P=[1.0, 0.0],
    )
    duct11 = Duct(name="duct11", type="duct", mn=0.3063, dPqP=0.0051)
    lpt = Turbine(
        name="lpt", type="turb", map_data="LPTMap", bleed_names=["cool1", "cool2"], map_extrap=True,
        mn=0.4127, eff_des=0.8996, frac_P=[1.0, 0.0],
    )
    duct13 = Duct(name="duct13", type="duct", mn=0.4463, dPqP=0.0107)
    core_nozz = Nozzle(name="core_nozz", type="nozz", nozz_type="CV", loss_coef="Cv", cv=0.9933)
    byp_bld = Bleed(name="byp_bld", type="bleed", bleed_names=["bypBld"], mn=0.4489, frac_W=[0.005])
    duct15 = Duct(name="duct15", type="duct", mn=0.4589, dPqP=0.0149)
    byp_nozz = Nozzle(name="byp_nozz", type="nozz", nozz_type="CV", loss_coef="Cv", cv=0.9939)
    lp_shaft = Shaft(name="lp_shaft", type="shaft", nmech_type="LP", num_ports=3)
    hp_shaft = Shaft(name="hp_shaft", type="shaft", nmech_type="HP", num_ports=2)

    perf = Performance(
        name="perf",
        pt2_source="inlet",
        pt3_source="hpc",
        wfuel_0_source="burner",
        ram_drag_source="inlet",
        fg_0_source="core_nozz",
        fg_1_source="byp_nozz",
    )

    cycle = PropulsionCycle(
        name="Cycle",
        elements=[
            inlet, fan, splitter, duct4, lpc, duct6, hpc, bld3, burner, hpt,
            duct11, lpt, duct13, core_nozz, byp_bld, duct15, byp_nozz, lp_shaft, hp_shaft,
        ],
        global_connections=["fan,lp_shaft", "lpc,lp_shaft", "lpt,lp_shaft", "hpc,hp_shaft", "hpt,hp_shaft"],
        flow_connections=[
            ["fc", "inlet"], ["inlet", "fan"], ["fan", "splitter"], ["splitter", "duct4__1"],
            ["duct4", "lpc"], ["lpc", "duct6"], ["duct6", "hpc"], ["hpc", "bld3"],
            ["bld3", "burner"], ["burner", "hpt"], ["hpt", "duct11"], ["duct11", "lpt"],
            ["lpt", "duct13"], ["duct13", "core_nozz"], ["splitter", "byp_bld__2"],
            ["byp_bld", "duct15"], ["duct15", "byp_nozz"],
        ],
    )

    cycle_performance = PropulsionCyclePerformance(
        name="CyclePerformance",
        thermo_method="CEA",
        throttle_mode="T4",
    )

    cycle_behavior = PropulsionCycleBehavior(
        name="CycleBehavior",
        design=True,
        flight_conditions_design=fc,
        performance_components=[perf],
    )

    fc2 = FlightConditions(
        name="od_full_pwr_fc",
        mn=[0.8, 0.4, 0.6, 0.8, 0.6, 0.4, 0.2, 0.001, 0.001, 0.2, 0.4, 0.6, 0.6, 0.4, 0.2, 0.001],
        alt=[35000, 20000, 20000, 20000, 10000, 10000, 10000, 10000, 1000, 1000, 1000, 1000, 0, 0, 0, 0],
        d_ts=0.0,
    )
    fc3 = FlightConditions(
        name="od_part_pwr_fc",
        mn=[0.8, 0.4, 0.8, 0.6, 0.4, 0.6, 0.4, 0.2],
        alt=[35000, 35000, 10000, 10000, 10000, 0, 0, 0],
        d_ts=0.0,
    )

    od1 = OffDesignPoint(name="OD_full_pwr", flight_conditions_od=fc2, throttle_mode="T4")
    od2 = OffDesignPoint(name="OD_part_pwr", flight_conditions_od=fc3, PC=[1.0, 0.8], throttle_mode="percent_thrust")

    multipoint = MultiPointCycle(design_point=cycle, od_points=[od1, od2])

    return Propulsion(
        name="Engine",
        description="Main high-bypass turbofan engine component",
        subcomponents=[],
        metadata=metadata,
        cycle=multipoint,
        performance=cycle_performance,
        behavior=cycle_behavior,
    )


def build_aircraft_system_propulsion(engine_mass_kg: float = 2850.0) -> AircraftSystem:
    """Attach the HBTF Propulsion cycle into a reconciled MIL-STD-881F AircraftSystem (WBS 3.1)."""
    prop = generate_test_ADH_propulsion()
    aircraft = AircraftSystem(
        propulsion=PropulsionWBS(
            engine=EngineWBS(
                architecture=prop,
                mass_kg=engine_mass_kg,
                sawe_group="SAWE_G08_PROPULSION",
            )
        )
    )
    aircraft.record_transaction(
        actor_or_tool="PropulsionDemo",
        action="update",
        target_path="AircraftSystem.Propulsion.Engine",
        summary=f"Populated HBTF MultiPointCycle ({len(prop.cycle.design_point.elements)} elements, {len(prop.cycle.od_points)} OD points).",
        source_standard="MIL-STD-881F",
    )
    return aircraft
