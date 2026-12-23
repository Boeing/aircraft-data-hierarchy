"""CPACS 3.5.1 Layer-1 Pydantic v2 source-schema package (PEP 562 lazy loading)."""

from __future__ import annotations

import importlib
from typing import Any

from .base import CPACSBaseModel, SourceProvenance
from .primitives import (
    CPACSBool,
    CPACSDouble,
    CPACSInt,
    CPACSString,
    CPACSStringUID,
    CPACSVector,
)

__all__ = [
    "CPACSBaseModel",
    "CPACSBool",
    "CPACSDocument",
    "CPACSDouble",
    "CPACSInt",
    "CPACSString",
    "CPACSStringUID",
    "CPACSVector",
    "SourceProvenance",
]


def __getattr__(name: str) -> Any:
    prim = importlib.import_module(".primitives", __name__)
    if hasattr(prim, name):
        val = getattr(prim, name)
        globals()[name] = val
        return val
    gen = importlib.import_module(".generated_types", __name__)
    if hasattr(gen, name):
        val = getattr(gen, name)
        globals()[name] = val
        return val
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
