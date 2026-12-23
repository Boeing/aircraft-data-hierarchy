"""DaveML 2.0.2 Behavior branch binding and allocator for ADH MSoSA nodes."""

from __future__ import annotations

from typing import List, Literal, Optional, Tuple

from pydantic import BaseModel, ConfigDict, Field

from ..errors import DuplicateIdentifierError
from ..schemas.daveml import DaveMLDocument
from ..work_breakdown_structure.msosa_node import MSoSANode
from ..work_breakdown_structure.wbs.air_vehicle import AirVehicle
from ..work_breakdown_structure.work_breakdown_structure import AircraftSystem

BehaviorDomain = Literal[
    "aerodynamics",
    "propulsion",
    "landing_gear",
    "mass_inertia",
    "flight_control",
    "subsystems",
    "generic",
]


class DaveMLModelBinding(BaseModel):
    """
    Binds an authoritative ANSI/AIAA-S-119-2011 DAVEfunc behavioral model to a reconciled
    ADH WBS node's Behavior view with explicit references to physical CPACS component uIDs
    (never duplicating Architecture objects).
    """

    model_id: str = Field(..., description="Unique identifier for this behavioral model binding.")
    domain: BehaviorDomain = Field(default="aerodynamics", description="Disciplinary behavioral domain.")
    target_wbs_path: str = Field(
        default="AircraftSystem.AirVehicle",
        description="Canonical ADH WBS path where this behavioral model is attached.",
    )
    target_component_uids: List[str] = Field(
        default_factory=list,
        description="Explicit CPACS uIDs of physical Architecture components described by this model.",
    )
    davefunc: DaveMLDocument = Field(..., description="Validated DaveML 2.0.2 DAVEfunc model.")

    model_config = ConfigDict(
        populate_by_name=True,
        validate_assignment=True,
        protected_namespaces=(),
    )


def allocate_daveml_to_adh(
    doc: DaveMLDocument,
    aircraft: Optional[AircraftSystem] = None,
    *,
    model_id: Optional[str] = None,
    domain: BehaviorDomain = "aerodynamics",
    target_wbs_path: str = "AircraftSystem.AirVehicle",
    target_component_uids: Optional[List[str]] = None,
    validate_ids: bool = True,
) -> Tuple[AircraftSystem, DaveMLModelBinding]:
    """Attach a validated DaveMLDocument to the target WBS node's Behavior view."""
    if validate_ids:
        doc.validate_id_references()

    if aircraft is None:
        aircraft = AircraftSystem(air_vehicle=AirVehicle())
    elif aircraft.air_vehicle is None and target_wbs_path.startswith("AircraftSystem.AirVehicle"):
        aircraft.air_vehicle = AirVehicle()

    target_node = aircraft.get_by_alias(target_wbs_path)
    if not isinstance(target_node, MSoSANode):
        raise ValueError(f"Target WBS path does not resolve to an MSoSANode: {target_wbs_path}")

    binding = DaveMLModelBinding(
        model_id=model_id or (doc.file_header.name or "daveml_model"),
        domain=domain,
        target_wbs_path=target_wbs_path,
        target_component_uids=list(target_component_uids or []),
        davefunc=doc,
    )

    if target_node.behavior is None:
        target_node.behavior = []
    if any(isinstance(b, DaveMLModelBinding) and b.model_id == binding.model_id for b in target_node.behavior):
        raise DuplicateIdentifierError([binding.model_id], standard="DaveML")
    target_node.behavior.append(binding)

    aircraft.record_transaction(
        actor_or_tool="daveml_allocator",
        action="allocate",
        target_path=target_wbs_path,
        summary=f"Attached DaveML 2.0.2 model '{binding.model_id}' ({len(doc.variable_def)} vars, {len(doc.function)} funcs).",
        source_standard="DaveML 2.0.2",
    )
    return aircraft, binding


def extract_daveml_bindings(
    aircraft: AircraftSystem,
    target_wbs_path: str = "AircraftSystem.AirVehicle",
) -> List[DaveMLModelBinding]:
    """Retrieve all DaveMLModelBinding instances attached to a WBS node's Behavior view."""
    node = aircraft.get_by_alias(target_wbs_path)
    if not isinstance(node, MSoSANode) or not node.behavior:
        return []
    return [item for item in node.behavior if isinstance(item, DaveMLModelBinding)]
