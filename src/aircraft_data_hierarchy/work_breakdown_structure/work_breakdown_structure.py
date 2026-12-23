"""
Reconciled MIL-STD-881F (Level 7) + SAWE RP A-8:2015a Work Breakdown Structure.

Auto-generated root container (`AircraftSystem`) holding all 11 MIL-STD-881F Level-1
branches as typed optional `MSoSANode` fields with PascalCase aliases and Digital Thread
transaction logging (`NASA/CR-20250007045`).
"""

from __future__ import annotations

from datetime import datetime
from typing import Any, List, Optional
from pydantic import Field

from .aliases import AliasRegistry, DEFAULT_ALIASES
from .msosa_node import ChangeLogEntry, MSoSANode, NodeKind, WBSEvmsMetadata
from .wbs.air_vehicle import AirVehicle
from .wbs.avionics import Avionics
from .wbs.propulsion import Propulsion as PropulsionWBS


class AircraftSystem(MSoSANode):
    """
    Top-level MIL-STD-881F Aircraft System Program container.

    Holds all 11 reconciled Level-1 WBS branches as typed optional fields (preserving
    IDE IntelliSense, runtime Pydantic v2 validation, and backward-compatible aliases).
    """

    wbs_no: str = Field(default="0.0", description="Program root WBS identifier.")
    wbs_name: str = Field(default="Aircraft System", description="Top-level Aircraft System name.")
    wbs_level: int = Field(default=0, description="Program root level.")
    legacy_wbs_no: Optional[str] = Field(default="1.0", description="Legacy ADH prototype root WBS code.")
    node_kind: NodeKind = Field(default="summary_element")

    # Product Level-1 branches (eagerly typed for fast IntelliSense & validation)
    air_vehicle: Optional[AirVehicle] = Field(default=None, alias="AirVehicle", description="WBS 1.0: AIR VEHICLE.")
    avionics: Optional[Avionics] = Field(default=None, alias="Avionics", description="WBS 2.0: AVIONICS.")
    propulsion: Optional[PropulsionWBS] = Field(default=None, alias="Propulsion", description="WBS 3.0: PROPULSION.")

    # Programmatic Level-1 branches (4.0–11.0; typed as Any at import time for <0.5s startup, validated via wbs.programmatic)
    production_system: Optional[Any] = Field(default=None, alias="ProductionSystem", description="WBS 4.0: PRODUCTION SYSTEM.")
    training: Optional[Any] = Field(default=None, alias="Training", description="WBS 5.0: TRAINING.")
    support_equipment: Optional[Any] = Field(default=None, alias="SupportEquipment", description="WBS 6.0: SUPPORT EQUIPMENT.")
    facilities: Optional[Any] = Field(default=None, alias="Facilities", description="WBS 7.0: FACILITIES.")
    program_management: Optional[Any] = Field(default=None, alias="ProgramManagement", description="WBS 8.0: PROGRAM MANAGEMENT.")
    systems_engineering: Optional[Any] = Field(default=None, alias="SystemsEngineering", description="WBS 9.0: SYSTEMS ENGINEERING.")
    test_evaluation: Optional[Any] = Field(default=None, alias="TestEvaluation", description="WBS 10.0: TEST & EVALUATION.")
    sustainment: Optional[Any] = Field(default=None, alias="Sustainment", description="WBS 11.0: SUSTAINMENT.")

    # Digital Thread transaction log (NASA CR Sec. 11.6)
    transaction_log: List[ChangeLogEntry] = Field(default_factory=list, description="Chronological log of data transactions.")

    def record_transaction(
        self,
        actor_or_tool: str,
        action: str,
        target_path: str,
        summary: str,
        source_standard: Optional[str] = None,
        timestamp: Optional[datetime] = None,
    ) -> ChangeLogEntry:
        """Append a Digital Thread transaction entry to this AircraftSystem."""
        kwargs: dict[str, Any] = {
            "actor_or_tool": actor_or_tool,
            "action": action,
            "target_path": target_path,
            "summary": summary,
            "source_standard": source_standard,
        }
        if timestamp is not None:
            kwargs["timestamp"] = timestamp
        entry = ChangeLogEntry(**kwargs)
        self.transaction_log.append(entry)
        return entry

    def get_by_alias(self, alias_or_path: str, registry: Optional[AliasRegistry] = None) -> Optional[Any]:
        """Resolve a WBS alias or dot-path directly against this AircraftSystem instance."""
        alias_map = registry.as_dict() if registry is not None else DEFAULT_ALIASES
        return self.resolve_path(alias_or_path, alias_map=alias_map)


__all__ = [
    "AircraftSystem",
    "AliasRegistry",
    "ChangeLogEntry",
    "DEFAULT_ALIASES",
    "MSoSANode",
    "WBSEvmsMetadata",
]
