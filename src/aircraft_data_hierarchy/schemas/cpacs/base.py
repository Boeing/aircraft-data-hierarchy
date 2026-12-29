"""Base Pydantic v2 infrastructure and source provenance for CPACS 3.5.1 Layer-1 models."""

from __future__ import annotations

from functools import lru_cache
from typing import List, Literal, Optional, Tuple

from pydantic import BaseModel, ConfigDict, Field


class SourceProvenance(BaseModel):
    """Tracks authoritative source origin of any imported or mapped engineering object."""

    standard: Literal["CPACS", "DaveML", "MIL-STD-881F", "SAWE-RP-A8", "ADH"] = Field(
        ..., description="Authoritative source standard."
    )
    version: str = Field(..., description="Standard version (e.g., '3.5.1', '2.0.2').")
    source_file: Optional[str] = Field(None, description="Originating file path or URI.")
    source_xpath_or_id: Optional[str] = Field(None, description="Original XPath, uID, or varID in source.")
    uid_or_varid: Optional[str] = Field(None, description="Canonical uID (CPACS) or varID/ID (DaveML).")

    model_config = ConfigDict(
        populate_by_name=True,
        validate_assignment=True,
        protected_namespaces=(),
    )


class CPACSBaseModel(BaseModel):
    """
    Lightweight Pydantic v2 base model for CPACS 3.5.1 Layer-1 source-schema types.

    Intentionally avoids per-instance node and alias dictionaries to keep 10+ MB CPACS
    documents fast and memory-efficient, while preserving full XML attribute/element
    round-trip metadata and optional SourceProvenance.
    """

    source_provenance: Optional[SourceProvenance] = Field(
        default=None,
        exclude=True,
        description="Optional runtime provenance metadata (excluded from CPACS XML output).",
    )

    model_config = ConfigDict(
        populate_by_name=True,
        validate_assignment=True,
        protected_namespaces=(),
    )

    @classmethod
    @lru_cache(maxsize=None)
    def xml_attribute_fields(cls) -> Tuple[Tuple[str, str], ...]:
        """Return cached tuple of (python_field_name, xml_attr_name) for XML attribute fields."""
        out: List[Tuple[str, str]] = []
        for fname, finfo in cls.model_fields.items():
            extra = finfo.json_schema_extra
            if isinstance(extra, dict) and extra.get("xml_kind") == "attribute":
                out.append((fname, str(extra.get("xml_name", finfo.alias or fname))))
        return tuple(out)

    @classmethod
    @lru_cache(maxsize=None)
    def xml_element_fields(cls) -> Tuple[Tuple[str, str], ...]:
        """Return cached tuple of (python_field_name, xml_elem_name) for XML child element fields."""
        out: List[Tuple[str, str]] = []
        for fname, finfo in cls.model_fields.items():
            extra = finfo.json_schema_extra
            if isinstance(extra, dict) and extra.get("xml_kind") == "element":
                out.append((fname, str(extra.get("xml_name", finfo.alias or fname))))
        return tuple(out)

    @classmethod
    @lru_cache(maxsize=None)
    def xml_text_field(cls) -> Optional[str]:
        """Return the python field name representing XML text content, if this is a simpleContent type."""
        for fname, finfo in cls.model_fields.items():
            extra = finfo.json_schema_extra
            if isinstance(extra, dict) and extra.get("xml_kind") == "text":
                return fname
        return None

    @classmethod
    @lru_cache(maxsize=None)
    def xml_any_field(cls) -> Optional[str]:
        """Return the python field name representing xs:any raw XML snippets, if present."""
        for fname, finfo in cls.model_fields.items():
            extra = finfo.json_schema_extra
            if isinstance(extra, dict) and extra.get("xml_kind") == "any":
                return fname
        return None
