"""Semantic allocation, uID registry, shared catalogs, context, and domain protocols."""

from .cpacs_allocator import allocate_cpacs_to_adh, assemble_adh_to_cpacs, classify_wing_role
from .cpacs_context import CPACSContext
from .cross_links import (
    CrossRelationshipType,
    CrossSchemaLink,
    CrossSchemaLinkRegistry,
    UnitMapping,
)
from .daveml_allocator import (
    BehaviorDomain,
    DaveMLModelBinding,
    allocate_daveml_to_adh,
    extract_daveml_bindings,
)
from .protocols import (
    AxialBodyAdapter,
    AxialBodyProtocol,
    LiftingSurfaceAdapter,
    LiftingSurfaceProtocol,
    iter_axial_bodies,
    iter_lifting_surfaces,
)
from .shared_catalogs import SharedCatalogs
from .uid_registry import UIDRegistry

__all__ = [
    "AxialBodyAdapter",
    "AxialBodyProtocol",
    "BehaviorDomain",
    "CPACSContext",
    "CrossRelationshipType",
    "CrossSchemaLink",
    "CrossSchemaLinkRegistry",
    "DaveMLModelBinding",
    "LiftingSurfaceAdapter",
    "LiftingSurfaceProtocol",
    "SharedCatalogs",
    "UIDRegistry",
    "UnitMapping",
    "allocate_cpacs_to_adh",
    "allocate_daveml_to_adh",
    "assemble_adh_to_cpacs",
    "classify_wing_role",
    "extract_daveml_bindings",
    "iter_axial_bodies",
    "iter_lifting_surfaces",
]
