"""
Authoritative DaveML 2.0.2 (ANSI/AIAA-S-119-2011) Layer-1 Pydantic v2 models.

Covers all 64 <!ELEMENT> declarations, 37 <!ATTLIST> declarations, and MathML 2.0
content markup in DAVEfunc.dtd, with full ID/IDREF integrity validation.
"""

from __future__ import annotations

import re
from enum import Enum
from math import isfinite
from typing import Any, Dict, List, Optional, Set, Tuple, Union

from lxml import etree
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from ...errors import DuplicateIdentifierError, ReferenceIntegrityError
from ..cpacs.base import SourceProvenance

DAVEML_NS = "http://daveml.org/2010/DAVEML"
XLINK_NS = "http://www.w3.org/1999/xlink"


class DaveMLBaseModel(BaseModel):
    """Lightweight Pydantic v2 base model for DaveML 2.0.2 Layer-1 structures."""

    source_provenance: Optional[SourceProvenance] = Field(default=None, exclude=True)

    model_config = ConfigDict(
        populate_by_name=True,
        validate_assignment=True,
        protected_namespaces=(),
    )


def parse_daveml_floats(raw: Union[str, List[float]]) -> List[float]:
    """Parse comma- or whitespace-separated floating-point numbers from DaveML text."""
    if isinstance(raw, list):
        vals = [float(x) for x in raw]
    elif isinstance(raw, str):
        tokens = [t for t in re.split(r"[\s,]+", raw.strip()) if t]
        vals = [float(t) for t in tokens]
    else:
        raise ValueError(f"Expected float list or numeric string, got {type(raw).__name__}")
    for x in vals:
        if not isfinite(x):
            raise ValueError(f"Non-finite value in DaveML numeric table: {x}")
    return vals


def format_daveml_floats(vals: List[float]) -> str:
    return ", ".join(repr(x) for x in vals)


# ==============================================================================
# Enumerations from DAVEfunc.dtd
# ==============================================================================


class ExtrapolateEnum(str, Enum):
    NEITHER = "neither"
    MIN = "min"
    MAX = "max"
    BOTH = "both"


class InterpolateEnum(str, Enum):
    DISCRETE = "discrete"
    FLOOR = "floor"
    CEILING = "ceiling"
    LINEAR = "linear"
    QUADRATIC_SPLINE = "quadraticSpline"
    CUBIC_SPLINE = "cubicSpline"


class ContactInfoType(str, Enum):
    ADDRESS = "address"
    PHONE = "phone"
    FAX = "fax"
    EMAIL = "email"
    INAME = "iname"
    WEB = "web"


class ContactLocation(str, Enum):
    PROFESSIONAL = "professional"
    PERSONAL = "personal"
    MOBILE = "mobile"


class UncertaintyEffect(str, Enum):
    ADDITIVE = "additive"
    MULTIPLICATIVE = "multiplicative"
    PERCENTAGE = "percentage"
    ABSOLUTE = "absolute"


# ==============================================================================
# Header, Metadata & Provenance Elements
# ==============================================================================


class ContactInfo(DaveMLBaseModel):
    value: str = ""
    contact_info_type: Optional[ContactInfoType] = Field(default=None, alias="contactInfoType")
    contact_location: Optional[ContactLocation] = Field(default=None, alias="contactLocation")


class Author(DaveMLBaseModel):
    name: str
    org: str
    xns: Optional[str] = None
    email: Optional[str] = None
    address: List[str] = Field(default_factory=list)
    contact_info: List[ContactInfo] = Field(default_factory=list, alias="contactInfo")

    @model_validator(mode="after")
    def _check_address_or_contact_info(self) -> Author:
        if self.address and self.contact_info:
            raise ValueError("DaveML author cannot specify both 'address' and 'contactInfo'.")
        return self


class Reference(DaveMLBaseModel):
    ref_id: str = Field(..., alias="refID")
    author: str
    title: str
    date: str
    classification: Optional[str] = None
    accession: Optional[str] = None
    href: Optional[str] = Field(default=None, alias="xlink:href")
    description: Optional[str] = None


class ExtraDocRef(DaveMLBaseModel):
    ref_id: str = Field(..., alias="refID")


class ModificationRecord(DaveMLBaseModel):
    mod_id: str = Field(..., alias="modID")
    date: str
    ref_id: Optional[str] = Field(default=None, alias="refID")
    author: List[Author] = Field(..., min_length=1)
    description: Optional[str] = None
    extra_doc_ref: List[ExtraDocRef] = Field(default_factory=list, alias="extraDocRef")


class DocumentRef(DaveMLBaseModel):
    ref_id: str = Field(..., alias="refID")
    doc_id: Optional[str] = Field(default=None, alias="docID")


class ModificationRef(DaveMLBaseModel):
    mod_id: str = Field(..., alias="modID")


class Provenance(DaveMLBaseModel):
    prov_id: Optional[str] = Field(default=None, alias="provID")
    author: List[Author] = Field(..., min_length=1)
    creation_date: str = Field(..., alias="creationDate")
    creation_date_deprecated_tag: Optional[str] = Field(
        default=None,
        exclude=True,
        description="Set to 'functionCreationDate' if imported from deprecated DTD element.",
    )
    document_ref: List[DocumentRef] = Field(default_factory=list, alias="documentRef")
    modification_ref: List[ModificationRef] = Field(default_factory=list, alias="modificationRef")
    description: Optional[str] = None


class ProvenanceRef(DaveMLBaseModel):
    prov_id: str = Field(..., alias="provID")


class FileHeader(DaveMLBaseModel):
    name: Optional[str] = None
    author: List[Author] = Field(..., min_length=1)
    creation_date: str = Field(..., alias="creationDate")
    creation_date_deprecated_tag: Optional[str] = Field(
        default=None,
        exclude=True,
        description="Set to 'fileCreationDate' if imported from deprecated DTD element.",
    )
    file_version: Optional[str] = Field(default=None, alias="fileVersion")
    description: Optional[str] = None
    reference: List[Reference] = Field(default_factory=list)
    modification_record: List[ModificationRecord] = Field(default_factory=list, alias="modificationRecord")
    provenance: List[Provenance] = Field(default_factory=list)


# ==============================================================================
# Mathematical & Uncertainty Elements
# ==============================================================================


class Calculation(DaveMLBaseModel):
    """Wraps MathML 2.0 <math> content markup preserved verbatim as canonical XML (c14n2)."""

    math_xml: str = Field(..., alias="math")

    @field_validator("math_xml")
    @classmethod
    def _validate_mathml_xml(cls, v: str) -> str:
        parser = etree.XMLParser(load_dtd=False, resolve_entities=False, no_network=True)
        try:
            root = etree.fromstring(v.encode("utf-8"), parser=parser)
        except etree.XMLSyntaxError as exc:
            raise ValueError(f"Calculation.math_xml is not well-formed XML: {exc}") from exc
        local = root.tag.split("}", 1)[1] if isinstance(root.tag, str) and "}" in root.tag else str(root.tag)
        if local != "math":
            raise ValueError(f"Calculation.math_xml root element must be <math>, got <{local}>.")
        return v


class CorrelatesWith(DaveMLBaseModel):
    var_id: str = Field(..., alias="varID")


class Correlation(DaveMLBaseModel):
    var_id: str = Field(..., alias="varID")
    corr_coef: float = Field(..., alias="corrCoef")

    @field_validator("corr_coef")
    @classmethod
    def _check_corr_coef(cls, v: float) -> float:
        if not isfinite(v) or not (-1.0 <= v <= 1.0):
            raise ValueError(f"Correlation.corr_coef must be finite and in [-1.0, 1.0], got {v}")
        return v


class VariableRef(DaveMLBaseModel):
    var_id: str = Field(..., alias="varID")


class DataTable(DaveMLBaseModel):
    values: List[float] = Field(default_factory=list)
    raw_comments: List[str] = Field(default_factory=list, exclude=True)

    @field_validator("values", mode="before")
    @classmethod
    def _parse_vals(cls, v: Any) -> List[float]:
        return parse_daveml_floats(v)


class Bounds(DaveMLBaseModel):
    """Mixed-content DaveML <bounds> supporting scalar text, dataTable, variableDef, or variableRef."""

    scalar_value: Optional[str] = None
    data_table: Optional[DataTable] = Field(default=None, alias="dataTable")
    variable_def: Optional[VariableDef] = Field(default=None, alias="variableDef")
    variable_ref: Optional[VariableRef] = Field(default=None, alias="variableRef")

    @model_validator(mode="after")
    def _check_non_empty(self) -> Bounds:
        if (
            self.scalar_value is None
            and self.data_table is None
            and self.variable_def is None
            and self.variable_ref is None
        ):
            raise ValueError("DaveML bounds must specify at least one of scalar_value, dataTable, variableDef, or variableRef.")
        return self


class NormalPDF(DaveMLBaseModel):
    num_sigmas: float = Field(..., alias="numSigmas")
    bounds: Bounds
    correlates_with: List[CorrelatesWith] = Field(default_factory=list, alias="correlatesWith")
    correlation: List[Correlation] = Field(default_factory=list)

    @field_validator("num_sigmas")
    @classmethod
    def _check_num_sigmas(cls, v: float) -> float:
        if not isfinite(v) or v <= 0.0:
            raise ValueError(f"NormalPDF.num_sigmas must be finite and > 0, got {v}")
        return v


class UniformPDF(DaveMLBaseModel):
    bounds: List[Bounds] = Field(..., min_length=1, max_length=2)


class Uncertainty(DaveMLBaseModel):
    effect: UncertaintyEffect
    normal_pdf: Optional[NormalPDF] = Field(default=None, alias="normalPDF")
    uniform_pdf: Optional[UniformPDF] = Field(default=None, alias="uniformPDF")

    @model_validator(mode="after")
    def _check_single_pdf(self) -> Uncertainty:
        if (self.normal_pdf is None) == (self.uniform_pdf is None):
            raise ValueError("DaveML uncertainty must specify exactly one of normalPDF or uniformPDF.")
        return self


# ==============================================================================
# Variables, Breakpoints, Tables & Functions
# ==============================================================================


class VariableDef(DaveMLBaseModel):
    name: str
    var_id: str = Field(..., alias="varID")
    units: str
    axis_system: Optional[str] = Field(default=None, alias="axisSystem")
    sign: Optional[str] = None
    alias: Optional[str] = None
    symbol: Optional[str] = None
    initial_value: Optional[float] = Field(default=None, alias="initialValue")
    min_value: Optional[float] = Field(default=None, alias="minValue")
    max_value: Optional[float] = Field(default=None, alias="maxValue")
    description: Optional[str] = None
    provenance: Optional[Provenance] = None
    provenance_ref: Optional[ProvenanceRef] = Field(default=None, alias="provenanceRef")
    calculation: Optional[Calculation] = None
    is_input: bool = Field(default=False, alias="isInput")
    is_control: bool = Field(default=False, alias="isControl")
    is_disturbance: bool = Field(default=False, alias="isDisturbance")
    is_state: bool = Field(default=False, alias="isState")
    is_state_deriv: bool = Field(default=False, alias="isStateDeriv")
    is_output: bool = Field(default=False, alias="isOutput")
    is_std_aiaa: bool = Field(default=False, alias="isStdAIAA")
    uncertainty: Optional[Uncertainty] = None

    @model_validator(mode="after")
    def _check_exclusives(self) -> VariableDef:
        if self.provenance is not None and self.provenance_ref is not None:
            raise ValueError("variableDef cannot have both provenance and provenanceRef.")
        if sum(1 for flag in (self.is_input, self.is_control, self.is_disturbance) if flag) > 1:
            raise ValueError("variableDef can specify at most one of isInput, isControl, or isDisturbance.")
        for fname, val in (
            ("initial_value", self.initial_value),
            ("min_value", self.min_value),
            ("max_value", self.max_value),
        ):
            if val is not None and not isfinite(val):
                raise ValueError(f"variableDef.{fname} must be finite, got {val}")
        if self.min_value is not None and self.max_value is not None and self.min_value > self.max_value:
            raise ValueError(f"variableDef min_value ({self.min_value}) > max_value ({self.max_value}).")
        return self


class BreakpointDef(DaveMLBaseModel):
    bp_id: str = Field(..., alias="bpID")
    name: Optional[str] = None
    units: Optional[str] = None
    description: Optional[str] = None
    bp_vals: List[float] = Field(..., alias="bpVals", min_length=1)

    @field_validator("bp_vals", mode="before")
    @classmethod
    def _parse_bp(cls, v: Any) -> List[float]:
        return parse_daveml_floats(v)


class BpRef(DaveMLBaseModel):
    bp_id: str = Field(..., alias="bpID")


class ConfidenceBound(DaveMLBaseModel):
    value: float

    @field_validator("value")
    @classmethod
    def _check_finite(cls, v: float) -> float:
        if not isfinite(v):
            raise ValueError(f"ConfidenceBound.value must be finite, got {v}")
        return v


class GriddedTableDef(DaveMLBaseModel):
    gt_id: str = Field(..., alias="gtID")
    name: Optional[str] = None
    units: Optional[str] = None
    description: Optional[str] = None
    provenance: Optional[Provenance] = None
    provenance_ref: Optional[ProvenanceRef] = Field(default=None, alias="provenanceRef")
    breakpoint_refs: List[BpRef] = Field(..., alias="breakpointRefs", min_length=1)
    uncertainty: Optional[Uncertainty] = None
    data_table: DataTable = Field(..., alias="dataTable")

    @model_validator(mode="after")
    def _check_provenance_exclusivity(self) -> GriddedTableDef:
        if self.provenance is not None and self.provenance_ref is not None:
            raise ValueError("griddedTableDef cannot have both provenance and provenanceRef.")
        return self


class GriddedTableRef(DaveMLBaseModel):
    gt_id: str = Field(..., alias="gtID")


class GriddedTable(DaveMLBaseModel):
    name: Optional[str] = None
    breakpoint_refs: List[BpRef] = Field(..., alias="breakpointRefs", min_length=1)
    confidence_bound: Optional[ConfidenceBound] = Field(default=None, alias="confidenceBound")
    data_table: DataTable = Field(..., alias="dataTable")


class DataPoint(DaveMLBaseModel):
    mod_id: Optional[str] = Field(default=None, alias="modID")
    values: List[float] = Field(..., min_length=1)

    @field_validator("values", mode="before")
    @classmethod
    def _parse_pt(cls, v: Any) -> List[float]:
        return parse_daveml_floats(v)


class UngriddedTableDef(DaveMLBaseModel):
    ut_id: str = Field(..., alias="utID")
    name: Optional[str] = None
    units: Optional[str] = None
    description: Optional[str] = None
    provenance: Optional[Provenance] = None
    provenance_ref: Optional[ProvenanceRef] = Field(default=None, alias="provenanceRef")
    uncertainty: Optional[Uncertainty] = None
    data_point: List[DataPoint] = Field(..., alias="dataPoint", min_length=1)

    @model_validator(mode="after")
    def _check_provenance_exclusivity(self) -> UngriddedTableDef:
        if self.provenance is not None and self.provenance_ref is not None:
            raise ValueError("ungriddedTableDef cannot have both provenance and provenanceRef.")
        return self


class UngriddedTableRef(DaveMLBaseModel):
    ut_id: str = Field(..., alias="utID")


class UngriddedTable(DaveMLBaseModel):
    name: Optional[str] = None
    confidence_bound: Optional[ConfidenceBound] = Field(default=None, alias="confidenceBound")
    data_point: List[DataPoint] = Field(..., alias="dataPoint", min_length=1)


class IndependentVarPts(DaveMLBaseModel):
    var_id: str = Field(..., alias="varID")
    name: Optional[str] = None
    units: Optional[str] = None
    sign: Optional[str] = None
    extrapolate: Optional[ExtrapolateEnum] = None
    interpolate: Optional[InterpolateEnum] = None
    values: List[float] = Field(..., min_length=1)

    @field_validator("values", mode="before")
    @classmethod
    def _parse_ivp(cls, v: Any) -> List[float]:
        return parse_daveml_floats(v)


class DependentVarPts(DaveMLBaseModel):
    var_id: str = Field(..., alias="varID")
    name: Optional[str] = None
    units: Optional[str] = None
    sign: Optional[str] = None
    values: List[float] = Field(..., min_length=1)

    @field_validator("values", mode="before")
    @classmethod
    def _parse_dvp(cls, v: Any) -> List[float]:
        return parse_daveml_floats(v)


class IndependentVarRef(DaveMLBaseModel):
    var_id: str = Field(..., alias="varID")
    min: Optional[float] = None
    max: Optional[float] = None
    extrapolate: Optional[ExtrapolateEnum] = None
    interpolate: Optional[InterpolateEnum] = None

    @model_validator(mode="after")
    def _check_bounds(self) -> IndependentVarRef:
        if self.min is not None and not isfinite(self.min):
            raise ValueError(f"IndependentVarRef.min must be finite, got {self.min}")
        if self.max is not None and not isfinite(self.max):
            raise ValueError(f"IndependentVarRef.max must be finite, got {self.max}")
        if self.min is not None and self.max is not None and self.min > self.max:
            raise ValueError(f"IndependentVarRef min ({self.min}) > max ({self.max}).")
        return self


class DependentVarRef(DaveMLBaseModel):
    var_id: str = Field(..., alias="varID")


class FunctionDefn(DaveMLBaseModel):
    name: Optional[str] = None
    gridded_table_ref: Optional[GriddedTableRef] = Field(default=None, alias="griddedTableRef")
    gridded_table_def: Optional[GriddedTableDef] = Field(default=None, alias="griddedTableDef")
    gridded_table: Optional[GriddedTable] = Field(default=None, alias="griddedTable")
    ungridded_table_ref: Optional[UngriddedTableRef] = Field(default=None, alias="ungriddedTableRef")
    ungridded_table_def: Optional[UngriddedTableDef] = Field(default=None, alias="ungriddedTableDef")
    ungridded_table: Optional[UngriddedTable] = Field(default=None, alias="ungriddedTable")

    @model_validator(mode="after")
    def _check_single_table(self) -> FunctionDefn:
        tables = (
            self.gridded_table_ref,
            self.gridded_table_def,
            self.gridded_table,
            self.ungridded_table_ref,
            self.ungridded_table_def,
            self.ungridded_table,
        )
        if sum(1 for t in tables if t is not None) != 1:
            raise ValueError("DaveML functionDefn must specify exactly one table element.")
        return self


class Function(DaveMLBaseModel):
    name: str
    description: Optional[str] = None
    provenance: Optional[Provenance] = None
    provenance_ref: Optional[ProvenanceRef] = Field(default=None, alias="provenanceRef")
    # Simple representation
    independent_var_pts: List[IndependentVarPts] = Field(default_factory=list, alias="independentVarPts")
    dependent_var_pts: Optional[DependentVarPts] = Field(default=None, alias="dependentVarPts")
    # Complex representation (dependentVarRef is singular 1..1 per DAVEfunc.dtd!)
    independent_var_ref: List[IndependentVarRef] = Field(default_factory=list, alias="independentVarRef")
    dependent_var_ref: Optional[DependentVarRef] = Field(default=None, alias="dependentVarRef")
    function_defn: Optional[FunctionDefn] = Field(default=None, alias="functionDefn")

    @model_validator(mode="after")
    def _check_representation(self) -> Function:
        if self.provenance is not None and self.provenance_ref is not None:
            raise ValueError("function cannot have both provenance and provenanceRef.")
        has_simple = bool(self.independent_var_pts) or self.dependent_var_pts is not None
        has_complex = bool(self.independent_var_ref) or self.dependent_var_ref is not None or self.function_defn is not None
        if has_simple and has_complex:
            raise ValueError("DaveML function cannot mix simple (VarPts) and complex (VarRef/functionDefn) forms.")
        if has_simple and not (self.independent_var_pts and self.dependent_var_pts is not None):
            raise ValueError("DaveML simple function requires independentVarPts+ and dependentVarPts.")
        if has_complex and not (self.independent_var_ref and self.dependent_var_ref is not None and self.function_defn is not None):
            raise ValueError("DaveML complex function requires independentVarRef+, dependentVarRef, and functionDefn.")
        if not (has_simple or has_complex):
            raise ValueError("DaveML function must specify either simple or complex representation.")
        return self


# ==============================================================================
# Verification / CheckData Elements
# ==============================================================================


class Signal(DaveMLBaseModel):
    signal_name: Optional[str] = Field(default=None, alias="signalName")
    signal_units: Optional[str] = Field(default=None, alias="signalUnits")
    var_id: Optional[str] = Field(default=None, alias="varID")
    signal_id: Optional[str] = Field(default=None, alias="signalID")
    signal_value: float = Field(..., alias="signalValue")
    tol: Optional[float] = None

    @model_validator(mode="after")
    def _check_signal_identity(self) -> Signal:
        if not isfinite(self.signal_value):
            raise ValueError(f"Signal.signal_value must be finite, got {self.signal_value}")
        if self.tol is not None and (not isfinite(self.tol) or self.tol < 0.0):
            raise ValueError(f"Signal.tol must be finite and >= 0, got {self.tol}")
        has_any_name_units = self.signal_name is not None or self.signal_units is not None
        has_both_name_units = self.signal_name is not None and self.signal_units is not None
        id_count = int(self.var_id is not None) + int(self.signal_id is not None)
        if has_any_name_units and not has_both_name_units:
            raise ValueError("DaveML signal must provide both signalName and signalUnits together.")
        if id_count > 1:
            raise ValueError("DaveML signal cannot specify both varID and signalID.")
        if has_both_name_units == (id_count == 1):
            raise ValueError("DaveML signal must specify either (signalName + signalUnits) or (varID | signalID).")
        return self


class StaticShot(DaveMLBaseModel):
    name: str
    ref_id: Optional[str] = Field(default=None, alias="refID")
    description: Optional[str] = None
    provenance: Optional[Provenance] = None
    provenance_ref: Optional[ProvenanceRef] = Field(default=None, alias="provenanceRef")
    check_inputs: List[Signal] = Field(default_factory=list, alias="checkInputs")
    internal_values: List[Signal] = Field(default_factory=list, alias="internalValues")
    check_outputs: List[Signal] = Field(..., alias="checkOutputs", min_length=1)

    @model_validator(mode="after")
    def _check_provenance_exclusivity(self) -> StaticShot:
        if self.provenance is not None and self.provenance_ref is not None:
            raise ValueError("staticShot cannot have both provenance and provenanceRef.")
        return self


class CheckData(DaveMLBaseModel):
    provenance: Optional[Provenance] = None
    provenance_ref: Optional[ProvenanceRef] = Field(default=None, alias="provenanceRef")
    static_shot: List[StaticShot] = Field(..., alias="staticShot", min_length=1)

    @model_validator(mode="after")
    def _check_provenance_exclusivity(self) -> CheckData:
        if self.provenance is not None and self.provenance_ref is not None:
            raise ValueError("checkData cannot have both provenance and provenanceRef.")
        return self


# ==============================================================================
# Root DAVEfunc Document with Full ID/IDREF Integrity Validation
# ==============================================================================


class DaveMLDocument(DaveMLBaseModel):
    """Root ANSI/AIAA-S-119-2011 DAVEfunc document model."""

    xmlns: str = Field(default=DAVEML_NS)
    file_header: FileHeader = Field(..., alias="fileHeader")
    variable_def: List[VariableDef] = Field(..., alias="variableDef", min_length=1)
    breakpoint_def: List[BreakpointDef] = Field(default_factory=list, alias="breakpointDef")
    gridded_table_def: List[GriddedTableDef] = Field(default_factory=list, alias="griddedTableDef")
    ungridded_table_def: List[UngriddedTableDef] = Field(default_factory=list, alias="ungriddedTableDef")
    function: List[Function] = Field(default_factory=list)
    check_data: Optional[CheckData] = Field(default=None, alias="checkData")

    def validate_id_references(self) -> Dict[str, Set[str]]:
        """
        Validate XML ID uniqueness and IDREF referential integrity across the entire DAVEfunc model.
        Raises DuplicateIdentifierError or ReferenceIntegrityError on violations.
        """
        ids: Dict[str, Set[str]] = {
            "varID": set(),
            "bpID": set(),
            "gtID": set(),
            "utID": set(),
            "refID": set(),
            "modID": set(),
            "provID": set(),
        }
        all_ids: Set[str] = set()
        duplicates: List[str] = []
        refs: List[Tuple[str, str]] = []

        def _reg(kind: str, val: Optional[str]) -> None:
            if not val:
                return
            if val in all_ids:
                duplicates.append(val)
            all_ids.add(val)
            ids[kind].add(val)

        def _reg_prov(p: Optional[Provenance], pref: Optional[ProvenanceRef]) -> None:
            if p is not None:
                _reg("provID", p.prov_id)
                for dr in p.document_ref:
                    refs.append(("refID", dr.ref_id))
                for mr in p.modification_ref:
                    refs.append(("modID", mr.mod_id))
            if pref is not None:
                refs.append(("provID", pref.prov_id))

        def _reg_bounds(b: Bounds) -> None:
            if b.variable_ref is not None:
                refs.append(("varID", b.variable_ref.var_id))
            if b.variable_def is not None:
                _reg_var(b.variable_def)

        def _reg_uncertainty(u: Optional[Uncertainty]) -> None:
            if u is None:
                return
            if u.normal_pdf is not None:
                _reg_bounds(u.normal_pdf.bounds)
                for cw in u.normal_pdf.correlates_with:
                    refs.append(("varID", cw.var_id))
                for corr in u.normal_pdf.correlation:
                    refs.append(("varID", corr.var_id))
            if u.uniform_pdf is not None:
                for b in u.uniform_pdf.bounds:
                    _reg_bounds(b)

        def _reg_var(v: VariableDef) -> None:
            _reg("varID", v.var_id)
            _reg_prov(v.provenance, v.provenance_ref)
            _reg_uncertainty(v.uncertainty)

        # Header IDs
        for r in self.file_header.reference:
            _reg("refID", r.ref_id)
        for m in self.file_header.modification_record:
            _reg("modID", m.mod_id)
            if m.ref_id:
                refs.append(("refID", m.ref_id))
            for edr in m.extra_doc_ref:
                refs.append(("refID", edr.ref_id))
        for p in self.file_header.provenance:
            _reg_prov(p, None)

        # VariableDefs
        for v in self.variable_def:
            _reg_var(v)

        # BreakpointDefs
        for b in self.breakpoint_def:
            _reg("bpID", b.bp_id)

        # GriddedTableDefs
        for g in self.gridded_table_def:
            _reg("gtID", g.gt_id)
            _reg_prov(g.provenance, g.provenance_ref)
            _reg_uncertainty(g.uncertainty)
            for bpr in g.breakpoint_refs:
                refs.append(("bpID", bpr.bp_id))

        # UngriddedTableDefs
        for u in self.ungridded_table_def:
            _reg("utID", u.ut_id)
            _reg_prov(u.provenance, u.provenance_ref)
            _reg_uncertainty(u.uncertainty)
            for dp in u.data_point:
                if dp.mod_id:
                    refs.append(("modID", dp.mod_id))

        # Functions
        for fn in self.function:
            _reg_prov(fn.provenance, fn.provenance_ref)
            for ivp in fn.independent_var_pts:
                refs.append(("varID", ivp.var_id))
            if fn.dependent_var_pts:
                refs.append(("varID", fn.dependent_var_pts.var_id))
            for ivr in fn.independent_var_ref:
                refs.append(("varID", ivr.var_id))
            if fn.dependent_var_ref:
                refs.append(("varID", fn.dependent_var_ref.var_id))
            if fn.function_defn:
                fd = fn.function_defn
                if fd.gridded_table_ref:
                    refs.append(("gtID", fd.gridded_table_ref.gt_id))
                if fd.gridded_table_def:
                    _reg("gtID", fd.gridded_table_def.gt_id)
                    _reg_prov(fd.gridded_table_def.provenance, fd.gridded_table_def.provenance_ref)
                    _reg_uncertainty(fd.gridded_table_def.uncertainty)
                    for bpr in fd.gridded_table_def.breakpoint_refs:
                        refs.append(("bpID", bpr.bp_id))
                if fd.gridded_table:
                    for bpr in fd.gridded_table.breakpoint_refs:
                        refs.append(("bpID", bpr.bp_id))
                if fd.ungridded_table_ref:
                    refs.append(("utID", fd.ungridded_table_ref.ut_id))
                if fd.ungridded_table_def:
                    _reg("utID", fd.ungridded_table_def.ut_id)
                    _reg_prov(fd.ungridded_table_def.provenance, fd.ungridded_table_def.provenance_ref)
                    _reg_uncertainty(fd.ungridded_table_def.uncertainty)
                    for dp in fd.ungridded_table_def.data_point:
                        if dp.mod_id:
                            refs.append(("modID", dp.mod_id))
                if fd.ungridded_table:
                    for dp in fd.ungridded_table.data_point:
                        if dp.mod_id:
                            refs.append(("modID", dp.mod_id))

        # CheckData
        if self.check_data:
            _reg_prov(self.check_data.provenance, self.check_data.provenance_ref)
            for ss in self.check_data.static_shot:
                _reg_prov(ss.provenance, ss.provenance_ref)
                if ss.ref_id:
                    refs.append(("refID", ss.ref_id))
                for sig in (*ss.check_inputs, *ss.internal_values, *ss.check_outputs):
                    if sig.var_id:
                        refs.append(("varID", sig.var_id))
                    if sig.signal_id:
                        refs.append(("varID", sig.signal_id))

        if duplicates:
            raise DuplicateIdentifierError(sorted(set(duplicates)), standard="DaveML")

        missing = sorted({f"{kind}:{val}" for kind, val in refs if val not in ids[kind]})
        if missing:
            raise ReferenceIntegrityError(missing, standard="DaveML")

        return ids


Bounds.model_rebuild()
NormalPDF.model_rebuild()
UniformPDF.model_rebuild()
Uncertainty.model_rebuild()
VariableDef.model_rebuild()
DaveMLDocument.model_rebuild()
