"""
CPACS 3.5.1 simpleTypes and simpleContent primitive/vector/array base models.

Provides both 100% lossless XML attribute preservation (uID, mapType, externalData*,
uncertainty, symmetry, relationalOperator, etc.) and ergonomic Python/JSON validation
(accepting plain float/int/bool/str/list[float] as well as full attribute dicts).
"""

from __future__ import annotations

from datetime import date as DateType
from datetime import datetime as DateTimeType
from datetime import time as TimeType
from enum import Enum
from math import isfinite
from typing import Any, List, Optional, Union

from pydantic import Field, field_validator, model_validator

from .base import CPACSBaseModel


# ==============================================================================
# Named XSD simpleTypes (8 total in CPACS 3.5.1)
# ==============================================================================


class AtaChapterListType(str, Enum):
    ATA21 = "ata21"
    ATA22 = "ata22"
    ATA23 = "ata23"
    ATA24 = "ata24"
    ATA25 = "ata25"
    ATA26 = "ata26"
    ATA27 = "ata27"
    ATA28 = "ata28"
    ATA29 = "ata29"
    ATA30 = "ata30"
    ATA31 = "ata31"
    ATA32 = "ata32"
    ATA33 = "ata33"
    ATA34 = "ata34"
    ATA49 = "ata49"


class GeometryRepresentationType(str, Enum):
    PHYSICAL = "physical"
    ENVELOPE = "envelope"
    PLACEHOLDER = "placeholder"


class IndividualSystemCategoriesType(str, Enum):
    GENERIC = "generic"


class LoftContinuityType(str, Enum):
    C0 = "C0"
    C2 = "C2"


class SpeciesTypeType(str, Enum):
    AIR = "Air"
    OXYGEN = "Oxygen"
    NITROGEN = "Nitrogen"
    METHANE = "Methane"


class SymmetryXyXzYzType(str, Enum):
    NONE = "none"
    INHERIT = "inherit"
    X_Y_PLANE = "x-y-plane"
    X_Z_PLANE = "x-z-plane"
    Y_Z_PLANE = "y-z-plane"


class UncertaintyFunctionType(str, Enum):
    GAUSSIAN_NORMAL_DISTRIBUTION = "GaussianNormalDistribution"
    EXPONENTIAL_DISTRIBUTION = "ExponentialDistribution"


SystemTypeType = Union[IndividualSystemCategoriesType, AtaChapterListType, str]


# ==============================================================================
# Common CPACS simpleContent / complexBaseType helpers
# ==============================================================================


class ComplexBaseType(CPACSBaseModel):
    """Base type extended by 1,050 CPACS 3.5.1 complexTypes."""

    external_data_directory: Optional[str] = Field(
        default=None,
        alias="externalDataDirectory",
        json_schema_extra={"xml_kind": "attribute", "xml_name": "externalDataDirectory"},
    )
    external_file_name: Optional[str] = Field(
        default=None,
        alias="externalFileName",
        json_schema_extra={"xml_kind": "attribute", "xml_name": "externalFileName"},
    )
    external_data_node_path: Optional[str] = Field(
        default=None,
        alias="externalDataNodePath",
        json_schema_extra={"xml_kind": "attribute", "xml_name": "externalDataNodePath"},
    )


class _SimpleContentBase(CPACSBaseModel):
    """Mixin for CPACS simpleContent types supporting scalar shorthand or dict with XML attrs."""

    external_data_directory: Optional[str] = Field(
        default=None,
        alias="externalDataDirectory",
        json_schema_extra={"xml_kind": "attribute", "xml_name": "externalDataDirectory"},
    )
    external_file_name: Optional[str] = Field(
        default=None,
        alias="externalFileName",
        json_schema_extra={"xml_kind": "attribute", "xml_name": "externalFileName"},
    )
    external_data_node_path: Optional[str] = Field(
        default=None,
        alias="externalDataNodePath",
        json_schema_extra={"xml_kind": "attribute", "xml_name": "externalDataNodePath"},
    )
    u_id: Optional[str] = Field(
        default=None,
        alias="uID",
        json_schema_extra={"xml_kind": "attribute", "xml_name": "uID"},
    )

    @model_validator(mode="before")
    @classmethod
    def _coerce_scalar_shorthand(cls, data: Any) -> Any:
        if not isinstance(data, dict) and not isinstance(data, CPACSBaseModel):
            return {"value": data}
        return data


def _parse_semicolon_floats(v: Any) -> List[float]:
    if isinstance(v, list):
        out: List[float] = []
        for x in v:
            if isinstance(x, bool):
                raise ValueError(f"Boolean value is not a valid CPACS float: {x!r}")
            out.append(float(x))
    elif isinstance(v, str):
        tokens = [t.strip() for t in v.replace("\n", ";").split(";") if t.strip()]
        out = [float(t) for t in tokens]
    else:
        raise ValueError(f"Expected semicolon-delimited string or list of floats, got {type(v).__name__}")
    for x in out:
        if not isfinite(x):
            raise ValueError(f"Non-finite float value in CPACS vector: {x}")
    return out


def _parse_semicolon_ints(v: Any) -> List[int]:
    if isinstance(v, list):
        out: List[int] = []
        for x in v:
            if isinstance(x, bool) or isinstance(x, float):
                raise ValueError(f"Non-integer value in CPACS int vector: {x!r}")
            out.append(int(x))
        return out
    if isinstance(v, str):
        tokens = [t.strip() for t in v.replace("\n", ";").split(";") if t.strip()]
        return [int(t) for t in tokens]
    raise ValueError(f"Expected semicolon-delimited string or list of ints, got {type(v).__name__}")


def _parse_semicolon_strings(v: Any) -> List[str]:
    if isinstance(v, list):
        return [str(x) for x in v]
    if isinstance(v, str):
        return [t.strip() for t in v.split(";") if t.strip()]
    raise ValueError(f"Expected semicolon-delimited string or list of strings, got {type(v).__name__}")


# ==============================================================================
# All 22 CPACS 3.5.1 simpleContent complexTypes
# ==============================================================================


class DoubleBaseType(_SimpleContentBase):
    value: float = Field(..., json_schema_extra={"xml_kind": "text"})
    uncertainty_function_name: Optional[str] = Field(
        default=None, alias="uncertaintyFunctionName", json_schema_extra={"xml_kind": "attribute", "xml_name": "uncertaintyFunctionName"}
    )
    mu: Optional[float] = Field(default=None, alias="mu", json_schema_extra={"xml_kind": "attribute", "xml_name": "mu"})
    delta: Optional[float] = Field(default=None, alias="delta", json_schema_extra={"xml_kind": "attribute", "xml_name": "delta"})
    a: Optional[float] = Field(default=None, alias="a", json_schema_extra={"xml_kind": "attribute", "xml_name": "a"})
    b: Optional[float] = Field(default=None, alias="b", json_schema_extra={"xml_kind": "attribute", "xml_name": "b"})
    c: Optional[float] = Field(default=None, alias="c", json_schema_extra={"xml_kind": "attribute", "xml_name": "c"})
    v: Optional[float] = Field(default=None, alias="v", json_schema_extra={"xml_kind": "attribute", "xml_name": "v"})
    w: Optional[float] = Field(default=None, alias="w", json_schema_extra={"xml_kind": "attribute", "xml_name": "w"})

    @field_validator("value", mode="before")
    @classmethod
    def _reject_bool_float(cls, val: Any) -> Any:
        if isinstance(val, bool):
            raise ValueError(f"CPACS double value cannot be a boolean: {val!r}")
        return val

    @field_validator("value", "mu", "delta", "a", "b", "c", "v", "w")
    @classmethod
    def _check_finite(cls, val: Optional[float]) -> Optional[float]:
        if val is not None and not isfinite(val):
            raise ValueError(f"CPACS double value must be finite, got {val}")
        return val


class PosExcl0DoubleBaseType(DoubleBaseType):
    @field_validator("value")
    @classmethod
    def _check_positive(cls, val: float) -> float:
        if val <= 0.0:
            raise ValueError(f"CPACS posExcl0DoubleBaseType must be > 0, got {val}")
        return val


class DoubleConstraintBaseType(DoubleBaseType):
    relational_operator: Optional[str] = Field(
        default=None, alias="relationalOperator", json_schema_extra={"xml_kind": "attribute", "xml_name": "relationalOperator"}
    )


class IntegerBaseType(_SimpleContentBase):
    value: int = Field(..., json_schema_extra={"xml_kind": "text"})

    @field_validator("value", mode="before")
    @classmethod
    def _reject_bool_int(cls, val: Any) -> Any:
        if isinstance(val, bool):
            raise ValueError(f"CPACS integer value cannot be a boolean: {val!r}")
        return val


class PosExcl0IntBaseType(IntegerBaseType):
    @field_validator("value")
    @classmethod
    def _check_positive_int(cls, val: int) -> int:
        if val <= 0:
            raise ValueError(f"CPACS posExcl0IntBaseType must be > 0, got {val}")
        return val


class BooleanBaseType(_SimpleContentBase):
    value: bool = Field(..., json_schema_extra={"xml_kind": "text"})

    @field_validator("value", mode="before")
    @classmethod
    def _coerce_xml_bool(cls, val: Any) -> Any:
        if isinstance(val, str):
            low = val.strip().lower()
            if low in ("true", "1"):
                return True
            if low in ("false", "0"):
                return False
        return val


class StringBaseType(_SimpleContentBase):
    value: str = Field(default="", json_schema_extra={"xml_kind": "text"})


class StringUIDBaseType(StringBaseType):
    is_link: Optional[str] = Field(
        default="True", alias="isLink", json_schema_extra={"xml_kind": "attribute", "xml_name": "isLink"}
    )


class DateBaseType(_SimpleContentBase):
    value: Union[DateType, str] = Field(..., json_schema_extra={"xml_kind": "text"})


class DateTimeBaseType(_SimpleContentBase):
    value: Union[DateTimeType, str] = Field(..., json_schema_extra={"xml_kind": "text"})


class TimeBaseType(_SimpleContentBase):
    value: Union[TimeType, str] = Field(..., json_schema_extra={"xml_kind": "text"})


class TimeConstraintBaseType(TimeBaseType):
    relational_operator: Optional[str] = Field(
        default=None, alias="relationalOperator", json_schema_extra={"xml_kind": "attribute", "xml_name": "relationalOperator"}
    )


class DoubleVectorBaseType(_SimpleContentBase):
    value: List[float] = Field(default_factory=list, json_schema_extra={"xml_kind": "text", "xml_sep": ";"})
    map_type: Optional[str] = Field(
        default="vector", alias="mapType", json_schema_extra={"xml_kind": "attribute", "xml_name": "mapType"}
    )

    @field_validator("value", mode="before")
    @classmethod
    def _parse_vec(cls, val: Any) -> List[float]:
        return _parse_semicolon_floats(val)

    def to_cpacs_string(self) -> str:
        return ";".join(repr(x) for x in self.value)


class DoubleVectorConstraintBaseType(DoubleVectorBaseType):
    relational_operator: Optional[str] = Field(
        default=None, alias="relationalOperator", json_schema_extra={"xml_kind": "attribute", "xml_name": "relationalOperator"}
    )


class DoubleArrayBaseType(DoubleVectorBaseType):
    map_type: Optional[str] = Field(
        default="array", alias="mapType", json_schema_extra={"xml_kind": "attribute", "xml_name": "mapType"}
    )


class PosIntVectorBaseType(_SimpleContentBase):
    value: List[int] = Field(default_factory=list, json_schema_extra={"xml_kind": "text", "xml_sep": ";"})
    map_type: Optional[str] = Field(
        default="vector", alias="mapType", json_schema_extra={"xml_kind": "attribute", "xml_name": "mapType"}
    )

    @field_validator("value", mode="before")
    @classmethod
    def _parse_int_vec(cls, val: Any) -> List[int]:
        out = _parse_semicolon_ints(val)
        if any(x <= 0 for x in out):
            raise ValueError("CPACS posIntVectorBaseType values must all be > 0")
        return out

    def to_cpacs_string(self) -> str:
        return ";".join(str(x) for x in self.value)


class StringVectorBaseType(_SimpleContentBase):
    value: List[str] = Field(default_factory=list, json_schema_extra={"xml_kind": "text", "xml_sep": ";"})
    map_type: Optional[str] = Field(
        default="vector", alias="mapType", json_schema_extra={"xml_kind": "attribute", "xml_name": "mapType"}
    )

    @field_validator("value", mode="before")
    @classmethod
    def _parse_str_vec(cls, val: Any) -> List[str]:
        return _parse_semicolon_strings(val)

    def to_cpacs_string(self) -> str:
        return ";".join(self.value)


class StringArrayBaseType(StringVectorBaseType):
    map_type: Optional[str] = Field(
        default="array", alias="mapType", json_schema_extra={"xml_kind": "attribute", "xml_name": "mapType"}
    )


class AtmosphericModelType(StringBaseType):
    pass


class LinkToFileType(StringBaseType):
    format: Optional[str] = Field(
        default=None, alias="format", json_schema_extra={"xml_kind": "attribute", "xml_name": "format"}
    )


class RequirementClassificationType(StringBaseType):
    pass


class SpeedDesignatorsType(StringBaseType):
    pass


# Ergonomic aliases for domain/user code
CPACSDouble = DoubleBaseType
CPACSString = StringBaseType
CPACSInt = IntegerBaseType
CPACSBool = BooleanBaseType
CPACSStringUID = StringUIDBaseType
CPACSVector = DoubleVectorBaseType


PRIMITIVE_TYPE_MAP = {
    # XSD built-ins
    "xsd:string": "str",
    "xsd:double": "float",
    "xsd:float": "float",
    "xsd:integer": "int",
    "xsd:int": "int",
    "xsd:positiveInteger": "int",
    "xsd:nonNegativeInteger": "int",
    "xsd:boolean": "bool",
    "xsd:date": "Union[DateType, str]",
    "xsd:dateTime": "Union[DateTimeType, str]",
    "xsd:time": "Union[TimeType, str]",
    "xsd:ID": "str",
    "xsd:IDREF": "str",
    "xsd:anyURI": "str",
    "xsd:decimal": "float",
    # Named simpleTypes
    "ataChapterListType": "AtaChapterListType",
    "geometryRepresentationType": "GeometryRepresentationType",
    "individualSystemCategoriesType": "IndividualSystemCategoriesType",
    "loftContinuityType": "LoftContinuityType",
    "speciesTypeType": "SpeciesTypeType",
    "symmetryXyXzYzType": "SymmetryXyXzYzType",
    "systemTypeType": "SystemTypeType",
    "uncertaintyFunctionType": "UncertaintyFunctionType",
    # Named simpleContent complexTypes (22)
    "complexBaseType": "ComplexBaseType",
    "doubleBaseType": "DoubleBaseType",
    "posExcl0DoubleBaseType": "PosExcl0DoubleBaseType",
    "doubleConstraintBaseType": "DoubleConstraintBaseType",
    "integerBaseType": "IntegerBaseType",
    "posExcl0IntBaseType": "PosExcl0IntBaseType",
    "booleanBaseType": "BooleanBaseType",
    "stringBaseType": "StringBaseType",
    "stringUIDBaseType": "StringUIDBaseType",
    "dateBaseType": "DateBaseType",
    "dateTimeBaseType": "DateTimeBaseType",
    "timeBaseType": "TimeBaseType",
    "timeConstraintBaseType": "TimeConstraintBaseType",
    "doubleVectorBaseType": "DoubleVectorBaseType",
    "doubleVectorConstraintBaseType": "DoubleVectorConstraintBaseType",
    "doubleArrayBaseType": "DoubleArrayBaseType",
    "posIntVectorBaseType": "PosIntVectorBaseType",
    "stringVectorBaseType": "StringVectorBaseType",
    "stringArrayBaseType": "StringArrayBaseType",
    "atmosphericModelType": "AtmosphericModelType",
    "linkToFileType": "LinkToFileType",
    "requirementClassificationType": "RequirementClassificationType",
    "speedDesignatorsType": "SpeedDesignatorsType",
}

__all__ = [
    "AtaChapterListType",
    "AtmosphericModelType",
    "BooleanBaseType",
    "CPACSBool",
    "CPACSDouble",
    "CPACSInt",
    "CPACSString",
    "CPACSStringUID",
    "CPACSVector",
    "ComplexBaseType",
    "DateBaseType",
    "DateTimeBaseType",
    "DoubleArrayBaseType",
    "DoubleBaseType",
    "DoubleConstraintBaseType",
    "DoubleVectorBaseType",
    "DoubleVectorConstraintBaseType",
    "GeometryRepresentationType",
    "IndividualSystemCategoriesType",
    "IntegerBaseType",
    "LinkToFileType",
    "LoftContinuityType",
    "PRIMITIVE_TYPE_MAP",
    "PosExcl0DoubleBaseType",
    "PosExcl0IntBaseType",
    "PosIntVectorBaseType",
    "RequirementClassificationType",
    "SpeciesTypeType",
    "SpeedDesignatorsType",
    "StringArrayBaseType",
    "StringBaseType",
    "StringUIDBaseType",
    "StringVectorBaseType",
    "SymmetryXyXzYzType",
    "SystemTypeType",
    "TimeBaseType",
    "TimeConstraintBaseType",
    "UncertaintyFunctionType",
]
