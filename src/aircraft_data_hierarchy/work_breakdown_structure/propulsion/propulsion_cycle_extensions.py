"""Promoted propulsion multi-point cycle behavior and performance models (from PropulsionDemo)."""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from pydantic import Field, field_validator

from ...behavior import Behavior, DAVEfunc
from ...common_base_model import CommonBaseModel
from ...performance import ModelDescription
from .propulsion_cycle import PropulsionCycle


class PropulsionPerformance(Behavior):
    """Engine cycle performance metrics and station sources."""

    name: Optional[str] = Field(None, description="Name of the performance component.")
    pt2_source: Optional[str] = Field(None, description="Component source for Pt2.")
    pt2: Optional[float] = Field(None, description="Total pressure at station 2.")
    pt3_source: Optional[str] = Field(None, description="Component source for Pt3.")
    pt3: Optional[float] = Field(None, description="Total pressure at station 3.")
    wfuel_0_source: Optional[str] = Field(None, description="Component source for fuel flow.")
    wfuel_0: Optional[float] = Field(None, description="Fuel flow rate.")
    ram_drag_source: Optional[str] = Field(None, description="Component source for ram drag.")
    ram_drag: Optional[float] = Field(None, description="Ram drag.")
    fg_0_source: Optional[str] = Field(None, description="Core nozzle gross thrust source.")
    fg_0: Optional[float] = Field(None, description="Gross thrust from core nozzle.")
    fg_1_source: Optional[str] = Field(None, description="Bypass nozzle gross thrust source.")
    fg_1: Optional[float] = Field(None, description="Gross thrust from bypass nozzle.")
    fn: Optional[float] = Field(None, description="Net thrust.")
    opr: Optional[float] = Field(None, description="Overall pressure ratio.")
    tsfc: Optional[float] = Field(None, description="Thrust specific fuel consumption.")


class PropulsionFlightConditions(CommonBaseModel):
    """Flight conditions for propulsion cycle design and off-design points."""

    name: str = Field(..., description="The name of the flight condition.")
    mn: Optional[List[float]] = Field(None, description="Mach numbers.")
    alt: Optional[List[float]] = Field(None, description="Altitudes in feet.")
    d_ts: Optional[float] = Field(None, description="Temperature deviation in degrees Rankine.")
    W: Optional[List[float]] = Field(None, description="Air mass flow rates.")


class OffDesignPoint(CommonBaseModel):
    """Off-design operating point in a multi-point propulsion cycle analysis."""

    name: str = Field(..., description="The name of the off-design point.")
    flight_conditions_od: Optional[PropulsionFlightConditions] = Field(None, description="Off-design flight conditions.")
    PC: Optional[List[float]] = Field(None, description="List of off-design throttle percentages.")
    throttle_mode: str = Field("T4", description="Quantity used to throttle engine for off-design cases.")

    @field_validator("throttle_mode")
    @classmethod
    def validate_throttle_mode(cls, v: str) -> str:
        allowed_methods = ["T4", "percent_thrust"]
        if v not in allowed_methods:
            raise ValueError(f"Throttle mode must be one of {allowed_methods}")
        return v


class MultiPointCycle(CommonBaseModel):
    """Multi-point propulsion cycle definition pairing a design point with off-design points."""

    design_point: PropulsionCycle = Field(..., description="Design point engine cycle.")
    od_points: List[OffDesignPoint] = Field(..., description="Off-design operating points.")
    global_des_od_connections: Optional[Dict[str, Any]] = Field(
        None, description="Design-to-off-design connections."
    )
    design_constants: Optional[Dict[str, Any]] = Field(None, description="Design constants.")
    seq_points: Optional[List[str]] = Field(None, description="Sequence of operating points.")


class PropulsionCycleBehavior(Behavior):
    """Analysis inputs and DaveML engine decks for a propulsion cycle."""

    name: str = Field(..., description="The name of the engine cycle analysis.")
    design: bool = Field(..., description="Whether the engine cycle is in design mode.")
    flight_conditions_design: Optional[PropulsionFlightConditions] = Field(None, description="Design flight conditions.")
    performance_components: Optional[List[PropulsionPerformance]] = Field(
        None, description="Performance components for the cycle."
    )
    engine_decks: Optional[List[DAVEfunc]] = Field(
        None, description="Engine decks in DaveML ungridded/gridded table format."
    )


class PropulsionCyclePerformance(ModelDescription):
    """Solver and thermodynamic configuration for propulsion cycle analysis."""

    name: str = Field(..., description="The name of the engine cycle analysis.")
    thermo_method: str = Field("TABULAR", description="Thermodynamic method ('CEA' or 'TABULAR').")
    thermo_data: Optional[str] = Field(None, description="Thermodynamic dataset identifier.")
    throttle_mode: str = Field("T4", description="Throttle mode ('T4' or 'percent_thrust').")
    solver_settings: Optional[Dict[str, Any]] = Field(None, description="Solver settings.")

    @field_validator("thermo_method")
    @classmethod
    def validate_thermo_method(cls, v: str) -> str:
        allowed_methods = ["CEA", "TABULAR"]
        if v not in allowed_methods:
            raise ValueError(f"Thermodynamic method must be one of {allowed_methods}")
        return v

    @field_validator("throttle_mode")
    @classmethod
    def validate_throttle_mode(cls, v: str) -> str:
        allowed_methods = ["T4", "percent_thrust"]
        if v not in allowed_methods:
            raise ValueError(f"Throttle mode must be one of {allowed_methods}")
        return v


__all__ = [
    "MultiPointCycle",
    "OffDesignPoint",
    "PropulsionCycleBehavior",
    "PropulsionCyclePerformance",
    "PropulsionFlightConditions",
    "PropulsionPerformance",
]
