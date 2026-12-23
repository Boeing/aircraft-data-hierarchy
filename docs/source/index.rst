.. Aircraft Data Hierarchy documentation master file.

Aircraft Data Hierarchy (ADH)
=============================

Overview
--------

The **Aircraft Data Hierarchy (ADH)** is a deterministic, Pydantic v2–validated aerospace data standard for multidisciplinary design analysis and optimization (MDAO) and Model-Based Systems Engineering (MBSE). It unifies:

- **MIL-STD-881F (Level 7)** & **SAWE RP A-8:2015a** Work Breakdown Structure (498 workbook nodes + 9 SAWE structural extensions across 11 Level-1 branches under ``AircraftSystem``).
- **CPACS 3.5.1** Architecture support (all 1,108 XSD declarations, strict Single Source of Truth with zero duplicate ``uID``s, ``UIDRegistry``, uniform ``LiftingSurfaceProtocol`` / ``AxialBodyProtocol`` adapters, and 18/18 lossless XSD-validated XML round-trips).
- **DaveML 2.0.2 (ANSI/AIAA-S-119-2011)** Behavior support (all 65 DTD declarations, offline DTD + MathML 2.0 ``c14n2`` AST preservation, full ``ID``/``IDREF`` validation, and lossless round-trips on ``F16_aero.dml`` and ``HL20_aero.dml``).
- **Cross-Schema Interoperability & Digital Thread**: ``CrossSchemaLinkRegistry`` with DaveML unit verification, ``SourceProvenance``, injectable-clock ``transaction_log``, and deterministic sorted JSON/YAML persistence (``save_adh_json``, ``save_adh_yaml``).

Requirements & Installation
---------------------------

Requires **Python 3.9+** (tested on Python 3.10–3.13) and **Pydantic v2**:

.. code-block:: bash

   pip install -e .
   pip install -e ".[viz]"         # Optional Graphviz / tabulate / IPython extras
   pip install -e ".[test,viz]"    # Full dev, lint (ruff), typecheck (mypy), and pytest suite

Architecture & Planning Documents
---------------------------------

- **Product Requirements Document (PRD)**: ``docs/PRD.md``
- **WBS & Data Alignment Plan**: ``docs/architecture_plan/WBS_and_Data_Alignment_Plan.md``
- **Verification & Completeness Report**: ``docs/architecture_plan/VERIFICATION_REPORT.md``
- **Migration Guide**: ``MIGRATION.md``

.. toctree::
   :maxdepth: 7
   :caption: API Reference:

   reference/index

Indices and tables
==================

* :ref:`genindex`
* :ref:`modindex`
* :ref:`search`
