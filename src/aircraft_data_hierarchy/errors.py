"""Typed exception hierarchy for ADH import/export, schema validation, and reference integrity."""

from __future__ import annotations

from typing import List, Optional


class ADHError(Exception):
    """Base exception for Aircraft Data Hierarchy operations."""


class SchemaValidationError(ADHError):
    """Raised when an XML/JSON/YAML payload fails XSD, DTD, or Pydantic schema validation."""

    def __init__(self, message: str, errors: Optional[List[str]] = None) -> None:
        self.errors: List[str] = errors or []
        detail = "\n".join(self.errors[:20])
        full_msg = f"{message}\n{detail}" if detail else message
        super().__init__(full_msg)


class ExportValidationError(SchemaValidationError):
    """Raised when exported XML fails post-serialization XSD or DTD validation."""


class DuplicateIdentifierError(ADHError):
    """Raised when duplicate uID (CPACS) or ID (DaveML) identifiers are detected."""

    def __init__(self, duplicate_ids: List[str], standard: str = "CPACS") -> None:
        self.duplicate_ids = sorted(set(duplicate_ids))
        self.standard = standard
        shown = self.duplicate_ids[:20]
        extra = f" (+{len(self.duplicate_ids) - 20} more)" if len(self.duplicate_ids) > 20 else ""
        super().__init__(f"Duplicate {standard} identifiers detected: {shown}{extra}")


class ReferenceIntegrityError(ADHError):
    """Raised when uIDRef (CPACS) or IDREF (DaveML) targets cannot be resolved."""

    def __init__(self, missing_refs: List[str], standard: str = "CPACS") -> None:
        self.missing_refs = sorted(set(missing_refs))
        self.standard = standard
        shown = self.missing_refs[:20]
        extra = f" (+{len(self.missing_refs) - 20} more)" if len(self.missing_refs) > 20 else ""
        super().__init__(f"Unresolved {standard} references detected: {shown}{extra}")
