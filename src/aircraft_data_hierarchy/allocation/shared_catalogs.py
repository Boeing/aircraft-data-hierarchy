"""Shared Vehicle-level CPACS Catalogs (single source of truth referenced by uID)."""

from __future__ import annotations

from typing import Any, Optional

from pydantic import BaseModel, ConfigDict, Field


class SharedCatalogs(BaseModel):
    """
    Authoritative repository for reusable CPACS vehicle libraries referenced by uID.

    Honors Principle 3.4 ("Avoid duplicate sources of truth"): profiles, structural elements,
    materials, deck elements, system elements, energy carriers, and flight points live here
    once and are referenced by uID from WBS component nodes.
    """

    profiles: Optional[Any] = Field(default=None, description="CPACS /vehicles/profiles catalog.")
    structural_elements: Optional[Any] = Field(default=None, description="CPACS /vehicles/structuralElements catalog.")
    deck_elements: Optional[Any] = Field(default=None, description="CPACS /vehicles/deckElements catalog.")
    system_elements: Optional[Any] = Field(default=None, description="CPACS /vehicles/systemElements catalog.")
    materials: Optional[Any] = Field(default=None, description="CPACS /vehicles/materials catalog.")
    energy_carriers: Optional[Any] = Field(default=None, description="CPACS /vehicles/energyCarriers catalog.")
    engines: Optional[Any] = Field(default=None, description="CPACS /vehicles/engines shared engine catalog.")
    flight_points: Optional[Any] = Field(default=None, description="CPACS /vehicles/flightPoints catalog.")
    performance_cases: Optional[Any] = Field(default=None, description="CPACS /vehicles/performanceCases catalog.")

    model_config = ConfigDict(
        populate_by_name=True,
        validate_assignment=True,
        arbitrary_types_allowed=True,
        protected_namespaces=(),
    )
