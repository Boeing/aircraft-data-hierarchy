# Aircraft Data Hierarchy (ADH) Migration Guide

This guide documents breaking changes and upgrade paths introduced during the MIL-STD-881F / SAWE RP A-8 / CPACS 3.5.1 / DaveML 2.0.2 alignment (`WP-0`–`WP-7`).

## Unchanged Public Interfaces
- `aircraft_data_hierarchy.requirements` (`Requirement`, `Requirements`): Unchanged (only a 1-line Pydantic v2 `ValidationInfo.field_name` fix in `Requirements.validate_non_empty`).
- `aircraft_data_hierarchy.performance` (`DataExchange`, `ModelDescription`, `Discipline`): Unchanged.
- `from aircraft_data_hierarchy import Behavior, CommonBaseModel, DataExchange, Requirements, AircraftSystem`: Preserved via PEP 562 lazy exports.
- `CommonBaseModel` dict-tree CRUD methods (`create_node`, `get_node`, `update_node`, `delete_node`, `move_node`, `copy_node`, `merge_nodes`, `link_nodes`, `unlink_nodes`, `search_nodes`): Preserved (with deep-copy and alias-resolution fixes).

## Breaking Changes & Upgrade Actions

1. **Unified `CommonBaseModel` and `Metadata` (`behavior.py`)**
   - *Previous*: `behavior.py` defined its own empty `CommonBaseModel(BaseModel)` and stripped-down `Metadata`.
   - *Now*: `behavior.py` imports `CommonBaseModel` and `Metadata` from `common_base_model.py`.
   - *Action*: Pass `key` and `value` when instantiating `Metadata` for `Activity`/`Behavior`.

2. **Reconciled MIL-STD-881F Level-7 WBS Structure (`work_breakdown_structure.py`)**
   - *Previous*: Nested inner classes under `AircraftSystem` (not wired as typed instance fields; `AirVehicle` was `1.2`, `Propulsion` `1.2.3`, `Avionics` `1.2.5`, `LandingGear` `1.2.4.9`, `FuelSubsystem` `1.2.4.8`).
   - *Now*: `AircraftSystem` holds all 11 MIL-STD-881F L7 branches as typed `MSoSANode` fields (`AirVehicle` `1.0`, `Avionics` `2.0`, `Propulsion` `3.0`, ..., `Sustainment` `11.0`), with `LandingGear` under `Airframe` (`1.1.5`) and `FuelSystem` under `Propulsion` (`3.3`).
   - *Action*: Use `AircraftSystem.get_by_alias(...)` with `AliasRegistry` for backward-compatible legacy dot-paths (`AircraftSystem.AirVehicle.Propulsion`, `AircraftSystem.AirVehicle.VehicleSubsystems.LandingGear`, `AircraftSystem.AirVehicle.VehicleSubsystems.FuelSubsystem`, `AircraftSystem.AirVehicle.Airframe.Nacelle`).

3. **`systems_diagrams.py` Type Fix & Optional `[viz]` Extra**
   - *Previous*: `systems_diagrams.py` imported `systems.System` (incompatible with `.attributes`) and required `graphviz`, `tabulate`, `IPython` unconditionally.
   - *Now*: `systems_diagrams.py` accepts `systems_parameters.System` (exported as `VehicleSystem`) and lazy-imports visualization dependencies. Install with `pip install "aircraft_data_hierarchy[viz]"`.

4. **Strict DaveML 2.0.2 Layer-1 Models (`schemas.daveml`)**
   - *Previous*: `behavior.py` made all DTD `#REQUIRED` attributes optional and lacked XML import/export.
   - *Now*: Full DTD 2.0.2 compliance + offline MathML `c14n2` XML import/export live in `aircraft_data_hierarchy.schemas.daveml` and `aircraft_data_hierarchy.io.daveml_io`, while legacy `behavior.py` classes remain importable for backward compatibility.

5. **Single Source of Truth & Demo Data Realignment**
   - *Previous*: `demos/NacelleDemo/aircraft_system.json` used a root `{"AircraftSystem": ...}` wrapper with old Appendix A WBS codes; `demos/PropulsionDemo/` used `"OuterNest"` JSON wrappers and out-of-tree `behaviorLib/` / `performanceLib/propulsion/propulsion_cycle_performance.py`; CPACS engines and rotorcraft were duplicated in `shared_catalogs`/`cpacs_context`.
   - *Now*: All demo JSON files (`aircraft_system.json`, `step1_adh.json`, `step5_adh.json`, `step8_adh.json`, `step12_adh.json`) live directly at canonical MIL-STD-881F Level-7 WBS locations with zero wrappers; `demos/NacelleDemo/aircraft_data_hierarchy_aliases.txt` provides 524 unique 1-to-1 PascalCase aliases; redundant `behaviorLib/` and `propulsion_cycle_performance.py` files have been removed; CPACS engines live solely in `Propulsion.Engine` (`WBS 3.1`) and rotorcraft branches solely in `Airframe.Rotors` / `Propulsion.gearbox`.
