"""Semantic CPACS 3.5.1 <-> ADH Architecture allocator and lossless reverse assembler."""

from __future__ import annotations

import re
from typing import Any, Dict, List, Literal, Optional, Tuple

from ..schemas.cpacs import CPACSDocument
from ..schemas.cpacs.generated_types import (
    AircraftModelType,
    AircraftType,
    DuctsType,
    EnginePositionsType,
    EnginePylonsType,
    FuelTanksType,
    FuselagesType,
    LandingGearsType,
    RotorcraftModelType,
    RotorcraftType,
    VehiclesType,
    WingsType,
)
from ..work_breakdown_structure.wbs.air_vehicle import (
    Airframe,
    AirVehicle,
    Canard,
    Empennage,
    Fuselage,
    HorizontalStabilizer,
    LandingGear,
    NacellesPylons,
    PropulsionIntegration,
    Rotors,
    VehicleSubsystems,
    VerticalStabilizer,
    Wing,
)
from ..work_breakdown_structure.wbs.propulsion import (
    Engine,
    FuelSystem,
    FuelTanks,
    Gearbox,
    Propulsion as PropulsionWBS,
)
from ..work_breakdown_structure.work_breakdown_structure import AircraftSystem
from .cpacs_context import CPACSContext
from .shared_catalogs import SharedCatalogs
from .uid_registry import UIDRegistry

WingRole = Literal["wing", "horizontal_stabilizer", "vertical_stabilizer", "canard"]


def _has_keyword(text: str, keywords: Tuple[str, ...]) -> bool:
    return any(re.search(rf"(?:^|[^a-z0-9]){re.escape(k)}(?:$|[^a-z0-9])", text) for k in keywords)


def classify_wing_role(wing_obj: Any) -> WingRole:
    """
    Deterministic semantic classifier mapping a CPACS /wings/wing element to its
    MIL-STD-881F WBS role (Wing 1.1.2 vs. Empennage 1.1.3.1/1.1.3.2/1.1.3.3).

    Inspects uID, name, symmetry, and X-rotation angle (vertical tails typically have
    symmetry='none' and rotation.x near ±90 deg or explicit VTP/fin/vertical naming).
    """
    uid = str(getattr(wing_obj, "u_id", "") or "").lower()
    name_obj = getattr(wing_obj, "name", None)
    name_val = getattr(name_obj, "value", name_obj)
    name = str(name_val or "").lower()
    combined = f"{uid} {name}"

    if _has_keyword(combined, ("canard", "canards")):
        return "canard"
    if _has_keyword(combined, ("vtp", "vertical", "fin", "v_tail", "vtail", "rudder")):
        return "vertical_stabilizer"
    if _has_keyword(combined, ("htp", "horizontal", "h_tail", "htail", "stabilizer", "tailplane", "elevator")):
        return "horizontal_stabilizer"

    # Geometric heuristic: vertical surface rotated ~90 deg around X with no x-z symmetry
    sym_obj = getattr(wing_obj, "symmetry", None)
    sym_val = sym_obj.value if (sym_obj is not None and hasattr(sym_obj, "value")) else sym_obj
    sym = str(sym_val or "").lower()
    trans = getattr(wing_obj, "transformation", None)
    rot = getattr(trans, "rotation", None) if trans is not None else None
    rx_obj = getattr(rot, "x", None) if rot is not None else None
    rx = getattr(rx_obj, "value", rx_obj)
    if isinstance(rx, (int, float)) and abs(abs(rx) - 90.0) < 15.0 and sym in ("", "none"):
        return "vertical_stabilizer"

    return "wing"


def allocate_cpacs_to_adh(
    doc: CPACSDocument,
    *,
    strict_duplicates: bool = True,
    strict_references: bool = False,
    source_file: Optional[str] = None,
) -> Tuple[AircraftSystem, UIDRegistry]:
    """
    Allocate a validated Layer-1 CPACSDocument into a reconciled ADH AircraftSystem.

    Preserves single source of truth via SharedCatalogs (uID references) and zero silent
    data loss via CPACSContext.
    """
    registry = UIDRegistry.from_cpacs_document(
        doc,
        strict_duplicates=strict_duplicates,
        strict_references=strict_references,
    )

    aircraft = AircraftSystem()
    context = CPACSContext(
        header=doc.header,
        airports=doc.airports,
        flights=doc.flights,
        airlines=doc.airlines,
        studies=doc.studies,
        toolspecific=doc.toolspecific,
    )

    if doc.vehicles is not None:
        v = doc.vehicles
        has_allocated_engines = v.engines is not None and bool(v.engines.engine)
        catalogs = SharedCatalogs(
            profiles=v.profiles,
            structural_elements=v.structural_elements,
            deck_elements=v.deck_elements,
            system_elements=v.system_elements,
            materials=v.materials,
            energy_carriers=v.energy_carriers,
            # Single Source of Truth: authoritative engines live in 3.1 Propulsion.Engine
            # when present, never duplicated in SharedCatalogs.
            engines=None if has_allocated_engines else v.engines,
            flight_points=v.flight_points,
            performance_cases=v.performance_cases,
        )

        av = AirVehicle()
        af = Airframe()
        prop_wbs = PropulsionWBS()
        has_prop_wbs = False

        # Authoritative engine catalog allocated to 3.1 Engine (single source of truth)
        if has_allocated_engines:
            prop_wbs.engine = Engine(architecture=v.engines)
            has_prop_wbs = True

        # Allocate primary aircraft model(s)
        if v.aircraft is not None and v.aircraft.model:
            for idx, model in enumerate(v.aircraft.model):
                wing_order: List[Tuple[WingRole, int]] = []

                if idx == 0:
                    # Fuselages -> 1.1.1 Fuselage
                    if model.fuselages is not None and model.fuselages.fuselage:
                        af.fuselage = Fuselage(architecture=list(model.fuselages.fuselage))

                    # Wings -> 1.1.2 Wing & 1.1.3 Empennage (HStab / VStab / Canard)
                    if model.wings is not None and model.wings.wing:
                        wings_bucket: List[Any] = []
                        hstab_bucket: List[Any] = []
                        vstab_bucket: List[Any] = []
                        canard_bucket: List[Any] = []
                        for w in model.wings.wing:
                            role = classify_wing_role(w)
                            if role == "wing":
                                wing_order.append((role, len(wings_bucket)))
                                wings_bucket.append(w)
                            elif role == "horizontal_stabilizer":
                                wing_order.append((role, len(hstab_bucket)))
                                hstab_bucket.append(w)
                            elif role == "vertical_stabilizer":
                                wing_order.append((role, len(vstab_bucket)))
                                vstab_bucket.append(w)
                            else:
                                wing_order.append((role, len(canard_bucket)))
                                canard_bucket.append(w)

                        if wings_bucket:
                            af.wing = Wing(architecture=wings_bucket)
                        if hstab_bucket or vstab_bucket or canard_bucket:
                            emp = Empennage()
                            if hstab_bucket:
                                emp.horizontal_stabilizer = HorizontalStabilizer(architecture=hstab_bucket)
                            if vstab_bucket:
                                emp.vertical_stabilizer = VerticalStabilizer(architecture=vstab_bucket)
                            if canard_bucket:
                                emp.canard = Canard(architecture=canard_bucket)
                            af.empennage = emp

                    # Engine Pylons & Ducts -> 1.1.4 Nacelles/Pylons
                    if (model.engine_pylons is not None) or (model.ducts is not None):
                        af.nacelles_pylons = NacellesPylons(
                            architecture={
                                "engine_pylons": list(model.engine_pylons.engine_pylon) if model.engine_pylons else [],
                                "ducts": list(model.ducts.duct) if model.ducts else [],
                                "duct_assemblies": list(model.ducts.duct_assembly) if model.ducts else [],
                            }
                        )

                    # Landing Gears -> 1.1.5 Landing Gear (SAWE Group 5)
                    if model.landing_gears is not None and model.landing_gears.landing_gear:
                        af.landing_gear = LandingGear(architecture=list(model.landing_gears.landing_gear))

                    # Engine Installations -> 1.2 Propulsion Integration (references 3.1 Engine by uID)
                    if model.engines is not None and model.engines.engine:
                        av.propulsion_integration = PropulsionIntegration(architecture=list(model.engines.engine))

                    # Fuel Tanks -> 3.3.1 Fuel Tanks (SAWE Group 8)
                    if model.fuel_tanks is not None and model.fuel_tanks.fuel_tank:
                        prop_wbs.fuel_system = FuelSystem(
                            fuel_tanks=FuelTanks(architecture=list(model.fuel_tanks.fuel_tank))
                        )
                        has_prop_wbs = True

                    # Systems & SystemArchitectures -> 1.3 Vehicle Subsystems
                    if model.systems is not None or model.system_architectures is not None:
                        av.vehicle_subsystems = VehicleSubsystems(
                            architecture={
                                "systems": model.systems,
                                "system_architectures": model.system_architectures,
                            }
                        )

                context.aircraft_models_meta.append(
                    {
                        "index": idx,
                        "u_id": model.u_id,
                        "name": model.name,
                        "description": model.description,
                        "reference": model.reference,
                        "configuration_definitions": model.configuration_definitions,
                        "generic_geometry_components": model.generic_geometry_components,
                        "global_": model.global_,
                        "analyses": model.analyses,
                        "performance_requirements": model.performance_requirements,
                        "wing_order": wing_order,
                        "extra_model": model if idx > 0 else None,
                    }
                )

        # Allocate rotorcraft model(s) without duplicating allocated branches in cpacs_context
        if v.rotorcraft is not None and v.rotorcraft.model:
            for idx, rmodel in enumerate(v.rotorcraft.model):
                if idx == 0:
                    if rmodel.rotors is not None or rmodel.rotor_blades is not None:
                        af.rotors = Rotors(
                            architecture={"rotors": rmodel.rotors, "rotor_blades": rmodel.rotor_blades}
                        )
                    if rmodel.drive_systems is not None:
                        prop_wbs.gearbox = Gearbox(architecture=rmodel.drive_systems)  # type: ignore[attr-defined]
                        has_prop_wbs = True
                    context.rotorcraft_models_meta.append(
                        {
                            "index": idx,
                            "u_id": rmodel.u_id,
                            "name": rmodel.name,
                            "description": rmodel.description,
                            "reference": rmodel.reference,
                            "fuselages": rmodel.fuselages,
                            "wings": rmodel.wings,
                            "engines": rmodel.engines,
                            "landing_gear": rmodel.landing_gear,
                            "systems": rmodel.systems,
                            "global_": rmodel.global_,
                            "analyses": rmodel.analyses,
                            "system_architectures": rmodel.system_architectures,
                            "extra_model": None,
                        }
                    )
                else:
                    context.rotorcraft_models_meta.append({"index": idx, "extra_model": rmodel})

        av.airframe = af
        av.shared_catalogs = catalogs  # type: ignore[attr-defined]
        aircraft.air_vehicle = av
        if has_prop_wbs:
            aircraft.propulsion = prop_wbs

    aircraft.cpacs_context = context  # type: ignore[attr-defined]
    aircraft.record_transaction(
        actor_or_tool="cpacs_allocator",
        action="allocate",
        target_path="AircraftSystem",
        summary=f"Allocated CPACS 3.5.1 document ({len(registry.definitions)} uIDs, {len(registry.references)} uIDRefs).",
        source_standard="CPACS 3.5.1",
    )
    return aircraft, registry


def assemble_adh_to_cpacs(aircraft: AircraftSystem) -> CPACSDocument:
    """Losslessly re-assemble an ADH AircraftSystem back into a Layer-1 CPACSDocument."""
    raw_context: Any = getattr(aircraft, "cpacs_context", None)
    if isinstance(raw_context, dict):
        context: Optional[CPACSContext] = CPACSContext.model_validate(raw_context)
    else:
        context = raw_context
    if context is None or context.header is None:
        raise ValueError("AircraftSystem is missing cpacs_context.header required for CPACS 3.5.1 export.")

    av = aircraft.air_vehicle
    af = av.airframe if av is not None else None
    raw_catalogs: Any = getattr(av, "shared_catalogs", None) if av is not None else None
    if isinstance(raw_catalogs, dict):
        catalogs: Optional[SharedCatalogs] = SharedCatalogs.model_validate(raw_catalogs)
    else:
        catalogs = raw_catalogs
    prop_wbs = aircraft.propulsion

    aircraft_models: List[AircraftModelType] = []
    for meta in context.aircraft_models_meta:
        if meta["index"] > 0 and meta.get("extra_model") is not None:
            aircraft_models.append(meta["extra_model"])
            continue

        # Reconstruct wings in exact original order
        rebuilt_wings: List[Any] = []
        if af is not None:
            buckets: Dict[WingRole, List[Any]] = {
                "wing": list(af.wing.architecture) if (af.wing and isinstance(af.wing.architecture, list)) else [],
                "horizontal_stabilizer": (
                    list(af.empennage.horizontal_stabilizer.architecture)
                    if (af.empennage and af.empennage.horizontal_stabilizer and isinstance(af.empennage.horizontal_stabilizer.architecture, list))
                    else []
                ),
                "vertical_stabilizer": (
                    list(af.empennage.vertical_stabilizer.architecture)
                    if (af.empennage and af.empennage.vertical_stabilizer and isinstance(af.empennage.vertical_stabilizer.architecture, list))
                    else []
                ),
                "canard": (
                    list(af.empennage.canard.architecture)
                    if (af.empennage and af.empennage.canard and isinstance(af.empennage.canard.architecture, list))
                    else []
                ),
            }
            wing_order: List[Tuple[WingRole, int]] = meta.get("wing_order") or []
            if wing_order:
                emitted_keys: set[Tuple[WingRole, int]] = set()
                for role, pos in wing_order:
                    if pos < len(buckets[role]):
                        rebuilt_wings.append(buckets[role][pos])
                        emitted_keys.add((role, pos))
                # Append any newly added wings/empennage surfaces not in original wing_order
                for role in ("wing", "horizontal_stabilizer", "vertical_stabilizer", "canard"):
                    for pos, w_obj in enumerate(buckets[role]):
                        if (role, pos) not in emitted_keys:
                            rebuilt_wings.append(w_obj)
            else:
                for role in ("wing", "horizontal_stabilizer", "vertical_stabilizer", "canard"):
                    rebuilt_wings.extend(buckets[role])

        fuselages = (
            FuselagesType(fuselage=af.fuselage.architecture)
            if (af and af.fuselage and af.fuselage.architecture)
            else None
        )
        wings = WingsType(wing=rebuilt_wings) if rebuilt_wings else None

        engine_pylons = None
        ducts = None
        if af and af.nacelles_pylons and isinstance(af.nacelles_pylons.architecture, dict):
            ep_list = af.nacelles_pylons.architecture.get("engine_pylons") or []
            d_list = af.nacelles_pylons.architecture.get("ducts") or []
            da_list = af.nacelles_pylons.architecture.get("duct_assemblies") or []
            if ep_list:
                engine_pylons = EnginePylonsType(enginePylon=ep_list)
            if d_list or da_list:
                ducts = DuctsType(duct=d_list, ductAssembly=da_list)

        landing_gears = (
            LandingGearsType(landingGear=af.landing_gear.architecture)
            if (af and af.landing_gear and af.landing_gear.architecture)
            else None
        )
        engine_positions = (
            EnginePositionsType(engine=av.propulsion_integration.architecture)
            if (av and av.propulsion_integration and av.propulsion_integration.architecture)
            else None
        )
        fuel_tanks = (
            FuelTanksType(fuelTank=prop_wbs.fuel_system.fuel_tanks.architecture)
            if (prop_wbs and prop_wbs.fuel_system and prop_wbs.fuel_system.fuel_tanks and prop_wbs.fuel_system.fuel_tanks.architecture)
            else None
        )

        systems = None
        system_architectures = None
        if av and av.vehicle_subsystems and isinstance(av.vehicle_subsystems.architecture, dict):
            systems = av.vehicle_subsystems.architecture.get("systems")
            system_architectures = av.vehicle_subsystems.architecture.get("system_architectures")

        aircraft_models.append(
            AircraftModelType.model_validate(
                {
                    "uID": meta["u_id"],
                    "name": meta["name"],
                    "description": meta.get("description"),
                    "reference": meta.get("reference"),
                    "configurationDefinitions": meta.get("configuration_definitions"),
                    "ducts": ducts,
                    "fuselages": fuselages,
                    "wings": wings,
                    "engines": engine_positions,
                    "enginePylons": engine_pylons,
                    "landingGears": landing_gears,
                    "fuelTanks": fuel_tanks,
                    "systems": systems,
                    "genericGeometryComponents": meta.get("generic_geometry_components"),
                    "global": meta.get("global_"),
                    "analyses": meta.get("analyses"),
                    "performanceRequirements": meta.get("performance_requirements"),
                    "systemArchitectures": system_architectures,
                }
            )
        )

    rotorcraft_models: List[RotorcraftModelType] = []
    for rmeta in context.rotorcraft_models_meta:
        if rmeta.get("extra_model") is not None:
            rotorcraft_models.append(rmeta["extra_model"])
            continue
        if rmeta.get("model") is not None:
            rotorcraft_models.append(rmeta["model"])
            continue
        rc_rotors = None
        rc_rotor_blades = None
        if af and af.rotors and isinstance(af.rotors.architecture, dict):
            rc_rotors = af.rotors.architecture.get("rotors")
            rc_rotor_blades = af.rotors.architecture.get("rotor_blades")
        gb_node = getattr(prop_wbs, "gearbox", None) if prop_wbs is not None else None
        rc_drive_systems = (
            gb_node.architecture
            if (gb_node is not None and getattr(gb_node, "architecture", None) is not None)
            else None
        )
        rotorcraft_models.append(
            RotorcraftModelType.model_validate(
                {
                    "uID": rmeta["u_id"],
                    "name": rmeta["name"],
                    "description": rmeta.get("description"),
                    "reference": rmeta.get("reference"),
                    "fuselages": rmeta.get("fuselages"),
                    "wings": rmeta.get("wings"),
                    "rotors": rc_rotors,
                    "rotorBlades": rc_rotor_blades,
                    "engines": rmeta.get("engines"),
                    "driveSystems": rc_drive_systems,
                    "landingGear": rmeta.get("landing_gear"),
                    "systems": rmeta.get("systems"),
                    "global": rmeta.get("global_"),
                    "analyses": rmeta.get("analyses"),
                    "systemArchitectures": rmeta.get("system_architectures"),
                }
            )
        )

    engines_catalog = None
    if prop_wbs and prop_wbs.engine and prop_wbs.engine.architecture is not None:
        engines_catalog = prop_wbs.engine.architecture
    elif catalogs is not None:
        engines_catalog = catalogs.engines

    vehicles = None
    if aircraft_models or rotorcraft_models or catalogs is not None or engines_catalog is not None:
        vehicles = VehiclesType.model_validate(
            {
                "aircraft": AircraftType(model=aircraft_models) if aircraft_models else None,
                "rotorcraft": RotorcraftType(model=rotorcraft_models) if rotorcraft_models else None,
                "engines": engines_catalog,
                "performanceCases": catalogs.performance_cases if catalogs else None,
                "flightPoints": catalogs.flight_points if catalogs else None,
                "profiles": catalogs.profiles if catalogs else None,
                "structuralElements": catalogs.structural_elements if catalogs else None,
                "deckElements": catalogs.deck_elements if catalogs else None,
                "systemElements": catalogs.system_elements if catalogs else None,
                "materials": catalogs.materials if catalogs else None,
                "energyCarriers": catalogs.energy_carriers if catalogs else None,
            }
        )

    return CPACSDocument(
        header=context.header,
        vehicles=vehicles,
        airports=context.airports,
        flights=context.flights,
        airlines=context.airlines,
        studies=context.studies,
        toolspecific=context.toolspecific,
    )
