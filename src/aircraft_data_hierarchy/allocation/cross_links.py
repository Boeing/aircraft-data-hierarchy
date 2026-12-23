"""Explicit, traceable cross-schema associations between CPACS Architecture and DaveML Behavior."""

from __future__ import annotations

from typing import Dict, List, Literal, Optional, Set

from pydantic import BaseModel, ConfigDict, Field

from ..errors import DuplicateIdentifierError, ReferenceIntegrityError
from ..schemas.cpacs.base import SourceProvenance
from ..work_breakdown_structure.msosa_node import MSoSANode
from ..work_breakdown_structure.work_breakdown_structure import AircraftSystem
from .daveml_allocator import DaveMLModelBinding, extract_daveml_bindings
from .uid_registry import UIDRegistry

CrossRelationshipType = Literal[
    "describes_aerodynamics",
    "describes_propulsion",
    "describes_control_effect",
    "describes_inertia",
    "references_geometry_param",
]


class UnitMapping(BaseModel):
    """Explicit unit declaration between a CPACS Architecture parameter and a DaveML variable."""

    cpacs_unit: str = Field(..., description="SI unit in CPACS (e.g., 'm', 'm^2', 'rad', 'kg').")
    daveml_unit: str = Field(..., description="Unit declared in DaveML variableDef (e.g., 'ft', 'deg', 'nd').")
    conversion_note: Optional[str] = Field(
        default=None, description="Explicit conversion factor or engineering note (no silent conversions)."
    )

    model_config = ConfigDict(populate_by_name=True, validate_assignment=True, protected_namespaces=())


class CrossSchemaLink(BaseModel):
    """
    Traceable association between a CPACS Architecture uID, a DaveML Behavior model/varID,
    and a reconciled ADH WBS anchor. Preserves independent authority of both standards.
    """

    link_id: str = Field(..., description="Unique identifier for this cross-schema link.")
    cpacs_uid: str = Field(..., description="Authoritative CPACS uID in the Architecture branch.")
    daveml_model_id: str = Field(..., description="model_id of the bound DaveMLModelBinding in Behavior.")
    daveml_var_id: Optional[str] = Field(
        default=None, description="Optional varID within the DaveML DAVEfunc model."
    )
    wbs_path: str = Field(..., description="Reconciled ADH WBS path anchoring this association.")
    daveml_wbs_path: str = Field(
        default="AircraftSystem.AirVehicle",
        description="WBS path where the DaveMLModelBinding is attached.",
    )
    relationship_type: CrossRelationshipType = Field(..., description="Semantic relationship type.")
    unit_mapping: Optional[UnitMapping] = Field(default=None, description="Explicit unit mapping if applicable.")
    provenance: Optional[SourceProvenance] = Field(default=None, description="Provenance of this association.")

    model_config = ConfigDict(populate_by_name=True, validate_assignment=True, protected_namespaces=())


class CrossSchemaLinkRegistry(BaseModel):
    """Stores and validates CrossSchemaLink associations against an AircraftSystem and UIDRegistry."""

    links: List[CrossSchemaLink] = Field(default_factory=list)

    model_config = ConfigDict(populate_by_name=True, validate_assignment=True, protected_namespaces=())

    def add(self, link: CrossSchemaLink) -> None:
        self.links.append(link)

    def validate_all(self, aircraft: AircraftSystem, uid_registry: UIDRegistry) -> None:
        """
        Verify every CrossSchemaLink resolves against:
        1. Unique link_id across the registry,
        2. CPACS UIDRegistry (`cpacs_uid`),
        3. Reconciled ADH WBS path (`wbs_path`),
        4. Bound DaveMLModelBinding (`daveml_model_id`), optional `daveml_var_id`, and `unit_mapping`.

        Raises DuplicateIdentifierError or ReferenceIntegrityError on violations.
        """
        seen_ids: Set[str] = set()
        dup_ids: List[str] = []
        for lnk in self.links:
            if lnk.link_id in seen_ids:
                dup_ids.append(lnk.link_id)
            seen_ids.add(lnk.link_id)
        if dup_ids:
            raise DuplicateIdentifierError(sorted(set(dup_ids)), standard="CrossSchema")

        errors: List[str] = []
        bindings_cache: Dict[str, Dict[str, DaveMLModelBinding]] = {}
        vars_cache: Dict[tuple[str, str], Dict[str, str]] = {}

        for lnk in self.links:
            if uid_registry.get(lnk.cpacs_uid) is None:
                errors.append(f"{lnk.link_id}: missing CPACS uID '{lnk.cpacs_uid}'")

            wbs_node = aircraft.get_by_alias(lnk.wbs_path)
            if not isinstance(wbs_node, MSoSANode):
                errors.append(f"{lnk.link_id}: unresolved WBS path '{lnk.wbs_path}'")

            if lnk.daveml_wbs_path not in bindings_cache:
                bindings = extract_daveml_bindings(aircraft, target_wbs_path=lnk.daveml_wbs_path)
                bindings_cache[lnk.daveml_wbs_path] = {b.model_id: b for b in bindings}

            binding = bindings_cache[lnk.daveml_wbs_path].get(lnk.daveml_model_id)
            if binding is None:
                errors.append(
                    f"{lnk.link_id}: missing DaveML model '{lnk.daveml_model_id}' at '{lnk.daveml_wbs_path}'"
                )
            elif lnk.daveml_var_id is not None:
                cache_key = (lnk.daveml_wbs_path, lnk.daveml_model_id)
                if cache_key not in vars_cache:
                    vars_cache[cache_key] = {v.var_id: v.units for v in binding.davefunc.variable_def}
                var_units = vars_cache[cache_key].get(lnk.daveml_var_id)
                if var_units is None:
                    errors.append(
                        f"{lnk.link_id}: missing DaveML varID '{lnk.daveml_var_id}' in '{lnk.daveml_model_id}'"
                    )
                elif lnk.unit_mapping is not None and lnk.unit_mapping.daveml_unit != var_units:
                    errors.append(
                        f"{lnk.link_id}: unit_mapping.daveml_unit '{lnk.unit_mapping.daveml_unit}' "
                        f"does not match DaveML variableDef '{lnk.daveml_var_id}' units '{var_units}'"
                    )

        if errors:
            raise ReferenceIntegrityError(sorted(errors), standard="CrossSchema")
