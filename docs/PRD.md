# Product Requirements Document (PRD) — Aircraft Data Hierarchy (ADH)

**Document Version:** 2.0 (Implemented & Verified)  
**Target Package:** `aircraft_data_hierarchy` (Python >= 3.9, tested on 3.10–3.13, Pydantic v2)  
**Authoritative References:**
- NASA Contractor Report `NASA/CR-20250007045`: *Model-Based Systems Analysis and Engineering: Aircraft Data Hierarchy* (Aug. 2025)
- `WBS/Aircraft WBS MIL-STD-881F Level 7.xlsx` (MIL-STD-881F Level 1–7, 498 elements)
- `SAWE RP A-8/SAWE_Weights_and_Balance_forms/` (SAWE RP A-8:2015a Weight Empty Groups 1–20 & Useful Load)
- `CPACS-3.5.1/schema/cpacs_schema.xsd` (CPACS 3.5.1, 1,108 named XSD declarations)
- `DaveML/DAVEfunc.dtd` (ANSI/AIAA-S-119-2011 / DaveML 2.0.2, 65 DTD declarations + MathML 2.0)

---

## 1. Product Vision & Scope

The **Aircraft Data Hierarchy (ADH)** is a deterministic, mission-critical, schema-validated Python data standard enabling aerospace multidisciplinary design analysis and optimization (MDAO) and Model-Based Systems Engineering (MBSE) tools (e.g., OpenMDAO, pyCycle, Aviary, Cameo/MagicDraw, DLR CPACS tools, NASA DaveML flight simulators) to exchange complete aircraft definitions through a single authoritative object model with **zero silent data loss** and **zero duplicate sources of truth**.

### Out of Scope / Preserved Boundaries
- The existing `requirements.py` (`Requirement`, `Requirements`) and `performance.py` (`DataExchange`, `ModelDescription`, `Discipline`) interfaces are preserved for backward compatibility (with strict Pydantic v2 bug fixes only).
- Non-3.5.1 legacy CPACS files (CPACS 3.2/3.3/3.4) are rejected under strict CPACS 3.5.1 XSD validation rather than silently coerced.

---

## 2. System Architecture (Four-Layer Separation)

To reconstruct the system from scratch, implement four strictly separated layers under `src/aircraft_data_hierarchy/`:

| Layer | Package Path | Responsibility | Generation / Authorship |
| :--- | :--- | :--- | :--- |
| **Layer 1: Source-Schema Models** | `schemas/cpacs/` & `schemas/daveml/` | 100% faithful Pydantic v2 models for all 1,108 CPACS 3.5.1 XSD declarations and all 65 DaveML 2.0.2 DTD declarations, preserving XML aliases, `uID`/`uIDRef`, `ID`/`IDREF`, `xs:any` (`raw_xml`), and `c14n2` MathML 2.0 XML. | CPACS: deterministic generator `scripts/generate_cpacs_models.py` + handcrafted `base.py` & `primitives.py`. DaveML: handcrafted `schemas/daveml/models.py`. |
| **Layer 2: WBS & MSoSA Shell** | `work_breakdown_structure/` | Reconciled MIL-STD-881F Level-7 + SAWE RP A-8 hierarchy (`MSoSANode` base + `AircraftSystem` root holding all 11 L1 branches) with four recursive MSoSA views (`architecture`, `requirements`, `performance`, `behavior`), EVMS metadata, `AliasRegistry`, and cycle-safe mass/SAWE rollups. | Deterministic generator `scripts/generate_wbs_models.py` reading `WBS/Aircraft WBS MIL-STD-881F Level 7.xlsx` → `wbs_taxonomy.yaml`, `sawe_crosswalk.yaml`, `aliases.py`, `wbs/{air_vehicle,avionics,propulsion,programmatic}.py`, `work_breakdown_structure.py`. |
| **Layer 3: Allocation, Registries & Protocols** | `allocation/` | Semantic allocation of Layer-1 CPACS into Layer-2 WBS (`cpacs_allocator.py`), `SharedCatalogs`, `CPACSContext`, `UIDRegistry`, DaveML `DaveMLModelBinding` (`daveml_allocator.py`), `CrossSchemaLinkRegistry` (`cross_links.py`), and uniform domain protocols (`LiftingSurfaceProtocol`, `AxialBodyProtocol`). | Hand-authored with 100% traceability to `cpacs_allocation_matrix.json` and `daveml_inventory_and_allocation.json`. |
| **Layer 4: Import/Export Codecs** | `io/` | Hardened offline XML/JSON/YAML codecs (`cpacs_io.py`, `daveml_io.py`, `adh_io.py`) with `lxml` XSD/DTD validation, canonical serialization, and typed error hierarchy (`errors.py`). | Hand-authored. |

---

## 3. Functional Requirements

| ID | Requirement | Acceptance Criterion / Verification |
| :--- | :--- | :--- |
| **FR-01** | **MIL-STD-881F Level-7 WBS Taxonomy**: Represent all 498 workbook elements across all 11 L1 branches (`1.0 AirVehicle` .. `11.0 Sustainment`) plus 9 justified SAWE product extensions under `AircraftSystem` (`0.0`). | `test_wbs_reconciliation.py` verifies 498/498 workbook codes + typed `MSoSANode` instantiation. |
| **FR-02** | **SAWE RP A-8:2015a Crosswalk & Mass Rollups**: Tag product WBS nodes with disjoint SAWE Group 1–20 codes; compute cycle-safe `rollup_mass()` and deterministically sorted `rollup_by_sawe_group()`. | `test_wbs_reconciliation.py` & `test_no_duplicate_data.py` (0 overlapping WBS codes across SAWE groups). |
| **FR-03** | **Single Source of Truth (Zero Duplicate Data)**: Every CPACS `uID` object must live in **exactly one** authoritative place in `AircraftSystem`: engines exclusively in `Propulsion.Engine` (`WBS 3.1`, `shared_catalogs.engines=None`), rotorcraft `rotors`/`rotor_blades`/`drive_systems` exclusively in `Airframe.Rotors`/`Propulsion.gearbox`, shared libraries exclusively in `AirVehicle.shared_catalogs`. | `test_no_duplicate_data.py` verifies 0 duplicate `uID`s in serialized JSON across all 18 CPACS 3.5.1 fixtures + mutation propagation. |
| **FR-04** | **100% CPACS 3.5.1 Schema Coverage & Lossless XML Round-Trip**: Parse, validate against `cpacs_schema.xsd`, allocate to ADH WBS, and re-export all 1,108 named XSD declarations (including `toolspecific` `xs:any` raw XML and newly added wings/empennage surfaces). | `test_cpacs_roundtrip.py` proves direct **original-XML vs. exported-XML** lossless equivalence (`rtol=1e-12`, 0 dropped elements/attrs) on all 18/18 strictly valid DLR CPACS 3.5.1 fixtures. |
| **FR-05** | **100% DaveML 2.0.2 Coverage & Lossless XML Round-Trip**: Parse, offline-validate against `DAVEfunc.dtd` + offline MathML 2.0 stub, validate full `ID`/`IDREF` integrity (vars, breakpoints, tables, functions, `checkData` signals, `bounds`, uncertainties), preserve MathML `<calculation>` via `c14n2`, and export deterministically with `xlink` namespace. | `test_daveml_roundtrip.py` proves **0 diffs** on direct original-XML vs. exported-XML comparison (`rtol=1e-12`) + source-vs-exported MathML AST identity on `F16_aero.dml` and `HL20_aero.dml`. |
| **FR-06** | **Referential Integrity Registries**: `UIDRegistry` walks all `StringUIDBaseType` references (including `UIDSequenceType.u_id` lists, honoring `isLink="False"`); `DaveMLDocument.validate_id_references()` validates all XML IDs/IDREFs. Violations raise `DuplicateIdentifierError` or `ReferenceIntegrityError`. | `test_determinism_and_bugfixes.py`, `test_cpacs_roundtrip.py`, `test_daveml_roundtrip.py`. |
| **FR-07** | **Cross-Schema Interoperability**: `CrossSchemaLinkRegistry` explicitly links CPACS `uID`s, DaveML `model_id`/`varID`s, and WBS paths; rejects duplicate `link_id`s and verifies `UnitMapping.daveml_unit` matches `VariableDef.units` (no silent unit conversions). | `test_cross_schema.py` & `test_determinism_and_bugfixes.py`. |
| **FR-08** | **Uniform Domain Protocols (NASA CR Sec. 10.5)**: Expose `LiftingSurfaceProtocol` (`iter_lifting_surfaces`) and `AxialBodyProtocol` (`iter_axial_bodies` covering fuselages, ducts, duct assemblies, engine pylons). | `test_cpacs_roundtrip.py`. |
| **FR-09** | **Canonical JSON/YAML Persistence**: `save_adh_json`, `load_adh_json`, `save_adh_yaml`, `load_adh_yaml` serialize with sorted keys and UTF-8 encoding; CPACS-populated `AircraftSystem` survives JSON round-trip and re-assembles cleanly. | `test_cpacs_roundtrip.py` & `test_determinism_and_bugfixes.py`. |
| **FR-10** | **Digital Thread Provenance & Transaction Log**: Every imported object retains `SourceProvenance`; `AircraftSystem.record_transaction()` supports injectable deterministic `timestamp`. | `test_work_breakdown_structure.py` & `test_cpacs_models.py`. |
| **FR-11** | **Canonical 1-to-1 Dictionary of Aliases**: `demos/NacelleDemo/aircraft_data_hierarchy_aliases.txt` provides 524 unique 1-to-1 PascalCase aliases covering all 508 `MSoSANode` WBS paths + 16 `SharedCatalogs`/`CPACSContext` paths (0 duplicates, 0 legacy paths). | `test_no_duplicate_data.py::test_zero_duplicate_aliases_in_aliases_txt`. |
| **FR-12** | **Canonical End-to-End Demos**: `SystemsDemo`, `NacelleDemo`, and `PropulsionDemo` (scripts, notebooks, and data files) use promoted `src/` models and canonical extended WBS locations (`WBS 1.1.4`, `WBS 1.3`, `WBS 3.1`) with zero legacy wrappers (`"AircraftSystem"`, `"OuterNest"`). | All 4 demo scripts + all 3 Jupyter notebooks execute with exit code 0. |

---

## 4. Non-Functional Requirements

| ID | Category | Requirement |
| :--- | :--- | :--- |
| **NFR-01** | **Determinism** | Byte-identical CPACS XML, DaveML XML, and sorted-key JSON/YAML across separate Python processes with different `PYTHONHASHSEED` (`0` vs. `42`). All error/duplicate ID lists deduplicated and sorted. |
| **NFR-02** | **XML Security & Air-Gapped Operation** | All `lxml.etree.XMLParser` instances enforce `load_dtd=False, resolve_entities=False, no_network=True`. Offline DaveML DTD validation requires zero internet access. |
| **NFR-03** | **Fail-Fast (No Silent Fabrication)** | Never fabricate defaults for missing required XML values (`signalValue`, `creationDate`, `model_id`, CPACS `header`). Reject `bool` as numeric and non-finite `NaN`/`±Inf` in CPACS/DaveML numeric fields. |
| **NFR-04** | **Performance** | `import aircraft_data_hierarchy` completes in `< 0.5 s` via PEP 562 lazy loading; `CPACSBaseModel` XML reflection memoized with `@lru_cache`; `CrossSchemaLinkRegistry.validate_all()` runs in `O(L + B + V)`. |
| **NFR-05** | **Static Typing & Linting** | `mypy src` (with `pydantic.mypy` plugin) passes with **0 errors** across all 49 source files; `ruff check src tests scripts` passes with **0 errors**. |
| **NFR-06** | **Machine-Verified Traceability** | `docs/architecture_plan/traceability_matrix.json` maps 1,173/1,173 declarations (1,108 CPACS + 65 DaveML) with **0 unresolved** entries, live-verified against XSD/DTD in CI. |
| **NFR-07** | **Packaging** | `pyproject.toml` declares `work_breakdown_structure/*.yaml` package data and `[test]`/`[viz]`/`[docs]` extras; CI tests against the built wheel (`dist/*.whl`). |
| **NFR-08** | **Test Suite Integrity** | Zero warnings, zero tautological/dead tests, zero global-state leaks (`ReferenceAxis.clear_registry()`). Current gate: **186 passed, 0 failed, 0 warnings**. |

---

## 5. Rebuild-From-Scratch Procedure

```bash
# 1. Create virtual environment & install package with dev/viz dependencies
python -m venv .venv
.venv/Scripts/pip install -e ".[test,viz]"   # or source .venv/bin/activate on POSIX

# 2. (Optional) Deterministically regenerate Layer-2 WBS & Layer-1 CPACS models from source standards
python scripts/generate_wbs_models.py
python scripts/generate_cpacs_models.py

# 3. Run all verification gates (must all exit 0 with 0 warnings)
ruff check src tests scripts
mypy src
pytest -v

# 4. Run all canonical demos
python demos/SystemsDemo/Vehicle_Systems.py
python demos/NacelleDemo/run_nacelle_demo.py
python demos/PropulsionDemo/step1_create_adh.py
python demos/PropulsionDemo/step5_extract_deck_aviary.py
```
