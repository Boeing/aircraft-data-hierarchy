"""First-class JSON and YAML persistence utilities for ADH models (NASA CR Sec. 12.4)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Type, TypeVar, Union

import yaml
from pydantic import BaseModel

T = TypeVar("T", bound=BaseModel)


def save_adh_json(
    model: BaseModel,
    path: Union[str, Path],
    *,
    exclude_none: bool = True,
    indent: int = 2,
) -> Path:
    """Serialize an ADH Pydantic v2 model to deterministic UTF-8 JSON (canonical key order)."""
    out = Path(path)
    payload = model.model_dump(mode="json", by_alias=True, exclude_none=exclude_none)
    out.write_text(
        json.dumps(payload, indent=indent, sort_keys=True, ensure_ascii=False),
        encoding="utf-8",
    )
    return out


def load_adh_json(path: Union[str, Path], model_cls: Type[T]) -> T:
    """Load and validate an ADH Pydantic v2 model from JSON."""
    raw = Path(path).read_text(encoding="utf-8")
    return model_cls.model_validate_json(raw)


def save_adh_yaml(
    model: BaseModel,
    path: Union[str, Path],
    *,
    exclude_none: bool = True,
) -> Path:
    """Serialize an ADH Pydantic v2 model to deterministic UTF-8 YAML."""
    out = Path(path)
    payload = model.model_dump(mode="json", by_alias=True, exclude_none=exclude_none)
    out.write_text(yaml.safe_dump(payload, sort_keys=True, allow_unicode=True), encoding="utf-8")
    return out


def load_adh_yaml(path: Union[str, Path], model_cls: Type[T]) -> T:
    """Load and validate an ADH Pydantic v2 model from YAML."""
    payload = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    if payload is None:
        raise ValueError(f"YAML file is empty: {path}")
    return model_cls.model_validate(payload)
