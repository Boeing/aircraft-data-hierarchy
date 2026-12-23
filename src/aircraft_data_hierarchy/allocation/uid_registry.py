"""CPACS uID uniqueness and uIDRef referential-integrity registry."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Tuple

from ..errors import DuplicateIdentifierError, ReferenceIntegrityError
from ..schemas.cpacs.base import CPACSBaseModel
from ..schemas.cpacs.primitives import StringUIDBaseType


@dataclass
class UIDRegistry:
    """Tracks all CPACS uID definitions and uIDRef references across a document or ADH tree."""

    definitions: Dict[str, Tuple[Any, str]] = field(default_factory=dict)
    references: List[Tuple[str, str]] = field(default_factory=list)
    duplicates: List[str] = field(default_factory=list)
    unresolved: List[str] = field(default_factory=list)

    @classmethod
    def from_cpacs_document(
        cls,
        doc: CPACSBaseModel,
        *,
        strict_duplicates: bool = True,
        strict_references: bool = False,
    ) -> UIDRegistry:
        """Walk a CPACSDocument, register all uIDs and uIDRefs, and validate integrity."""
        registry = cls()
        registry._walk(doc, "/cpacs")

        if registry.duplicates and strict_duplicates:
            raise DuplicateIdentifierError(sorted(set(registry.duplicates)), standard="CPACS")

        registry.unresolved = sorted(
            {uid for uid, _ in registry.references if uid and uid not in registry.definitions}
        )
        if registry.unresolved and strict_references:
            raise ReferenceIntegrityError(registry.unresolved, standard="CPACS")

        return registry

    def _walk(self, obj: Any, path: str) -> None:
        if isinstance(obj, StringUIDBaseType):
            if obj.value and str(obj.is_link if obj.is_link is not None else "True").lower() != "false":
                self.references.append((obj.value, path))
            if obj.u_id:
                self._register_uid(obj.u_id, obj, path)
            return

        if isinstance(obj, CPACSBaseModel):
            uid = getattr(obj, "u_id", None)
            if isinstance(uid, str) and uid:
                self._register_uid(uid, obj, path)

            for fname in obj.__class__.model_fields:
                if fname == "source_provenance":
                    continue
                val = getattr(obj, fname, None)
                if val is None:
                    continue
                # Skip scalar u_id attribute (already registered above), but DO walk
                # list[StringUIDBaseType] fields such as UIDSequenceType.u_id!
                if fname == "u_id" and isinstance(val, str):
                    continue
                child_path = f"{path}/{fname}"
                if isinstance(val, list):
                    for idx, item in enumerate(val):
                        self._walk(item, f"{child_path}[{idx}]")
                elif isinstance(val, CPACSBaseModel):
                    self._walk(val, child_path)

    def _register_uid(self, uid: str, obj: Any, path: str) -> None:
        if uid in self.definitions:
            self.duplicates.append(uid)
        else:
            self.definitions[uid] = (obj, path)

    def get(self, uid: str) -> Any:
        entry = self.definitions.get(uid)
        return entry[0] if entry is not None else None

    def path_of(self, uid: str) -> str | None:
        entry = self.definitions.get(uid)
        return entry[1] if entry is not None else None
