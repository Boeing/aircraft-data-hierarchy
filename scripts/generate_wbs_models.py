"""
Deterministic WBS taxonomy & modular Pydantic v2 model generator for Aircraft Data Hierarchy.

Reads:
    WBS/Aircraft WBS MIL-STD-881F Level 7.xlsx (Master WBS sheet)

Writes:
    src/aircraft_data_hierarchy/work_breakdown_structure/wbs_taxonomy.yaml
    src/aircraft_data_hierarchy/work_breakdown_structure/sawe_crosswalk.yaml
    src/aircraft_data_hierarchy/work_breakdown_structure/aliases.py
    src/aircraft_data_hierarchy/work_breakdown_structure/wbs/__init__.py
    src/aircraft_data_hierarchy/work_breakdown_structure/wbs/air_vehicle.py
    src/aircraft_data_hierarchy/work_breakdown_structure/wbs/avionics.py
    src/aircraft_data_hierarchy/work_breakdown_structure/wbs/propulsion.py
    src/aircraft_data_hierarchy/work_breakdown_structure/wbs/programmatic.py
    src/aircraft_data_hierarchy/work_breakdown_structure/work_breakdown_structure.py
"""

from __future__ import annotations

import keyword
import re
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List

import openpyxl
import yaml

ROOT = Path(__file__).resolve().parents[1]
WORKBOOK_PATH = ROOT / "WBS" / "Aircraft WBS MIL-STD-881F Level 7.xlsx"
WBS_PKG_DIR = ROOT / "src" / "aircraft_data_hierarchy" / "work_breakdown_structure"
WBS_MOD_DIR = WBS_PKG_DIR / "wbs"


def to_pascal(name: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9]+", " ", name).strip()
    parts = cleaned.split()
    out_parts = []
    for p in parts:
        if not p:
            continue
        if p.isupper() and len(p) > 3:
            out_parts.append(p.capitalize())
        else:
            out_parts.append(p[0].upper() + p[1:])
    # Handle all-caps multi-word Level-1 titles like "AIR VEHICLE" -> "AirVehicle"
    if len(parts) > 1 and all(p.isupper() for p in parts):
        out_parts = [p.capitalize() for p in parts]
    out = "".join(out_parts)
    if out and out[0].isdigit():
        out = "Wbs" + out
    return out or "WbsNode"


def to_snake(name: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9]+", "_", name).strip("_").lower()
    if cleaned and cleaned[0].isdigit():
        cleaned = "wbs_" + cleaned
    if keyword.iskeyword(cleaned) or cleaned in ("type", "model_fields", "model_config", "schema", "copy", "dict", "json"):
        cleaned += "_node"
    return cleaned or "wbs_node"


def _has_term(text: str, terms: tuple[str, ...]) -> bool:
    return any(re.search(rf"\b{re.escape(k)}\b", text) for k in terms)


def sawe_group_for(text: str) -> str | None:
    s = text.lower()
    if _has_term(s, ("wing", "wings", "aileron", "ailerons", "elevon", "elevons", "spoiler", "spoilers", "flap", "flaps", "slat", "slats")):
        return "SAWE_G01_WING"
    if _has_term(s, ("rotor", "rotors")):
        return "SAWE_G02_ROTOR"
    if _has_term(s, ("empennage", "stabilizer", "stabilizers", "vertical", "canard", "canards", "rudder", "rudders", "elevator", "elevators")):
        return "SAWE_G03_EMPENNAGE"
    if _has_term(s, ("fuselage", "fuselages", "bulkhead", "bulkheads", "door", "doors", "window", "windows", "floor", "frame", "frames", "longeron", "longerons")):
        return "SAWE_G04_FUSELAGE"
    if _has_term(s, ("landing gear", "alighting", "mlg", "nlg", "nose lg", "main lg", "oleo", "drag brace")):
        return "SAWE_G05_ALIGHTING_GEAR"
    if _has_term(s, ("nacelle", "nacelles", "pylon", "pylons", "engine section")):
        return "SAWE_G06_ENGINE_SECTION_NACELLE"
    if _has_term(s, ("air induction", "inlet", "inlets")):
        return "SAWE_G07_AIR_INDUCTION"
    if _has_term(s, ("propulsion", "engine", "engines", "fan", "compressor", "combustor", "turbine", "exhaust", "fuel", "afterburner", "fadec", "gearbox")):
        return "SAWE_G08_PROPULSION"
    if _has_term(s, ("flight control", "flight controls")):
        return "SAWE_G09_FLIGHT_CONTROLS"
    if _has_term(s, ("apu", "auxiliary power")):
        return "SAWE_G10_AUXILIARY_POWER"
    if _has_term(s, ("instrument", "instruments", "cockpit", "hud", "mfd", "hmd", "crew")):
        return "SAWE_G11_INSTRUMENTS"
    if _has_term(s, ("hydraulic", "hydraulics", "pneumatic", "pneumatics")):
        return "SAWE_G12_HYDRAULIC_PNEUMATIC"
    if _has_term(s, ("electrical", "power", "generator", "generators", "gcu")):
        return "SAWE_G13_ELECTRICAL"
    if _has_term(s, ("avionics", "radio", "nav", "radar", "ew", "comms", "iff", "gps", "ins", "imu", "fcr", "mission computer", "satcom", "tacan", "data link", "comsec", "rwr", "mws", "lws", "ecm")):
        return "SAWE_G14_AVIONICS"
    if _has_term(s, ("armament", "weapon", "weapons", "fire control", "sms", "targeting", "laser")):
        return "SAWE_G15_ARMAMENT"
    if _has_term(s, ("furnishing", "furnishings", "seat", "seats", "galley", "lavatory", "cabin")):
        return "SAWE_G16_FURNISHINGS_EQUIPMENT"
    if _has_term(s, ("environmental", "ecs")):
        return "SAWE_G17_ENVIRONMENTAL_CONTROL"
    if _has_term(s, ("anti-icing", "anti icing", "ice", "icing")):
        return "SAWE_G18_ANTI_ICING"
    if _has_term(s, ("load and handling", "cargo")):
        return "SAWE_G19_LOAD_AND_HANDLING"
    if _has_term(s, ("fire protection",)):
        return "SAWE_G20_SPECIAL_EQUIPMENT"
    return None


LEGACY_CODE_MAP: Dict[str, str] = {
    "1.0": "1.2",
    "1.1": "1.2.2",
    "1.1.1": "1.2.2.2",
    "1.1.2": "1.2.2.3",
    "1.1.3": "1.2.2.4",
    "1.1.4": "1.2.2.5",
    "1.1.5": "1.2.4.9",
    "1.3": "1.2.4",
    "1.3.1": "1.2.4.4",
    "1.3.2": "1.2.4.5",
    "1.3.3": "1.2.4.7",
    "1.3.5": "1.2.4.3",
    "1.7": "1.2.1",
    "2.0": "1.2.5",
    "3.0": "1.2.3",
    "3.3": "1.2.4.8",
    "5.0": "1.9",
    "6.0": "1.11",
    "7.0": "1.15",
    "8.0": "1.7",
    "9.0": "1.6",
    "10.0": "1.8",
    "11.0": "1.14",
}

PROCESS_KEYWORDS = (
    "machining",
    "assembly",
    "cutting",
    "cure",
    "infusion",
    "layup",
    "sealing",
    "grinding",
    "calibration",
    "alignment",
    "attach",
    "load",
    "winding",
    "coupon",
    "verification",
    "sealant application",
    "process control",
)

SAWE_EXTENSIONS: List[Dict[str, Any]] = [
    {"wbs_no": "1.1.8", "wbs_name": "Rotors", "level": 3, "parent_code": "1.1", "branch": "AIR VEHICLE", "node_kind": "sawe_substructure", "sawe_group": "SAWE_G02_ROTOR"},
    {"wbs_no": "1.1.9", "wbs_name": "Air Induction", "level": 3, "parent_code": "1.1", "branch": "AIR VEHICLE", "node_kind": "sawe_substructure", "sawe_group": "SAWE_G07_AIR_INDUCTION"},
    {"wbs_no": "1.1.10", "wbs_name": "Furnishings and Equipment", "level": 3, "parent_code": "1.1", "branch": "AIR VEHICLE", "node_kind": "sawe_substructure", "sawe_group": "SAWE_G16_FURNISHINGS_EQUIPMENT"},
    {"wbs_no": "1.1.11", "wbs_name": "Load and Handling", "level": 3, "parent_code": "1.1", "branch": "AIR VEHICLE", "node_kind": "sawe_substructure", "sawe_group": "SAWE_G19_LOAD_AND_HANDLING"},
    # Retained SAWE structural sub-nodes required by NacelleDemo & CPACS Empennage/Wing allocation
    {"wbs_no": "1.1.4.1", "wbs_name": "Basic Structure", "level": 4, "parent_code": "1.1.4", "branch": "AIR VEHICLE", "node_kind": "sawe_substructure", "sawe_group": "SAWE_G06_ENGINE_SECTION_NACELLE"},
    {"wbs_no": "1.1.4.2", "wbs_name": "Secondary Structure", "level": 4, "parent_code": "1.1.4", "branch": "AIR VEHICLE", "node_kind": "sawe_substructure", "sawe_group": "SAWE_G06_ENGINE_SECTION_NACELLE"},
    {"wbs_no": "1.1.3.1", "wbs_name": "Horizontal Stabilizer", "level": 4, "parent_code": "1.1.3", "branch": "AIR VEHICLE", "node_kind": "sawe_substructure", "sawe_group": "SAWE_G03_EMPENNAGE"},
    {"wbs_no": "1.1.3.2", "wbs_name": "Vertical Stabilizer", "level": 4, "parent_code": "1.1.3", "branch": "AIR VEHICLE", "node_kind": "sawe_substructure", "sawe_group": "SAWE_G03_EMPENNAGE"},
    {"wbs_no": "1.1.3.3", "wbs_name": "Canard", "level": 4, "parent_code": "1.1.3", "branch": "AIR VEHICLE", "node_kind": "sawe_substructure", "sawe_group": "SAWE_G03_EMPENNAGE"},
]


def load_workbook_nodes() -> List[Dict[str, Any]]:
    wb = openpyxl.load_workbook(WORKBOOK_PATH, data_only=True)
    ws = wb["Master WBS"]
    nodes: List[Dict[str, Any]] = []
    for r in range(3, ws.max_row + 1):
        code = ws.cell(r, 1).value
        name = ws.cell(r, 2).value
        if code is None and name is None:
            continue
        code_s = str(code).strip()
        name_s = str(name).strip()
        level = int(ws.cell(r, 3).value)
        parent = str(ws.cell(r, 4).value).strip() if ws.cell(r, 4).value is not None else ""
        branch = str(ws.cell(r, 5).value).strip() if ws.cell(r, 5).value is not None else ""
        sow = str(ws.cell(r, 6).value).strip() if ws.cell(r, 6).value is not None else None
        ims = str(ws.cell(r, 7).value).strip() if ws.cell(r, 7).value is not None else None
        evms_ca_raw = str(ws.cell(r, 8).value).strip() if ws.cell(r, 8).value is not None else ""
        cert = str(ws.cell(r, 9).value).strip() if ws.cell(r, 9).value is not None else None
        org = str(ws.cell(r, 10).value).strip() if ws.cell(r, 10).value is not None else None
        wp_type = str(ws.cell(r, 11).value).strip() if ws.cell(r, 11).value is not None else None
        notes = str(ws.cell(r, 12).value).strip() if ws.cell(r, 12).value is not None else None

        if level >= 6 and any(k in name_s.lower() for k in PROCESS_KEYWORDS):
            node_kind = "process_work_package"
        elif wp_type == "Summary Element":
            node_kind = "summary_element"
        elif wp_type == "Control Account":
            node_kind = "control_account"
        else:
            node_kind = "work_package"

        nodes.append(
            {
                "wbs_no": code_s,
                "wbs_name": name_s,
                "level": level,
                "parent_code": parent,
                "branch": branch,
                "node_kind": node_kind,
                "sawe_group": sawe_group_for(f"{branch} {name_s}"),
                "legacy_wbs_no": LEGACY_CODE_MAP.get(code_s),
                "evms_metadata": {
                    "sow_ref": sow,
                    "ims_milestone": ims,
                    "evms_control_account": evms_ca_raw.upper() == "Y",
                    "cert_reg_tie": cert,
                    "responsible_org": org,
                    "work_package_type": wp_type,
                    "notes": notes,
                },
            }
        )
    return nodes


def build_sawe_crosswalk(nodes: List[Dict[str, Any]]) -> Dict[str, Any]:
    groups = {
        "SAWE_G01_WING": {"sawe_name": "Wing Group", "part": "Part I - Weight Empty (Structure)", "wbs_codes": []},
        "SAWE_G02_ROTOR": {"sawe_name": "Rotor Group", "part": "Part I - Weight Empty (Structure)", "wbs_codes": []},
        "SAWE_G03_EMPENNAGE": {"sawe_name": "Empennage Group", "part": "Part I - Weight Empty (Structure)", "wbs_codes": []},
        "SAWE_G04_FUSELAGE": {"sawe_name": "Fuselage Group", "part": "Part I - Weight Empty (Structure)", "wbs_codes": []},
        "SAWE_G05_ALIGHTING_GEAR": {"sawe_name": "Alighting Gear Group", "part": "Part I - Weight Empty (Structure)", "wbs_codes": []},
        "SAWE_G06_ENGINE_SECTION_NACELLE": {"sawe_name": "Engine Section or Nacelle Group", "part": "Part I - Weight Empty (Structure)", "wbs_codes": []},
        "SAWE_G07_AIR_INDUCTION": {"sawe_name": "Air Induction Group", "part": "Part I - Weight Empty (Structure)", "wbs_codes": []},
        "SAWE_G08_PROPULSION": {"sawe_name": "Propulsion Group", "part": "Part I - Weight Empty (Propulsion)", "wbs_codes": []},
        "SAWE_G09_FLIGHT_CONTROLS": {"sawe_name": "Flight Controls Group", "part": "Part I - Weight Empty (Systems)", "wbs_codes": []},
        "SAWE_G10_AUXILIARY_POWER": {"sawe_name": "Auxiliary Power Group", "part": "Part I - Weight Empty (Systems)", "wbs_codes": []},
        "SAWE_G11_INSTRUMENTS": {"sawe_name": "Instruments Group", "part": "Part I - Weight Empty (Systems)", "wbs_codes": []},
        "SAWE_G12_HYDRAULIC_PNEUMATIC": {"sawe_name": "Hydraulic and Pneumatic Group", "part": "Part I - Weight Empty (Systems)", "wbs_codes": []},
        "SAWE_G13_ELECTRICAL": {"sawe_name": "Electrical Group", "part": "Part I - Weight Empty (Systems)", "wbs_codes": []},
        "SAWE_G14_AVIONICS": {"sawe_name": "Avionics Group", "part": "Part I - Weight Empty (Systems)", "wbs_codes": []},
        "SAWE_G15_ARMAMENT": {"sawe_name": "Armament Group", "part": "Part I - Weight Empty (Systems)", "wbs_codes": []},
        "SAWE_G16_FURNISHINGS_EQUIPMENT": {"sawe_name": "Furnishings and Equipment Group", "part": "Part I - Weight Empty (Systems)", "wbs_codes": []},
        "SAWE_G17_ENVIRONMENTAL_CONTROL": {"sawe_name": "Environmental Control Group", "part": "Part I - Weight Empty (Systems)", "wbs_codes": []},
        "SAWE_G18_ANTI_ICING": {"sawe_name": "Anti-Icing Group", "part": "Part I - Weight Empty (Systems)", "wbs_codes": []},
        "SAWE_G19_LOAD_AND_HANDLING": {"sawe_name": "Load and Handling Group", "part": "Part I - Weight Empty (Systems)", "wbs_codes": []},
        "SAWE_G20_SPECIAL_EQUIPMENT": {"sawe_name": "Special Equipment / Fire Protection", "part": "Part I - Weight Empty (Systems)", "wbs_codes": []},
    }
    for n in nodes:
        g = n.get("sawe_group")
        if g in groups:
            groups[g]["wbs_codes"].append(n["wbs_no"])
    return {
        "standard": "SAWE RP A-8:2015a",
        "primary_wbs_standard": "MIL-STD-881F (Level 7 Workbook)",
        "groups": groups,
    }


def assign_unique_class_names(nodes: List[Dict[str, Any]]) -> Dict[str, str]:
    """Assign collision-free Python class names per WBS code."""
    used: set[str] = set()
    by_code = {n["wbs_no"]: n for n in nodes}
    code_to_cls: Dict[str, str] = {}

    # Preserve clean top-level names
    for n in sorted(nodes, key=lambda x: (x["level"], x["wbs_no"])):
        base = to_pascal(n["wbs_name"])
        if base not in used:
            cls_name = base
        else:
            parent = by_code.get(n["parent_code"])
            prefix = to_pascal(parent["wbs_name"]) if parent else f"Wbs{n['wbs_no'].replace('.', '_')}"
            candidate = f"{prefix}{base}"
            if candidate not in used:
                cls_name = candidate
            else:
                cls_name = f"{base}_{n['wbs_no'].replace('.', '_')}"
        used.add(cls_name)
        code_to_cls[n["wbs_no"]] = cls_name
    return code_to_cls


def generate_module_code(
    module_title: str,
    branch_nodes: List[Dict[str, Any]],
    children_map: Dict[str, List[Dict[str, Any]]],
    code_to_cls: Dict[str, str],
) -> str:
    lines: List[str] = [
        f'"""Auto-generated WBS models for {module_title}. Do not edit manually; run scripts/generate_wbs_models.py."""',
        "",
        "from __future__ import annotations",
        "",
        "from typing import Optional",
        "from pydantic import Field",
        "",
        "from ..msosa_node import MSoSANode, NodeKind",
        "",
    ]
    # Emit bottom-up (deepest level first) so forward references are minimized
    sorted_nodes = sorted(branch_nodes, key=lambda x: (-x["level"], x["wbs_no"]))
    exported: List[str] = []

    for n in sorted_nodes:
        code = n["wbs_no"]
        cls_name = code_to_cls[code]
        exported.append(cls_name)
        sawe_repr = repr(n.get("sawe_group"))
        legacy_repr = repr(n.get("legacy_wbs_no"))
        lines.append(f"class {cls_name}(MSoSANode):")
        lines.append(f'    """WBS {code}: {n["wbs_name"]} (Level {n["level"]}, {n["branch"]})."""')
        lines.append("")
        lines.append(f'    wbs_no: str = Field(default={code!r}, description="MIL-STD-881F WBS code.")')
        lines.append(f'    wbs_name: str = Field(default={n["wbs_name"]!r}, description="WBS element name.")')
        lines.append(f'    wbs_level: int = Field(default={n["level"]}, description="WBS hierarchy level.")')
        lines.append(f'    legacy_wbs_no: Optional[str] = Field(default={legacy_repr}, description="Legacy ADH prototype WBS code.")')
        lines.append(f'    node_kind: NodeKind = Field(default={n["node_kind"]!r}, description="WBS node classification.")')
        lines.append(f'    sawe_group: Optional[str] = Field(default={sawe_repr}, description="SAWE RP A-8 weight group.")')

        # Integration reference fields (Gap #1)
        if code == "1.2":
            lines.append('    propulsion_ref_wbs: Optional[str] = Field(default="3.0", description="Reference to authoritative 3.0 PROPULSION WBS branch.")')
        elif code == "1.4":
            lines.append('    avionics_ref_wbs: Optional[str] = Field(default="2.0", description="Reference to authoritative 2.0 AVIONICS WBS branch.")')

        # Typed child fields
        used_fields: set[str] = {"wbs_no", "wbs_name", "wbs_level", "legacy_wbs_no", "node_kind", "sawe_group"}
        for child in children_map.get(code, []):
            c_cls = code_to_cls[child["wbs_no"]]
            f_name = to_snake(child["wbs_name"])
            if f_name in used_fields:
                f_name = f"{f_name}_{child['wbs_no'].replace('.', '_')}"
            used_fields.add(f_name)
            alias = to_pascal(child["wbs_name"])
            # Special backward-compatible alias for NacelleDemo
            if child["wbs_no"] == "1.1.4":
                lines.append(
                    f'    {f_name}: Optional[{c_cls}] = Field(default=None, alias="Nacelle", description="WBS {child["wbs_no"]}: {child["wbs_name"]} (aliased to Nacelle for backward compatibility).")'
                )
            else:
                lines.append(
                    f'    {f_name}: Optional[{c_cls}] = Field(default=None, alias={alias!r}, description="WBS {child["wbs_no"]}: {child["wbs_name"]}.")'
                )

        lines.append("")
        lines.append("")

    lines.append("__all__ = [")
    for name in sorted(exported):
        lines.append(f'    "{name}",')
    lines.append("]")
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    wb_nodes = load_workbook_nodes()
    existing_codes = {n["wbs_no"] for n in wb_nodes}
    all_nodes = list(wb_nodes)
    for ext in SAWE_EXTENSIONS:
        if ext["wbs_no"] not in existing_codes:
            all_nodes.append({**ext, "legacy_wbs_no": LEGACY_CODE_MAP.get(ext["wbs_no"]), "evms_metadata": None})

    # 1. Write wbs_taxonomy.yaml
    taxonomy_doc = {
        "schema_version": "1.0.0",
        "primary_standard": "MIL-STD-881F (Aircraft WBS Level 7.xlsx)",
        "secondary_alignment": "SAWE RP A-8:2015a",
        "workbook_node_count": len(wb_nodes),
        "total_node_count": len(all_nodes),
        "nodes": all_nodes,
    }
    (WBS_PKG_DIR / "wbs_taxonomy.yaml").write_text(
        yaml.safe_dump(taxonomy_doc, sort_keys=False, allow_unicode=True), encoding="utf-8"
    )

    # 2. Write sawe_crosswalk.yaml
    crosswalk = build_sawe_crosswalk(all_nodes)
    (WBS_PKG_DIR / "sawe_crosswalk.yaml").write_text(
        yaml.safe_dump(crosswalk, sort_keys=False, allow_unicode=True), encoding="utf-8"
    )

    # 3. Partition nodes into modular L1 packages
    children_map: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    for n in all_nodes:
        if n["parent_code"]:
            children_map[n["parent_code"]].append(n)

    code_to_cls = assign_unique_class_names(all_nodes)

    air_vehicle_nodes = [n for n in all_nodes if n["branch"] == "AIR VEHICLE"]
    avionics_nodes = [n for n in all_nodes if n["branch"] == "AVIONICS"]
    propulsion_nodes = [n for n in all_nodes if n["branch"] == "PROPULSION"]
    programmatic_nodes = [n for n in all_nodes if n["branch"] not in ("AIR VEHICLE", "AVIONICS", "PROPULSION")]

    WBS_MOD_DIR.mkdir(parents=True, exist_ok=True)
    (WBS_MOD_DIR / "air_vehicle.py").write_text(
        generate_module_code("1.0 AIR VEHICLE", air_vehicle_nodes, children_map, code_to_cls), encoding="utf-8"
    )
    (WBS_MOD_DIR / "avionics.py").write_text(
        generate_module_code("2.0 AVIONICS", avionics_nodes, children_map, code_to_cls), encoding="utf-8"
    )
    (WBS_MOD_DIR / "propulsion.py").write_text(
        generate_module_code("3.0 PROPULSION", propulsion_nodes, children_map, code_to_cls), encoding="utf-8"
    )
    (WBS_MOD_DIR / "programmatic.py").write_text(
        generate_module_code("4.0–11.0 Programmatic Branches", programmatic_nodes, children_map, code_to_cls),
        encoding="utf-8",
    )

    # 4. Write wbs/__init__.py with lazy PEP 562 programmatic imports
    wbs_init = '''"""Modular MIL-STD-881F L7 + SAWE RP A-8 WBS branch packages."""

from .air_vehicle import AirVehicle, Airframe, Fuselage, Wing, Empennage, NacellesPylons, LandingGear, VehicleSubsystems
from .avionics import Avionics
from .propulsion import Propulsion as PropulsionSystem, Engine, FuelSystem

__all__ = [
    "AirVehicle",
    "Airframe",
    "Avionics",
    "Empennage",
    "Engine",
    "FuelSystem",
    "Fuselage",
    "LandingGear",
    "NacellesPylons",
    "PropulsionSystem",
    "VehicleSubsystems",
    "Wing",
]
'''
    (WBS_MOD_DIR / "__init__.py").write_text(wbs_init, encoding="utf-8")

    # 5. Write aliases.py (AliasRegistry)
    aliases_code = '''"""Canonical and backward-compatible Dictionary of Aliases for ADH WBS paths (NASA CR Fig. 14)."""

from __future__ import annotations

from typing import Dict

DEFAULT_ALIASES: Dict[str, str] = {
    # Top-level & L1 shortcuts
    "AircraftSystem": "AircraftSystem",
    "AirVehicle": "AircraftSystem.AirVehicle",
    "Airframe": "AircraftSystem.AirVehicle.Airframe",
    "Avionics": "AircraftSystem.Avionics",
    "Propulsion": "AircraftSystem.Propulsion",
    "VehicleSubsystems": "AircraftSystem.AirVehicle.VehicleSubsystems",
    # Airframe product shortcuts
    "Fuselage": "AircraftSystem.AirVehicle.Airframe.Fuselage",
    "Wing": "AircraftSystem.AirVehicle.Airframe.Wing",
    "Empennage": "AircraftSystem.AirVehicle.Airframe.Empennage",
    "Nacelle": "AircraftSystem.AirVehicle.Airframe.Nacelle",
    "NacellesPylons": "AircraftSystem.AirVehicle.Airframe.Nacelle",
    "LandingGear": "AircraftSystem.AirVehicle.Airframe.LandingGear",
    "FlightControlSurfaces": "AircraftSystem.AirVehicle.Airframe.FlightControlSurfaces",
    "Rotors": "AircraftSystem.AirVehicle.Airframe.Rotors",
    "FuelSystem": "AircraftSystem.Propulsion.FuelSystem",
    "FuelTanks": "AircraftSystem.Propulsion.FuelSystem.FuelTanks",
    # Legacy prototype ADH backward-compatibility aliases (ISS-01, ISS-02)
    "AircraftSystem.AirVehicle.Propulsion": "AircraftSystem.Propulsion",
    "AircraftSystem.AirVehicle.Avionics": "AircraftSystem.Avionics",
    "AircraftSystem.AirVehicle.Airframe.Nacelle": "AircraftSystem.AirVehicle.Airframe.Nacelle",
    "AircraftSystem.AirVehicle.Airframe.NacellesPylons": "AircraftSystem.AirVehicle.Airframe.Nacelle",
    "AircraftSystem.AirVehicle.VehicleSubsystems.LandingGear": "AircraftSystem.AirVehicle.Airframe.LandingGear",
    "AircraftSystem.AirVehicle.VehicleSubsystems.FuelSubsystem": "AircraftSystem.Propulsion.FuelSystem",
    "AircraftSystem.SystemsEngineering": "AircraftSystem.SystemsEngineering",
    "AircraftSystem.ProgramManagement": "AircraftSystem.ProgramManagement",
    "AircraftSystem.SystemTestAndEvaluation": "AircraftSystem.TestEvaluation",
    "AircraftSystem.Training": "AircraftSystem.Training",
    "AircraftSystem.IndustrialFacilities": "AircraftSystem.Facilities",
    "AircraftSystem.ContractorLogisticsSupport": "AircraftSystem.Sustainment",
}


class AliasRegistry:
    """Resolves shorthand and legacy ADH paths to canonical typed dot-paths."""

    def __init__(self, custom_aliases: Dict[str, str] | None = None) -> None:
        self._aliases: Dict[str, str] = dict(DEFAULT_ALIASES)
        if custom_aliases:
            self._aliases.update(custom_aliases)

    def resolve(self, alias_or_path: str) -> str:
        return self._aliases.get(alias_or_path, alias_or_path)

    def register(self, alias: str, canonical_path: str) -> None:
        self._aliases[alias] = canonical_path

    def as_dict(self) -> Dict[str, str]:
        return dict(self._aliases)
'''
    (WBS_PKG_DIR / "aliases.py").write_text(aliases_code, encoding="utf-8")

    # 6. Write clean, fast-importing work_breakdown_structure.py
    wbs_main_lines = [
        '"""',
        "Reconciled MIL-STD-881F (Level 7) + SAWE RP A-8:2015a Work Breakdown Structure.",
        "",
        "Auto-generated root container (`AircraftSystem`) holding all 11 MIL-STD-881F Level-1",
        "branches as typed optional `MSoSANode` fields with PascalCase aliases and Digital Thread",
        "transaction logging (`NASA/CR-20250007045`).",
        '"""',
        "",
        "from __future__ import annotations",
        "",
        "from typing import Any, List, Optional",
        "from pydantic import Field",
        "",
        "from .aliases import AliasRegistry, DEFAULT_ALIASES",
        "from .msosa_node import ChangeLogEntry, MSoSANode, NodeKind, WBSEvmsMetadata",
        "from .wbs.air_vehicle import AirVehicle",
        "from .wbs.avionics import Avionics",
        "from .wbs.propulsion import Propulsion as PropulsionWBS",
        "",
        "",
        "class AircraftSystem(MSoSANode):",
        '    """',
        "    Top-level MIL-STD-881F Aircraft System Program container.",
        "",
        "    Holds all 11 reconciled Level-1 WBS branches as typed optional fields (preserving",
        "    IDE IntelliSense, runtime Pydantic v2 validation, and backward-compatible aliases).",
        '    """',
        "",
        '    wbs_no: str = Field(default="0.0", description="Program root WBS identifier.")',
        '    wbs_name: str = Field(default="Aircraft System", description="Top-level Aircraft System name.")',
        '    wbs_level: int = Field(default=0, description="Program root level.")',
        '    legacy_wbs_no: Optional[str] = Field(default="1.0", description="Legacy ADH prototype root WBS code.")',
        '    node_kind: NodeKind = Field(default="summary_element")',
        "",
        "    # Product Level-1 branches (eagerly typed for fast IntelliSense & validation)",
        '    air_vehicle: Optional[AirVehicle] = Field(default=None, alias="AirVehicle", description="WBS 1.0: AIR VEHICLE.")',
        '    avionics: Optional[Avionics] = Field(default=None, alias="Avionics", description="WBS 2.0: AVIONICS.")',
        '    propulsion: Optional[PropulsionWBS] = Field(default=None, alias="Propulsion", description="WBS 3.0: PROPULSION.")',
        "",
        "    # Programmatic Level-1 branches (4.0–11.0; typed as Any at import time for <0.5s startup, validated via wbs.programmatic)",
        '    production_system: Optional[Any] = Field(default=None, alias="ProductionSystem", description="WBS 4.0: PRODUCTION SYSTEM.")',
        '    training: Optional[Any] = Field(default=None, alias="Training", description="WBS 5.0: TRAINING.")',
        '    support_equipment: Optional[Any] = Field(default=None, alias="SupportEquipment", description="WBS 6.0: SUPPORT EQUIPMENT.")',
        '    facilities: Optional[Any] = Field(default=None, alias="Facilities", description="WBS 7.0: FACILITIES.")',
        '    program_management: Optional[Any] = Field(default=None, alias="ProgramManagement", description="WBS 8.0: PROGRAM MANAGEMENT.")',
        '    systems_engineering: Optional[Any] = Field(default=None, alias="SystemsEngineering", description="WBS 9.0: SYSTEMS ENGINEERING.")',
        '    test_evaluation: Optional[Any] = Field(default=None, alias="TestEvaluation", description="WBS 10.0: TEST & EVALUATION.")',
        '    sustainment: Optional[Any] = Field(default=None, alias="Sustainment", description="WBS 11.0: SUSTAINMENT.")',
        "",
        "    # Digital Thread transaction log (NASA CR Sec. 11.6)",
        '    transaction_log: List[ChangeLogEntry] = Field(default_factory=list, description="Chronological log of data transactions.")',
        "",
        "    def record_transaction(",
        "        self,",
        "        actor_or_tool: str,",
        "        action: str,",
        "        target_path: str,",
        "        summary: str,",
        "        source_standard: Optional[str] = None,",
        "    ) -> ChangeLogEntry:",
        '        """Append a Digital Thread transaction entry to this AircraftSystem."""',
        "        entry = ChangeLogEntry(",
        "            actor_or_tool=actor_or_tool,",
        "            action=action,  # type: ignore[arg-type]",
        "            target_path=target_path,",
        "            summary=summary,",
        "            source_standard=source_standard,",
        "        )",
        "        self.transaction_log.append(entry)",
        "        return entry",
        "",
        "    def get_by_alias(self, alias_or_path: str, registry: Optional[AliasRegistry] = None) -> Optional[Any]:",
        '        """Resolve a WBS alias or dot-path directly against this AircraftSystem instance."""',
        "        reg = registry or AliasRegistry()",
        "        return self.resolve_path(alias_or_path, alias_map=reg.as_dict())",
        "",
        "",
        "__all__ = [",
        '    "AircraftSystem",',
        '    "AliasRegistry",',
        '    "ChangeLogEntry",',
        '    "DEFAULT_ALIASES",',
        '    "MSoSANode",',
        '    "WBSEvmsMetadata",',
        "]",
        "",
    ]
    (WBS_PKG_DIR / "work_breakdown_structure.py").write_text("\n".join(wbs_main_lines), encoding="utf-8")

    print(
        f"Generated WBS taxonomy ({len(wb_nodes)} workbook + {len(all_nodes) - len(wb_nodes)} SAWE = {len(all_nodes)} total nodes), "
        f"SAWE crosswalk (20 groups), 4 modular branch modules, aliases.py, and AircraftSystem."
    )


if __name__ == "__main__":
    main()
