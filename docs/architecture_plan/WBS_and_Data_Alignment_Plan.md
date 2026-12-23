# Aircraft Data Hierarchy (ADH) Alignment & Population Implementation Plan

**Status:** Implemented, Hardened & Verified (WP-0–WP-7 + Critical Audit Remediation & Demo Realignment Complete)  
**Authoritative Target:** Aircraft Data Hierarchy (`aircraft_data_hierarchy`, Pydantic v2, Python >= 3.10 recommended / >= 3.8 compatible)  
**Supporting Machine-Readable Artifacts (Persistent in Repository):**
- [wbs_reconciliation_matrix.csv](wbs_reconciliation_matrix.csv) — 765-row reconciliation of existing ADH WBS (297 nodes) vs. MIL-STD-881F Level 7 workbook (498 rows) + SAWE RP A-8 crosswalk
- [cpacs_schema_inventory.json](cpacs_schema_inventory.json) — Exhaustive inventory of all 1,108 named CPACS 3.5.1 XSD declarations
- [cpacs_allocation_matrix.json](cpacs_allocation_matrix.json) — Semantic allocation of 642 CPACS engineering objects, metadata, and reference types to ADH Architecture
- [daveml_inventory_and_allocation.json](daveml_inventory_and_allocation.json) — Exhaustive inventory of all 65 DaveML 2.0.2 DTD declarations (64 elements, 37 attlists, 1 external entity) and ADH Behavior allocation
- [traceability_matrix.json](traceability_matrix.json) — Unified 1,173-declaration traceability registry (0 unresolved)

---

## 1. Executive Summary

This plan defines a rigorous, schema-driven architecture to align the **Aircraft Data Hierarchy (ADH)** Work Breakdown Structure (WBS) with **MIL-STD-881F (Level 7 workbook)** and **SAWE RP A-8:2015a**, and to comprehensively populate the **ADH Architecture** branch with **CPACS 3.5.1** and the **ADH Behavior** branch with **DaveML 2.0.2 (ANSI/AIAA-S-119-2011)**, while leaving the **Requirements** and **Performance** branches untouched.

### Normative vs. Derived Boundary (Principle 3.6)
| Classification | Examples in This Plan |
| :--- | :--- |
| **Normative Source Standards** | MIL-STD-881F Level 7 WBS codes & hierarchy; SAWE RP A-8:2015a weight groups; CPACS 3.5.1 `cpacs_schema.xsd` types, `uID`/`uIDRef` graph, `xs:all`/`xs:choice`, `versionKey`/`versionKeyRef`; DaveML 2.0.2 `DAVEfunc.dtd` elements, required attributes, `ID`/`IDREF`, MathML 2.0 content markup. |
| **Existing ADH Requirements** | Four MSoSA views (`Architecture`, `Requirements`, `Performance`, `Behavior`) repeated recursively per WBS node; IDE IntelliSense via dot-notation; Dictionary of Aliases; Pydantic v2 runtime validation; unmodified `Requirements` and `Performance` branches; backward compatibility with existing demos (`NacelleDemo`, `PropulsionDemo`, `SystemsDemo`). |
| **Derived Engineering Requirements** | Separation of WBS classification from CPACS/DaveML technical data schemas; single source of truth via shared `uID` catalogs; explicit SAWE RP A-8 crosswalk without distorting MIL-STD-881F; zero silent data loss on XML round-trips; offline MathML 2.0 DTD resolution; machine-verified 100% traceability. |
| **Proposed Implementation Decisions** | Layered Pydantic v2 architecture (Source-Schema Layer + ADH Domain/WBS Allocation Layer + XML/JSON/YAML Codec Layer); code-generated WBS classes from canonical YAML/JSON taxonomy; `lxml` XSD/DTD validation + deterministic XML serialization; `xsdata`-style or custom AST generator for the 1,099 CPACS complexTypes. |

---

## 2. Existing Architecture Assessment

Inspection of `src/aircraft_data_hierarchy/`, `tests/`, `demos/`, and `docs/Model-Based Systems Analysis and Engineering - Aircraft Data Hierarchy.pdf` (`NASA/CR-20250007045`) established the following verified baseline:

| Component | Current State | Key Findings & Technical Debt |
| :--- | :--- | :--- |
| `common_base_model.py` | `CommonBaseModel` + `Metadata` | Embeds 3 mutable dicts (`adh_data`, `adh_root`, `aliases`) on every leaf object; CRUD methods only operate on untyped `adh_root`, not Pydantic fields; `aliases` are written by `link_nodes` but never resolved by `get_node`; `copy_node` shallow-copies lists; `Metadata` uses deprecated Pydantic v1 `class Config`. |
| `work_breakdown_structure.py` | 3,879 lines, 297 nested classes, max depth 8 | Rooted at `1.0 AircraftSystem` (MIL-STD-881F App A). Nested classes are **inner class definitions, not typed Pydantic fields** on parent classes—so loaded JSON falls through `extra="allow"` as unvalidated `dict`s and breaks instance IntelliSense. None of the WBS nodes expose the 4 MSoSA views (`architecture`, `requirements`, `performance`, `behavior`). |
| `behavior.py` | 1,037 lines, 56 classes (46 DaveML + `Activity`/`Behavior`/`Metadata`) | Redefines an empty `class CommonBaseModel(BaseModel): pass` and a separate `Metadata` class, shadowing/severing it from `common_base_model.py`. Makes all DTD `#REQUIRED` attributes `Optional = None`. Missing deprecated-but-valid DTD elements (`fileCreationDate`, `functionCreationDate`, `signalID`). Broken Pydantic v2 `info.data` validators in `Uncertainty` and `FunctionDefn`. `Function.dependent_var_ref` wrongly typed as `List`. No XML importer/exporter. |
| `requirements.py` | 158 lines (`Requirement`, `Requirements`) | **Satisfactory / Do Not Modify** except minimal P0 fix if incompatible (`Requirements.validate_non_empty` accesses `field.name` instead of `info.field_name` in Pydantic v2—documented in Issue Registry, gated on approval). |
| `performance.py` | 117 lines (`DataExchange`, `ModelDescription`, `Discipline`) | **Satisfactory / Do Not Modify.** Cleanly models disciplinary tool metadata. |
| `work_breakdown_structure/airframe/` | `airframe.py`, `airframe_geometry.py`, `airframe_parameters.py` | Star-imports cause `airframe_geometry` (`Airfoil`, `LiftingSurface`, `Body`) to silently overwrite `airframe_parameters`. Broken Pydantic v2 validators in `Spline`, `ReferenceAxis`, `FlightConditions`, `ConfigurationLayout`, `FlapType` (`TRIPLE = 0 == NONE`). `airframe_parameters.py` has DATCOM-style fields with `ToDo` comments noting refactor needed. |
| `work_breakdown_structure/propulsion/` | `propulsion.py`, `propulsion_cycle.py`, `propulsion_geometry.py` | `EngineElement` dumps all subclass fields onto base class (duplicating `mn` 3×, `area` 2×) and rejects `fuel_type=None`; `propulsion_geometry.py` is a `hello_world` stub; `PropulsionDemo` imports out-of-tree `behaviorLib`/`performanceLib`. |
| `work_breakdown_structure/systems/` | `systems.py`, `systems_parameters.py`, `systems_diagrams.py` | Duplicate incompatible `System` classes; `systems_diagrams.py` imports `systems.System` but accesses `systems_parameters.System.attributes`. Viscosity unit mismatch (`centistokes` vs. `Pa·s`). |
| Persistence / I/O | None in `src/` | README & NASA CR claim JSON, YAML, XML support, but `src/` has no I/O utilities (`PropulsionDemo` hand-rolls `ADH_JSON_tools.py` with `"OuterNest"`). |
| Tests & CI | 9 test files; `.github/workflows/test-package.yml` | Only tests Python 3.9; no `ruff`/`mypy`; `test_work_breakdown_structure.py` is a `hello_world` stub; `test_performance.py` calls `unittest.main()` at module top level. |

---

## 3. Reference-Document Inventory & Missing Dependencies

All supplied local paths were verified directly on disk:

| Reference | Local Path | Status | Verified Contents |
| :--- | :--- | :--- | :--- |
| **MIL-STD-881F L7 Workbook** | `WBS/Aircraft WBS MIL-STD-881F Level 7.xlsx` | **Present & Verified** | 6 sheets: `Master WBS` (498 elements, Levels 1–7, 11 L1 branches), `WBS Schema Guide`, `EVMS Control Accounts`, `IMS Milestone Dictionary`, `SOW Task Cross-Reference`, `Cert & Regulatory Matrix`. |
| **SAWE RP A-8:2015a** | `SAWE RP A-8/SAWE_Weights_and_Balance_forms/` | **Present & Verified** | `SAWE_RP_A-8_2015a.pdf` + `SAWE_RP_A-8_2015a_Forms.xlsx` (38 sheets: Part I Group Weight Statement, Weight Empty, Useful Load, Part II Detailed Weight Statements for 19+ groups, Part III). |
| **CPACS 3.5.1 Schema** | `CPACS-3.5.1/schema/cpacs_schema.xsd` | **Present & Verified** | 2,539,885 bytes; self-contained single XSD (0 `xs:import`, 0 `xs:include`); 1 global element, 1,099 complexTypes, 8 simpleTypes. Companion `toolspecific_template.xsd` (7,902 bytes). |
| **CPACS 3.5.1 Examples** | `CPACS-3.5.1/examples/` | **Present & Verified** | 30+ authoritative XML fixtures (`simpleAircraft.xml`, `D150-BWB-2035.xml`, `D250-TF-2040.xml`, `D250-TFLH2-MHEP-2040.xml`, `cs23_base.xml`, `nacelles.xml`, `landingGears.xml`, `fuelTanks.xml`, `simpleSystems.xml`, etc.). |
| **DaveML 2.0.2 DTD** | `DaveML/DAVEfunc.dtd` | **Present & Verified** | 39,921 bytes; Version 2.0.2 (12 July 2011, ANSI/AIAA-S-119-2011); 64 `<!ELEMENT>`, 37 `<!ATTLIST>`, 1 external entity `%mathml2;`. |
| **DaveML Docs & Examples** | `DaveML/` | **Present & Verified** | `AIAA_S-119_Final_for_2PR2.pdf`, `Dave-ML Reference.pdf`, `The DaveML Translator.pdf`, `Vector and Matrix Variable Definitions in DAVE-ML.pdf`, `examples/F16_aero.dml`, `examples/HL20_aero.dml.zip`. |
| **NASA ADH Report** | `docs/Model-Based Systems Analysis and Engineering - Aircraft Data Hierarchy.pdf` | **Present & Verified** | `NASA/CR-20250007045` (44 pages, Aug 2025). |
| **W3C MathML 2.0 DTD** | Referenced by `DAVEfunc.dtd:1122-1124` (`http://www.w3.org/Math/DTD/mathml2/mathml2.dtd`) | **MISSING LOCALLY** | **Dependency Gap**: Not bundled in `DaveML/`. Offline `lxml.etree.DTD` validation will fail unless resolved via a bundled W3C MathML 2.0 DTD catalog or two-stage validation (DAVEfunc DTD with stub/local MathML2 + MathML2 RelaxNG/XSD check). See Issue **ISS-04**. |

---

## 4. WBS Reconciliation Findings

Full 765-row reconciliation is recorded in [wbs_reconciliation_matrix.csv](wbs_reconciliation_matrix.csv).

### Key Structural Discrepancies Identified
1. **Top-Level Hierarchy Divergence (Critical)**:
   - Existing ADH roots at `1.0 AircraftSystem` (16 Level-2 branches `1.1`–`1.16` per MIL-STD-881F Appendix A, where `1.2 AirVehicle` contains `1.2.2 Airframe`, `1.2.3 Propulsion`, `1.2.4 VehicleSubsystems`, `1.2.5 Avionics`).
   - Supplied Level-7 workbook defines **11 Level-1 branches**: `1.0 AIR VEHICLE` (57 nodes), `2.0 AVIONICS` (63), `3.0 PROPULSION` (47), `4.0 PRODUCTION SYSTEM` (39), `5.0 TRAINING` (34), `6.0 SUPPORT EQUIPMENT` (36), `7.0 FACILITIES` (30), `8.0 PROGRAM MANAGEMENT` (43), `9.0 SYSTEMS ENGINEERING` (43), `10.0 TEST & EVALUATION` (47), `11.0 SUSTAINMENT` (59), while placing `1.2 Propulsion Integration` and `1.4 Avionics Integration` under `1.0 AIR VEHICLE`.
2. **Product Breakdown vs. Manufacturing/Process Work Packages (Levels 6–7)**:
   - 36 workbook Level 6–7 nodes are manufacturing/test process activities (e.g., `1.1.1.1.1.1.1 Main Frame Machining`, `1.1.2.1.1.1.2 Autoclave Cure`, `3.1.1.1.1.1.1 Blade Root Machining`). These belong in WBS governance/EVMS/IMS metadata, **not** as CPACS physical geometry owners.
3. **Two High-Impact Product Reclassifications**:
   - **Landing Gear**: Existing ADH `1.2.4.9` (under Vehicle Subsystems) vs. Workbook `1.1.5` (under Airframe) & SAWE RP A-8 Group 5 (under Total Structure: Alighting Gear). **Decision**: Primary allocation under `Airframe.LandingGear` (`1.1.5`), with backward-compatible alias under `VehicleSubsystems`.
   - **Fuel System**: Existing ADH `1.2.4.8` (under Vehicle Subsystems) vs. Workbook `3.3` (under `3.0 PROPULSION`) & SAWE RP A-8 Group 8 (Propulsion Group). **Decision**: Primary allocation under `Propulsion.FuelSystem` (`3.3`), with explicit cross-reference from `Airframe.Wing`/`Fuselage` for integral tanks and alias under `VehicleSubsystems`.
4. **Finer-Grained SAWE RP A-8 Structural Sub-Elements**:
   - Existing ADH has 88 fine-grained Airframe/Control-Surface sub-nodes (`CenterSection`, `IntermediatePanel`, `OuterPanel`, `Skins`, `Spars`, `Ribs`, `Ailerons`, `Flaps`, `Slats`, `Canard`, `Stabilizer`, `Vertical`) derived from SAWE RP A-8 that are more granular than the workbook's L4–L5 product nodes. **Decision**: Retain all 88 under their reconciled MIL-STD-881F parents as product-structure sub-nodes (ensuring zero regression and clean CPACS geometry allocation).
5. **Reconciliation Action Summary (765 total rows)**:
   - `RETAIN_ROOT_AND_ALIGN`: 1 | `ALIGN_CODE_AND_PRESERVE_ALIAS`: 37 | `ALIGN_AND_CROSSWALK`: 3 | `RECLASSIFY_WITH_CROSSWALK`: 2 | `RETAIN_SAWE_SUBSTRUCTURE`: 88 | `RETAIN_LEGACY_MIL881F_APP_A`: 166 | `ADD_PRODUCT_WBS_NODE`: 122 | `ADD_PROCESS_WP_NODE`: 36 | `ADD_PROGRAMMATIC_WBS_NODE`: 310.

### SAWE RP A-8 Secondary Alignment & Crosswalk
Per Principle 3.2 and Section 4, MIL-STD-881F remains the primary WBS hierarchy, and SAWE RP A-8:2015a is integrated via:
1. **Explicit `sawe_group_code` metadata attribute** on every product WBS node (mapping to SAWE Part I Weight Empty Groups 1–20 and Useful Load Groups).
2. **Minimal, justified SAWE product extensions** under `1.1 Airframe`: `Rotors` (SAWE Group 2, required for CPACS `rotorcraft/model/rotors`), `AirInduction` (SAWE Group 7, paired with `1.1.4 Nacelles/Pylons`), and `FurnishingsAndEquipment` / `LoadAndHandling` (SAWE Groups 16 & 19, required for CPACS `deckElements`).
3. **Crosswalk table** (`sawe_crosswalk.yaml`) enabling automated SAWE Part I Group Weight Statement & Part II Detailed Weight Statement rollups directly from MIL-STD-881F WBS nodes and CPACS `massBreakdown` without distorting the MIL-STD-881F tree.

---

## 5. CPACS 3.5.1 Schema Analysis

Complete machine-readable inventory: [cpacs_schema_inventory.json](cpacs_schema_inventory.json) (1,108 named declarations).

### Verified XSD Structural Profile
| Construct | Count | Architectural Implication |
| :--- | ---: | :--- |
| Global `<xs:element>` | 1 (`cpacs`) | Single document root (`cpacsType`) with 7 children: `header` (1..1), `vehicles`, `airports`, `flights`, `airlines`, `studies`, `toolspecific` (all 0..1). |
| Named `<xs:complexType>` | 1,099 | 1,095 reachable from `/cpacs`; 4 unreachable (`complexBaseType`, `powerFlowBaseType` base types; `missionEndRunwayType`, `timeConstraintBaseType` schema orphans). 1,050 extend `complexBaseType`. |
| Named `<xs:simpleType>` | 8 | `ataChapterListType` (15 enums), `geometryRepresentationType` (3), `individualSystemCategoriesType` (1), `loftContinuityType` (2), `speciesTypeType` (4), `symmetryXyXzYzType` (5), `systemTypeType` (union), `uncertaintyFunctionType` (2). |
| `<xs:enumeration>` values | 265 | Across both named and inline restricted simpleTypes; map to `str, Enum` / `Literal`. |
| `<xs:choice>` / `<xs:all>` | 82 / 509 | `xs:choice` requires mutually-exclusive union/model_validator handling; `xs:all` allows arbitrary element order on import (exporter must emit deterministic canonical order). |
| `<xs:any>` | 1 | Inside `toolspecificType` (`processContents="lax"`): preserve raw XML elements verbatim. |
| Identity constraints (`xs:key` / `xs:keyref`) | 1 / 1 | `versionKey` / `versionKeyRef` on `header/versionInfos/*/@version`. |
| `uID` attributes / `uIDRef` elements | 243 / 346 | **Primary relational graph mechanism** across CPACS (`stringUIDBaseType` with `isLink="True"`). Must be validated for uniqueness and referential integrity by a dedicated `UIDRegistry`. |
| Vector/Array primitives | `doubleVectorBaseType`, `stringVectorBaseType`, `stringArrayBaseType` | Semicolon-delimited text with `mapType="vector"` / `"array"` attributes (e.g., `"0.0;0.5;1.0"`). Must support typed numeric arrays in Python while serializing to exact semicolon-delimited CPACS XML. |
| Units & Coordinates | SI by CPACS convention (`m`, `kg`, `s`, `rad`/`deg` per element doc); `transformationType` (`scaling`, `rotation`, `translation`, `refType`: `absGlobal` / `absLocal`), `symmetry` (`x-y-plane`, `x-z-plane`, `y-z-plane`). | Preserve `refType`, `symmetry`, and CPACS SI unit metadata explicitly on models. |

### Classification Breakdown (All 1,108 Declarations)
- **A. Instantiable engineering data objects**: 626
- **B. Reusable type definitions**: 103
- **C. Structural containers**: 331
- **D. Primitive value definitions**: 28
- **E. Metadata**: 5
- **F. References and relationships**: 10
- **G. Schema infrastructure**: 5

---

## 6. DaveML 2.0.2 Schema Analysis

Complete machine-readable inventory: [daveml_inventory_and_allocation.json](daveml_inventory_and_allocation.json) (64 elements, 37 attlists, 1 external entity `%mathml2;`).

### Verified DTD Structural Profile & Delta vs. Existing `behavior.py`
| Category | Count | Key Constructs & Special Handling |
| :--- | ---: | :--- |
| Behavioral root | 1 | `DAVEfunc` (`xmlns="http://daveml.org/2010/DAVEML"` `#FIXED`). |
| Model metadata | 16 | `fileHeader`, `author` (`address* \| contactInfo*` mutually exclusive), `creationDate` / deprecated `fileCreationDate` / `functionCreationDate`, `fileVersion`, `description`, `reference` (XLink attributes), `modificationRecord`, `extraDocRef`, `provenance`, `provenanceRef`, `documentRef`, `modificationRef`. |
| Inputs / Outputs / State / Params | 9 | `variableDef` (`name`, `varID` ID, `units` all `#REQUIRED`; `axisSystem`, `sign`, `alias`, `symbol`, `initialValue`, `minValue`, `maxValue`), `variableRef`, empty flag elements `isInput`, `isControl`, `isDisturbance` (mutually exclusive!), `isState`, `isStateDeriv`, `isOutput`, `isStdAIAA`. |
| Mathematical relationships | 2 | `calculation` wrapping `<math>` (MathML 2.0 content markup referencing `varID` via `<ci>`). **Must be preserved verbatim as canonical XML**—never parsed/rewritten lossily. External `%mathml2;` DTD is missing locally (see ISS-04). |
| Functions & Vars | 6 | `function` (`name` `#REQUIRED`; mutually exclusive simple `independentVarPts+ + dependentVarPts` vs. complex `independentVarRef+ + dependentVarRef (1..1) + functionDefn`). |
| Tables & Breakpoints | 12 | `breakpointDef` (`bpID` ID), `bpVals`, `breakpointRefs`, `bpRef`, `griddedTableDef` (`gtID` ID), `griddedTableRef`, `griddedTable`, `ungriddedTableDef` (`utID` ID), `ungriddedTableRef`, `ungriddedTable`, `dataTable` (last-dimension-fastest unraveled floats, may contain XML comments), `dataPoint` (`modID` IDREF). |
| Uncertainty | 7 | `uncertainty` (`effect` `#REQUIRED`, `normalPDF \| uniformPDF`), `normalPDF` (`numSigmas` `#REQUIRED`, `bounds`, `correlatesWith*`, `correlation*`), `uniformPDF` (`bounds+`), `bounds` (mixed content: `#PCDATA \| dataTable \| variableDef \| variableRef`), `confidenceBound` (deprecated). |
| Verification / Check Data | 12 | `checkData`, `staticShot` (`name` `#REQUIRED`), `checkInputs`, `internalValues`, `checkOutputs`, `signal` (`(signalName, signalUnits) \| (varID \| signalID)`, `signalValue`, `tol?`). |

**Exact Gap vs. Existing `behavior.py`**: 18 DTD elements lack dedicated model/field parity (`fileCreationDate`, `functionCreationDate`, `signalID` missing entirely; 15 others flattened without DTD-compliant serialization); all `#REQUIRED` attributes are erroneously `Optional = None`; `dependentVarRef` is erroneously a `List`; `author`, `variableDef`, `uncertainty`, and `functionDefn` mutual-exclusivity rules are missing or broken; and `behavior.py` inherits from a shadowed empty `CommonBaseModel`.

---

## 7. Proposed ADH Architecture Changes

1. **Unify `CommonBaseModel` & Separate Tree Container from Leaf Models**:
   - Keep `CommonBaseModel` in `common_base_model.py` as the single base class for all ADH models (deleting the duplicate in `behavior.py`), migrating all `class Config:` to Pydantic v2 `model_config = ConfigDict(...)`.
   - Move `adh_root` / dict-CRUD compatibility onto an explicit `ADHContainerMixin` / `AircraftHierarchy` (retaining backward-compatible methods on `CommonBaseModel` via lazy/optional properties so existing `TestCommonBaseModel` tests continue passing without allocating 3 empty dicts on every leaf `Point` or `VariableDef`).
   - Make `get_node`/`set_node` resolve **both** `self.aliases` and real Pydantic model attributes (`getattr` / `model_fields`).
2. **Code-Generated, Modular, Typed, Recursive `MSoSANode` WBS**:
   - Store the reconciled MIL-STD-881F L7 + SAWE RP A-8 taxonomy in `src/aircraft_data_hierarchy/work_breakdown_structure/wbs_taxonomy.yaml`.
   - Auto-generate **modular** WBS packages split by Level-1 branch (`wbs/air_vehicle.py`, `wbs/avionics.py`, `wbs/propulsion.py`, `wbs/programmatic.py`) with PEP 562 lazy imports to keep `import aircraft_data_hierarchy` < 0.5 s and preserve snappy IDE IntelliSense.
   - Every WBS node inherits from `MSoSANode(CommonBaseModel)` carrying:
     - `wbs_no: str`, `wbs_name: str`, `wbs_level: int`, `sawe_group: Optional[str]`, `evms_metadata: Optional[WBSEvmsMetadata]`
     - Four MSoSA views: `architecture` (domain/CPACS payload), `requirements` (existing `Requirements` / `List[Requirement]`), `performance` (existing `List[Discipline]`), `behavior` (`List[Behavior]` / `List[DAVEfunc]`).
     - Typed optional child fields for every child WBS element (preserving dot-notation IntelliSense AND runtime validation).
   - Retain `AircraftSystem` as the MIL-STD-881F Program/System root container holding all 11 workbook L1 branches (`1.0 AirVehicle`, `2.0 Avionics`, `3.0 Propulsion`, ... `11.0 Sustainment`). Within `1.0 AirVehicle`, `PropulsionIntegration (1.2)` and `AvionicsIntegration (1.4)` hold typed **references** (not duplicates) to `3.0 Propulsion` and `2.0 Avionics`, while backward-compatible aliases (`AircraftSystem.AirVehicle.Propulsion`, `AircraftSystem.AirVehicle.Avionics`, `AircraftSystem.AirVehicle.Airframe.Nacelle`) resolve transparently via `AliasRegistry`.
   - **Principle of Similar Treatment (NASA CR Sec. 10.5)**: Expose lightweight domain protocols (`LiftingSurfaceProtocol`, `AxialBodyProtocol`, `MassBearingComponentProtocol`) in Layer 3 over CPACS `wingType`, `fuselageType`, `ductType`, and `genericGeometricComponentType` so downstream MDAO/analysis tools treat natural component groupings uniformly without coupling to CPACS-specific class names.
3. **Shared Catalogs & Operational Context (Zero Duplication, Zero Data Loss)**:
   - Add `SharedCatalogs` at the `AirVehicle` level holding CPACS reusable libraries (`profiles`, `structural_elements`, `deck_elements`, `system_elements`, `materials`, `energy_carriers`, `engines`, `flight_points`) referenced by `uID` from WBS component nodes.
   - Add `CPACSContext` on the root ADH container for non-Air-Vehicle CPACS branches (`airports`, `flights`, `airlines`, `studies`, `toolspecific`) so full CPACS documents round-trip with zero silent data loss.
4. **Eliminate Wildcard Import Collisions**:
   - Replace `from ... import *` in all `__init__.py` files with explicit `__all__` exports and unambiguous names (reconciling `systems.System` vs `systems_parameters.System`, `airframe_geometry` vs `airframe_parameters`, and `behavior.Metadata` vs `common_base_model.Metadata`).
5. **Preserve `Requirements` and `Performance` Branches**:
   - Zero structural changes to `requirements.py` and `performance.py`. CPACS `global`/`performanceRequirements` and `analyses` link to them via read-only bridge/reference adapters.

---

## 8. Proposed Pydantic v2 Model Architecture

Use a **four-layer architecture** that separates XML schema fidelity from WBS classification:

| Layer | Package Path | Purpose | Generation Strategy |
| :--- | :--- | :--- | :--- |
| **Layer 1: Source-Schema Models** | `src/aircraft_data_hierarchy/schemas/cpacs/` & `.../schemas/daveml/` | 100% faithful Pydantic v2 representations of `cpacs_schema.xsd` (1,108 declarations) and `DAVEfunc.dtd` (65 declarations). Preserves XML element/attribute names via `Field(alias=...)`, `uID`/`uIDRef`, `xs:choice` validators, `mapType`, `symmetry`, MathML XML fragments, and source provenance. | CPACS: deterministic XSD-to-Pydantic code generator (validated via `WP-2A` spike comparing `xsdata` vs. targeted CPACS 3.5.1 generator) emitting modular domain files (`geometry.py`, `airframe.py`, `propulsion.py`, `systems.py`, `rotorcraft.py`, `catalogs.py`, `analyses.py`, `operations.py`, `primitives.py`) with PEP 562 lazy `__getattr__` exports. DaveML: curated Pydantic v2 models in `schemas/daveml/`. |
| **Layer 2: WBS Classification & MSoSA Shell** | `src/aircraft_data_hierarchy/work_breakdown_structure/` | Reconciled MIL-STD-881F L7 + SAWE RP A-8 hierarchy (`MSoSANode` subclasses) with typed child fields, EVMS/SOW/IMS/Cert metadata, SAWE group tags, and Dictionary of Aliases. | Generated from `wbs_taxonomy.yaml` (`scripts/generate_wbs_models.py`), split by L1 branch (`wbs/air_vehicle.py`, `wbs/avionics.py`, `wbs/propulsion.py`, `wbs/programmatic.py`). |
| **Layer 3: Allocation & Cross-Reference Bindings** | `src/aircraft_data_hierarchy/allocation/` | Semantic allocators mapping Layer-1 CPACS objects into Layer-2 WBS `architecture` views (ownership vs. `uID` reference) and Layer-1 DaveML `DAVEfunc` models into Layer-2 WBS `behavior` views, plus `UIDRegistry`, `CrossSchemaLink` (CPACS `uID` ↔ DaveML `varID`/model), and uniform domain protocols (`LiftingSurfaceProtocol`, `AxialBodyProtocol`, `MassBearingComponentProtocol`). | Hand-authored, semantically verified against `cpacs_allocation_matrix.json` and `daveml_inventory_and_allocation.json`. |
| **Layer 4: Import/Export Codecs** | `src/aircraft_data_hierarchy/io/` | `cpacs_io.py` (XSD validation + XML↔Layer-1↔ADH), `daveml_io.py` (DTD/MathML validation + XML↔Layer-1↔ADH), `adh_io.py` (JSON/YAML/XML persistence). | Hand-authored using `lxml.etree` + Pydantic v2 `model_validate`/`model_dump`. |

### Key Pydantic v2 Standards Enforced Across All Layers
- `model_config = ConfigDict(populate_by_name=True, validate_assignment=True, protected_namespaces=())` (no Pydantic v1 `class Config`, no `min_items`/`max_items`).
- **Ergonomic CPACS Scalar Types (`CPACSDouble`, `CPACSString`)**: Accept/emit plain `float`/`str` when no CPACS XML attributes (`uID`, `uncertainty`, `externalDataDirectory`, etc.) are present, and transparently preserve the full `DoubleBaseType`/`StringBaseType` wrapper when attributes exist—preserving both lossless XML round-trip and clean Python/Cameo/OpenMDAO JSON ergonomics.
- **Dual-Mode Numeric Vector Types (`CPACSVector`, `DaveMLNumericSeries`)**: Use `BeforeValidator` + `PlainSerializer` to accept semicolon/comma/whitespace XML strings *or* Python `list[float]`/`np.ndarray`, validate finiteness & shape, and serialize back to exact source XML format.
- **Scoped Schema Projections (OpenAPI v3 & MCP / PydanticAI Readiness, NASA CR Sec. 15.2 & 15.4)**: Every domain branch (`Fuselage`, `Wing`, `Propulsion`, `DAVEfunc`, `MassProperties`) must be an independently schema-exportable Pydantic model whose `model_json_schema()` succeeds cleanly with 0 `$defs` collisions, enabling branch-scoped OpenAPI endpoints and token-efficient MCP/PydanticAI tool schemas without exposing all 1,099 CPACS types at once.
- **Discriminated Unions**: Use `Field(discriminator="type")` for `EngineElement` in `propulsion_cycle.py` and for CPACS `xs:choice` / DaveML `function` & `uncertainty` variants.
- **`@model_validator(mode="after")`**: Required for all cross-field and mutual-exclusivity rules.

---

## 9. CPACS Allocation Strategy

Complete 642-row domain allocation is in [cpacs_allocation_matrix.json](cpacs_allocation_matrix.json). Summary of ownership vs. reference rules:

| CPACS XPath Branch | ADH Allocation Target | Ownership Semantics |
| :--- | :--- | :--- |
| `/cpacs/header` | `AircraftSystem.metadata` (`CPACSHeader`) | Metadata |
| `/cpacs/vehicles/aircraft/model/fuselages` | `AirVehicle.Airframe.Fuselage` (`WBS 1.1.1`) | Owned; references `profiles`, `structuralElements`, `deckElements`, `materials` by `uID` |
| `/cpacs/vehicles/aircraft/model/wings` | `AirVehicle.Airframe.Wing` (`1.1.2`), `Empennage` (`1.1.3`), `FlightControlSurfaces` (`1.1.6`) | Owned; semantic routing rule classifies `wing` into Wing vs. Horizontal/Vertical Tail vs. Canard (via CPACS `componentSegment`/position/name/symmetry metadata, defaulting to `Wing` with explicit provenance when unspecified) |
| `/cpacs/vehicles/aircraft/model/enginePylons` & `ducts` | `AirVehicle.Airframe.NacellesPylons` (`1.1.4`) | Owned; `ducts` associated with `PropulsionIntegration` (`1.2`) |
| `/cpacs/vehicles/aircraft/model/engines` | `AirVehicle.PropulsionIntegration` (`1.2`) | Installation owned; references authoritative engine in `Propulsion.Engine` (`3.1`) via `engineUID` |
| `/cpacs/vehicles/engines` | `Propulsion.Engine` (`3.1`) | Authoritative engine definition (Single Source of Truth; `SharedCatalogs.engines` is `None` when allocated to WBS `3.1` to guarantee zero duplicate data) |
| `/cpacs/vehicles/aircraft/model/landingGears` | `AirVehicle.Airframe.LandingGear` (`1.1.5`) | Owned (SAWE Group 5); alias under `VehicleSubsystems` |
| `/cpacs/vehicles/aircraft/model/fuelTanks` | `Propulsion.FuelSystem.FuelTanks` (`3.3.1`) | Owned (SAWE Group 8); referenced from `Wing`/`Fuselage` via `uID` |
| `/cpacs/vehicles/aircraft/model/systems` & `systemArchitectures` | `AirVehicle.VehicleSubsystems` (`1.3`) + `Avionics` (`2.5` Flight Control Laws, `2.6` Cockpit Controls) | Owned by functional subsystem (ATA/systemType classification) |
| `/cpacs/vehicles/rotorcraft/model/rotors` & `rotorBlades` | `AirVehicle.Airframe.Rotors` (`1.1` / SAWE Group 2) | Owned |
| `/cpacs/vehicles/rotorcraft/model/driveSystems` | `Propulsion.Gearbox` (`3.1.5`) | Owned |
| `/cpacs/vehicles/profiles`, `structuralElements`, `deckElements`, `systemElements`, `materials`, `energyCarriers`, `flightPoints` | `AirVehicle.SharedCatalogs.*` | Authoritative shared libraries (never duplicated into WBS leaves; referenced by `uID`) |
| `/cpacs/vehicles/aircraft/model/analyses/massBreakdown` & `weightAndBalance` | `AirVehicle.MassProperties` (SAWE RP A-8 Crosswalk) | Owned mass-properties view linked to WBS nodes |
| `/cpacs/vehicles/aircraft/model/global`, `performanceRequirements`, other `analyses/*` | Cross-branch read-only bridges (`Requirements_Ref`, `Performance_Ref`, `Behavior_Ref`) | Preserved without altering `Requirements`/`Performance` branches |
| `/cpacs/airports`, `flights`, `airlines`, `studies`, `toolspecific` | `CPACSContext` (root operational/study/extension container) | Preserved outside Air Vehicle WBS for lossless CPACS round-trip |

---

## 10. DaveML Allocation Strategy

Complete 65-declaration inventory and allocation is in [daveml_inventory_and_allocation.json](daveml_inventory_and_allocation.json).

- **Hierarchical Behavior Attachment**: Every `MSoSANode` carries a `behavior` view supporting:
  1. `activities: List[Behavior]` (existing sequence/activity workflow models preserved unchanged), and
  2. `dynamic_models: List[DaveMLModelBinding]` where each binding wraps a validated `DAVEfunc` model with:
     - `domain`: `Literal["aerodynamics", "propulsion", "landing_gear", "mass_inertia", "flight_control", "subsystems", "generic"]`
     - `target_wbs_path: str` (e.g., `AircraftSystem.AirVehicle` for full-aircraft aero like `F16_aero.dml`, `AircraftSystem.Propulsion.Engine` for pyCycle/Aviary engine decks, `AircraftSystem.AirVehicle.Airframe.LandingGear` for gear models)
     - `target_component_uids: List[str]` (explicit links to CPACS `uID`s—never duplicating Architecture geometry!)
     - `davefunc: DAVEfunc` (full ANSI/AIAA-S-119-2011 model)
- **Internal Structure Preserved**: `fileHeader`, `variableDef+`, `breakpointDef*`, `griddedTableDef*`, `ungriddedTableDef*`, `function*`, `checkData?`, plus `ID`/`IDREF` graph validation (`varID`, `bpID`, `gtID`, `utID`, `refID`, `modID`, `provID`), mixed-content `<bounds>` preservation, and verbatim MathML 2.0 XML preservation in `calculation.math` using `lxml.etree.tostring(..., method="c14n2")` (XML Exclusive Canonicalization) so MathML expressions are provably AST-invariant across round-trips.

---

## 11. Import/Export Subsystem Architecture

```
CPACS 3.5.1 XML  ──► lxml XSD Validate ──► Layer-1 CPACSDocument ──► UIDRegistry & Semantic Allocator ──► ADH AircraftSystem
ADH AircraftSystem ──► Reverse Assembler ──► Layer-1 CPACSDocument ──► Canonical XML Serializer ──► lxml XSD Validate ──► CPACS 3.5.1 XML

DaveML 2.0.2 XML ──► lxml DTD+MathML Validate ──► Layer-1 DAVEfunc ──► ID/IDREF Check & Binding ──► ADH Behavior Branch
ADH Behavior Branch ──► Extract DAVEfunc ──► Canonical XML (+MathML) Serializer ──► lxml DTD Validate ──► DaveML 2.0.2 XML
```

### Explicit Error-Handling Policy (No Silent Data Loss)
| Condition | Importer Behavior | Exporter Behavior |
| :--- | :--- | :--- |
| **XSD / DTD schema violation** | Raise `SchemaValidationError` with line/column/XPath diagnostics (strict default; optional `collect_errors=True` audit mode). | Validate output XML against XSD/DTD before returning; raise `ExportValidationError` on failure. |
| **Missing required data** | Fail validation with missing field/XPath list. | Fail export if required CPACS (`header/name`, `header/version`) or DaveML (`fileHeader`, `variableDef+`) fields are absent. |
| **Unresolved `uIDRef` / `IDREF`** | Raise `ReferenceIntegrityError` (or record in `ValidationReport` if `allow_partial=True`). | Raise `ReferenceIntegrityError` if exported subset references missing `uID`/`varID`. |
| **Duplicate `uID` / `ID`** | Raise `DuplicateIdentifierError` immediately. | Raise `DuplicateIdentifierError` before serialization. |
| **Unsupported extensions (`toolspecific`, unknown attrs)** | Preserve `toolspecific` raw XML in `CPACSContext.toolspecific`; reject unknown elements outside `xs:any` in strict mode. | Re-emit `toolspecific` raw XML verbatim. |
| **Incomplete ADH dataset** | N/A | Export only populated optional CPACS/DaveML branches while enforcing mandatory headers/containers; never fabricate engineering numbers. |

### Round-Trip Fidelity & Non-Reversible Transformations
- **Target**: **Semantic equivalence** (identical validated Pydantic object graph, identical numeric arrays within `1e-12` relative tolerance, identical `uID`/`IDREF` topology, identical MathML content AST, and XSD/DTD-valid output XML)—*not* byte-for-byte whitespace/attribute-order identity.
- **Documented Non-Reversible Formatting Transformations**:
  1. XML whitespace/indentation and attribute ordering normalized to canonical form.
  2. XML comments inside `<dataTable>` or `<bpVals>` (allowed by DaveML DTD) are stripped if parsed to float arrays—mitigated by optionally storing `raw_comments` metadata on `DataTable`.
  3. CPACS `xs:all` child elements are emitted in canonical schema order rather than original file order.
  4. Deprecated DaveML elements (`fileCreationDate`, `functionCreationDate`, `signalID`) are accepted on import, flagged with provenance `deprecated_tag`, and can be exported either in canonical 2.0.2 form or legacy-preserving mode.

---

## 12. Cross-Schema Interoperability Strategy

CPACS (Architecture) and DaveML (Behavior) remain independently authoritative. Associations are modeled via a dedicated **`CrossSchemaLink`** model in `src/aircraft_data_hierarchy/allocation/cross_links.py`:
- `link_id: str`
- `source_standard: Literal["CPACS", "DaveML", "ADH"]`
- `cpacs_uid: str` (e.g., wing `uID`, control surface `uID`, engine `uID`, aircraft model `uID`)
- `daveml_model_id: str` and optional `daveml_var_id: Optional[str]` (e.g., `CL`, `alpha`, `thrust_net`)
- `wbs_path: str` (reconciled ADH WBS anchor)
- `relationship_type: Literal["describes_aerodynamics", "describes_propulsion", "describes_control_effect", "describes_inertia", "references_geometry_param"]`
- `unit_mapping: Optional[UnitMapping]` (explicit unit declaration—no implicit silent unit conversions!)
- `provenance: ProvenanceRecord`

No name-matching heuristics are permitted to assert identity; every cross-schema link must be explicitly declared and validated against both registries.

---

## 13. Traceability & Provenance Strategy

1. **Machine-Readable Traceability Registry**: [traceability_matrix.json](traceability_matrix.json) tracks all **1,173** source declarations (1,108 CPACS + 65 DaveML) with: `source_standard`, `source_version`, `source_file`, `source_identifier`, `source_type`, `adh_disposition`, `adh_allocation`, `pydantic_representation`, `import_support`, `export_support`, `validation_coverage`, `test_coverage`, and `engineering_rationale`.
2. **Automated Completeness Gate**: A pytest test (`tests/test_traceability_completeness.py`) parses `cpacs_schema.xsd` and `DAVEfunc.dtd` at test time, diffs against `traceability_matrix.json`, and **fails CI** if any declaration is missing, has disposition `"Unresolved"`, or points to a non-existent Python class.
3. **Runtime Provenance & Digital Thread Transaction Log (NASA CR Sec. 11.6)**: Every imported CPACS/DaveML object carries a lightweight `SourceProvenance(standard, version, source_file, source_xpath_or_id, uid_or_varid)` record, and `AircraftSystem` exposes an optional, zero-overhead `transaction_log: List[ChangeLogEntry]` hook automatically populated by `WP-4`/`WP-5` import/export and bidirectional MagicDraw/Cameo ↔ OpenMDAO sync operations.

---

## 14. Migration & Backward-Compatibility Strategy

| Existing Interface / Workflow | Compatibility Policy | Notes |
| :--- | :--- | :--- |
| `from aircraft_data_hierarchy import Behavior, CommonBaseModel, DataExchange, Requirements` | **Preserved** | Explicit exports in `__init__.py` replace `import *`. |
| `AircraftSystem.AirVehicle.Airframe.Nacelle` (NacelleDemo) | **Preserved via Alias + Typed Fields** | Existing dot-paths and `aircraft_data_hierarchy_aliases.txt` continue working; loaded JSON now validates into typed `MSoSANode` models instead of raw dicts. |
| `Propulsion`, `PropulsionCycle`, `Inlet`..`Shaft` (PropulsionDemo) | **Preserved + Upgraded** | Discriminated union on `EngineElement` preserves constructor signatures while fixing JSON round-trip and `fuel_type=None`. |
| `CommonBaseModel` dict CRUD (`create_node`, `get_node`, etc.) | **Preserved** | `TestCommonBaseModel` passes unchanged; methods additionally support traversing typed Pydantic attributes and resolving `aliases`. |
| `Requirements` & `Performance` | **Unchanged** | Zero API changes. |
| **Unavoidable Breaking Changes (Documented)** | 1. Duplicate `behavior.CommonBaseModel` and `behavior.Metadata` removed in favor of `common_base_model`.<br>2. `systems_diagrams.py` fixed to accept `systems_parameters.System`.<br>3. `behavior.py` DaveML models enforce DTD `#REQUIRED` fields (strict mode) and singular `Function.dependent_var_ref` (deprecated shim accepts 1-element list with warning).<br>4. WBS numeric codes aligned to MIL-STD-881F L7 workbook (`legacy_wbs_no` retained on nodes for lookup). | Documented in `CHANGELOG.md` and `MIGRATION.md`. |

---

## 15–17. Detailed Implementation Phases, Work Packages, File Tasks & Sequencing

```
WP-0 (Foundation & P0 Fixes)
  ├──► WP-1 (WBS Taxonomy & SAWE Crosswalk)
  │       ├──► WP-2 (CPACS 3.5.1 Schema Generator & Layer-1 Models)
  │       │       └──► WP-3 (CPACS Allocation to ADH Architecture)
  │       │               └──► WP-4 (CPACS Import/Export & Round-Trip)
  │       └──► WP-5 (DaveML 2.0.2 Models, Behavior Allocation & Import/Export)
  │                       │
  └───────────────────────┴──► WP-6 (Cross-Schema Links, Traceability Gate & Full V&V Suite)
                                 └──► WP-7 (Demo Migration, Docs & Final Coverage Report)
```

### Work Package Definitions

| WP | Objective & Scope | Prerequisites | Source Files Affected | Deliverables & Acceptance Criteria |
| :--- | :--- | :--- | :--- | :--- |
| **WP-0: Foundation, P0 Fixes & CI Hygiene** | Bootstrap reproducible local dev/test environment (`uv venv` + `pytest`, `ruff`, `mypy`); eliminate `import *` collisions; unify `CommonBaseModel`/`Metadata`; fix Pydantic v2 validators (`Spline`, `ReferenceAxis`, `FlightConditions`, `ConfigurationLayout`, `FlapType`, `EngineElement`, `systems_diagrams.py`, `requirements.py:101`); move `graphviz`/`tabulate`/`IPython` to `[viz]`; add `lxml`, `pyyaml` deps; update CI to Python 3.10–3.13 + `ruff` + `mypy`. | Plan approved | `pyproject.toml`, `.github/workflows/test-package.yml`, `src/aircraft_data_hierarchy/__init__.py`, `common_base_model.py`, `requirements.py`, `work_breakdown_structure/airframe/*`, `propulsion/propulsion_cycle.py`, `systems/*`, `tests/test_performance.py` | Local & CI `pytest` pass on Python 3.10–3.13; 0 Pydantic deprecation warnings; 0 duplicate class collisions; `ruff` & `mypy` clean. |
| **WP-1: Reconciled WBS & SAWE RP A-8 Alignment** | Author canonical `wbs_taxonomy.yaml` (all 498 MIL-STD-881F L7 nodes + 88 retained SAWE substructures + legacy aliases) & `sawe_crosswalk.yaml`; implement `MSoSANode` base + `scripts/generate_wbs_models.py`; regenerate modular WBS packages (`wbs/air_vehicle.py`, `wbs/avionics.py`, `wbs/propulsion.py`, `wbs/programmatic.py`) with typed child fields, `PropulsionIntegration`/`AvionicsIntegration` references, and `AliasRegistry`. | WP-0 | `src/aircraft_data_hierarchy/work_breakdown_structure/wbs_taxonomy.yaml`, `sawe_crosswalk.yaml`, `msosa_node.py`, `wbs/*.py`, `work_breakdown_structure.py`, `aliases.py`, `scripts/generate_wbs_models.py`, `tests/test_wbs_reconciliation.py` | 100% of workbook L1–L7 codes present; SAWE Group 1–20 rollup test passes; `import aircraft_data_hierarchy` < 0.5 s; instance dot-notation & `Nacelle_Demo` JSON validate cleanly into typed models. |
| **WP-2: CPACS 3.5.1 Schema Generator & Layer-1 Models (incl. WP-2A Spike Gate)** | **WP-2A Spike Gate (1 day)**: Benchmark `xsdata` vs. a targeted CPACS 3.5.1 generator on `simpleAircraft.xml` (verifying `CPACSDouble`/`CPACSString` scalar ergonomics, `xs:choice`, `xs:all`, semicolon vectors, and `model_rebuild()`). **WP-2B**: Emit modular Pydantic v2 models for all 1,108 declarations with PEP 562 lazy `__getattr__` exports. | WP-0 | `scripts/generate_cpacs_models.py`, `src/aircraft_data_hierarchy/schemas/cpacs/*.py`, `tests/test_cpacs_models.py` | Spike gate signed off; all 1,108 XSD declarations have verified Pydantic representation; branch-scoped `model_json_schema()` succeeds with 0 `$defs` collisions; `import aircraft_data_hierarchy` remains < 0.5 s; all `xs:choice`, enums, `uID`/`uIDRef`, and semicolon vectors validate. |
| **WP-3: CPACS Allocation to ADH Architecture** | Implement `UIDRegistry`, `SharedCatalogs`, `CPACSContext`, uniform domain protocols (`LiftingSurfaceProtocol`, `AxialBodyProtocol`, `MassBearingComponentProtocol`), and semantic allocator mapping Layer-1 CPACS objects into Layer-2 WBS `architecture` views per `cpacs_allocation_matrix.json`, preserving ownership vs. reference semantics. | WP-1, WP-2 | `src/aircraft_data_hierarchy/allocation/uid_registry.py`, `cpacs_allocator.py`, `shared_catalogs.py`, `cpacs_context.py`, `protocols.py`, `tests/test_cpacs_allocation.py` | 100% of allocated CPACS objects map to valid WBS/Catalog/Context paths; 0 duplicated catalog definitions; 0 dangling `uIDRef`s across all 30+ CPACS example files; domain protocols verified across `Wing`, `Fuselage`, and `Nacelle`/`Duct`; per-branch JSON Schema exports cleanly. |
| **WP-4: CPACS 3.5.1 Import/Export & Round-Trip** | Implement `io/cpacs_io.py` (`import_cpacs_xml`, `export_cpacs_xml`) with `lxml.etree.XMLSchema` validation against `cpacs_schema.xsd`, deterministic XML serialization, `toolspecific` preservation, `transaction_log` recording, and strict error reporting. | WP-3 | `src/aircraft_data_hierarchy/io/cpacs_io.py`, `io/adh_io.py`, `io/errors.py`, `tests/test_cpacs_roundtrip.py` | Round-trip tests pass on authoritative CPACS examples (`simpleAircraft.xml`, `basicWing.xml`, `nacelles.xml`, `landingGears.xml`, `fuelTanks.xml`, `simpleSystems.xml`, `D150-BWB-2035.xml`, `D250-TF-2040.xml`, `cs23_base.xml`); exported XML passes `cpacs_schema.xsd` validation with 0 errors. |
| **WP-5: DaveML 2.0.2 Models, Behavior Allocation & Import/Export** | Upgrade `behavior.py` / `schemas/daveml/` to 100% DTD 2.0.2 compliance (all 64 elements, required attrs, `ID`/`IDREF` validation, mixed-content `<bounds>`, `c14n2` MathML 2.0 XML preservation, offline MathML2 DTD resolution); implement `DaveMLModelBinding` & `io/daveml_io.py`; promote/bridge `PropulsionDemo`'s `MultiPointCycle`/`OffDesignPoint`/`PropulsionCycleBehavior`/`PropulsionCyclePerformance` into `src/` (replacing out-of-tree `behaviorLib`/`performanceLib` imports). | WP-1 | `src/aircraft_data_hierarchy/schemas/daveml/*.py`, `behavior.py`, `work_breakdown_structure/propulsion/propulsion_cycle.py`, `allocation/daveml_allocator.py`, `io/daveml_io.py`, `tests/test_daveml_roundtrip.py` | Authoritative `F16_aero.dml` and `HL20_aero.dml` import, validate, bind to ADH Behavior, and round-trip export with identical checkData, tables, and unaltered `c14n2` MathML expressions; `PropulsionDemo` models resolve cleanly from `src/`. |
| **WP-6: Cross-Schema Links, Traceability & Full V&V Suite** | Implement `CrossSchemaLink`, automated traceability gate test against `traceability_matrix.json`, and all 15 required test categories (A–O in Section 13), including invalid-input, incomplete-dataset, and determinism tests. | WP-4, WP-5 | `src/aircraft_data_hierarchy/allocation/cross_links.py`, `tests/test_traceability_completeness.py`, `tests/test_cross_schema.py`, `tests/test_error_handling.py`, `tests/test_determinism.py` | All 15 test categories pass; 1,173/1,173 traceability coverage with 0 unresolved declarations; coverage report >= 90% on new modules. |
| **WP-7: Demo Alignment, Docs & Final Verification Report** | Update `NacelleDemo`, `PropulsionDemo`, `SystemsDemo` to use first-class `adh_io`/`cpacs_io`/`daveml_io`; update Sphinx docs, `README.md`, `MIGRATION.md`, and generate final verification & coverage report. | WP-6 | `demos/**`, `docs/source/**`, `README.md`, `docs/architecture_plan/VERIFICATION_REPORT.md` | All demos execute cleanly; Sphinx docs build with 0 warnings; all 18 Definition of Done criteria verified. |

---

## 18. Technical Risks & Mitigations

| Risk | Likelihood | Impact | Mitigation |
| :--- | :---: | :---: | :--- |
| **R1: W3C MathML 2.0 DTD absent locally** | Confirmed | High | Bundle offline W3C MathML 2.0 DTD entity catalog (under `schemas/daveml/dtd/`) or use two-stage validation (`DAVEfunc` DTD + MathML2 schema) with zero network dependency. |
| **R2: Large CPACS XML files (10–12 MB, e.g. `D250-TFLH2-MHEP-2040.xml`) memory/speed** | High | Medium | Use `lxml` streaming/iterparse where needed, keep Layer-1 models lightweight (no `adh_root`/`aliases` dicts per node), store numeric vectors as compact arrays, benchmark import/export in WP-4 (< 3 s target for 12 MB XML). |
| **R3: CPACS `wings` ambiguity (Wing vs. Tail vs. Canard)** | High | Medium | CPACS stores wings, horizontal tails, vertical tails, and canards all under `/wings/wing`. Resolve via explicit deterministic classifier inspecting CPACS `symmetry`, `transformation/rotation`, `uID`/`name`, and `parentUID`, while preserving original `/wings/wing` source path for lossless re-export. |
| **R4: Pydantic v2 import time for 1,099 CPACS classes** | Medium | Medium | Split generated CPACS models across domain submodules with lazy imports in `__init__.py` so importing `AircraftSystem` or `DAVEfunc` does not eagerly compile unused CPACS schemas. |
| **R5: Backward compatibility with existing ADH tests/demos** | Medium | High | Maintain `AircraftSystem` alias registry and run full legacy regression suite in CI on every PR from WP-0 onward. |

---

## 19. Automated Test Strategy & Measurable Acceptance Criteria

| Category | Test Suite | Measurable Acceptance Criterion |
| :--- | :--- | :--- |
| **A. WBS Reconciliation** | `test_wbs_reconciliation.py` | 100% of 498 workbook rows & 297 legacy ADH nodes verified present/crosswalked; SAWE Groups 1–20 rollups match expected sums. |
| **B. Schema Inventory Completeness** | `test_traceability_completeness.py` | Live parse of `cpacs_schema.xsd` (1,108) and `DAVEfunc.dtd` (65) matches `traceability_matrix.json` with 0 missing and 0 `Unresolved` entries. |
| **C. CPACS Allocation Completeness** | `test_cpacs_allocation.py` | 100% of Category A/E/F CPACS types map to valid ADH WBS/Catalog/Context targets; 0 duplicate catalog ownership. |
| **D. DaveML Allocation Completeness** | `test_daveml_allocation.py` | All 64 DTD elements + `%mathml2;` have verified model & Behavior branch mappings. |
| **E. Pydantic Validation** | `test_cpacs_models.py`, `test_daveml_models.py` | All field types, enums (265 CPACS + DaveML), bounds, `xs:choice`, and `#REQUIRED` constraints verified with positive & negative cases. |
| **F. Reference Integrity** | `test_reference_integrity.py` | Duplicate `uID`/`ID` raises `DuplicateIdentifierError`; dangling `uIDRef`/`IDREF` raises `ReferenceIntegrityError`. |
| **G. XML Schema Validation** | `test_xml_validation.py` | `lxml.etree.XMLSchema(cpacs_schema.xsd)` and `DTD(DAVEfunc.dtd)` accept all exported fixtures and reject mutated invalid XML. |
| **H. CPACS Round-Trip** | `test_cpacs_roundtrip.py`, `test_cpacs_large_benchmarks.py` | All **18/18** strictly CPACS 3.5.1 XSD-valid `CPACS-3.5.1/examples/*.xml` fixtures round-trip with direct **original-XML vs. exported-XML** structural, attribute, and numeric (`rtol=1e-12`) lossless equivalence & XSD-valid output; legacy CPACS 3.2/3.3/3.4 files (`cs23_base.xml`, `D150-BWB-2035.xml`, `D250-TF-2040.xml`) are verified to be cleanly rejected under strict 3.5.1 XSD mode. |
| **I. DaveML Round-Trip** | `test_daveml_roundtrip.py` | `F16_aero.dml` and `HL20_aero.dml` round-trip with **0 diffs** on direct original-XML vs. exported-XML comparison (`rtol=1e-12`), identical breakpoints/tables/functions/`checkData`, and unaltered source-vs-exported `c14n2` MathML AST. |
| **J. Invalid Input & Error Handling** | `test_cpacs_roundtrip.py`, `test_daveml_roundtrip.py`, `test_determinism_and_bugfixes.py` | Every row in Section 11 error matrix triggers its specified typed exception with deterministic, actionable diagnostics. |
| **K. Regression** | Existing `tests/**` | 100% of existing ADH tests pass without weakening assertions; broken/tautological legacy tests repaired (`AsymmetricControl`, `Mesh.calculate_volume`, `test_work_breakdown_structure.py`). |
| **L. Cross-Branch References** | `test_cross_schema.py`, `test_determinism_and_bugfixes.py` | `CrossSchemaLinkRegistry` validates unique `link_id`, CPACS `uID`, DaveML `model_id`/`varID`, `UnitMapping` against `VariableDef.units`, and WBS path existence. |
| **M. Provenance Preservation** | `test_cpacs_models.py`, `test_cross_schema.py` | Every imported engineering object retains `SourceProvenance` and deterministic `transaction_log` entries. |
| **N. Serialization Determinism & SSOT** | `test_determinism_and_bugfixes.py`, `test_no_duplicate_data.py` | Cross-process `PYTHONHASHSEED` (`0` vs. `42`) produces byte-identical CPACS XML and DaveML XML; zero duplicate `uID`s across all 18 allocated `AircraftSystem` JSON trees and zero duplicate repository data files. |
| **O. Incomplete / Inconsistent Datasets** | `test_partial_datasets.py` | Partial ADH datasets (e.g., wing-only or propulsion-only) export valid minimal CPACS/DaveML without fabricating values; inconsistent states fail explicitly. |

---

## 20–21. Acceptance Criteria & Definition of Done

Implementation is complete **only when all 18 DoD criteria are verified by automated CI evidence**:
1. WBS reconciled against `Aircraft WBS MIL-STD-881F Level 7.xlsx` (100% of 498 nodes accounted for).
2. SAWE RP A-8:2015a alignment and crosswalk implemented and tested.
3. All 1,108 CPACS 3.5.1 declarations have verified dispositions (0 unresolved).
4. All 65 DaveML 2.0.2 declarations have verified dispositions (0 unresolved).
5. Every ADH allocation documented in persistent repository artifacts.
6. All required Pydantic v2 models implemented and validated.
7. CPACS 3.5.1 import/export operational and XSD-validated on authoritative fixtures.
8. DaveML 2.0.2 import/export operational and DTD/MathML-validated on authoritative fixtures.
9. Cross-object (`uID`/`uIDRef`, `ID`/`IDREF`) and cross-schema references preserved.
10. Source provenance preserved end-to-end.
11. All 15 automated test categories (A–O) pass in CI.
12. Existing ADH functionality (`Requirements`, `Performance`, legacy tests, demos) remains operational.
13. Zero unresolved schema declarations remain.
14. Zero unresolved allocation decisions remain.
15. Zero known silent data-loss conditions remain.
16. All deviations from source standards explicitly documented.
17. Repository documentation accurately describes the implemented system.
18. Final automated coverage and verification report committed to `docs/architecture_plan/VERIFICATION_REPORT.md`.

---

## 22. Open Issues & Resolved Engineering Decisions Registry

Every discoverable issue from the repository and authoritative inputs is resolved below:

| ID | Problem & Affected Objects | Source Evidence | Options Evaluated | Recommended Resolution & Decision | Implementation Consequence & Verification |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **ISS-01** | **Top-level WBS root conflict**: Existing ADH (and NASA CR Fig. 11/13) roots at `1.0 AircraftSystem` with `Propulsion` & `Avionics` inside `AirVehicle`; MIL-STD-881F L7 workbook uses 11 L1 branches (`1.0 AIR VEHICLE`, `2.0 AVIONICS`, `3.0 PROPULSION`, ... `11.0 SUSTAINMENT`). | `work_breakdown_structure.py`, NASA CR Fig. 11/13 vs. `Aircraft WBS MIL-STD-881F Level 7.xlsx` (`Master WBS`). | (1) Replace root with 11 sibling roots (breaks existing `AircraftSystem` API); (2) Keep `AircraftSystem` as Program/System container holding all 11 workbook L1 branches as typed children, link `AirVehicle.PropulsionIntegration (1.2)` → `3.0 Propulsion` and `AirVehicle.AvionicsIntegration (1.4)` → `2.0 Avionics` via typed references, and preserve legacy paths (`AircraftSystem.AirVehicle.Propulsion`, `AircraftSystem.AirVehicle.Avionics`) via `AliasRegistry`. | **Decision: Option 2.** Preserves `AircraftSystem` root, SysML/Cameo physical integration links, and legacy aliases while adopting exact workbook L1–L7 codes (`1.0`–`11.0`). | `wbs_taxonomy.yaml` records both `wbs_code` (workbook) and `legacy_adh_wbs_no`. Verified by `test_wbs_reconciliation.py`. |
| **ISS-02** | **Landing Gear (`1.1.5` vs `1.2.4.9`) and Fuel System (`3.3` vs `1.2.4.8`) reclassification** between existing ADH and L7 workbook / SAWE RP A-8. | Workbook rows 15, 126; SAWE Groups 5 & 8; `work_breakdown_structure.py`. | (1) Keep old ADH placement; (2) Align primary ownership to Workbook + SAWE (`Airframe.LandingGear`, `Propulsion.FuelSystem`) and retain `VehicleSubsystems` alias. | **Decision: Option 2.** Aligns MIL-STD-881F L7, SAWE RP A-8, and CPACS semantics simultaneously. | Non-breaking via `AliasRegistry`. Verified by `test_wbs_reconciliation.py`. |
| **ISS-03** | **Workbook L6–L7 manufacturing/process Work Packages** (36 nodes like `Main Frame Machining`, `Autoclave Cure`) are process tasks, not physical CPACS product components. | `Master WBS` rows 25–26, 36–37, 44–45, 143–144, etc. | (1) Omit L6–L7 process nodes; (2) Include them in WBS taxonomy tagged `node_kind="process_work_package"` with EVMS/IMS/SOW/Cert metadata, disallowing CPACS physical geometry ownership. | **Decision: Option 2.** Preserves 100% workbook reconciliation without polluting physical product architecture. | Verified by `test_wbs_reconciliation.py`. |
| **ISS-04** | **Missing local W3C MathML 2.0 DTD** referenced by `DAVEfunc.dtd:1122-1124`. | `DaveML/DAVEfunc.dtd` vs. `DaveML/` directory listing (file absent). | (1) Fetch over network at runtime (breaks air-gapped/CI environments); (2) Vendor W3C MathML 2.0 DTD (W3C Software License) into `schemas/daveml/dtd/` with local XML catalog + fallback XML well-formedness/MathML2 content validator. | **Decision: Option 2.** Guarantees deterministic offline DTD validation. **Evidence Gap**: W3C MathML 2.0 DTD file must be obtained and committed in WP-5. | Verified by offline `test_daveml_roundtrip.py` (with network disabled). |
| **ISS-05** | **CPACS `wings/wing` represents Wings, Tails, and Canards** in one XML element, while ADH WBS separates `1.1.2 Wing` and `1.1.3 Empennage`. | `cpacs_schema.xsd` (`wingsType`/`wingType`), `examples/canards.xml`, `examples/P3-Wing-Model-VT-plus-Rudder.xml`. | (1) Put all wings under `1.1.2 Wing`; (2) Allocate semantically to `Wing` vs. `Empennage` using explicit classification metadata (`wing_role` / CPACS attributes + provenance) and re-assemble all into `/wings/wing` on export. | **Decision: Option 2.** Preserves WBS semantic fidelity and 100% lossless CPACS round-trip. | Verified by `canards.xml` and `P3-Wing-Model-VT-plus-Rudder.xml` round-trip tests. |
| **ISS-06** | **4 unreachable `complexType`s in `cpacs_schema.xsd`** (`complexBaseType`, `powerFlowBaseType`, `missionEndRunwayType`, `timeConstraintBaseType`). | BFS reachability analysis of `cpacs_schema.xsd`. | (1) Ignore silently; (2) Explicitly classify `complexBaseType`/`powerFlowBaseType` as `Schema infrastructure` and `missionEndRunwayType`/`timeConstraintBaseType` as `Not applicable, with justification` (schema orphans retained as library types). | **Decision: Option 2.** Guarantees 100% traceable disposition with 0 omissions. | Verified by `test_traceability_completeness.py`. |
| **ISS-07** | **`Requirements.validate_non_empty` bug (`field.name` -> `info.field_name`)** in `requirements.py:101`. | `requirements.py` lines 86–103 vs. Section 1 rule ("Requirements branch unchanged unless technical incompatibility requires modification"). | (1) Leave broken; (2) Apply 1-line Pydantic v2 compatibility fix (`info: ValidationInfo`, `info.field_name`) while keeping all Requirements schema/API identical. | **Decision: Option 2 (minimal technical compatibility fix).** Prevents `AttributeError` on invalid input during V&V test category J. | Verified by `test_requirements.py` + `test_error_handling.py`. |
| **ISS-08** | **CPACS non-Air-Vehicle branches** (`airports`, `flights`, `airlines`, `studies`, `toolspecific`) do not belong in the MIL-STD-881F Air Vehicle WBS. | `cpacs_schema.xsd` root children vs. MIL-STD-881F scope. | (1) Discard on import (violates no-silent-data-loss); (2) Store in `CPACSContext` on ADH root with disposition `Not applicable, with justification` (for WBS) / `Represented through a parent object` (for `studies`). | **Decision: Option 2.** Preserves WBS purity and 100% CPACS round-trip fidelity. | Verified by `test_cpacs_roundtrip.py` on `toolspecific.xml` and full aircraft files. |

---

## 23. Post-Implementation Critical Audit, Hardening & Demo Realignment Log

Following initial WP-0–WP-7 implementation, a full static, dynamic, determinism, deduplication, and test-quality audit was conducted across all 49 source modules, 2 code generators, all demos, CI workflows, and unit tests. All identified defects were resolved and verified:

### 23.1 Single Source of Truth & Zero Duplicate Data
- **CPACS Engines (`cpacs_allocator.py`)**: Eliminated duplication of `/vehicles/engines` between `AirVehicle.shared_catalogs.engines` and `Propulsion.Engine.architecture` (30 duplicate `uID`s in `nacelles.xml`); authoritative engines now live solely in `Propulsion.Engine` (`WBS 3.1`).
- **CPACS Rotorcraft (`cpacs_allocator.py`)**: Eliminated duplication of `rotors`, `rotor_blades`, and `drive_systems` between `Airframe.Rotors`/`Propulsion.gearbox` and `cpacs_context.rotorcraft_models_meta` (25 duplicate `uID`s in `simpleAircraft.xml`); `assemble_adh_to_cpacs()` now reconstructs `RotorcraftModelType` directly from the authoritative ADH WBS nodes so ADH edits propagate losslessly.
- **Repository Data Files**: Removed 2 exact byte-identical duplicate files (`CPACS-3.5.1/examples/D250-TF-2040(2).xml`, `CPACS-3.5.1/examples/D250-TF-2040-1.pdf`).
- **Automated Gate (`tests/test_no_duplicate_data.py`)**: Enforces 0 duplicate `uID`s in serialized `AircraftSystem` JSON across all 18 strictly valid CPACS 3.5.1 fixtures, single-source mutation propagation, 0 duplicate entries in `wbs_taxonomy.yaml` / `sawe_crosswalk.yaml` / `traceability_matrix.json`, and 0 duplicate files across `src/`, `tests/`, `docs/architecture_plan/`, and `CPACS-3.5.1/examples/`.

### 23.2 Schema, Generator & Validation Hardening
- **`scripts/generate_cpacs_models.py` & `schemas/cpacs/generated_types.py`**: Emits typed `Enum`/`bool`/`int`/`float` default literals (eliminating Pydantic serializer warnings), emits `value` for `xs:simpleContent` built-in extensions, includes `simpleContent` in topological sorting, and escapes docstrings cleanly.
- **`schemas/cpacs/base.py` & `primitives.py`**: Memoized XML field introspection (`@lru_cache`), rejected `bool` coercion and non-finite `mu`/`delta`/`a`/`b`/`c`/`v`/`w` values, added `PosIntVectorBaseType.to_cpacs_string()`.
- **`schemas/daveml/models.py`**: Added hardened XML well-formedness & `<math>` root validation on `Calculation.math_xml`, strict `Signal`/`Bounds`/`NormalPDF`/`Correlation`/`VariableDef`/`IndependentVarRef` and `(provenance | provenanceRef)` mutual-exclusion validators, and expanded `validate_id_references()` to validate `CheckData` signals, `Bounds`, table uncertainties, and inline `FunctionDefn` tables.
- **`scripts/generate_wbs_models.py`**: Replaced raw substring SAWE matching with word-boundary regex (`_has_term`) and full `keyword.iskeyword()` guarding.

### 23.3 Allocator, Registry, I/O & Determinism Hardening
- **`allocation/cpacs_allocator.py`**: Fixed Python 3.11+ `str, Enum` bug (`Enum.value`) and word-boundary matching in `classify_wing_role()`; preserved newly added wings on `assemble_adh_to_cpacs()`; coerced dict-deserialized `cpacs_context`/`shared_catalogs` after JSON round-trip.
- **`allocation/uid_registry.py`**: Fixed `_walk()` to traverse `UIDSequenceType.u_id` lists, honor `isLink="False"`, and sort duplicate IDs deterministically.
- **`allocation/cross_links.py`, `daveml_allocator.py`, `protocols.py`**: Added duplicate `link_id` / `model_id` detection, DaveML `unit_mapping.daveml_unit` verification against `VariableDef.units`, `O(L + B + V)` cached validation, and `duct_assemblies`/`engine_pylons` support in `iter_axial_bodies()`.
- **`io/cpacs_io.py`, `io/daveml_io.py`, `io/adh_io.py`, `errors.py`**: Hardened XML parsers (`load_dtd=False, resolve_entities=False, no_network=True`), added safe inline XML detection avoiding Windows `OSError`, enforced fail-fast on missing `model_id`/`signalValue`/`creationDate`, declared `xlink` namespace on DaveML export, canonicalized JSON/YAML key ordering (`sort_keys=True`), and sorted error ID lists deterministically.
- **Core & Domain Models**: Fixed `MSoSANode` default `wbs_name`, cycle-safe `rollup_mass()`/`rollup_by_sawe_group()`, prefix alias resolution, injectable deterministic `timestamp` on `AircraftSystem.record_transaction()`, `PropulsionCycle`/`Loft`/`AerodynamicsData` dict round-trips, `AsymmetricControl` deflection-length validation, `ModelDescription` UUIDv4 validation, `Discipline.add_tool(tools=None)`, `systems_diagrams.py` `importlib.import_module()`, `ReferenceAxis.clear_registry()`, and `ADHError` inheritance.

### 23.4 Demo Realignment & Legacy Cleanup
- **Rewritten Demos**: Updated `demos/SystemsDemo/` (`Vehicle_Systems.py`, `System_Demo.ipynb`), `demos/NacelleDemo/` (`run_nacelle_demo.py`, `Nacelle_Demo.ipynb`), and `demos/PropulsionDemo/` (`step1_create_adh.py`, `step5_extract_deck_aviary.py`, `step234_run_pycycle.py`, `step91011_run_pycycle.py`, `utils/ADH_JSON_tools.py`, `utils/generate_demo_adh.py`, `performanceLib/propulsion/propulsion_performance_builder.py`, `ADH_to_pycycle_and_aviary_walkthrough.ipynb`) to use promoted `src/` models and first-class `aircraft_data_hierarchy.io`.
- **Realigned Legacy Data Files**: Migrated `demos/NacelleDemo/aircraft_system.json`, `demos/NacelleDemo/aircraft_data_hierarchy_aliases.txt` (524 unique 1-to-1 PascalCase aliases: 508 extended WBS paths + 16 `SharedCatalogs`/`CPACSContext` paths, 0 duplicate aliases or target paths, 0 legacy paths), and `demos/PropulsionDemo/output_files/{step1,step5,step8,step12}_adh.json` in place to canonical MIL-STD-881F Level-7 WBS locations (removing all `"AircraftSystem"` and `"OuterNest"` wrappers).
- **Removed Redundant Legacy Files**: Deleted `demos/PropulsionDemo/behaviorLib/`, `demos/PropulsionDemo/performanceLib/propulsion/propulsion_cycle_performance.py`, and `demos/PropulsionDemo/output_files/step1_aircraft_system.json`.

### 23.5 CI, Packaging & Final Verified State
- Updated `pyproject.toml` (`plugins = ["pydantic.mypy"]`, `openpyxl` in `[test]`, `*.yaml` package data) and `.github/workflows/test-package.yml` (full `ruff check src tests scripts`, full `mypy src`, wheel-based test execution).
- Upgraded `test_cpacs_roundtrip.py` and `test_daveml_roundtrip.py` to direct **original-XML vs. exported-XML** lossless diffing (`rtol=1e-12`), fixed active/tautological test bugs (`test_airframe_parameters.py`, `test_airframe_geometry.py`, `test_work_breakdown_structure.py`), and added cross-process `PYTHONHASHSEED` determinism tests (`test_determinism_and_bugfixes.py`).
- **Final Verification Gate**: `ruff check src tests scripts` (**0 errors**), `mypy src` (**0 issues in 49 source files**), `pytest -q` (**186 passed, 0 failed, 0 warnings**).
