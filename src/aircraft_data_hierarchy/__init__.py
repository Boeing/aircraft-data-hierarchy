"""A Python module for Aircraft Data Hierarchy (lazy PEP 562 top-level exports for <0.5s startup)."""

from __future__ import annotations

import importlib
from typing import Any, Dict, Tuple

_LAZY_EXPORTS: Dict[str, Tuple[str, str]] = {
    # common_base_model
    "CommonBaseModel": (".common_base_model", "CommonBaseModel"),
    "Metadata": (".common_base_model", "Metadata"),
    "NodeNotFoundError": (".common_base_model", "NodeNotFoundError"),
    "PathAlreadyExistsError": (".common_base_model", "PathAlreadyExistsError"),
    # performance
    "DataExchange": (".performance", "DataExchange"),
    "Discipline": (".performance", "Discipline"),
    "ModelDescription": (".performance", "ModelDescription"),
    # requirements
    "Requirement": (".requirements", "Requirement"),
    "Requirements": (".requirements", "Requirements"),
    # behavior
    "Activity": (".behavior", "Activity"),
    "ActivityState": (".behavior", "ActivityState"),
    "Author": (".behavior", "Author"),
    "Behavior": (".behavior", "Behavior"),
    "Bounds": (".behavior", "Bounds"),
    "BpRef": (".behavior", "BpRef"),
    "BreakpointDef": (".behavior", "BreakpointDef"),
    "Calculation": (".behavior", "Calculation"),
    "CheckData": (".behavior", "CheckData"),
    "CheckInputs": (".behavior", "CheckInputs"),
    "CheckOutputs": (".behavior", "CheckOutputs"),
    "ConfidenceBound": (".behavior", "ConfidenceBound"),
    "ContactInfo": (".behavior", "ContactInfo"),
    "ContactInfoType": (".behavior", "ContactInfoType"),
    "ContactLocation": (".behavior", "ContactLocation"),
    "CorrelatesWith": (".behavior", "CorrelatesWith"),
    "Correlation": (".behavior", "Correlation"),
    "CreationDate": (".behavior", "CreationDate"),
    "DAVEfunc": (".behavior", "DAVEfunc"),
    "DataPoint": (".behavior", "DataPoint"),
    "DataTable": (".behavior", "DataTable"),
    "DependentVarPts": (".behavior", "DependentVarPts"),
    "DependentVarRef": (".behavior", "DependentVarRef"),
    "Description": (".behavior", "Description"),
    "DocumentRef": (".behavior", "DocumentRef"),
    "ExtraDocRef": (".behavior", "ExtraDocRef"),
    "ExtrapolateEnum": (".behavior", "ExtrapolateEnum"),
    "FileHeader": (".behavior", "FileHeader"),
    "FileVersion": (".behavior", "FileVersion"),
    "Function": (".behavior", "Function"),
    "FunctionDefn": (".behavior", "FunctionDefn"),
    "GriddedTable": (".behavior", "GriddedTable"),
    "GriddedTableDef": (".behavior", "GriddedTableDef"),
    "GriddedTableRef": (".behavior", "GriddedTableRef"),
    "IndependentVarPts": (".behavior", "IndependentVarPts"),
    "IndependentVarRef": (".behavior", "IndependentVarRef"),
    "InternalValues": (".behavior", "InternalValues"),
    "InterpolateEnum": (".behavior", "InterpolateEnum"),
    "ModificationRecord": (".behavior", "ModificationRecord"),
    "ModificationRef": (".behavior", "ModificationRef"),
    "NormalPDF": (".behavior", "NormalPDF"),
    "Provenance": (".behavior", "Provenance"),
    "ProvenanceRef": (".behavior", "ProvenanceRef"),
    "Reference": (".behavior", "Reference"),
    "Signal": (".behavior", "Signal"),
    "StaticShot": (".behavior", "StaticShot"),
    "Uncertainty": (".behavior", "Uncertainty"),
    "UncertaintyEffect": (".behavior", "UncertaintyEffect"),
    "UngriddedTable": (".behavior", "UngriddedTable"),
    "UngriddedTableDef": (".behavior", "UngriddedTableDef"),
    "UngriddedTableRef": (".behavior", "UngriddedTableRef"),
    "UniformPDF": (".behavior", "UniformPDF"),
    "VariableDef": (".behavior", "VariableDef"),
    "VariableRef": (".behavior", "VariableRef"),
    # work_breakdown_structure
    "AircraftSystem": (".work_breakdown_structure", "AircraftSystem"),
    "AliasRegistry": (".work_breakdown_structure", "AliasRegistry"),
    "ChangeLogEntry": (".work_breakdown_structure", "ChangeLogEntry"),
    "Component": (".work_breakdown_structure", "Component"),
    "Equipment": (".work_breakdown_structure", "Equipment"),
    "MSoSANode": (".work_breakdown_structure", "MSoSANode"),
    "Propulsion": (".work_breakdown_structure", "Propulsion"),
    "PropulsionCycle": (".work_breakdown_structure", "PropulsionCycle"),
    "PropulsionGeometry": (".work_breakdown_structure", "PropulsionGeometry"),
    "System": (".work_breakdown_structure", "System"),
    "WBSEvmsMetadata": (".work_breakdown_structure", "WBSEvmsMetadata"),
}

__all__ = sorted(_LAZY_EXPORTS.keys())


def __getattr__(name: str) -> Any:
    if name in _LAZY_EXPORTS:
        mod_path, attr = _LAZY_EXPORTS[name]
        module = importlib.import_module(mod_path, __name__)
        val = getattr(module, attr)
        globals()[name] = val
        return val
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
