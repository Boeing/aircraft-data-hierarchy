"""
ADH JSON/YAML persistence helpers for PropulsionDemo.

Delegates to first-class `aircraft_data_hierarchy.io` (`save_adh_json`, `load_adh_json`)
while maintaining backward compatibility with legacy `"OuterNest"` JSON files.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Type, TypeVar, Union

from pydantic import BaseModel

from aircraft_data_hierarchy.io import load_adh_json, save_adh_json

T = TypeVar("T", bound=BaseModel)


def ADH_to_JSON(
    ADHInstance: BaseModel,
    path: Union[str, Path],
    exclude_unset: bool = False,
    exclude_defaults: bool = False,
) -> Path:
    """Persist an ADH Pydantic v2 model to deterministic UTF-8 JSON using `aircraft_data_hierarchy.io`."""
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    if exclude_unset or exclude_defaults:
        payload = ADHInstance.model_dump(
            mode="json",
            by_alias=True,
            exclude_none=True,
            exclude_unset=exclude_unset,
            exclude_defaults=exclude_defaults,
        )
        out.write_text(json.dumps(payload, indent=2, sort_keys=True, ensure_ascii=False), encoding="utf-8")
        return out
    return save_adh_json(ADHInstance, out, exclude_none=True, indent=2)


def JSON_to_ADH(path: Union[str, Path], ADHClass: Type[T]) -> T:
    """Load and validate an ADH JSON file (supporting both canonical ADH JSON and legacy OuterNest JSON)."""
    p = Path(path)
    raw = json.loads(p.read_text(encoding="utf-8"))
    if isinstance(raw, dict) and "OuterNest" in raw:
        return ADHClass.model_validate(raw["OuterNest"])
    return load_adh_json(p, ADHClass)


def ADH_to_Engine_Deck(input_path: Union[str, Path], output_path: Union[str, Path]) -> Path:
    """Extract the `engine_decks` payload from a canonical ADH AircraftSystem (WBS 3.1) or Propulsion JSON file."""
    raw = json.loads(Path(input_path).read_text(encoding="utf-8"))
    if isinstance(raw, dict) and "Propulsion" in raw and isinstance(raw["Propulsion"], dict):
        engine_node = raw["Propulsion"].get("Engine") or raw["Propulsion"].get("engine") or {}
        root = engine_node.get("architecture") or engine_node
    elif isinstance(raw, dict) and "OuterNest" in raw:
        root = raw["OuterNest"]
    else:
        root = raw

    behavior = root.get("behavior") or {}
    if isinstance(behavior, dict) and "engine_decks" in behavior and behavior["engine_decks"]:
        engine_deck = behavior["engine_decks"][0]
    else:
        raise KeyError(f"The input JSON file '{input_path}' does not contain 'behavior.engine_decks'.")

    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(engine_deck, indent=2, sort_keys=True), encoding="utf-8")
    return out
