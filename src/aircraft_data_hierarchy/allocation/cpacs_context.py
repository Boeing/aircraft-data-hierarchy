"""CPACS operational, study, header, and extension context preserved outside the Air Vehicle WBS."""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from pydantic import BaseModel, ConfigDict, Field


class CPACSContext(BaseModel):
    """
    Preserves CPACS document-level and non-Air-Vehicle branches so round-trip CPACS
    import/export achieves zero silent data loss without distorting the MIL-STD-881F WBS.
    """

    header: Optional[Any] = Field(default=None, description="CPACS /cpacs/header metadata.")
    airports: Optional[Any] = Field(default=None, description="CPACS /cpacs/airports operational context.")
    flights: Optional[Any] = Field(default=None, description="CPACS /cpacs/flights operational context.")
    airlines: Optional[Any] = Field(default=None, description="CPACS /cpacs/airlines operational context.")
    studies: Optional[Any] = Field(default=None, description="CPACS /cpacs/studies parametric DOE context.")
    toolspecific: Optional[Any] = Field(default=None, description="CPACS /cpacs/toolspecific xs:any extensions.")

    # Aircraft/Rotorcraft model-level cross-branch & vehicle metadata preserved for lossless round-trip
    aircraft_models_meta: List[Dict[str, Any]] = Field(
        default_factory=list,
        description="Per-aircraft-model metadata (uID, name, description, reference, global, analyses, performanceRequirements, configurationDefinitions, genericGeometryComponents, wing_order).",
    )
    rotorcraft_models_meta: List[Dict[str, Any]] = Field(
        default_factory=list,
        description="Per-rotorcraft-model metadata preserved for lossless round-trip.",
    )

    model_config = ConfigDict(
        populate_by_name=True,
        validate_assignment=True,
        arbitrary_types_allowed=True,
        protected_namespaces=(),
    )
