"""Recursive Model-Based System-of-Systems Architecture (MSoSA) node base for ADH WBS."""

from __future__ import annotations

from collections import defaultdict
from datetime import datetime, timezone
from typing import Any, Dict, Iterator, List, Literal, Optional, Tuple, Union

from pydantic import ConfigDict, Field

from ..common_base_model import CommonBaseModel, Metadata
from ..performance import Discipline
from ..requirements import Requirement, Requirements

NodeKind = Literal[
    "summary_element",
    "product_element",
    "control_account",
    "work_package",
    "process_work_package",
    "sawe_substructure",
    "legacy_extension",
]


class WBSEvmsMetadata(CommonBaseModel):
    """Programmatic EVMS, IMS, SOW, and Certification metadata from MIL-STD-881F L7."""

    sow_ref: Optional[str] = Field(None, description="Statement of Work section reference (e.g., SOW-1.1.2).")
    ims_milestone: Optional[str] = Field(None, description="Gating IMS Milestone ID (e.g., MS-021).")
    evms_control_account: Optional[bool] = Field(
        None, description="Whether this WBS element is an EIA-748 EVMS Control Account."
    )
    cert_reg_tie: Optional[str] = Field(None, description="Applicable certification/regulatory standards.")
    responsible_org: Optional[str] = Field(None, description="Responsible IPT or functional organization.")
    work_package_type: Optional[str] = Field(None, description="Summary Element, Control Account, Work Package, etc.")
    notes: Optional[str] = Field(None, description="Supplemental notes, CA/WP IDs, or cross-references.")

    model_config = ConfigDict(
        populate_by_name=True,
        validate_assignment=True,
        extra="allow",
        protected_namespaces=(),
    )


class ChangeLogEntry(CommonBaseModel):
    """Digital Thread transaction log entry recording data flowing into/out of ADH (NASA CR Sec. 11.6)."""

    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        description="UTC timestamp of the transaction.",
    )
    actor_or_tool: str = Field(..., description="Originating tool, workflow, or engineer (e.g., cpacs_io, pyCycle, Cameo).")
    action: Literal["import", "export", "update", "allocate", "validate", "sync"] = Field(
        ..., description="Type of transaction performed."
    )
    target_path: str = Field(..., description="Affected ADH WBS or data path.")
    summary: str = Field(..., description="Human-readable summary of the change.")
    source_standard: Optional[str] = Field(None, description="Authoritative standard involved (e.g., CPACS 3.5.1, DaveML 2.0.2).")

    model_config = ConfigDict(
        populate_by_name=True,
        validate_assignment=True,
        protected_namespaces=(),
    )


class MSoSANode(CommonBaseModel):
    """
    Base class for every Work Breakdown Structure (WBS) node in the Aircraft Data Hierarchy.

    Implements the recursive MSoSA pattern (NASA/CR-20250007045 Fig. 10, 12, 13) where every
    WBS paragraph provides Architecture (parent view) alongside Requirements, Performance,
    and Behavior (child views), plus MIL-STD-881F / SAWE RP A-8 classification metadata.
    """

    wbs_no: str = Field(..., description="Authoritative MIL-STD-881F WBS code.")
    wbs_name: str = Field(default="WBS Node", description="Human-readable WBS element name.")
    wbs_level: int = Field(default=1, ge=0, le=9, description="Hierarchy depth level (0=Program Root, 1-7=MIL-STD-881F, 8+=SAWE sub-detail).")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype MIL-STD-881F Appendix A code, if remapped.")
    node_kind: NodeKind = Field(default="product_element", description="Classification distinguishing product elements from process work packages.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8:2015a Weight Group crosswalk identifier.")
    evms_metadata: Optional[WBSEvmsMetadata] = Field(default=None, description="EVMS, IMS, SOW, and Certification metadata.")

    # Four MSoSA views
    architecture: Optional[Any] = Field(default=None, description="Architecture view payload (CPACS / domain geometry & parameters).")
    requirements: Optional[Union[Requirements, List[Requirement]]] = Field(
        default=None, description="Requirements view (unchanged ADH Requirements models)."
    )
    performance: Optional[List[Discipline]] = Field(
        default=None, description="Performance view (unchanged ADH Discipline/ModelDescription models)."
    )
    behavior: Optional[List[Any]] = Field(
        default=None, description="Behavior view (ADH Behavior sequences and/or DaveML DAVEfunc bindings)."
    )

    # Direct component convenience fields (backward-compatible with NacelleDemo & prototype JSON)
    geometry: Optional[Any] = Field(default=None, description="Component geometry definition (backward-compatible convenience slot).")
    parameters: Optional[Dict[str, Any]] = Field(default=None, description="Component physical/operational parameters.")
    metadata: Optional[Union[Metadata, Dict[str, Any]]] = Field(default=None, description="Supplemental metadata.")

    # Mass-properties rollup slot (kg, SI canonical)
    mass_kg: Optional[float] = Field(default=None, ge=0.0, description="Direct mass of this WBS element in kilograms (for SAWE/WBS rollups).")

    model_config = ConfigDict(
        populate_by_name=True,
        validate_assignment=True,
        arbitrary_types_allowed=True,
        extra="allow",
        protected_namespaces=(),
    )

    def iter_child_nodes(self) -> Iterator[Tuple[str, MSoSANode]]:
        """Yield (field_name, child_node) for all populated child MSoSANode attributes."""
        for fname in self.__class__.model_fields:
            val = getattr(self, fname, None)
            if isinstance(val, MSoSANode):
                yield fname, val
            elif isinstance(val, list):
                for idx, item in enumerate(val):
                    if isinstance(item, MSoSANode):
                        yield f"{fname}[{idx}]", item
        extra = getattr(self, "__pydantic_extra__", None) or {}
        for fname, val in extra.items():
            if isinstance(val, MSoSANode):
                yield fname, val
            elif isinstance(val, list):
                for idx, item in enumerate(val):
                    if isinstance(item, MSoSANode):
                        yield f"{fname}[{idx}]", item

    def rollup_mass(self) -> float:
        """Recursively compute total mass (kg) of this node plus all populated descendants."""
        visited: set[int] = set()

        def _walk(node: MSoSANode) -> float:
            nid = id(node)
            if nid in visited:
                return 0.0
            visited.add(nid)
            total = float(node.mass_kg) if node.mass_kg is not None else 0.0
            for _, child in node.iter_child_nodes():
                total += _walk(child)
            return total

        return _walk(self)

    def rollup_by_sawe_group(self) -> Dict[str, float]:
        """Recursively aggregate mass (kg) by SAWE RP A-8 weight group across this subtree."""
        totals: Dict[str, float] = defaultdict(float)
        visited: set[int] = set()

        def _walk(node: MSoSANode) -> None:
            nid = id(node)
            if nid in visited:
                return
            visited.add(nid)
            if node.mass_kg is not None and node.mass_kg > 0.0:
                group = node.sawe_group or "Unclassified"
                totals[group] += float(node.mass_kg)
            for _, child in node.iter_child_nodes():
                _walk(child)

        _walk(self)
        return dict(sorted(totals.items()))

    def resolve_path(self, path: str, alias_map: Optional[Dict[str, str]] = None) -> Optional[Any]:
        """
        Traverse typed Pydantic attributes (and optional AliasRegistry mappings) by dot-path.
        Supports both snake_case field names and PascalCase field aliases.
        """
        if alias_map:
            if path in alias_map:
                path = alias_map[path]
            else:
                for alias_prefix in sorted(alias_map.keys(), key=len, reverse=True):
                    if path.startswith(alias_prefix + "."):
                        path = alias_map[alias_prefix] + path[len(alias_prefix):]
                        break

        parts = path.split(".")
        # Strip leading root class name if it matches self's class name
        if parts and parts[0] == self.__class__.__name__:
            parts = parts[1:]

        current: Any = self
        for part in parts:
            if current is None:
                return None
            if isinstance(current, dict):
                current = current.get(part)
                continue
            matched = False
            if hasattr(current.__class__, "model_fields"):
                mfields = current.__class__.model_fields
                if part in mfields:
                    current = getattr(current, part)
                    matched = True
                else:
                    for fname, finfo in mfields.items():
                        if finfo.alias == part or fname.lower() == part.lower():
                            current = getattr(current, fname)
                            matched = True
                            break
            if not matched:
                extra = getattr(current, "__pydantic_extra__", None) or {}
                if part in extra:
                    current = extra[part]
                else:
                    return None
        return current
