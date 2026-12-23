# Aircraft Data Hierarchy (ADH)

[![Python package](https://github.com/Boeing/aircraft-data-hierarchy/actions/workflows/python-package.yml/badge.svg?branch=main)](https://github.com/Boeing/aircraft-data-hierarchy/actions/workflows/python-package.yml)
[![Test Package](https://github.com/Boeing/aircraft-data-hierarchy/actions/workflows/test-package.yml/badge.svg?branch=main)](https://github.com/Boeing/aircraft-data-hierarchy/actions/workflows/test-package.yml)
[![Build and Deploy Documentation](https://github.com/Boeing/aircraft-data-hierarchy/actions/workflows/sphinx-docs.yml/badge.svg?branch=main)](https://github.com/Boeing/aircraft-data-hierarchy/actions/workflows/sphinx-docs.yml)

The **Aircraft Data Hierarchy (ADH)** is a deterministic, Pydantic v2–validated aerospace data standard for multidisciplinary aircraft design studies. It unifies **MIL-STD-881F (Level 7)**, **SAWE RP A-8:2015a**, **CPACS 3.5.1**, and **DaveML 2.0.2 (ANSI/AIAA-S-119-2011)** under the Model-Based System-of-Systems Architecture (MSoSA) four-view pattern (`Architecture`, `Requirements`, `Performance`, `Behavior`) with **Single Source of Truth** enforcement and **100% lossless XML/JSON/YAML round-tripping**.

## Key Capabilities

- **Reconciled MIL-STD-881F (Level 7) & SAWE RP A-8:2015a WBS**: All 498 MIL-STD-881F Level-7 nodes + 9 SAWE RP A-8 structural extensions implemented as modular, recursive `MSoSANode` Pydantic v2 models (`AircraftSystem` root `0.0` → 11 L1 branches `1.0`–`11.0`) with cycle-safe `rollup_mass()`, sorted `rollup_by_sawe_group()`, and a 524-entry 1-to-1 `AliasRegistry` / `aircraft_data_hierarchy_aliases.txt`.
- **CPACS 3.5.1 Architecture Support**: 100% coverage of all 1,108 CPACS 3.5.1 XSD declarations, semantic WBS allocation with strict Single Source of Truth (zero duplicate `uID`s across `AircraftSystem`), `UIDRegistry`, uniform `LiftingSurfaceProtocol`/`AxialBodyProtocol` adapters, and lossless XSD-validated XML import/export (`import_cpacs_xml`, `export_cpacs_xml` — verified 18/18 lossless on DLR CPACS 3.5.1 fixtures).
- **DaveML 2.0.2 Behavior Support**: 100% DTD 2.0.2 Layer-1 models (64 elements + offline MathML 2.0), full `ID`/`IDREF` integrity validation, verbatim `c14n2` MathML AST preservation, and lossless offline DTD-validated XML import/export (`import_daveml_xml`, `export_daveml_xml` — verified 0 diffs on `F16_aero.dml` and `HL20_aero.dml`).
- **Cross-Schema Interoperability, Determinism & Digital Thread**: `CrossSchemaLinkRegistry` with DaveML unit verification, `SourceProvenance`, injectable-clock `AircraftSystem.transaction_log`, hardened offline XML parsers (XXE-safe), canonical sorted JSON/YAML persistence (`save_adh_json`, `save_adh_yaml`), and cross-process `PYTHONHASHSEED` determinism.

## Repository Layout

```text
src/aircraft_data_hierarchy/
├── schemas/
│   ├── cpacs/                 # Layer 1: CPACS 3.5.1 (base.py, primitives.py, generated_types.py)
│   └── daveml/                # Layer 1: DaveML 2.0.2 (models.py)
├── work_breakdown_structure/
│   ├── msosa_node.py          # Layer 2: MSoSANode, ChangeLogEntry, WBSEvmsMetadata
│   ├── work_breakdown_structure.py  # AircraftSystem root container (WBS 0.0)
│   ├── wbs/                   # Generated L1 branches: air_vehicle, avionics, propulsion, programmatic
│   ├── wbs_taxonomy.yaml      # Canonical 507-node MIL-STD-881F + SAWE taxonomy
│   ├── sawe_crosswalk.yaml    # Disjoint SAWE RP A-8 Groups 1–20 crosswalk
│   ├── aliases.py             # AliasRegistry & DEFAULT_ALIASES
│   └── airframe/, propulsion/, systems/  # Domain geometry, cycle & vehicle system models
├── allocation/                # Layer 3: cpacs_allocator, daveml_allocator, uid_registry, cross_links, protocols, shared_catalogs, cpacs_context
├── io/                        # Layer 4: cpacs_io, daveml_io, adh_io, errors
├── requirements.py            # Preserved Requirements branch
├── performance.py             # Preserved Performance branch
└── behavior.py                # Legacy Behavior sequences (unified CommonBaseModel)
scripts/
├── generate_wbs_models.py     # Deterministic Excel -> YAML + WBS Pydantic generator
└── generate_cpacs_models.py   # Deterministic CPACS XSD -> Pydantic generator
demos/
├── SystemsDemo/               # Hydraulic power system -> WBS 1.3 + Graphviz/HTML tables
├── NacelleDemo/               # Realigned aircraft_system.json, 524-alias dict, CPACS nacelles.xml
└── PropulsionDemo/            # 19-element HBTF MultiPointCycle -> WBS 3.1 + DaveML F16_aero.dml
docs/
├── PRD.md                     # Product Requirements Document & Rebuild-from-Scratch Spec
└── architecture_plan/
    ├── WBS_and_Data_Alignment_Plan.md  # Full Architectural & Implementation Plan (Sec. 1–23)
    ├── VERIFICATION_REPORT.md          # Automated Verification & Completeness Report
    └── *.json / *.csv                  # Machine-readable inventories & traceability matrix
```

## Installation & Rebuild from Scratch

Requires Python 3.9+ (tested on Python 3.10–3.13) and Pydantic v2:

```bash
pip install -e .
# Optional visualization extras (graphviz, tabulate, IPython):
pip install -e ".[viz]"
# Full development, type-checking, linting & test tools:
pip install -e ".[test,viz]"
```

### Regenerating Models & Running Quality Gates

```bash
# Deterministically regenerate WBS and CPACS Layer-1 models from source standards
python scripts/generate_wbs_models.py
python scripts/generate_cpacs_models.py

# Full verification suite (0 lint errors, 0 mypy errors across 49 files, 186 passed, 0 warnings)
ruff check src tests scripts
mypy src
pytest -v
```

### Running the Demos

```bash
python demos/SystemsDemo/Vehicle_Systems.py
python demos/NacelleDemo/run_nacelle_demo.py
python demos/PropulsionDemo/step1_create_adh.py
python demos/PropulsionDemo/step5_extract_deck_aviary.py
```

## Quickstart

```python
from aircraft_data_hierarchy.io import (
    export_cpacs_xml,
    import_cpacs_xml,
    import_daveml_xml,
    save_adh_json,
)

# 1. Import and XSD-validate a CPACS 3.5.1 aircraft into ADH
aircraft, uid_registry = import_cpacs_xml("CPACS-3.5.1/examples/simpleAircraft.xml")

# 2. Attach an authoritative DaveML 2.0.2 aerodynamic model to Behavior
aircraft, aero_binding = import_daveml_xml(
    "DaveML/examples/F16_aero.dml",
    aircraft=aircraft,
    domain="aerodynamics",
    target_wbs_path="AircraftSystem.AirVehicle",
)

# 3. Export back to XSD-validated CPACS 3.5.1 XML or deterministic ADH JSON
xml_bytes = export_cpacs_xml(aircraft)
save_adh_json(aircraft, "aircraft_adh.json")
```

## Documentation Suite

- **Product Requirements Document (PRD)**: [docs/PRD.md](docs/PRD.md)
- **Architecture & Implementation Plan**: [docs/architecture_plan/WBS_and_Data_Alignment_Plan.md](docs/architecture_plan/WBS_and_Data_Alignment_Plan.md)
- **Verification & Completeness Report**: [docs/architecture_plan/VERIFICATION_REPORT.md](docs/architecture_plan/VERIFICATION_REPORT.md)
- **Migration Guide**: [MIGRATION.md](MIGRATION.md)

## Cite Us

[Engelbeck, R. M., Ocampo, E., Gablonsky, J., Shi, M., Wakayama, S., Carrere, A., Plybon, R., Refford, M., Mokotoff, P., Bakhshi, S., Kerlee, A., Cinar, G., and Martins, J., "Model-Based Systems Analysis and Engineering: Aircraft Data Hierarchy," NASA Contractor Report NASA/CR-20250007045, National Aeronautics and Space Administration, Glenn Research Center, Aug. 1, 2025.](https://ntrs.nasa.gov/citations/20250007045)

## Contributing & License

To contribute, see [CONTRIBUTING.md](CONTRIBUTING.md).  
Copyright 2025 The Boeing Company. Licensed under the Apache License 2.0 — see [LICENSE](LICENSE) for details.
