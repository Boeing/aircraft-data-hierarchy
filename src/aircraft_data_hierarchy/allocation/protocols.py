"""
Uniform domain protocols honoring NASA CR-20250007045 Section 10.5 ("Principle of Similar Treatment").

Allows downstream MDAO and analysis tools to iterate uniformly over natural component groupings
(lifting surfaces, axial bodies, mass-bearing components) without coupling to CPACS-specific types.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Iterator, Optional, Protocol, runtime_checkable


@runtime_checkable
class LiftingSurfaceProtocol(Protocol):
    """Uniform interface over wings, horizontal/vertical stabilizers, and canards."""

    @property
    def uid(self) -> Optional[str]: ...

    @property
    def name(self) -> Optional[str]: ...

    @property
    def role(self) -> str: ...

    @property
    def raw_model(self) -> Any: ...


@runtime_checkable
class AxialBodyProtocol(Protocol):
    """Uniform interface over axial bodies (fuselages, nacelles/ducts, generic pods)."""

    @property
    def uid(self) -> Optional[str]: ...

    @property
    def name(self) -> Optional[str]: ...

    @property
    def body_kind(self) -> str: ...

    @property
    def raw_model(self) -> Any: ...


@dataclass
class LiftingSurfaceAdapter:
    uid: Optional[str]
    name: Optional[str]
    role: str
    raw_model: Any


@dataclass
class AxialBodyAdapter:
    uid: Optional[str]
    name: Optional[str]
    body_kind: str
    raw_model: Any


def _extract_str(val: Any) -> Optional[str]:
    if val is None:
        return None
    if hasattr(val, "value"):
        inner = val.value
        return None if inner is None else str(inner)
    return str(val)


def iter_lifting_surfaces(aircraft: Any) -> Iterator[LiftingSurfaceAdapter]:
    """Yield all lifting surfaces (Wing, Horizontal/Vertical Stabilizer, Canard) uniformly."""
    av = getattr(aircraft, "air_vehicle", None)
    af = getattr(av, "airframe", None) if av is not None else None
    if af is None:
        return

    wing_node = getattr(af, "wing", None)
    if wing_node is not None and isinstance(wing_node.architecture, list):
        for w in wing_node.architecture:
            yield LiftingSurfaceAdapter(
                uid=getattr(w, "u_id", None),
                name=_extract_str(getattr(w, "name", None)),
                role="wing",
                raw_model=w,
            )

    emp = getattr(af, "empennage", None)
    if emp is not None:
        for role_attr in ("horizontal_stabilizer", "vertical_stabilizer", "canard"):
            sub = getattr(emp, role_attr, None)
            if sub is not None and isinstance(sub.architecture, list):
                for w in sub.architecture:
                    yield LiftingSurfaceAdapter(
                        uid=getattr(w, "u_id", None),
                        name=_extract_str(getattr(w, "name", None)),
                        role=role_attr,
                        raw_model=w,
                    )


def iter_axial_bodies(aircraft: Any) -> Iterator[AxialBodyAdapter]:
    """Yield all axial bodies (Fuselages, Nacelles/Ducts) uniformly."""
    av = getattr(aircraft, "air_vehicle", None)
    af = getattr(av, "airframe", None) if av is not None else None
    if af is None:
        return

    fus_node = getattr(af, "fuselage", None)
    if fus_node is not None and isinstance(fus_node.architecture, list):
        for f in fus_node.architecture:
            yield AxialBodyAdapter(
                uid=getattr(f, "u_id", None),
                name=_extract_str(getattr(f, "name", None)),
                body_kind="fuselage",
                raw_model=f,
            )

    nac_node = getattr(af, "nacelles_pylons", None)
    if nac_node is not None and isinstance(nac_node.architecture, dict):
        for d in nac_node.architecture.get("ducts", []) or []:
            yield AxialBodyAdapter(
                uid=getattr(d, "u_id", None),
                name=_extract_str(getattr(d, "name", None)),
                body_kind="duct_nacelle",
                raw_model=d,
            )
        for da in nac_node.architecture.get("duct_assemblies", []) or []:
            yield AxialBodyAdapter(
                uid=getattr(da, "u_id", None),
                name=_extract_str(getattr(da, "name", None)),
                body_kind="duct_assembly",
                raw_model=da,
            )
        for p in nac_node.architecture.get("engine_pylons", []) or []:
            yield AxialBodyAdapter(
                uid=getattr(p, "u_id", None),
                name=_extract_str(getattr(p, "name", None)),
                body_kind="engine_pylon",
                raw_model=p,
            )
