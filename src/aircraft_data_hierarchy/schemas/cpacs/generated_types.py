"""Auto-generated CPACS 3.5.1 Pydantic v2 Layer-1 models (1076 complexTypes + inline types). Do not edit manually; regenerate via scripts/generate_cpacs_models.py."""

from __future__ import annotations

from datetime import date as DateType, datetime as DateTimeType, time as TimeType  # noqa: F401
from typing import Any, List, Literal, Optional, Union  # noqa: F401
from pydantic import Field

from .base import CPACSBaseModel
from .primitives import (
    AtaChapterListType,
    AtmosphericModelType,
    BooleanBaseType,
    ComplexBaseType,
    DateBaseType,
    DateTimeBaseType,
    DoubleArrayBaseType,
    DoubleBaseType,
    DoubleConstraintBaseType,
    DoubleVectorBaseType,
    DoubleVectorConstraintBaseType,
    GeometryRepresentationType,
    IndividualSystemCategoriesType,  # noqa: F401
    IntegerBaseType,
    LinkToFileType,
    LoftContinuityType,
    PosExcl0DoubleBaseType,
    PosExcl0IntBaseType,
    PosIntVectorBaseType,
    RequirementClassificationType,
    SpeciesTypeType,
    SpeedDesignatorsType,
    StringArrayBaseType,
    StringBaseType,
    StringUIDBaseType,
    StringVectorBaseType,
    SymmetryXyXzYzType,
    SystemTypeType,
    TimeBaseType,
    TimeConstraintBaseType,
    UncertaintyFunctionType,  # noqa: F401
)

class ActuatorAttachmentType(ComplexBaseType):
    """CPACS 3.5.1 actuatorAttachmentType. """
    eta_control_surface: DoubleBaseType = Field(..., alias='etaControlSurface', json_schema_extra={"xml_kind": "element", "xml_name": 'etaControlSurface'})
    parent_attachment: ActuatorParentAttachmentType = Field(..., alias='parentAttachment', json_schema_extra={"xml_kind": "element", "xml_name": 'parentAttachment'})
    control_surface_attachment: ActuatorControlSurfaceAttachmentType = Field(..., alias='controlSurfaceAttachment', json_schema_extra={"xml_kind": "element", "xml_name": 'controlSurfaceAttachment'})

class ActuatorControlSurfaceAttachmentType(ComplexBaseType):
    """CPACS 3.5.1 actuatorControlSurfaceAttachmentType. """
    parent_xsi: DoubleBaseType = Field(..., alias='parentXsi', json_schema_extra={"xml_kind": "element", "xml_name": 'parentXsi'})
    parent_height: DoubleBaseType = Field(..., alias='parentHeight', json_schema_extra={"xml_kind": "element", "xml_name": 'parentHeight'})
    material: MaterialDefinitionType = Field(..., alias='material', json_schema_extra={"xml_kind": "element", "xml_name": 'material'})

class ActuatorFuselageWingAttachmentType(ComplexBaseType):
    """CPACS 3.5.1 actuatorFuselageWingAttachmentType. """
    ref_point: EtaXsiRelHeightPointType = Field(..., alias='refPoint', json_schema_extra={"xml_kind": "element", "xml_name": 'refPoint'})
    material: MaterialDefinitionType = Field(..., alias='material', json_schema_extra={"xml_kind": "element", "xml_name": 'material'})

class ActuatorFuselageWingType(ComplexBaseType):
    """CPACS 3.5.1 actuatorFuselageWingType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    actuator_uid: StringUIDBaseType = Field(..., alias='actuatorUID', json_schema_extra={"xml_kind": "element", "xml_name": 'actuatorUID'})
    fuselage_attachment: PointXYZType = Field(..., alias='fuselageAttachment', json_schema_extra={"xml_kind": "element", "xml_name": 'fuselageAttachment'})
    wing_attachment: ActuatorFuselageWingAttachmentType = Field(..., alias='wingAttachment', json_schema_extra={"xml_kind": "element", "xml_name": 'wingAttachment'})

class ActuatorParentAttachmentType(ComplexBaseType):
    """CPACS 3.5.1 actuatorParentAttachmentType. """
    parent_xsi: DoubleBaseType = Field(..., alias='parentXsi', json_schema_extra={"xml_kind": "element", "xml_name": 'parentXsi'})
    parent_height: DoubleBaseType = Field(..., alias='parentHeight', json_schema_extra={"xml_kind": "element", "xml_name": 'parentHeight'})
    material: MaterialDefinitionType = Field(..., alias='material', json_schema_extra={"xml_kind": "element", "xml_name": 'material'})

class ActuatorsFuselageWingType(ComplexBaseType):
    """CPACS 3.5.1 actuatorsFuselageWingType. """
    actuator: List[ActuatorFuselageWingType] = Field(default_factory=list, alias='actuator', json_schema_extra={"xml_kind": "element", "xml_name": 'actuator'})

class AeroCaseAeroDataType(ComplexBaseType):
    """CPACS 3.5.1 aeroCaseAeroDataType. """
    angle_of_attack: DoubleBaseType = Field(..., alias='angleOfAttack', json_schema_extra={"xml_kind": "element", "xml_name": 'angleOfAttack'})
    angle_of_sideslip: DoubleBaseType = Field(..., alias='angleOfSideslip', json_schema_extra={"xml_kind": "element", "xml_name": 'angleOfSideslip'})
    vehicle: Optional[AeroDataVehicleType] = Field(default=None, alias='vehicle', json_schema_extra={"xml_kind": "element", "xml_name": 'vehicle'})
    components: Optional[AeroDataComponentsType] = Field(default=None, alias='components', json_schema_extra={"xml_kind": "element", "xml_name": 'components'})

class AeroCaseCoefficientsType(ComplexBaseType):
    """CPACS 3.5.1 aeroCaseCoefficientsType. """
    cd: Optional[DoubleVectorBaseType] = Field(default=None, alias='cd', json_schema_extra={"xml_kind": "element", "xml_name": 'cd'})
    cs: Optional[DoubleVectorBaseType] = Field(default=None, alias='cs', json_schema_extra={"xml_kind": "element", "xml_name": 'cs'})
    cl: Optional[DoubleVectorBaseType] = Field(default=None, alias='cl', json_schema_extra={"xml_kind": "element", "xml_name": 'cl'})
    cmd: Optional[DoubleVectorBaseType] = Field(default=None, alias='cmd', json_schema_extra={"xml_kind": "element", "xml_name": 'cmd'})
    cms: Optional[DoubleVectorBaseType] = Field(default=None, alias='cms', json_schema_extra={"xml_kind": "element", "xml_name": 'cms'})
    cml: Optional[DoubleVectorBaseType] = Field(default=None, alias='cml', json_schema_extra={"xml_kind": "element", "xml_name": 'cml'})
    drag_contributions: Optional[DragContributionsType] = Field(default=None, alias='dragContributions', json_schema_extra={"xml_kind": "element", "xml_name": 'dragContributions'})

class AeroCaseSpecificationType(CPACSBaseModel):
    """CPACS 3.5.1 aeroCaseSpecificationType. """
    environment: EnvironmentType = Field(..., alias='environment', json_schema_extra={"xml_kind": "element", "xml_name": 'environment'})
    altitude: DoubleBaseType = Field(..., alias='altitude', json_schema_extra={"xml_kind": "element", "xml_name": 'altitude'})
    mach_number: DoubleBaseType = Field(..., alias='machNumber', json_schema_extra={"xml_kind": "element", "xml_name": 'machNumber'})
    angle_of_sideslip: DoubleBaseType = Field(..., alias='angleOfSideslip', json_schema_extra={"xml_kind": "element", "xml_name": 'angleOfSideslip'})
    angle_of_attack: Optional[DoubleBaseType] = Field(default=None, alias='angleOfAttack', json_schema_extra={"xml_kind": "element", "xml_name": 'angleOfAttack'})
    target_cl: Optional[DoubleBaseType] = Field(default=None, alias='targetCl', json_schema_extra={"xml_kind": "element", "xml_name": 'targetCl'})
    p_star: Optional[DoubleBaseType] = Field(default=None, alias='pStar', json_schema_extra={"xml_kind": "element", "xml_name": 'pStar'})
    q_star: Optional[DoubleBaseType] = Field(default=None, alias='qStar', json_schema_extra={"xml_kind": "element", "xml_name": 'qStar'})
    r_star: Optional[DoubleBaseType] = Field(default=None, alias='rStar', json_schema_extra={"xml_kind": "element", "xml_name": 'rStar'})
    configuration: Optional[ConfigurationType] = Field(default=None, alias='configuration', json_schema_extra={"xml_kind": "element", "xml_name": 'configuration'})
    weight_and_balance_uid: Optional[StringUIDBaseType] = Field(default=None, alias='weightAndBalanceUID', json_schema_extra={"xml_kind": "element", "xml_name": 'weightAndBalanceUID'})

class AeroCaseType(ComplexBaseType):
    """CPACS 3.5.1 aeroCaseType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    specification: AeroCaseSpecificationType = Field(..., alias='specification', json_schema_extra={"xml_kind": "element", "xml_name": 'specification'})
    aero_data: Optional[AeroCaseAeroDataType] = Field(default=None, alias='aeroData', json_schema_extra={"xml_kind": "element", "xml_name": 'aeroData'})

class AeroCasesType(ComplexBaseType):
    """CPACS 3.5.1 aeroCasesType. """
    aero_case: List[AeroCaseType] = Field(default_factory=list, alias='aeroCase', json_schema_extra={"xml_kind": "element", "xml_name": 'aeroCase'})

class AeroDataComponentType(ComplexBaseType):
    """CPACS 3.5.1 aeroDataComponentType. """
    component_uid: StringUIDBaseType = Field(..., alias='componentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'componentUID'})
    coefficients: AeroCaseCoefficientsType = Field(..., alias='coefficients', json_schema_extra={"xml_kind": "element", "xml_name": 'coefficients'})

class AeroDataComponentsType(ComplexBaseType):
    """CPACS 3.5.1 aeroDataComponentsType. """
    component: List[AeroDataComponentType] = Field(default_factory=list, alias='component', json_schema_extra={"xml_kind": "element", "xml_name": 'component'})

class AeroDataVehicleType(ComplexBaseType):
    """CPACS 3.5.1 aeroDataVehicleType. """
    coefficients: AeroCaseCoefficientsType = Field(..., alias='coefficients', json_schema_extra={"xml_kind": "element", "xml_name": 'coefficients'})
    coefficients_breakdown: Optional[CoefficientsBreakdownType] = Field(default=None, alias='coefficientsBreakdown', json_schema_extra={"xml_kind": "element", "xml_name": 'coefficientsBreakdown'})

class AeroLimitsIncrementMapType(ComplexBaseType):
    """CPACS 3.5.1 aeroLimitsIncrementMapType. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    configuration_definition_uid: Optional[StringUIDBaseType] = Field(default=None, alias='configurationDefinitionUID', json_schema_extra={"xml_kind": "element", "xml_name": 'configurationDefinitionUID'})
    aero_performance_increment_map_uid: Optional[StringUIDBaseType] = Field(default=None, alias='aeroPerformanceIncrementMapUID', json_schema_extra={"xml_kind": "element", "xml_name": 'aeroPerformanceIncrementMapUID'})
    operation_limit_increments: Optional[OperationLimitIncrementsType] = Field(default=None, alias='operationLimitIncrements', json_schema_extra={"xml_kind": "element", "xml_name": 'operationLimitIncrements'})

class AeroLimitsIncrementMapsType(ComplexBaseType):
    """CPACS 3.5.1 aeroLimitsIncrementMapsType. """
    increment_map: List[AeroLimitsIncrementMapType] = Field(default_factory=list, alias='incrementMap', json_schema_extra={"xml_kind": "element", "xml_name": 'incrementMap'})

class AeroLimitsMapType(ComplexBaseType):
    """CPACS 3.5.1 aeroLimitsMapType. """
    altitude: DoubleVectorBaseType = Field(..., alias='altitude', json_schema_extra={"xml_kind": "element", "xml_name": 'altitude'})
    mach_number: DoubleVectorBaseType = Field(..., alias='machNumber', json_schema_extra={"xml_kind": "element", "xml_name": 'machNumber'})
    angle_of_sideslip: DoubleVectorBaseType = Field(..., alias='angleOfSideslip', json_schema_extra={"xml_kind": "element", "xml_name": 'angleOfSideslip'})
    operation_limit: Optional[AeroMapOperationLimitType] = Field(default=None, alias='operationLimit', json_schema_extra={"xml_kind": "element", "xml_name": 'operationLimit'})
    increment_maps: Optional[AeroLimitsIncrementMapsType] = Field(default=None, alias='incrementMaps', json_schema_extra={"xml_kind": "element", "xml_name": 'incrementMaps'})

class AeroMapOperationLimitType(ComplexBaseType):
    """CPACS 3.5.1 aeroMapOperationLimitType. """
    angle_of_attack_min: DoubleVectorBaseType = Field(..., alias='angleOfAttackMin', json_schema_extra={"xml_kind": "element", "xml_name": 'angleOfAttackMin'})
    angle_of_attack_max: DoubleVectorBaseType = Field(..., alias='angleOfAttackMax', json_schema_extra={"xml_kind": "element", "xml_name": 'angleOfAttackMax'})

class AeroMapType(ComplexBaseType):
    """CPACS 3.5.1 aeroMapType. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    boundary_conditions: AeroPerformanceBoundaryConditionsType = Field(..., alias='boundaryConditions', json_schema_extra={"xml_kind": "element", "xml_name": 'boundaryConditions'})
    aero_performance_map: AeroPerformanceMapType = Field(..., alias='aeroPerformanceMap', json_schema_extra={"xml_kind": "element", "xml_name": 'aeroPerformanceMap'})
    aero_limits_map: Optional[AeroLimitsMapType] = Field(default=None, alias='aeroLimitsMap', json_schema_extra={"xml_kind": "element", "xml_name": 'aeroLimitsMap'})

class AeroPerformanceBoundaryConditionsType(ComplexBaseType):
    """CPACS 3.5.1 aeroPerformanceBoundaryConditionsType. """
    atmospheric_model: AtmosphericModelType = Field(..., alias='atmosphericModel', json_schema_extra={"xml_kind": "element", "xml_name": 'atmosphericModel'})
    delta_temperature: Optional[DoubleBaseType] = Field(default=None, alias='deltaTemperature', json_schema_extra={"xml_kind": "element", "xml_name": 'deltaTemperature'})
    configuration: Optional[ConfigurationType] = Field(default=None, alias='configuration', json_schema_extra={"xml_kind": "element", "xml_name": 'configuration'})

class AeroPerformanceIncrementMapType(ComplexBaseType):
    """CPACS 3.5.1 aeroPerformanceIncrementMapType. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    control_device_uid: Optional[StringUIDBaseType] = Field(default=None, alias='controlDeviceUID', json_schema_extra={"xml_kind": "element", "xml_name": 'controlDeviceUID'})
    control_parameters: Optional[DoubleVectorBaseType] = Field(default=None, alias='controlParameters', json_schema_extra={"xml_kind": "element", "xml_name": 'controlParameters'})
    control_distributor_uid: Optional[StringUIDBaseType] = Field(default=None, alias='controlDistributorUID', json_schema_extra={"xml_kind": "element", "xml_name": 'controlDistributorUID'})
    command_inputs: Optional[DoubleVectorBaseType] = Field(default=None, alias='commandInputs', json_schema_extra={"xml_kind": "element", "xml_name": 'commandInputs'})
    dcd: Optional[DoubleArrayBaseType] = Field(default=None, alias='dcd', json_schema_extra={"xml_kind": "element", "xml_name": 'dcd'})
    dcs: Optional[DoubleArrayBaseType] = Field(default=None, alias='dcs', json_schema_extra={"xml_kind": "element", "xml_name": 'dcs'})
    dcl: Optional[DoubleArrayBaseType] = Field(default=None, alias='dcl', json_schema_extra={"xml_kind": "element", "xml_name": 'dcl'})
    dcmd: Optional[DoubleArrayBaseType] = Field(default=None, alias='dcmd', json_schema_extra={"xml_kind": "element", "xml_name": 'dcmd'})
    dcms: Optional[DoubleArrayBaseType] = Field(default=None, alias='dcms', json_schema_extra={"xml_kind": "element", "xml_name": 'dcms'})
    dcml: Optional[DoubleArrayBaseType] = Field(default=None, alias='dcml', json_schema_extra={"xml_kind": "element", "xml_name": 'dcml'})

class AeroPerformanceIncrementMapsType(ComplexBaseType):
    """CPACS 3.5.1 aeroPerformanceIncrementMapsType. """
    increment_map: List[AeroPerformanceIncrementMapType] = Field(default_factory=list, alias='incrementMap', json_schema_extra={"xml_kind": "element", "xml_name": 'incrementMap'})

class AeroPerformanceMapRCType(ComplexBaseType):
    """CPACS 3.5.1 aeroPerformanceMapRCType. """
    atmospheric_model: AtmosphericModelOldType = Field(..., alias='atmosphericModel', json_schema_extra={"xml_kind": "element", "xml_name": 'atmosphericModel'})
    mach_number: StringVectorBaseType = Field(..., alias='machNumber', json_schema_extra={"xml_kind": "element", "xml_name": 'machNumber'})
    altitude: StringVectorBaseType = Field(..., alias='altitude', json_schema_extra={"xml_kind": "element", "xml_name": 'altitude'})
    angle_of_sideslip: StringVectorBaseType = Field(..., alias='angleOfSideslip', json_schema_extra={"xml_kind": "element", "xml_name": 'angleOfSideslip'})
    angle_of_attack: StringVectorBaseType = Field(..., alias='angleOfAttack', json_schema_extra={"xml_kind": "element", "xml_name": 'angleOfAttack'})
    analysis_tool: Optional[ToolType] = Field(default=None, alias='analysisTool', json_schema_extra={"xml_kind": "element", "xml_name": 'analysisTool'})
    analysis_level: Optional[IntegerBaseType] = Field(default=None, alias='analysisLevel', json_schema_extra={"xml_kind": "element", "xml_name": 'analysisLevel'})
    cfx: Optional[StringArrayBaseType] = Field(default=None, alias='cfx', json_schema_extra={"xml_kind": "element", "xml_name": 'cfx'})
    cfy: Optional[StringArrayBaseType] = Field(default=None, alias='cfy', json_schema_extra={"xml_kind": "element", "xml_name": 'cfy'})
    cfz: Optional[StringArrayBaseType] = Field(default=None, alias='cfz', json_schema_extra={"xml_kind": "element", "xml_name": 'cfz'})
    cmx: Optional[StringArrayBaseType] = Field(default=None, alias='cmx', json_schema_extra={"xml_kind": "element", "xml_name": 'cmx'})
    cmy: Optional[StringArrayBaseType] = Field(default=None, alias='cmy', json_schema_extra={"xml_kind": "element", "xml_name": 'cmy'})
    cmz: Optional[StringArrayBaseType] = Field(default=None, alias='cmz', json_schema_extra={"xml_kind": "element", "xml_name": 'cmz'})
    damping_derivatives: Optional[DampingDerivativesRatesArrayType] = Field(default=None, alias='dampingDerivatives', json_schema_extra={"xml_kind": "element", "xml_name": 'dampingDerivatives'})

class AeroPerformanceMapType(ComplexBaseType):
    """CPACS 3.5.1 aeroPerformanceMapType. """
    altitude: DoubleVectorBaseType = Field(..., alias='altitude', json_schema_extra={"xml_kind": "element", "xml_name": 'altitude'})
    mach_number: DoubleVectorBaseType = Field(..., alias='machNumber', json_schema_extra={"xml_kind": "element", "xml_name": 'machNumber'})
    angle_of_sideslip: DoubleVectorBaseType = Field(..., alias='angleOfSideslip', json_schema_extra={"xml_kind": "element", "xml_name": 'angleOfSideslip'})
    angle_of_attack: DoubleVectorBaseType = Field(..., alias='angleOfAttack', json_schema_extra={"xml_kind": "element", "xml_name": 'angleOfAttack'})
    cd: Optional[DoubleVectorBaseType] = Field(default=None, alias='cd', json_schema_extra={"xml_kind": "element", "xml_name": 'cd'})
    cs: Optional[DoubleVectorBaseType] = Field(default=None, alias='cs', json_schema_extra={"xml_kind": "element", "xml_name": 'cs'})
    cl: Optional[DoubleVectorBaseType] = Field(default=None, alias='cl', json_schema_extra={"xml_kind": "element", "xml_name": 'cl'})
    cmd: Optional[DoubleVectorBaseType] = Field(default=None, alias='cmd', json_schema_extra={"xml_kind": "element", "xml_name": 'cmd'})
    cms: Optional[DoubleVectorBaseType] = Field(default=None, alias='cms', json_schema_extra={"xml_kind": "element", "xml_name": 'cms'})
    cml: Optional[DoubleVectorBaseType] = Field(default=None, alias='cml', json_schema_extra={"xml_kind": "element", "xml_name": 'cml'})
    damping_derivatives: Optional[DampingDerivativesRatesType] = Field(default=None, alias='dampingDerivatives', json_schema_extra={"xml_kind": "element", "xml_name": 'dampingDerivatives'})
    increment_maps: Optional[AeroPerformanceIncrementMapsType] = Field(default=None, alias='incrementMaps', json_schema_extra={"xml_kind": "element", "xml_name": 'incrementMaps'})

class AeroPerformanceMapsRCType(ComplexBaseType):
    """CPACS 3.5.1 aeroPerformanceMapsRCType. """
    aero_performance_map: List[AeroPerformanceMapRCType] = Field(default_factory=list, alias='aeroPerformanceMap', json_schema_extra={"xml_kind": "element", "xml_name": 'aeroPerformanceMap'})

class AeroPerformanceRCType(ComplexBaseType):
    """CPACS 3.5.1 aeroPerformanceRCType. """
    global_aero_performance: Optional[GlobalAeroPerformanceType] = Field(default=None, alias='globalAeroPerformance', json_schema_extra={"xml_kind": "element", "xml_name": 'globalAeroPerformance'})
    fuselages_aero_performance: Optional[FuselagesAeroPerformanceType] = Field(default=None, alias='fuselagesAeroPerformance', json_schema_extra={"xml_kind": "element", "xml_name": 'fuselagesAeroPerformance'})
    wings_aero_performance: Optional[WingsAeroPerformanceType] = Field(default=None, alias='wingsAeroPerformance', json_schema_extra={"xml_kind": "element", "xml_name": 'wingsAeroPerformance'})
    control_surfaces_aero_performance: Optional[ControlSurfacePerformanceMapsOldType] = Field(default=None, alias='controlSurfacesAeroPerformance', json_schema_extra={"xml_kind": "element", "xml_name": 'controlSurfacesAeroPerformance'})
    airfoils_aero_performance: Optional[AirfoilsAeroPerformanceType] = Field(default=None, alias='airfoilsAeroPerformance', json_schema_extra={"xml_kind": "element", "xml_name": 'airfoilsAeroPerformance'})

class AeroPerformanceType(ComplexBaseType):
    """CPACS 3.5.1 aeroPerformanceType. """
    aero_map: List[AeroMapType] = Field(default_factory=list, alias='aeroMap', json_schema_extra={"xml_kind": "element", "xml_name": 'aeroMap'})

class AeroelasticDivergenceType(ComplexBaseType):
    """CPACS 3.5.1 aeroelasticDivergenceType. """
    cases: DivergenceCasesType = Field(..., alias='cases', json_schema_extra={"xml_kind": "element", "xml_name": 'cases'})

class AeroelasticStaticMaxDisplacementType(ComplexBaseType):
    """CPACS 3.5.1 aeroelasticStaticMaxDisplacementType. """
    translation: Optional[PointType] = Field(default=None, alias='translation', json_schema_extra={"xml_kind": "element", "xml_name": 'translation'})
    rotation: Optional[PointType] = Field(default=None, alias='rotation', json_schema_extra={"xml_kind": "element", "xml_name": 'rotation'})

class AeroelasticsType(ComplexBaseType):
    """CPACS 3.5.1 aeroelasticsType. """
    divergence: Optional[AeroelasticDivergenceType] = Field(default=None, alias='divergence', json_schema_extra={"xml_kind": "element", "xml_name": 'divergence'})
    static_max_displacement: Optional[AeroelasticStaticMaxDisplacementType] = Field(default=None, alias='staticMaxDisplacement', json_schema_extra={"xml_kind": "element", "xml_name": 'staticMaxDisplacement'})

class AircraftAnalysesGlobalType(ComplexBaseType):
    """CPACS 3.5.1 aircraftAnalysesGlobalType. """
    load_application_point_sets: Optional[LoadApplicationPointSetsType] = Field(default=None, alias='loadApplicationPointSets', json_schema_extra={"xml_kind": "element", "xml_name": 'loadApplicationPointSets'})

class AircraftAnalysesType(ComplexBaseType):
    """CPACS 3.5.1 aircraftAnalysesType. """
    global_: Optional[AircraftAnalysesGlobalType] = Field(default=None, alias='global', json_schema_extra={"xml_kind": "element", "xml_name": 'global'})
    aero_performance: Optional[AeroPerformanceType] = Field(default=None, alias='aeroPerformance', json_schema_extra={"xml_kind": "element", "xml_name": 'aeroPerformance'})
    aeroelastics: Optional[AeroelasticsType] = Field(default=None, alias='aeroelastics', json_schema_extra={"xml_kind": "element", "xml_name": 'aeroelastics'})
    flight_dynamics: Optional[FlightDynamicsAnalysisType] = Field(default=None, alias='flightDynamics', json_schema_extra={"xml_kind": "element", "xml_name": 'flightDynamics'})
    flight_systems: Optional[FlightSystemsType] = Field(default=None, alias='flightSystems', json_schema_extra={"xml_kind": "element", "xml_name": 'flightSystems'})
    landing_gear_position_safety_margins: Optional[LandingGearPositionSafetyMarginsType] = Field(default=None, alias='landingGearPositionSafetyMargins', json_schema_extra={"xml_kind": "element", "xml_name": 'landingGearPositionSafetyMargins'})
    load_analysis: Optional[LoadAnalysisType] = Field(default=None, alias='loadAnalysis', json_schema_extra={"xml_kind": "element", "xml_name": 'loadAnalysis'})
    mass_breakdown: Optional[MassBreakdownType] = Field(default=None, alias='massBreakdown', json_schema_extra={"xml_kind": "element", "xml_name": 'massBreakdown'})
    monetary_values: Optional[MonetaryValuesAnalysisType] = Field(default=None, alias='monetaryValues', json_schema_extra={"xml_kind": "element", "xml_name": 'monetaryValues'})
    noise: Optional[NoiseAnalysisType] = Field(default=None, alias='noise', json_schema_extra={"xml_kind": "element", "xml_name": 'noise'})
    trajectories: Optional[TrajectoriesType] = Field(default=None, alias='trajectories', json_schema_extra={"xml_kind": "element", "xml_name": 'trajectories'})
    power_breakdowns: Optional[PowerBreakdownsType] = Field(default=None, alias='powerBreakdowns', json_schema_extra={"xml_kind": "element", "xml_name": 'powerBreakdowns'})
    weight_and_balance: Optional[WeightAndBalanceType] = Field(default=None, alias='weightAndBalance', json_schema_extra={"xml_kind": "element", "xml_name": 'weightAndBalance'})

class AircraftControlElementType(ComplexBaseType):
    """CPACS 3.5.1 aircraftControlElementType. """
    control_device_uid: Optional[StringUIDBaseType] = Field(default=None, alias='controlDeviceUID', json_schema_extra={"xml_kind": "element", "xml_name": 'controlDeviceUID'})
    control_parameter: Optional[DoubleBaseType] = Field(default=None, alias='controlParameter', json_schema_extra={"xml_kind": "element", "xml_name": 'controlParameter'})
    control_distributor_uid: Optional[StringUIDBaseType] = Field(default=None, alias='controlDistributorUID', json_schema_extra={"xml_kind": "element", "xml_name": 'controlDistributorUID'})
    command_input: Optional[DoubleBaseType] = Field(default=None, alias='commandInput', json_schema_extra={"xml_kind": "element", "xml_name": 'commandInput'})

class AircraftControlElementsType(ComplexBaseType):
    """CPACS 3.5.1 aircraftControlElementsType. """
    control_element: List[AircraftControlElementType] = Field(default_factory=list, alias='controlElement', json_schema_extra={"xml_kind": "element", "xml_name": 'controlElement'})

class AircraftGlobalType(ComplexBaseType):
    """CPACS 3.5.1 aircraftGlobalType. """
    design_range: Optional[RequirementType] = Field(default=None, alias='designRange', json_schema_extra={"xml_kind": "element", "xml_name": 'designRange'})
    payload: Optional[PayloadGlobalType] = Field(default=None, alias='payload', json_schema_extra={"xml_kind": "element", "xml_name": 'payload'})
    airport_compatibility: Optional[AirportCompatibilityGlobalType] = Field(default=None, alias='airportCompatibility', json_schema_extra={"xml_kind": "element", "xml_name": 'airportCompatibility'})
    performance_targets: Optional[PerformanceTargetsGlobalType] = Field(default=None, alias='performanceTargets', json_schema_extra={"xml_kind": "element", "xml_name": 'performanceTargets'})
    flight_envelopes: Optional[FlightEnvelopesType] = Field(default=None, alias='flightEnvelopes', json_schema_extra={"xml_kind": "element", "xml_name": 'flightEnvelopes'})

class AircraftModelType(ComplexBaseType):
    """CPACS 3.5.1 aircraftModelType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    reference: Optional[ReferenceType] = Field(default=None, alias='reference', json_schema_extra={"xml_kind": "element", "xml_name": 'reference'})
    configuration_definitions: Optional[ConfigurationDefinitionsType] = Field(default=None, alias='configurationDefinitions', json_schema_extra={"xml_kind": "element", "xml_name": 'configurationDefinitions'})
    ducts: Optional[DuctsType] = Field(default=None, alias='ducts', json_schema_extra={"xml_kind": "element", "xml_name": 'ducts'})
    fuselages: Optional[FuselagesType] = Field(default=None, alias='fuselages', json_schema_extra={"xml_kind": "element", "xml_name": 'fuselages'})
    wings: Optional[WingsType] = Field(default=None, alias='wings', json_schema_extra={"xml_kind": "element", "xml_name": 'wings'})
    engines: Optional[EnginePositionsType] = Field(default=None, alias='engines', json_schema_extra={"xml_kind": "element", "xml_name": 'engines'})
    engine_pylons: Optional[EnginePylonsType] = Field(default=None, alias='enginePylons', json_schema_extra={"xml_kind": "element", "xml_name": 'enginePylons'})
    landing_gears: Optional[LandingGearsType] = Field(default=None, alias='landingGears', json_schema_extra={"xml_kind": "element", "xml_name": 'landingGears'})
    fuel_tanks: Optional[FuelTanksType] = Field(default=None, alias='fuelTanks', json_schema_extra={"xml_kind": "element", "xml_name": 'fuelTanks'})
    systems: Optional[SystemsType] = Field(default=None, alias='systems', json_schema_extra={"xml_kind": "element", "xml_name": 'systems'})
    generic_geometry_components: Optional[GenericGeometryComponentsType] = Field(default=None, alias='genericGeometryComponents', json_schema_extra={"xml_kind": "element", "xml_name": 'genericGeometryComponents'})
    global_: Optional[AircraftGlobalType] = Field(default=None, alias='global', json_schema_extra={"xml_kind": "element", "xml_name": 'global'})
    analyses: Optional[AircraftAnalysesType] = Field(default=None, alias='analyses', json_schema_extra={"xml_kind": "element", "xml_name": 'analyses'})
    performance_requirements: Optional[PerformanceRequirementsType] = Field(default=None, alias='performanceRequirements', json_schema_extra={"xml_kind": "element", "xml_name": 'performanceRequirements'})
    system_architectures: Optional[SystemArchitecturesType] = Field(default=None, alias='systemArchitectures', json_schema_extra={"xml_kind": "element", "xml_name": 'systemArchitectures'})

class AircraftType(ComplexBaseType):
    """CPACS 3.5.1 aircraftType. """
    model: List[AircraftModelType] = Field(default_factory=list, alias='model', json_schema_extra={"xml_kind": "element", "xml_name": 'model'})

class AirfoilAeroPerformanceType(ComplexBaseType):
    """CPACS 3.5.1 airfoilAeroPerformanceType. """
    airfoil_uid: StringUIDBaseType = Field(..., alias='airfoilUID', json_schema_extra={"xml_kind": "element", "xml_name": 'airfoilUID'})
    reference: Optional[ReferenceType] = Field(default=None, alias='reference', json_schema_extra={"xml_kind": "element", "xml_name": 'reference'})
    aero_performance_maps: AeroPerformanceMapsRCType = Field(..., alias='aeroPerformanceMaps', json_schema_extra={"xml_kind": "element", "xml_name": 'aeroPerformanceMaps'})

class AirfoilsAeroPerformanceType(ComplexBaseType):
    """CPACS 3.5.1 airfoilsAeroPerformanceType. """
    airfoil_aero_performance: List[AirfoilAeroPerformanceType] = Field(default_factory=list, alias='airfoilAeroPerformance', json_schema_extra={"xml_kind": "element", "xml_name": 'airfoilAeroPerformance'})

class AirframeMaintenanceCostType(ComplexBaseType):
    """CPACS 3.5.1 airframeMaintenanceCostType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    components: Optional[ComponentCostType] = Field(default=None, alias='components', json_schema_extra={"xml_kind": "element", "xml_name": 'components'})

class AirlineType(ComplexBaseType):
    """CPACS 3.5.1 airlineType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    fleet: Optional[FleetType] = Field(default=None, alias='fleet', json_schema_extra={"xml_kind": "element", "xml_name": 'fleet'})

class AirlinesType(ComplexBaseType):
    """CPACS 3.5.1 airlinesType. """
    airline: List[AirlineType] = Field(default_factory=list, alias='airline', json_schema_extra={"xml_kind": "element", "xml_name": 'airline'})

class AirportCompatibilityGlobalType(ComplexBaseType):
    """CPACS 3.5.1 airportCompatibilityGlobalType. """
    wing_span: Optional[RequirementType] = Field(default=None, alias='wingSpan', json_schema_extra={"xml_kind": "element", "xml_name": 'wingSpan'})
    wheel_track_width: Optional[RequirementType] = Field(default=None, alias='wheelTrackWidth', json_schema_extra={"xml_kind": "element", "xml_name": 'wheelTrackWidth'})
    runway_loading: Optional[RequirementType] = Field(default=None, alias='runwayLoading', json_schema_extra={"xml_kind": "element", "xml_name": 'runwayLoading'})
    take_off_field_length: Optional[RequirementType] = Field(default=None, alias='takeOffFieldLength', json_schema_extra={"xml_kind": "element", "xml_name": 'takeOffFieldLength'})
    landing_field_length: Optional[RequirementType] = Field(default=None, alias='landingFieldLength', json_schema_extra={"xml_kind": "element", "xml_name": 'landingFieldLength'})

class AirportType(ComplexBaseType):
    """CPACS 3.5.1 airportType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    iata_code: Optional[StringBaseType] = Field(default=None, alias='iataCode', json_schema_extra={"xml_kind": "element", "xml_name": 'iataCode'})
    icao_code: Optional[StringBaseType] = Field(default=None, alias='icaoCode', json_schema_extra={"xml_kind": "element", "xml_name": 'icaoCode'})
    position_north: Optional[DoubleBaseType] = Field(default=None, alias='positionNorth', json_schema_extra={"xml_kind": "element", "xml_name": 'positionNorth'})
    position_east: Optional[DoubleBaseType] = Field(default=None, alias='positionEast', json_schema_extra={"xml_kind": "element", "xml_name": 'positionEast'})
    elevation: Optional[DoubleBaseType] = Field(default=None, alias='elevation', json_schema_extra={"xml_kind": "element", "xml_name": 'elevation'})
    runways: Optional[RunwaysType] = Field(default=None, alias='runways', json_schema_extra={"xml_kind": "element", "xml_name": 'runways'})

class AirportsType(ComplexBaseType):
    """CPACS 3.5.1 airportsType. """
    airport: List[AirportType] = Field(default_factory=list, alias='airport', json_schema_extra={"xml_kind": "element", "xml_name": 'airport'})

class AlignmentCrossBeamType(ComplexBaseType):
    """CPACS 3.5.1 alignmentCrossBeamType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    offset1_loc_x: Optional[DoubleBaseType] = Field(default=None, alias='offset1LocX', json_schema_extra={"xml_kind": "element", "xml_name": 'offset1LocX'})
    offset2_loc_x: Optional[DoubleBaseType] = Field(default=None, alias='offset2LocX', json_schema_extra={"xml_kind": "element", "xml_name": 'offset2LocX'})
    rotation_loc_x: Optional[DoubleBaseType] = Field(default=None, alias='rotationLocX', json_schema_extra={"xml_kind": "element", "xml_name": 'rotationLocX'})
    translation_loc_y: Optional[DoubleBaseType] = Field(default=None, alias='translationLocY', json_schema_extra={"xml_kind": "element", "xml_name": 'translationLocY'})
    translation_loc_z: Optional[DoubleBaseType] = Field(default=None, alias='translationLocZ', json_schema_extra={"xml_kind": "element", "xml_name": 'translationLocZ'})

class AlignmentFloorPanelType(ComplexBaseType):
    """CPACS 3.5.1 alignmentFloorPanelType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    offset1_loc_y: Optional[DoubleBaseType] = Field(default=None, alias='offset1LocY', json_schema_extra={"xml_kind": "element", "xml_name": 'offset1LocY'})
    offset2_loc_y: Optional[DoubleBaseType] = Field(default=None, alias='offset2LocY', json_schema_extra={"xml_kind": "element", "xml_name": 'offset2LocY'})
    offset_loc_z: Optional[DoubleBaseType] = Field(default=None, alias='offsetLocZ', json_schema_extra={"xml_kind": "element", "xml_name": 'offsetLocZ'})

class AlignmentStringFrameType(ComplexBaseType):
    """CPACS 3.5.1 alignmentStringFrameType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    rotation_loc_x: Optional[DoubleBaseType] = Field(default=None, alias='rotationLocX', json_schema_extra={"xml_kind": "element", "xml_name": 'rotationLocX'})
    translation_loc_y: Optional[DoubleBaseType] = Field(default=None, alias='translationLocY', json_schema_extra={"xml_kind": "element", "xml_name": 'translationLocY'})
    translation_loc_z: Optional[DoubleBaseType] = Field(default=None, alias='translationLocZ', json_schema_extra={"xml_kind": "element", "xml_name": 'translationLocZ'})

class AlignmentStructMemberType(ComplexBaseType):
    """CPACS 3.5.1 alignmentStructMemberType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    offset_loc_x: Optional[DoubleBaseType] = Field(default=None, alias='offsetLocX', json_schema_extra={"xml_kind": "element", "xml_name": 'offsetLocX'})
    rotation_loc_x: Optional[DoubleBaseType] = Field(default=None, alias='rotationLocX', json_schema_extra={"xml_kind": "element", "xml_name": 'rotationLocX'})
    translation_loc_y: Optional[DoubleBaseType] = Field(default=None, alias='translationLocY', json_schema_extra={"xml_kind": "element", "xml_name": 'translationLocY'})
    translation_loc_z: Optional[DoubleBaseType] = Field(default=None, alias='translationLocZ', json_schema_extra={"xml_kind": "element", "xml_name": 'translationLocZ'})

class AlternatingCurrentTrajectoryType(ComplexBaseType):
    """CPACS 3.5.1 alternatingCurrentTrajectoryType. """
    effective_voltage: DoubleVectorBaseType = Field(..., alias='effectiveVoltage', json_schema_extra={"xml_kind": "element", "xml_name": 'effectiveVoltage'})
    frequency: Optional[DoubleVectorBaseType] = Field(default=None, alias='frequency', json_schema_extra={"xml_kind": "element", "xml_name": 'frequency'})
    phase: Optional[DoubleVectorBaseType] = Field(default=None, alias='phase', json_schema_extra={"xml_kind": "element", "xml_name": 'phase'})

class AlternatingCurrentType(ComplexBaseType):
    """CPACS 3.5.1 alternatingCurrentType. """
    effective_voltage: DoubleBaseType = Field(..., alias='effectiveVoltage', json_schema_extra={"xml_kind": "element", "xml_name": 'effectiveVoltage'})
    frequency: Optional[DoubleBaseType] = Field(default=None, alias='frequency', json_schema_extra={"xml_kind": "element", "xml_name": 'frequency'})
    phase: Optional[DoubleBaseType] = Field(default=None, alias='phase', json_schema_extra={"xml_kind": "element", "xml_name": 'phase'})

class AnisotropicShellPropertiesType(ComplexBaseType):
    """CPACS 3.5.1 anisotropicShellPropertiesType. """
    q11: DoubleBaseType = Field(..., alias='Q11', json_schema_extra={"xml_kind": "element", "xml_name": 'Q11'})
    q12: DoubleBaseType = Field(..., alias='Q12', json_schema_extra={"xml_kind": "element", "xml_name": 'Q12'})
    q13: DoubleBaseType = Field(..., alias='Q13', json_schema_extra={"xml_kind": "element", "xml_name": 'Q13'})
    q22: DoubleBaseType = Field(..., alias='Q22', json_schema_extra={"xml_kind": "element", "xml_name": 'Q22'})
    q23: DoubleBaseType = Field(..., alias='Q23', json_schema_extra={"xml_kind": "element", "xml_name": 'Q23'})
    q33: DoubleBaseType = Field(..., alias='Q33', json_schema_extra={"xml_kind": "element", "xml_name": 'Q33'})
    thermal_expansion_coeff1: Optional[DoubleBaseType] = Field(default=None, alias='thermalExpansionCoeff1', json_schema_extra={"xml_kind": "element", "xml_name": 'thermalExpansionCoeff1'})
    thermal_expansion_coeff2: Optional[DoubleBaseType] = Field(default=None, alias='thermalExpansionCoeff2', json_schema_extra={"xml_kind": "element", "xml_name": 'thermalExpansionCoeff2'})
    thermal_expansion_coeff12: Optional[DoubleBaseType] = Field(default=None, alias='thermalExpansionCoeff12', json_schema_extra={"xml_kind": "element", "xml_name": 'thermalExpansionCoeff12'})
    thermal_conductivity1: Optional[DoubleBaseType] = Field(default=None, alias='thermalConductivity1', json_schema_extra={"xml_kind": "element", "xml_name": 'thermalConductivity1'})
    thermal_conductivity2: Optional[DoubleBaseType] = Field(default=None, alias='thermalConductivity2', json_schema_extra={"xml_kind": "element", "xml_name": 'thermalConductivity2'})
    thermal_conductivity3: Optional[DoubleBaseType] = Field(default=None, alias='thermalConductivity3', json_schema_extra={"xml_kind": "element", "xml_name": 'thermalConductivity3'})
    sig1t: Optional[DoubleBaseType] = Field(default=None, alias='sig1t', json_schema_extra={"xml_kind": "element", "xml_name": 'sig1t'})
    sig1c: Optional[DoubleBaseType] = Field(default=None, alias='sig1c', json_schema_extra={"xml_kind": "element", "xml_name": 'sig1c'})
    sig2t: Optional[DoubleBaseType] = Field(default=None, alias='sig2t', json_schema_extra={"xml_kind": "element", "xml_name": 'sig2t'})
    sig2c: Optional[DoubleBaseType] = Field(default=None, alias='sig2c', json_schema_extra={"xml_kind": "element", "xml_name": 'sig2c'})
    tau12: Optional[DoubleBaseType] = Field(default=None, alias='tau12', json_schema_extra={"xml_kind": "element", "xml_name": 'tau12'})
    eps1t: Optional[DoubleBaseType] = Field(default=None, alias='eps1t', json_schema_extra={"xml_kind": "element", "xml_name": 'eps1t'})
    eps1c: Optional[DoubleBaseType] = Field(default=None, alias='eps1c', json_schema_extra={"xml_kind": "element", "xml_name": 'eps1c'})
    eps2t: Optional[DoubleBaseType] = Field(default=None, alias='eps2t', json_schema_extra={"xml_kind": "element", "xml_name": 'eps2t'})
    eps2c: Optional[DoubleBaseType] = Field(default=None, alias='eps2c', json_schema_extra={"xml_kind": "element", "xml_name": 'eps2c'})
    gamma12: Optional[DoubleBaseType] = Field(default=None, alias='gamma12', json_schema_extra={"xml_kind": "element", "xml_name": 'gamma12'})

class AnisotropicSolidPropertiesType(ComplexBaseType):
    """CPACS 3.5.1 anisotropicSolidPropertiesType. """
    c11: DoubleBaseType = Field(..., alias='C11', json_schema_extra={"xml_kind": "element", "xml_name": 'C11'})
    c12: DoubleBaseType = Field(..., alias='C12', json_schema_extra={"xml_kind": "element", "xml_name": 'C12'})
    c13: DoubleBaseType = Field(..., alias='C13', json_schema_extra={"xml_kind": "element", "xml_name": 'C13'})
    c14: DoubleBaseType = Field(..., alias='C14', json_schema_extra={"xml_kind": "element", "xml_name": 'C14'})
    c15: DoubleBaseType = Field(..., alias='C15', json_schema_extra={"xml_kind": "element", "xml_name": 'C15'})
    c16: DoubleBaseType = Field(..., alias='C16', json_schema_extra={"xml_kind": "element", "xml_name": 'C16'})
    c22: DoubleBaseType = Field(..., alias='C22', json_schema_extra={"xml_kind": "element", "xml_name": 'C22'})
    c23: DoubleBaseType = Field(..., alias='C23', json_schema_extra={"xml_kind": "element", "xml_name": 'C23'})
    c24: DoubleBaseType = Field(..., alias='C24', json_schema_extra={"xml_kind": "element", "xml_name": 'C24'})
    c25: DoubleBaseType = Field(..., alias='C25', json_schema_extra={"xml_kind": "element", "xml_name": 'C25'})
    c26: DoubleBaseType = Field(..., alias='C26', json_schema_extra={"xml_kind": "element", "xml_name": 'C26'})
    c33: DoubleBaseType = Field(..., alias='C33', json_schema_extra={"xml_kind": "element", "xml_name": 'C33'})
    c34: DoubleBaseType = Field(..., alias='C34', json_schema_extra={"xml_kind": "element", "xml_name": 'C34'})
    c35: DoubleBaseType = Field(..., alias='C35', json_schema_extra={"xml_kind": "element", "xml_name": 'C35'})
    c36: DoubleBaseType = Field(..., alias='C36', json_schema_extra={"xml_kind": "element", "xml_name": 'C36'})
    c44: DoubleBaseType = Field(..., alias='C44', json_schema_extra={"xml_kind": "element", "xml_name": 'C44'})
    c45: DoubleBaseType = Field(..., alias='C45', json_schema_extra={"xml_kind": "element", "xml_name": 'C45'})
    c46: DoubleBaseType = Field(..., alias='C46', json_schema_extra={"xml_kind": "element", "xml_name": 'C46'})
    c55: DoubleBaseType = Field(..., alias='C55', json_schema_extra={"xml_kind": "element", "xml_name": 'C55'})
    c56: DoubleBaseType = Field(..., alias='C56', json_schema_extra={"xml_kind": "element", "xml_name": 'C56'})
    c66: DoubleBaseType = Field(..., alias='C66', json_schema_extra={"xml_kind": "element", "xml_name": 'C66'})
    thermal_expansion_coeff1: Optional[DoubleBaseType] = Field(default=None, alias='thermalExpansionCoeff1', json_schema_extra={"xml_kind": "element", "xml_name": 'thermalExpansionCoeff1'})
    thermal_expansion_coeff2: Optional[DoubleBaseType] = Field(default=None, alias='thermalExpansionCoeff2', json_schema_extra={"xml_kind": "element", "xml_name": 'thermalExpansionCoeff2'})
    thermal_expansion_coeff3: Optional[DoubleBaseType] = Field(default=None, alias='thermalExpansionCoeff3', json_schema_extra={"xml_kind": "element", "xml_name": 'thermalExpansionCoeff3'})
    thermal_expansion_coeff23: Optional[DoubleBaseType] = Field(default=None, alias='thermalExpansionCoeff23', json_schema_extra={"xml_kind": "element", "xml_name": 'thermalExpansionCoeff23'})
    thermal_expansion_coeff31: Optional[DoubleBaseType] = Field(default=None, alias='thermalExpansionCoeff31', json_schema_extra={"xml_kind": "element", "xml_name": 'thermalExpansionCoeff31'})
    thermal_expansion_coeff12: Optional[DoubleBaseType] = Field(default=None, alias='thermalExpansionCoeff12', json_schema_extra={"xml_kind": "element", "xml_name": 'thermalExpansionCoeff12'})
    thermal_conductivity1: Optional[DoubleBaseType] = Field(default=None, alias='thermalConductivity1', json_schema_extra={"xml_kind": "element", "xml_name": 'thermalConductivity1'})
    thermal_conductivity2: Optional[DoubleBaseType] = Field(default=None, alias='thermalConductivity2', json_schema_extra={"xml_kind": "element", "xml_name": 'thermalConductivity2'})
    thermal_conductivity3: Optional[DoubleBaseType] = Field(default=None, alias='thermalConductivity3', json_schema_extra={"xml_kind": "element", "xml_name": 'thermalConductivity3'})
    thermal_conductivity23: Optional[DoubleBaseType] = Field(default=None, alias='thermalConductivity23', json_schema_extra={"xml_kind": "element", "xml_name": 'thermalConductivity23'})
    thermal_conductivity31: Optional[DoubleBaseType] = Field(default=None, alias='thermalConductivity31', json_schema_extra={"xml_kind": "element", "xml_name": 'thermalConductivity31'})
    thermal_conductivity12: Optional[DoubleBaseType] = Field(default=None, alias='thermalConductivity12', json_schema_extra={"xml_kind": "element", "xml_name": 'thermalConductivity12'})
    sig1t: Optional[DoubleBaseType] = Field(default=None, alias='sig1t', json_schema_extra={"xml_kind": "element", "xml_name": 'sig1t'})
    sig1c: Optional[DoubleBaseType] = Field(default=None, alias='sig1c', json_schema_extra={"xml_kind": "element", "xml_name": 'sig1c'})
    sig2t: Optional[DoubleBaseType] = Field(default=None, alias='sig2t', json_schema_extra={"xml_kind": "element", "xml_name": 'sig2t'})
    sig2c: Optional[DoubleBaseType] = Field(default=None, alias='sig2c', json_schema_extra={"xml_kind": "element", "xml_name": 'sig2c'})
    sig3t: Optional[DoubleBaseType] = Field(default=None, alias='sig3t', json_schema_extra={"xml_kind": "element", "xml_name": 'sig3t'})
    sig3c: Optional[DoubleBaseType] = Field(default=None, alias='sig3c', json_schema_extra={"xml_kind": "element", "xml_name": 'sig3c'})
    tau23: Optional[DoubleBaseType] = Field(default=None, alias='tau23', json_schema_extra={"xml_kind": "element", "xml_name": 'tau23'})
    tau31: Optional[DoubleBaseType] = Field(default=None, alias='tau31', json_schema_extra={"xml_kind": "element", "xml_name": 'tau31'})
    tau12: Optional[DoubleBaseType] = Field(default=None, alias='tau12', json_schema_extra={"xml_kind": "element", "xml_name": 'tau12'})
    eps1t: Optional[DoubleBaseType] = Field(default=None, alias='eps1t', json_schema_extra={"xml_kind": "element", "xml_name": 'eps1t'})
    eps1c: Optional[DoubleBaseType] = Field(default=None, alias='eps1c', json_schema_extra={"xml_kind": "element", "xml_name": 'eps1c'})
    eps2t: Optional[DoubleBaseType] = Field(default=None, alias='eps2t', json_schema_extra={"xml_kind": "element", "xml_name": 'eps2t'})
    eps2c: Optional[DoubleBaseType] = Field(default=None, alias='eps2c', json_schema_extra={"xml_kind": "element", "xml_name": 'eps2c'})
    eps3t: Optional[DoubleBaseType] = Field(default=None, alias='eps3t', json_schema_extra={"xml_kind": "element", "xml_name": 'eps3t'})
    eps3c: Optional[DoubleBaseType] = Field(default=None, alias='eps3c', json_schema_extra={"xml_kind": "element", "xml_name": 'eps3c'})
    gamma23: Optional[DoubleBaseType] = Field(default=None, alias='gamma23', json_schema_extra={"xml_kind": "element", "xml_name": 'gamma23'})
    gamma31: Optional[DoubleBaseType] = Field(default=None, alias='gamma31', json_schema_extra={"xml_kind": "element", "xml_name": 'gamma31'})
    gamma12: Optional[DoubleBaseType] = Field(default=None, alias='gamma12', json_schema_extra={"xml_kind": "element", "xml_name": 'gamma12'})

class AtmosphericModelOldType(ComplexBaseType):
    """CPACS 3.5.1 atmosphericModelOldType. """
    atmospheric_model: AtmosphericModelOldTypeAtmosphericModelInline = Field(..., alias='atmosphericModel', json_schema_extra={"xml_kind": "element", "xml_name": 'atmosphericModel'})
    delta_temperature: Optional[DoubleBaseType] = Field(default=None, alias='deltaTemperature', json_schema_extra={"xml_kind": "element", "xml_name": 'deltaTemperature'})

class AttachmentPinType(ComplexBaseType):
    """CPACS 3.5.1 attachmentPinType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    rel_position: EtaXsiRelHeightPointType = Field(..., alias='relPosition', json_schema_extra={"xml_kind": "element", "xml_name": 'relPosition'})
    orientation: Optional[PointYZType] = Field(default=None, alias='orientation', json_schema_extra={"xml_kind": "element", "xml_name": 'orientation'})
    blocked_dof: Optional[PointXYZType] = Field(default=None, alias='blockedDOF', json_schema_extra={"xml_kind": "element", "xml_name": 'blockedDOF'})
    bolt: Optional[StrutType] = Field(default=None, alias='bolt', json_schema_extra={"xml_kind": "element", "xml_name": 'bolt'})
    attachment_structure: Optional[MaterialDefinitionType] = Field(default=None, alias='attachmentStructure', json_schema_extra={"xml_kind": "element", "xml_name": 'attachmentStructure'})

class AttachmentPinsType(ComplexBaseType):
    """CPACS 3.5.1 attachmentPinsType. """
    attachment_pin: List[AttachmentPinType] = Field(default_factory=list, alias='attachmentPin', json_schema_extra={"xml_kind": "element", "xml_name": 'attachmentPin'})

class AxleAssembliesType(ComplexBaseType):
    """CPACS 3.5.1 axleAssembliesType. """
    axle_assembly: List[AxleAssemblyType] = Field(default_factory=list, alias='axleAssembly', json_schema_extra={"xml_kind": "element", "xml_name": 'axleAssembly'})

class AxleAssemblyType(ComplexBaseType):
    """CPACS 3.5.1 axleAssemblyType. """
    axle: AxleType = Field(..., alias='axle', json_schema_extra={"xml_kind": "element", "xml_name": 'axle'})
    pos_on_bogie: float = Field(..., alias='posOnBogie', json_schema_extra={"xml_kind": "element", "xml_name": 'posOnBogie'})

class AxleType(ComplexBaseType):
    """CPACS 3.5.1 axleType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    length: DoubleBaseType = Field(..., alias='length', json_schema_extra={"xml_kind": "element", "xml_name": 'length'})
    shaft_properties: StrutPropertiesType = Field(..., alias='shaftProperties', json_schema_extra={"xml_kind": "element", "xml_name": 'shaftProperties'})
    number_of_wheels: IntegerBaseType = Field(..., alias='numberOfWheels', json_schema_extra={"xml_kind": "element", "xml_name": 'numberOfWheels'})
    side_of_first_wheel: Literal['inboard', 'outboard', 'centre'] = Field(..., alias='sideOfFirstWheel', json_schema_extra={"xml_kind": "element", "xml_name": 'sideOfFirstWheel'})
    wheel: WheelType = Field(..., alias='wheel', json_schema_extra={"xml_kind": "element", "xml_name": 'wheel'})

class BeamCrossSectionType(ComplexBaseType):
    """CPACS 3.5.1 beamCrossSectionType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    area: DoubleBaseType = Field(..., alias='area', json_schema_extra={"xml_kind": "element", "xml_name": 'area'})
    x_min: DoubleBaseType = Field(..., alias='xMin', json_schema_extra={"xml_kind": "element", "xml_name": 'xMin'})
    x_max: DoubleBaseType = Field(..., alias='xMax', json_schema_extra={"xml_kind": "element", "xml_name": 'xMax'})
    y_min: DoubleBaseType = Field(..., alias='yMin', json_schema_extra={"xml_kind": "element", "xml_name": 'yMin'})
    y_max: DoubleBaseType = Field(..., alias='yMax', json_schema_extra={"xml_kind": "element", "xml_name": 'yMax'})

class BeamStiffnessType(ComplexBaseType):
    """CPACS 3.5.1 beamStiffnessType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    ea: DoubleBaseType = Field(..., alias='EA', json_schema_extra={"xml_kind": "element", "xml_name": 'EA'})
    e_ixx: DoubleBaseType = Field(..., alias='EIxx', json_schema_extra={"xml_kind": "element", "xml_name": 'EIxx'})
    e_iyy: DoubleBaseType = Field(..., alias='EIyy', json_schema_extra={"xml_kind": "element", "xml_name": 'EIyy'})
    e_ixy: DoubleBaseType = Field(..., alias='EIxy', json_schema_extra={"xml_kind": "element", "xml_name": 'EIxy'})
    g_it: DoubleBaseType = Field(..., alias='GIt', json_schema_extra={"xml_kind": "element", "xml_name": 'GIt'})
    g: DoubleBaseType = Field(..., alias='G', json_schema_extra={"xml_kind": "element", "xml_name": 'G'})
    it: DoubleBaseType = Field(..., alias='It', json_schema_extra={"xml_kind": "element", "xml_name": 'It'})

class BlockedDOFType(ComplexBaseType):
    """CPACS 3.5.1 blockedDOFType. """
    positive: BooleanBaseType = Field(..., alias='positive', json_schema_extra={"xml_kind": "element", "xml_name": 'positive'})
    negative: BooleanBaseType = Field(..., alias='negative', json_schema_extra={"xml_kind": "element", "xml_name": 'negative'})

class BogieType(ComplexBaseType):
    """CPACS 3.5.1 bogieType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    length: DoubleBaseType = Field(..., alias='length', json_schema_extra={"xml_kind": "element", "xml_name": 'length'})
    tilt_angle: DoubleBaseType = Field(..., alias='tiltAngle', json_schema_extra={"xml_kind": "element", "xml_name": 'tiltAngle'})
    strut_properties: StrutPropertiesType = Field(..., alias='strutProperties', json_schema_extra={"xml_kind": "element", "xml_name": 'strutProperties'})
    axle_assemblies: AxleAssembliesType = Field(..., alias='axleAssemblies', json_schema_extra={"xml_kind": "element", "xml_name": 'axleAssemblies'})

class BoundingElementUIDsType(ComplexBaseType):
    """CPACS 3.5.1 boundingElementUIDsType. A list of uIDs referencing other structural/geometric elements that shall serve as a boundary of the wall element. Possible references are floor, wall or genericGeometryComponent. """
    bounding_element_uid: List[StringUIDBaseType] = Field(default_factory=list, alias='boundingElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'boundingElementUID'})

class BreakdownDataType(ComplexBaseType):
    """CPACS 3.5.1 breakdownDataType. """
    power_flow: List[PowerFlowType] = Field(default_factory=list, alias='powerFlow', json_schema_extra={"xml_kind": "element", "xml_name": 'powerFlow'})

class CabinAisleType(ComplexBaseType):
    """CPACS 3.5.1 cabinAisleType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    x: DoubleVectorBaseType = Field(..., alias='x', json_schema_extra={"xml_kind": "element", "xml_name": 'x'})
    y: DoubleVectorBaseType = Field(..., alias='y', json_schema_extra={"xml_kind": "element", "xml_name": 'y'})
    width_y: DoubleVectorBaseType = Field(..., alias='widthY', json_schema_extra={"xml_kind": "element", "xml_name": 'widthY'})

class CabinAislesType(ComplexBaseType):
    """CPACS 3.5.1 cabinAislesType. """
    aisle: List[CabinAisleType] = Field(default_factory=list, alias='aisle', json_schema_extra={"xml_kind": "element", "xml_name": 'aisle'})

class CabinGeometryContourType(ComplexBaseType):
    """CPACS 3.5.1 cabinGeometryContourType. """
    y: DoubleVectorBaseType = Field(..., alias='y', json_schema_extra={"xml_kind": "element", "xml_name": 'y'})
    z: DoubleBaseType = Field(..., alias='z', json_schema_extra={"xml_kind": "element", "xml_name": 'z'})

class CabinGeometryContoursType(ComplexBaseType):
    """CPACS 3.5.1 cabinGeometryContoursType. """
    contour: List[CabinGeometryContourType] = Field(default_factory=list, alias='contour', json_schema_extra={"xml_kind": "element", "xml_name": 'contour'})

class CabinGeometryType(ComplexBaseType):
    """CPACS 3.5.1 cabinGeometryType. """
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    contours: CabinGeometryContoursType = Field(..., alias='contours', json_schema_extra={"xml_kind": "element", "xml_name": 'contours'})
    x: DoubleVectorBaseType = Field(..., alias='x', json_schema_extra={"xml_kind": "element", "xml_name": 'x'})

class CabinSpaceType(ComplexBaseType):
    """CPACS 3.5.1 cabinSpaceType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    x: DoubleVectorBaseType = Field(..., alias='x', json_schema_extra={"xml_kind": "element", "xml_name": 'x'})
    y: DoubleVectorBaseType = Field(..., alias='y', json_schema_extra={"xml_kind": "element", "xml_name": 'y'})
    height: DoubleBaseType = Field(..., alias='height', json_schema_extra={"xml_kind": "element", "xml_name": 'height'})

class CabinSpacesType(ComplexBaseType):
    """CPACS 3.5.1 cabinSpacesType. """
    space: List[CabinSpaceType] = Field(default_factory=list, alias='space', json_schema_extra={"xml_kind": "element", "xml_name": 'space'})

class CapType(ComplexBaseType):
    """CPACS 3.5.1 capType. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    area: DoubleBaseType = Field(..., alias='area', json_schema_extra={"xml_kind": "element", "xml_name": 'area'})
    material: MaterialDefinitionType = Field(..., alias='material', json_schema_extra={"xml_kind": "element", "xml_name": 'material'})

class CargoContainerElementsType(ComplexBaseType):
    """CPACS 3.5.1 cargoContainerElementsType. """
    cargo_container_element: List[VehicleElementBaseType] = Field(default_factory=list, alias='cargoContainerElement', json_schema_extra={"xml_kind": "element", "xml_name": 'cargoContainerElement'})

class CargoContainersType(ComplexBaseType):
    """CPACS 3.5.1 cargoContainersType. """
    cargo_container: List[DeckComponentBaseType] = Field(default_factory=list, alias='cargoContainer', json_schema_extra={"xml_kind": "element", "xml_name": 'cargoContainer'})

class CargoCrossBeamStrutsAssemblyType(ComplexBaseType):
    """CPACS 3.5.1 cargoCrossBeamStrutsAssemblyType. """
    cargo_cross_beam_strut: List[CrossBeamStrutAssemblyPositionType] = Field(default_factory=list, alias='cargoCrossBeamStrut', json_schema_extra={"xml_kind": "element", "xml_name": 'cargoCrossBeamStrut'})

class CargoCrossBeamsAssemblyType(ComplexBaseType):
    """CPACS 3.5.1 cargoCrossBeamsAssemblyType. """
    cargo_cross_beam: List[CrossBeamAssemblyPositionType] = Field(default_factory=list, alias='cargoCrossBeam', json_schema_extra={"xml_kind": "element", "xml_name": 'cargoCrossBeam'})

class CargoDoorsAssemblyType(ComplexBaseType):
    """CPACS 3.5.1 cargoDoorsAssemblyType. """
    cargo_door: List[DoorAssemblyPositionType] = Field(default_factory=list, alias='cargoDoor', json_schema_extra={"xml_kind": "element", "xml_name": 'cargoDoor'})

class CeilingPanelElementsType(ComplexBaseType):
    """CPACS 3.5.1 ceilingPanelElementsType. """
    ceiling_panel_element: List[VehicleElementBaseType] = Field(default_factory=list, alias='ceilingPanelElement', json_schema_extra={"xml_kind": "element", "xml_name": 'ceilingPanelElement'})

class CeilingPanelsType(ComplexBaseType):
    """CPACS 3.5.1 ceilingPanelsType. """
    ceiling_panel: List[DeckComponentBaseType] = Field(default_factory=list, alias='ceilingPanel', json_schema_extra={"xml_kind": "element", "xml_name": 'ceilingPanel'})

class CellPositioningChordwiseType(ComplexBaseType):
    """CPACS 3.5.1 cellPositioningChordwiseType. """
    xsi1: Optional[DoubleBaseType] = Field(default=None, alias='xsi1', json_schema_extra={"xml_kind": "element", "xml_name": 'xsi1'})
    xsi2: Optional[DoubleBaseType] = Field(default=None, alias='xsi2', json_schema_extra={"xml_kind": "element", "xml_name": 'xsi2'})
    spar_uid: Optional[StringUIDBaseType] = Field(default=None, alias='sparUID', json_schema_extra={"xml_kind": "element", "xml_name": 'sparUID'})
    contour_coordinate: Optional[DoubleBaseType] = Field(default=None, alias='contourCoordinate', json_schema_extra={"xml_kind": "element", "xml_name": 'contourCoordinate'})

class CellPositioningSpanwiseType(ComplexBaseType):
    """CPACS 3.5.1 cellPositioningSpanwiseType. """
    eta1: Optional[EtaIsoLineType] = Field(default=None, alias='eta1', json_schema_extra={"xml_kind": "element", "xml_name": 'eta1'})
    eta2: Optional[EtaIsoLineType] = Field(default=None, alias='eta2', json_schema_extra={"xml_kind": "element", "xml_name": 'eta2'})
    rib_number: Optional[IntegerBaseType] = Field(default=None, alias='ribNumber', json_schema_extra={"xml_kind": "element", "xml_name": 'ribNumber'})
    rib_definition_uid: Optional[StringUIDBaseType] = Field(default=None, alias='ribDefinitionUID', json_schema_extra={"xml_kind": "element", "xml_name": 'ribDefinitionUID'})
    contour_coordinate: Optional[DoubleBaseType] = Field(default=None, alias='contourCoordinate', json_schema_extra={"xml_kind": "element", "xml_name": 'contourCoordinate'})

class CenterFuselageAreaType(ComplexBaseType):
    """CPACS 3.5.1 centerFuselageAreaType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    start_frame_uid: Optional[StringUIDBaseType] = Field(default=None, alias='startFrameUID', json_schema_extra={"xml_kind": "element", "xml_name": 'startFrameUID'})
    end_frame_uid: Optional[StringUIDBaseType] = Field(default=None, alias='endFrameUID', json_schema_extra={"xml_kind": "element", "xml_name": 'endFrameUID'})
    start_stringer_uid: Optional[StringUIDBaseType] = Field(default=None, alias='startStringerUID', json_schema_extra={"xml_kind": "element", "xml_name": 'startStringerUID'})
    end_stringer_uid: Optional[StringUIDBaseType] = Field(default=None, alias='endStringerUID', json_schema_extra={"xml_kind": "element", "xml_name": 'endStringerUID'})
    center_fuselage_low_wing_configuration: Optional[CenterFuselageLowWingConfigurationType] = Field(default=None, alias='centerFuselageLowWingConfiguration', json_schema_extra={"xml_kind": "element", "xml_name": 'centerFuselageLowWingConfiguration'})
    center_fuselage_high_wing_configuration: Optional[CenterFuselageHighWingConfigurationType] = Field(default=None, alias='centerFuselageHighWingConfiguration', json_schema_extra={"xml_kind": "element", "xml_name": 'centerFuselageHighWingConfiguration'})

class CenterFuselageAreasAssemblyType(ComplexBaseType):
    """CPACS 3.5.1 centerFuselageAreasAssemblyType. """
    center_fuselage_area: List[CenterFuselageAreaType] = Field(default_factory=list, alias='centerFuselageArea', json_schema_extra={"xml_kind": "element", "xml_name": 'centerFuselageArea'})

class CenterFuselageHighWingConfigurationType(ComplexBaseType):
    """CPACS 3.5.1 centerFuselageHighWingConfigurationType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    wing_interface_definitions: WingInterfaceDefinitionsType = Field(..., alias='wingInterfaceDefinitions', json_schema_extra={"xml_kind": "element", "xml_name": 'wingInterfaceDefinitions'})
    landing_gear_interface_definitions: Optional[LandingGearInterfaceDefinitionsType] = Field(default=None, alias='landingGearInterfaceDefinitions', json_schema_extra={"xml_kind": "element", "xml_name": 'landingGearInterfaceDefinitions'})
    main_strut_interface_definitions: Optional[MainStrutInterfaceDefinitionsType] = Field(default=None, alias='mainStrutInterfaceDefinitions', json_schema_extra={"xml_kind": "element", "xml_name": 'mainStrutInterfaceDefinitions'})

class CenterFuselageKeelbeamType(ComplexBaseType):
    """CPACS 3.5.1 centerFuselageKeelbeamType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    sheet_element_uid: StringUIDBaseType = Field(..., alias='sheetElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'sheetElementUID'})
    keel_width_stringer_uid: StringUIDBaseType = Field(..., alias='keelWidthStringerUID', json_schema_extra={"xml_kind": "element", "xml_name": 'keelWidthStringerUID'})
    keel_height_stringer_uid: StringUIDBaseType = Field(..., alias='keelHeightStringerUID', json_schema_extra={"xml_kind": "element", "xml_name": 'keelHeightStringerUID'})
    h_fwd_con_length_frame_uid: StringUIDBaseType = Field(..., alias='hFwdConLengthFrameUID', json_schema_extra={"xml_kind": "element", "xml_name": 'hFwdConLengthFrameUID'})
    h_fwd_con_height_stringer_uid: StringUIDBaseType = Field(..., alias='hFwdConHeightStringerUID', json_schema_extra={"xml_kind": "element", "xml_name": 'hFwdConHeightStringerUID'})
    h_rear_con_length_frame_uid: StringUIDBaseType = Field(..., alias='hRearConLengthFrameUID', json_schema_extra={"xml_kind": "element", "xml_name": 'hRearConLengthFrameUID'})
    h_rear_con_height_stringer_uid: StringUIDBaseType = Field(..., alias='hRearConHeightStringerUID', json_schema_extra={"xml_kind": "element", "xml_name": 'hRearConHeightStringerUID'})
    v_fwd_con_length_frame_uid: StringUIDBaseType = Field(..., alias='vFwdConLengthFrameUID', json_schema_extra={"xml_kind": "element", "xml_name": 'vFwdConLengthFrameUID'})
    v_rear_con_length_frame_uid: StringUIDBaseType = Field(..., alias='vRearConLengthFrameUID', json_schema_extra={"xml_kind": "element", "xml_name": 'vRearConLengthFrameUID'})
    start_cwb_con_frame_uid: StringUIDBaseType = Field(..., alias='startCwbConFrameUID', json_schema_extra={"xml_kind": "element", "xml_name": 'startCwbConFrameUID'})
    end_cwb_con_frame_uid: StringUIDBaseType = Field(..., alias='endCwbConFrameUID', json_schema_extra={"xml_kind": "element", "xml_name": 'endCwbConFrameUID'})
    h_fwd_reinfocement_element_uid: StringUIDBaseType = Field(..., alias='hFwdReinfocementElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'hFwdReinfocementElementUID'})
    h_rear_reinfocement_element_uid: StringUIDBaseType = Field(..., alias='hRearReinfocementElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'hRearReinfocementElementUID'})
    v_fwd_reinfocement_element_uid: StringUIDBaseType = Field(..., alias='vFwdReinfocementElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'vFwdReinfocementElementUID'})
    v_rear_reinfocement_element_uid: StringUIDBaseType = Field(..., alias='vRearReinfocementElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'vRearReinfocementElementUID'})
    cwb_con_reinfocement_element_uid: StringUIDBaseType = Field(..., alias='cwbConReinfocementElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'cwbConReinfocementElementUID'})

class CenterFuselageLateralPanelsType(ComplexBaseType):
    """CPACS 3.5.1 centerFuselageLateralPanelsType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    transition_frame_uid: StringUIDBaseType = Field(..., alias='transitionFrameUID', json_schema_extra={"xml_kind": "element", "xml_name": 'transitionFrameUID'})
    fwd_lat_panel_low_y: DoubleBaseType = Field(..., alias='fwdLatPanelLowY', json_schema_extra={"xml_kind": "element", "xml_name": 'fwdLatPanelLowY'})
    fwd_lat_panel_sheet_uid: StringUIDBaseType = Field(..., alias='fwdLatPanelSheetUID', json_schema_extra={"xml_kind": "element", "xml_name": 'fwdLatPanelSheetUID'})
    fwd_lat_panel_reinforcement_uid: StringUIDBaseType = Field(..., alias='fwdLatPanelReinforcementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'fwdLatPanelReinforcementUID'})
    rear_lat_panel_height_stringer_uid: StringUIDBaseType = Field(..., alias='rearLatPanelHeightStringerUID', json_schema_extra={"xml_kind": "element", "xml_name": 'rearLatPanelHeightStringerUID'})
    rear_lat_panel_sheet_uid: StringUIDBaseType = Field(..., alias='rearLatPanelSheetUID', json_schema_extra={"xml_kind": "element", "xml_name": 'rearLatPanelSheetUID'})
    rear_lat_panel_reinforcement_uid: StringUIDBaseType = Field(..., alias='rearLatPanelReinforcementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'rearLatPanelReinforcementUID'})

class CenterFuselageLongFloorBeamsConnectionType(ComplexBaseType):
    """CPACS 3.5.1 centerFuselageLongFloorBeamsConnectionType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    connection_profile_uid: StringUIDBaseType = Field(..., alias='connectionProfileUID', json_schema_extra={"xml_kind": "element", "xml_name": 'connectionProfileUID'})

class CenterFuselageLowWingConfigurationType(ComplexBaseType):
    """CPACS 3.5.1 centerFuselageLowWingConfigurationType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    center_fuselage_main_frames: CenterFuselageMainFramesType = Field(..., alias='centerFuselageMainFrames', json_schema_extra={"xml_kind": "element", "xml_name": 'centerFuselageMainFrames'})
    center_fuselage_pressure_floor: CenterFuselagePressureFloorType = Field(..., alias='centerFuselagePressureFloor', json_schema_extra={"xml_kind": "element", "xml_name": 'centerFuselagePressureFloor'})
    center_fuselage_sidebox: CenterFuselageSideboxType = Field(..., alias='centerFuselageSidebox', json_schema_extra={"xml_kind": "element", "xml_name": 'centerFuselageSidebox'})
    center_fuselage_lateral_panels: CenterFuselageLateralPanelsType = Field(..., alias='centerFuselageLateralPanels', json_schema_extra={"xml_kind": "element", "xml_name": 'centerFuselageLateralPanels'})
    center_fuselage_keelbeam: CenterFuselageKeelbeamType = Field(..., alias='centerFuselageKeelbeam', json_schema_extra={"xml_kind": "element", "xml_name": 'centerFuselageKeelbeam'})
    center_fuselage_long_floor_beams_connection: CenterFuselageLongFloorBeamsConnectionType = Field(..., alias='centerFuselageLongFloorBeamsConnection', json_schema_extra={"xml_kind": "element", "xml_name": 'centerFuselageLongFloorBeamsConnection'})

class CenterFuselageMainFramesType(ComplexBaseType):
    """CPACS 3.5.1 centerFuselageMainFramesType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    main_frame1_uid: StringUIDBaseType = Field(..., alias='mainFrame1UID', json_schema_extra={"xml_kind": "element", "xml_name": 'mainFrame1UID'})
    main_frame1_pressure_bulkhead_uid: StringUIDBaseType = Field(..., alias='mainFrame1PressureBulkheadUID', json_schema_extra={"xml_kind": "element", "xml_name": 'mainFrame1PressureBulkheadUID'})
    main_frame2_uid: StringUIDBaseType = Field(..., alias='mainFrame2UID', json_schema_extra={"xml_kind": "element", "xml_name": 'mainFrame2UID'})
    main_frame3_uid: StringUIDBaseType = Field(..., alias='mainFrame3UID', json_schema_extra={"xml_kind": "element", "xml_name": 'mainFrame3UID'})
    main_frame3_pressure_bulkhead_uid: StringUIDBaseType = Field(..., alias='mainFrame3PressureBulkheadUID', json_schema_extra={"xml_kind": "element", "xml_name": 'mainFrame3PressureBulkheadUID'})

class CenterFuselagePressureFloorType(ComplexBaseType):
    """CPACS 3.5.1 centerFuselagePressureFloorType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    position_z_stringer_uid: StringUIDBaseType = Field(..., alias='positionZStringerUID', json_schema_extra={"xml_kind": "element", "xml_name": 'positionZStringerUID'})
    start_horizontal_frame_uid: StringUIDBaseType = Field(..., alias='startHorizontalFrameUID', json_schema_extra={"xml_kind": "element", "xml_name": 'startHorizontalFrameUID'})
    membrane_radius: DoubleBaseType = Field(..., alias='membraneRadius', json_schema_extra={"xml_kind": "element", "xml_name": 'membraneRadius'})
    sheet_element_uid: StringUIDBaseType = Field(..., alias='sheetElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'sheetElementUID'})
    reinforcement_element_uid: StringUIDBaseType = Field(..., alias='reinforcementElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'reinforcementElementUID'})

class CenterFuselageSideboxType(ComplexBaseType):
    """CPACS 3.5.1 centerFuselageSideboxType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    sidebox_width_factor: DoubleBaseType = Field(..., alias='sideboxWidthFactor', json_schema_extra={"xml_kind": "element", "xml_name": 'sideboxWidthFactor'})
    sheet_element_uid: StringUIDBaseType = Field(..., alias='sheetElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'sheetElementUID'})

class CertificationCasesType(ComplexBaseType):
    """CPACS 3.5.1 certificationCasesType. """
    certification_case: List[WeightAndBalanceCaseType] = Field(default_factory=list, alias='certificationCase', json_schema_extra={"xml_kind": "element", "xml_name": 'certificationCase'})

class ChangeLogType(ComplexBaseType):
    """CPACS 3.5.1 changeLogType. """
    log_entry: List[LogEntryType] = Field(default_factory=list, alias='logEntry', json_schema_extra={"xml_kind": "element", "xml_name": 'logEntry'})

class ChargesCostType(ComplexBaseType):
    """CPACS 3.5.1 chargesCostType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    navigation: Optional[GenericCostType] = Field(default=None, alias='navigation', json_schema_extra={"xml_kind": "element", "xml_name": 'navigation'})
    landing: Optional[GenericCostType] = Field(default=None, alias='landing', json_schema_extra={"xml_kind": "element", "xml_name": 'landing'})
    ground: Optional[GenericCostType] = Field(default=None, alias='ground', json_schema_extra={"xml_kind": "element", "xml_name": 'ground'})
    environmental_fees: Optional[GenericCostType] = Field(default=None, alias='environmentalFees', json_schema_extra={"xml_kind": "element", "xml_name": 'environmentalFees'})

class ChordwisePartType(ComplexBaseType):
    """CPACS 3.5.1 chordwisePartType. """
    inner_border_to_segment_xsi: DoubleBaseType = Field(..., alias='innerBorderToSegmentXsi', json_schema_extra={"xml_kind": "element", "xml_name": 'innerBorderToSegmentXsi'})
    outer_border_to_segment_xsi: DoubleBaseType = Field(..., alias='outerBorderToSegmentXsi', json_schema_extra={"xml_kind": "element", "xml_name": 'outerBorderToSegmentXsi'})
    coefficients: AeroCaseCoefficientsType = Field(..., alias='coefficients', json_schema_extra={"xml_kind": "element", "xml_name": 'coefficients'})
    reference: CoefficientReferenceType = Field(..., alias='reference', json_schema_extra={"xml_kind": "element", "xml_name": 'reference'})

class ChordwisePartsType(ComplexBaseType):
    """CPACS 3.5.1 chordwisePartsType. """
    part: List[ChordwisePartType] = Field(default_factory=list, alias='part', json_schema_extra={"xml_kind": "element", "xml_name": 'part'})

class ClassDividerElementsType(ComplexBaseType):
    """CPACS 3.5.1 classDividerElementsType. """
    class_divider_element: List[VehicleElementBaseType] = Field(default_factory=list, alias='classDividerElement', json_schema_extra={"xml_kind": "element", "xml_name": 'classDividerElement'})

class ClassDividersType(ComplexBaseType):
    """CPACS 3.5.1 classDividersType. """
    class_divider: List[DeckComponentBaseType] = Field(default_factory=list, alias='classDivider', json_schema_extra={"xml_kind": "element", "xml_name": 'classDivider'})

class CockpitControlType(ComplexBaseType):
    """CPACS 3.5.1 cockpitControlType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: Optional[StringBaseType] = Field(default=None, alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    command_case_uid: List[StringUIDBaseType] = Field(default_factory=list, alias='commandCaseUID', json_schema_extra={"xml_kind": "element", "xml_name": 'commandCaseUID'})
    pilot_input: StringVectorBaseType = Field(..., alias='pilotInput', json_schema_extra={"xml_kind": "element", "xml_name": 'pilotInput'})
    command_output: StringVectorBaseType = Field(..., alias='commandOutput', json_schema_extra={"xml_kind": "element", "xml_name": 'commandOutput'})

class CockpitControlsType(ComplexBaseType):
    """CPACS 3.5.1 cockpitControlsType. """
    stick_pitch: CockpitControlType = Field(..., alias='stickPitch', json_schema_extra={"xml_kind": "element", "xml_name": 'stickPitch'})
    stick_roll: CockpitControlType = Field(..., alias='stickRoll', json_schema_extra={"xml_kind": "element", "xml_name": 'stickRoll'})
    pedals: CockpitControlType = Field(..., alias='pedals', json_schema_extra={"xml_kind": "element", "xml_name": 'pedals'})
    cockpit_control: List[CockpitControlType] = Field(default_factory=list, alias='cockpitControl', json_schema_extra={"xml_kind": "element", "xml_name": 'cockpitControl'})

class CoefficientReferenceType(ComplexBaseType):
    """CPACS 3.5.1 coefficientReferenceType. """
    area: DoubleBaseType = Field(..., alias='area', json_schema_extra={"xml_kind": "element", "xml_name": 'area'})
    length: DoubleBaseType = Field(..., alias='length', json_schema_extra={"xml_kind": "element", "xml_name": 'length'})
    geometry_point: PointXYZType = Field(..., alias='geometryPoint', json_schema_extra={"xml_kind": "element", "xml_name": 'geometryPoint'})
    deformation_translation: Optional[PointXYZType] = Field(default=None, alias='deformationTranslation', json_schema_extra={"xml_kind": "element", "xml_name": 'deformationTranslation'})
    deformation_rotation: Optional[PointXYZType] = Field(default=None, alias='deformationRotation', json_schema_extra={"xml_kind": "element", "xml_name": 'deformationRotation'})

class CoefficientsBreakdownComponentType(ComplexBaseType):
    """CPACS 3.5.1 coefficientsBreakdownComponentType. """
    component_uid: StringUIDBaseType = Field(..., alias='componentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'componentUID'})
    coefficients: AeroCaseCoefficientsType = Field(..., alias='coefficients', json_schema_extra={"xml_kind": "element", "xml_name": 'coefficients'})

class CoefficientsBreakdownComponentsType(ComplexBaseType):
    """CPACS 3.5.1 coefficientsBreakdownComponentsType. """
    component: List[CoefficientsBreakdownComponentType] = Field(default_factory=list, alias='component', json_schema_extra={"xml_kind": "element", "xml_name": 'component'})

class CoefficientsBreakdownSegmentType(ComplexBaseType):
    """CPACS 3.5.1 coefficientsBreakdownSegmentType. """
    segment_uid: StringUIDBaseType = Field(..., alias='segmentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'segmentUID'})
    coefficients: AeroCaseCoefficientsType = Field(..., alias='coefficients', json_schema_extra={"xml_kind": "element", "xml_name": 'coefficients'})
    strips: Optional[CoefficientsBreakdownStripsType] = Field(default=None, alias='strips', json_schema_extra={"xml_kind": "element", "xml_name": 'strips'})
    remaining_contributions: Optional[RemainingContributionsType] = Field(default=None, alias='remainingContributions', json_schema_extra={"xml_kind": "element", "xml_name": 'remainingContributions'})

class CoefficientsBreakdownStripType(ComplexBaseType):
    """CPACS 3.5.1 coefficientsBreakdownStripType. """
    to_segment_eta: DoubleBaseType = Field(..., alias='toSegmentEta', json_schema_extra={"xml_kind": "element", "xml_name": 'toSegmentEta'})
    coefficients: AeroCaseCoefficientsType = Field(..., alias='coefficients', json_schema_extra={"xml_kind": "element", "xml_name": 'coefficients'})
    reference: CoefficientReferenceType = Field(..., alias='reference', json_schema_extra={"xml_kind": "element", "xml_name": 'reference'})
    chordwise_parts: Optional[ChordwisePartsType] = Field(default=None, alias='chordwiseParts', json_schema_extra={"xml_kind": "element", "xml_name": 'chordwiseParts'})
    remaining_contributions: Optional[RemainingContributionsType] = Field(default=None, alias='remainingContributions', json_schema_extra={"xml_kind": "element", "xml_name": 'remainingContributions'})

class CoefficientsBreakdownStripsType(ComplexBaseType):
    """CPACS 3.5.1 coefficientsBreakdownStripsType. """
    strip: List[CoefficientsBreakdownStripType] = Field(default_factory=list, alias='strip', json_schema_extra={"xml_kind": "element", "xml_name": 'strip'})

class CoefficientsBreakdownType(ComplexBaseType):
    """CPACS 3.5.1 coefficientsBreakdownType. """
    wings: Optional[CoefficientsBreakdownWingsType] = Field(default=None, alias='wings', json_schema_extra={"xml_kind": "element", "xml_name": 'wings'})
    other_components: Optional[CoefficientsBreakdownComponentsType] = Field(default=None, alias='otherComponents', json_schema_extra={"xml_kind": "element", "xml_name": 'otherComponents'})
    remaining_contributions: Optional[RemainingContributionsType] = Field(default=None, alias='remainingContributions', json_schema_extra={"xml_kind": "element", "xml_name": 'remainingContributions'})

class CoefficientsBreakdownWingSegmentsType(ComplexBaseType):
    """CPACS 3.5.1 coefficientsBreakdownWingSegmentsType. """
    segment: List[CoefficientsBreakdownSegmentType] = Field(default_factory=list, alias='segment', json_schema_extra={"xml_kind": "element", "xml_name": 'segment'})

class CoefficientsBreakdownWingType(ComplexBaseType):
    """CPACS 3.5.1 coefficientsBreakdownWingType. """
    wing_uid: StringUIDBaseType = Field(..., alias='wingUID', json_schema_extra={"xml_kind": "element", "xml_name": 'wingUID'})
    coefficients: AeroCaseCoefficientsType = Field(..., alias='coefficients', json_schema_extra={"xml_kind": "element", "xml_name": 'coefficients'})
    segments: Optional[CoefficientsBreakdownWingSegmentsType] = Field(default=None, alias='segments', json_schema_extra={"xml_kind": "element", "xml_name": 'segments'})
    remaining_contributions: Optional[RemainingContributionsType] = Field(default=None, alias='remainingContributions', json_schema_extra={"xml_kind": "element", "xml_name": 'remainingContributions'})

class CoefficientsBreakdownWingsType(ComplexBaseType):
    """CPACS 3.5.1 coefficientsBreakdownWingsType. """
    wing: List[CoefficientsBreakdownWingType] = Field(default_factory=list, alias='wing', json_schema_extra={"xml_kind": "element", "xml_name": 'wing'})

class CommandCaseCommandType(ComplexBaseType):
    """CPACS 3.5.1 commandCaseCommandType. """
    control_distributor_uid: Optional[StringUIDBaseType] = Field(default=None, alias='controlDistributorUID', json_schema_extra={"xml_kind": "element", "xml_name": 'controlDistributorUID'})
    control_function_uid: Optional[StringUIDBaseType] = Field(default=None, alias='controlFunctionUID', json_schema_extra={"xml_kind": "element", "xml_name": 'controlFunctionUID'})
    gain: DoubleBaseType = Field(..., alias='gain', json_schema_extra={"xml_kind": "element", "xml_name": 'gain'})

class CommandCaseType(ComplexBaseType):
    """CPACS 3.5.1 commandCaseType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: Optional[StringBaseType] = Field(default=None, alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    command: List[CommandCaseCommandType] = Field(default_factory=list, alias='command', json_schema_extra={"xml_kind": "element", "xml_name": 'command'})

class CommandCasesType(ComplexBaseType):
    """CPACS 3.5.1 commandCasesType. """
    dp: CommandCaseType = Field(..., alias='dp', json_schema_extra={"xml_kind": "element", "xml_name": 'dp'})
    dq: CommandCaseType = Field(..., alias='dq', json_schema_extra={"xml_kind": "element", "xml_name": 'dq'})
    dr: CommandCaseType = Field(..., alias='dr', json_schema_extra={"xml_kind": "element", "xml_name": 'dr'})
    dx: Optional[CommandCaseType] = Field(default=None, alias='dx', json_schema_extra={"xml_kind": "element", "xml_name": 'dx'})
    dy: Optional[CommandCaseType] = Field(default=None, alias='dy', json_schema_extra={"xml_kind": "element", "xml_name": 'dy'})
    dz: Optional[CommandCaseType] = Field(default=None, alias='dz', json_schema_extra={"xml_kind": "element", "xml_name": 'dz'})
    command_case: List[CommandCaseType] = Field(default_factory=list, alias='commandCase', json_schema_extra={"xml_kind": "element", "xml_name": 'commandCase'})

class CompartmentGeometryType(ComplexBaseType):
    """CPACS 3.5.1 compartmentGeometryType. """
    boundary_element_uid: List[StringUIDBaseType] = Field(default_factory=list, alias='boundaryElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'boundaryElementUID'})

class CompartmentType(ComplexBaseType):
    """CPACS 3.5.1 compartmentType. The compartment defines an enclosed volume in the fuselage. It is defined by a set of border geometries. This could be pressureBulkheads, walls or floors and they are referenced by"""
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    geometry: CompartmentGeometryType = Field(..., alias='geometry', json_schema_extra={"xml_kind": "element", "xml_name": 'geometry'})
    name: Optional[StringBaseType] = Field(default=None, alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    design_volume: Optional[CompartmentTypeDesignVolumeInline] = Field(default=None, alias='designVolume', json_schema_extra={"xml_kind": "element", "xml_name": 'designVolume'})

class CompartmentsType(ComplexBaseType):
    """CPACS 3.5.1 compartmentsType. """
    compartment: List[CompartmentType] = Field(default_factory=list, alias='compartment', json_schema_extra={"xml_kind": "element", "xml_name": 'compartment'})

class ComponentCostType(ComplexBaseType):
    """CPACS 3.5.1 componentCostType. """
    component: List[GenericCostType] = Field(default_factory=list, alias='component', json_schema_extra={"xml_kind": "element", "xml_name": 'component'})

class ComponentSegmentPathType(ComplexBaseType):
    """CPACS 3.5.1 componentSegmentPathType. """
    hinge_point: EtaXsiRelHeightPointType = Field(..., alias='hingePoint', json_schema_extra={"xml_kind": "element", "xml_name": 'hingePoint'})
    hinge_rotation: PointXYZType = Field(..., alias='hingeRotation', json_schema_extra={"xml_kind": "element", "xml_name": 'hingeRotation'})
    steps: List[ComponentSegmentStepsType] = Field(default_factory=list, alias='steps', json_schema_extra={"xml_kind": "element", "xml_name": 'steps'})

class ComponentSegmentStepType(ComplexBaseType):
    """CPACS 3.5.1 componentSegmentStepType. """
    control_parameter: DoubleBaseType = Field(..., alias='controlParameter', json_schema_extra={"xml_kind": "element", "xml_name": 'controlParameter'})
    hinge_translation: Optional[PointXYZType] = Field(default=None, alias='hingeTranslation', json_schema_extra={"xml_kind": "element", "xml_name": 'hingeTranslation'})
    hinge_line_rotation: Optional[DoubleBaseType] = Field(default=None, alias='hingeLineRotation', json_schema_extra={"xml_kind": "element", "xml_name": 'hingeLineRotation'})

class ComponentSegmentStepsType(ComplexBaseType):
    """CPACS 3.5.1 componentSegmentStepsType. """
    step: List[ComponentSegmentStepType] = Field(default_factory=list, alias='step', json_schema_extra={"xml_kind": "element", "xml_name": 'step'})

class ComponentSegmentType(ComplexBaseType):
    """CPACS 3.5.1 componentSegmentType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    from_element_uid: StringUIDBaseType = Field(..., alias='fromElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'fromElementUID'})
    to_element_uid: StringUIDBaseType = Field(..., alias='toElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'toElementUID'})
    structure: Optional[WingComponentSegmentStructureType] = Field(default=None, alias='structure', json_schema_extra={"xml_kind": "element", "xml_name": 'structure'})
    control_surfaces: Optional[ControlSurfacesType] = Field(default=None, alias='controlSurfaces', json_schema_extra={"xml_kind": "element", "xml_name": 'controlSurfaces'})
    path: Optional[ComponentSegmentPathType] = Field(default=None, alias='path', json_schema_extra={"xml_kind": "element", "xml_name": 'path'})
    wing_fuselage_attachments: Optional[WingFuselageAttachmentsType] = Field(default=None, alias='wingFuselageAttachments', json_schema_extra={"xml_kind": "element", "xml_name": 'wingFuselageAttachments'})
    wing_wing_attachments: Optional[WingWingAttachmentsType] = Field(default=None, alias='wingWingAttachments', json_schema_extra={"xml_kind": "element", "xml_name": 'wingWingAttachments'})
    wing_fuel_tanks: Optional[WingFuelTanksType] = Field(default=None, alias='wingFuelTanks', json_schema_extra={"xml_kind": "element", "xml_name": 'wingFuelTanks'})
    wing_structural_mounts: Optional[WingStructuralMountsType] = Field(default=None, alias='wingStructuralMounts', json_schema_extra={"xml_kind": "element", "xml_name": 'wingStructuralMounts'})

class ComponentSegmentsType(ComplexBaseType):
    """CPACS 3.5.1 componentSegmentsType. """
    component_segment: List[ComponentSegmentType] = Field(default_factory=list, alias='componentSegment', json_schema_extra={"xml_kind": "element", "xml_name": 'componentSegment'})

class ComponentType(ComplexBaseType):
    """CPACS 3.5.1 componentType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    system_element_uid: StringUIDBaseType = Field(..., alias='systemElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'systemElementUID'})
    parent_uid: Optional[StringUIDBaseType] = Field(default=None, alias='parentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'parentUID'})
    transformation: Optional[TransformationSE3Type] = Field(default=None, alias='transformation', json_schema_extra={"xml_kind": "element", "xml_name": 'transformation'})
    structural_mount_ui_ds: Optional[UIDSequenceType] = Field(default=None, alias='structuralMountUIDs', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralMountUIDs'})

class ComponentsType(ComplexBaseType):
    """CPACS 3.5.1 componentsType. """
    component: List[ComponentType] = Field(default_factory=list, alias='component', json_schema_extra={"xml_kind": "element", "xml_name": 'component'})

class CompositeLayerType(ComplexBaseType):
    """CPACS 3.5.1 compositeLayerType. This type defines single composite layers by giving a ply thickness, ply reference angle and a materialUID."""
    name: Optional[StringBaseType] = Field(default=None, alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    thickness: DoubleBaseType = Field(..., alias='thickness', json_schema_extra={"xml_kind": "element", "xml_name": 'thickness'})
    phi: DoubleBaseType = Field(..., alias='phi', json_schema_extra={"xml_kind": "element", "xml_name": 'phi'})
    material_uid: StringUIDBaseType = Field(..., alias='materialUID', json_schema_extra={"xml_kind": "element", "xml_name": 'materialUID'})

class CompositeType(ComplexBaseType):
    """CPACS 3.5.1 compositeType. Within this type individual stackings of composites can be introduced by defining an offset and a set of composite layers. The order of the composite layers defines the stacking or"""
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    offset: Optional[DoubleBaseType] = Field(default=None, alias='offset', json_schema_extra={"xml_kind": "element", "xml_name": 'offset'})
    composite_layer: List[CompositeLayerType] = Field(default_factory=list, alias='compositeLayer', json_schema_extra={"xml_kind": "element", "xml_name": 'compositeLayer'})

class CompositesType(ComplexBaseType):
    """CPACS 3.5.1 compositesType. """
    composite: List[CompositeType] = Field(default_factory=list, alias='composite', json_schema_extra={"xml_kind": "element", "xml_name": 'composite'})

class ConeType(ComplexBaseType):
    """CPACS 3.5.1 coneType. """
    lower_radius: DoubleBaseType = Field(..., alias='lowerRadius', json_schema_extra={"xml_kind": "element", "xml_name": 'lowerRadius'})
    upper_radius: Optional[DoubleBaseType] = Field(default=None, alias='upperRadius', json_schema_extra={"xml_kind": "element", "xml_name": 'upperRadius'})
    height: DoubleBaseType = Field(..., alias='height', json_schema_extra={"xml_kind": "element", "xml_name": 'height'})
    transformation: Optional[TransformationSE3Type] = Field(default=None, alias='transformation', json_schema_extra={"xml_kind": "element", "xml_name": 'transformation'})

class ConesType(ComplexBaseType):
    """CPACS 3.5.1 conesType. """
    cone: List[ConeType] = Field(default_factory=list, alias='cone', json_schema_extra={"xml_kind": "element", "xml_name": 'cone'})

class ConfigurationDefinitionType(ComplexBaseType):
    """CPACS 3.5.1 configurationDefinitionType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    control_elements: Optional[AircraftControlElementsType] = Field(default=None, alias='controlElements', json_schema_extra={"xml_kind": "element", "xml_name": 'controlElements'})
    energy_carriers: Optional[StoredEnergyCarriersType] = Field(default=None, alias='energyCarriers', json_schema_extra={"xml_kind": "element", "xml_name": 'energyCarriers'})

class ConfigurationDefinitionsType(ComplexBaseType):
    """CPACS 3.5.1 configurationDefinitionsType. """
    configuration_definition: List[ConfigurationDefinitionType] = Field(default_factory=list, alias='configurationDefinition', json_schema_extra={"xml_kind": "element", "xml_name": 'configurationDefinition'})

class ConfigurationReferenceType(ComplexBaseType):
    """CPACS 3.5.1 configurationReferenceType. """
    u_id: StringUIDBaseType = Field(..., alias='uID', json_schema_extra={"xml_kind": "element", "xml_name": 'uID'})
    vector_index: Optional[PosExcl0IntBaseType] = Field(default=None, alias='vectorIndex', json_schema_extra={"xml_kind": "element", "xml_name": 'vectorIndex'})

class ConfigurationReferencesType(ComplexBaseType):
    """CPACS 3.5.1 configurationReferencesType. """
    configuration: List[ConfigurationReferenceType] = Field(default_factory=list, alias='configuration', json_schema_extra={"xml_kind": "element", "xml_name": 'configuration'})

class ConfigurationType(ComplexBaseType):
    """CPACS 3.5.1 configurationType. """
    configuration_definition_uid: Optional[StringUIDBaseType] = Field(default=None, alias='configurationDefinitionUID', json_schema_extra={"xml_kind": "element", "xml_name": 'configurationDefinitionUID'})
    control_elements: Optional[AircraftControlElementsType] = Field(default=None, alias='controlElements', json_schema_extra={"xml_kind": "element", "xml_name": 'controlElements'})

class ConnectivitiesType(ComplexBaseType):
    """CPACS 3.5.1 connectivitiesType. """
    connectivity: List[ConnectivityType] = Field(default_factory=list, alias='connectivity', json_schema_extra={"xml_kind": "element", "xml_name": 'connectivity'})

class ConnectivityType(ComplexBaseType):
    """CPACS 3.5.1 connectivityType. """
    load_app_point1_id: IntegerBaseType = Field(..., alias='loadAppPoint1ID', json_schema_extra={"xml_kind": "element", "xml_name": 'loadAppPoint1ID'})
    load_app_point2_id: IntegerBaseType = Field(..., alias='loadAppPoint2ID', json_schema_extra={"xml_kind": "element", "xml_name": 'loadAppPoint2ID'})
    rotation: Optional[PointXYZType] = Field(default=None, alias='rotation', json_schema_extra={"xml_kind": "element", "xml_name": 'rotation'})
    stiffness: Optional[StiffnessType] = Field(default=None, alias='stiffness', json_schema_extra={"xml_kind": "element", "xml_name": 'stiffness'})

class ConstraintSettingsType(ComplexBaseType):
    """CPACS 3.5.1 constraintSettingsType. """
    reference_end_condition_uid: Optional[StringUIDBaseType] = Field(default=None, alias='referenceEndConditionUID', json_schema_extra={"xml_kind": "element", "xml_name": 'referenceEndConditionUID'})
    end_condition_ratio: Optional[DoubleVectorBaseType] = Field(default=None, alias='endConditionRatio', json_schema_extra={"xml_kind": "element", "xml_name": 'endConditionRatio'})
    continuity: Optional[ConstraintSettingsTypeContinuityInline] = Field(default=None, alias='continuity', json_schema_extra={"xml_kind": "element", "xml_name": 'continuity'})
    calibrated_air_speed: Optional[DoubleVectorConstraintBaseType] = Field(default=None, alias='calibratedAirSpeed', json_schema_extra={"xml_kind": "element", "xml_name": 'calibratedAirSpeed'})
    mach_number: Optional[DoubleVectorConstraintBaseType] = Field(default=None, alias='machNumber', json_schema_extra={"xml_kind": "element", "xml_name": 'machNumber'})
    climb_angle: Optional[DoubleVectorConstraintBaseType] = Field(default=None, alias='climbAngle', json_schema_extra={"xml_kind": "element", "xml_name": 'climbAngle'})
    rate_of_climb: Optional[DoubleConstraintBaseType] = Field(default=None, alias='rateOfClimb', json_schema_extra={"xml_kind": "element", "xml_name": 'rateOfClimb'})
    step_climb_specific_excess_power: Optional[DoubleConstraintBaseType] = Field(default=None, alias='stepClimbSpecificExcessPower', json_schema_extra={"xml_kind": "element", "xml_name": 'stepClimbSpecificExcessPower'})
    step_climb_altitude_difference: Optional[DoubleVectorConstraintBaseType] = Field(default=None, alias='stepClimbAltitudeDifference', json_schema_extra={"xml_kind": "element", "xml_name": 'stepClimbAltitudeDifference'})
    heading: Optional[DoubleVectorConstraintBaseType] = Field(default=None, alias='heading', json_schema_extra={"xml_kind": "element", "xml_name": 'heading'})
    turn_angle: Optional[DoubleVectorConstraintBaseType] = Field(default=None, alias='turnAngle', json_schema_extra={"xml_kind": "element", "xml_name": 'turnAngle'})
    rate_of_turn: Optional[DoubleVectorConstraintBaseType] = Field(default=None, alias='rateOfTurn', json_schema_extra={"xml_kind": "element", "xml_name": 'rateOfTurn'})
    thrust_setting: Optional[DoubleVectorConstraintBaseType] = Field(default=None, alias='thrustSetting', json_schema_extra={"xml_kind": "element", "xml_name": 'thrustSetting'})
    acceleration: Optional[DoubleVectorConstraintBaseType] = Field(default=None, alias='acceleration', json_schema_extra={"xml_kind": "element", "xml_name": 'acceleration'})
    load_factor: Optional[DoubleVectorConstraintBaseType] = Field(default=None, alias='loadFactor', json_schema_extra={"xml_kind": "element", "xml_name": 'loadFactor'})
    altitude: Optional[DoubleVectorConstraintBaseType] = Field(default=None, alias='altitude', json_schema_extra={"xml_kind": "element", "xml_name": 'altitude'})
    priority_setting: Optional[ConstraintSettingsTypePrioritySettingInline] = Field(default=None, alias='prioritySetting', json_schema_extra={"xml_kind": "element", "xml_name": 'prioritySetting'})

class ConstraintsType(ComplexBaseType):
    """CPACS 3.5.1 constraintsType. """
    constraint: List[ConstraintSettingsType] = Field(default_factory=list, alias='constraint', json_schema_extra={"xml_kind": "element", "xml_name": 'constraint'})

class ContourReferenceType(ComplexBaseType):
    """CPACS 3.5.1 contourReferenceType. """
    airfoil_uid: StringUIDBaseType = Field(..., alias='airfoilUID', json_schema_extra={"xml_kind": "element", "xml_name": 'airfoilUID'})
    rot_x: DoubleBaseType = Field(..., alias='rotX', json_schema_extra={"xml_kind": "element", "xml_name": 'rotX'})
    scal_y: DoubleBaseType = Field(..., alias='scalY', json_schema_extra={"xml_kind": "element", "xml_name": 'scalY'})
    scal_z: DoubleBaseType = Field(..., alias='scalZ', json_schema_extra={"xml_kind": "element", "xml_name": 'scalZ'})

class ControlDistributorType(ComplexBaseType):
    """CPACS 3.5.1 controlDistributorType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: Optional[StringBaseType] = Field(default=None, alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    command_inputs: StringVectorBaseType = Field(..., alias='commandInputs', json_schema_extra={"xml_kind": "element", "xml_name": 'commandInputs'})
    control_elements: ControlElementsType = Field(..., alias='controlElements', json_schema_extra={"xml_kind": "element", "xml_name": 'controlElements'})

class ControlDistributorsType(ComplexBaseType):
    """CPACS 3.5.1 controlDistributorsType. """
    control_distributor: List[ControlDistributorType] = Field(default_factory=list, alias='controlDistributor', json_schema_extra={"xml_kind": "element", "xml_name": 'controlDistributor'})

class ControlElementType(ComplexBaseType):
    """CPACS 3.5.1 controlElementType. """
    control_device_uid: StringUIDBaseType = Field(..., alias='controlDeviceUID', json_schema_extra={"xml_kind": "element", "xml_name": 'controlDeviceUID'})
    control_parameters: StringVectorBaseType = Field(..., alias='controlParameters', json_schema_extra={"xml_kind": "element", "xml_name": 'controlParameters'})

class ControlElementsType(ComplexBaseType):
    """CPACS 3.5.1 controlElementsType. """
    control_element: List[ControlElementType] = Field(default_factory=list, alias='controlElement', json_schema_extra={"xml_kind": "element", "xml_name": 'controlElement'})

class ControlFunctionType(ComplexBaseType):
    """CPACS 3.5.1 controlFunctionType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    control_distributor_uid: StringUIDBaseType = Field(..., alias='controlDistributorUID', json_schema_extra={"xml_kind": "element", "xml_name": 'controlDistributorUID'})
    k_rate: DoubleBaseType = Field(..., alias='kRate', json_schema_extra={"xml_kind": "element", "xml_name": 'kRate'})
    k_rate_i: DoubleBaseType = Field(..., alias='kRateI', json_schema_extra={"xml_kind": "element", "xml_name": 'kRateI'})
    k_angle: DoubleBaseType = Field(..., alias='kAngle', json_schema_extra={"xml_kind": "element", "xml_name": 'kAngle'})
    k_angle_i: DoubleBaseType = Field(..., alias='kAngleI', json_schema_extra={"xml_kind": "element", "xml_name": 'kAngleI'})
    k_angle_rate_f1: DoubleBaseType = Field(..., alias='kAngleRateF1', json_schema_extra={"xml_kind": "element", "xml_name": 'kAngleRateF1'})
    k_angle_rate_f2: DoubleBaseType = Field(..., alias='kAngleRateF2', json_schema_extra={"xml_kind": "element", "xml_name": 'kAngleRateF2'})

class ControlFunctionsType(ComplexBaseType):
    """CPACS 3.5.1 controlFunctionsType. """
    control_function: List[ControlFunctionType] = Field(default_factory=list, alias='controlFunction', json_schema_extra={"xml_kind": "element", "xml_name": 'controlFunction'})

class ControlLawModeType(ComplexBaseType):
    """CPACS 3.5.1 controlLawModeType. """
    control_functions: ControlFunctionsType = Field(..., alias='controlFunctions', json_schema_extra={"xml_kind": "element", "xml_name": 'controlFunctions'})

class ControlLawModesType(ComplexBaseType):
    """CPACS 3.5.1 controlLawModesType. """
    mode: List[ControlLawModeType] = Field(default_factory=list, alias='mode', json_schema_extra={"xml_kind": "element", "xml_name": 'mode'})

class ControlLawsType(ComplexBaseType):
    """CPACS 3.5.1 controlLawsType. """
    manual_modes: ControlLawModesType = Field(..., alias='manualModes', json_schema_extra={"xml_kind": "element", "xml_name": 'manualModes'})
    automatic_modes: ControlLawModesType = Field(..., alias='automaticModes', json_schema_extra={"xml_kind": "element", "xml_name": 'automaticModes'})

class ControlSurfaceActuatorType(ComplexBaseType):
    """CPACS 3.5.1 controlSurfaceActuatorType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    actuator_uid: StringUIDBaseType = Field(..., alias='actuatorUID', json_schema_extra={"xml_kind": "element", "xml_name": 'actuatorUID'})
    attachment: ActuatorAttachmentType = Field(..., alias='attachment', json_schema_extra={"xml_kind": "element", "xml_name": 'attachment'})

class ControlSurfaceActuatorsType(ComplexBaseType):
    """CPACS 3.5.1 controlSurfaceActuatorsType. """
    actuator: List[ControlSurfaceActuatorType] = Field(default_factory=list, alias='actuator', json_schema_extra={"xml_kind": "element", "xml_name": 'actuator'})

class ControlSurfaceAirfoilType(ComplexBaseType):
    """CPACS 3.5.1 controlSurfaceAirfoilType. """
    eta: EtaIsoLineType = Field(..., alias='eta', json_schema_extra={"xml_kind": "element", "xml_name": 'eta'})
    airfoil_uid: StringUIDBaseType = Field(..., alias='airfoilUID', json_schema_extra={"xml_kind": "element", "xml_name": 'airfoilUID'})
    rot_x: DoubleBaseType = Field(..., alias='rotX', json_schema_extra={"xml_kind": "element", "xml_name": 'rotX'})
    rot_z: DoubleBaseType = Field(..., alias='rotZ', json_schema_extra={"xml_kind": "element", "xml_name": 'rotZ'})
    scal_y: DoubleBaseType = Field(..., alias='scalY', json_schema_extra={"xml_kind": "element", "xml_name": 'scalY'})
    scal_z: DoubleBaseType = Field(..., alias='scalZ', json_schema_extra={"xml_kind": "element", "xml_name": 'scalZ'})

class ControlSurfaceBorderLeadingEdgeType(ComplexBaseType):
    """CPACS 3.5.1 controlSurfaceBorderLeadingEdgeType. """
    eta_le: EtaIsoLineType = Field(..., alias='etaLE', json_schema_extra={"xml_kind": "element", "xml_name": 'etaLE'})
    eta_te: Optional[EtaIsoLineType] = Field(default=None, alias='etaTE', json_schema_extra={"xml_kind": "element", "xml_name": 'etaTE'})
    xsi_te: Optional[XsiIsoLineType] = Field(default=None, alias='xsiTE', json_schema_extra={"xml_kind": "element", "xml_name": 'xsiTE'})
    xsi_te_upper: Optional[DoubleBaseType] = Field(default=None, alias='xsiTEUpper', json_schema_extra={"xml_kind": "element", "xml_name": 'xsiTEUpper'})
    xsi_te_lower: Optional[DoubleBaseType] = Field(default=None, alias='xsiTELower', json_schema_extra={"xml_kind": "element", "xml_name": 'xsiTELower'})
    inner_shape: Optional[LeadingEdgeHollowType] = Field(default=None, alias='innerShape', json_schema_extra={"xml_kind": "element", "xml_name": 'innerShape'})
    leading_edge_shape: Optional[LeadingEdgeShapeType] = Field(default=None, alias='leadingEdgeShape', json_schema_extra={"xml_kind": "element", "xml_name": 'leadingEdgeShape'})
    airfoil: Optional[ContourReferenceType] = Field(default=None, alias='airfoil', json_schema_extra={"xml_kind": "element", "xml_name": 'airfoil'})

class ControlSurfaceBorderSpoilerType(ComplexBaseType):
    """CPACS 3.5.1 controlSurfaceBorderSpoilerType. """
    eta_le: EtaIsoLineType = Field(..., alias='etaLE', json_schema_extra={"xml_kind": "element", "xml_name": 'etaLE'})
    eta_te: Optional[EtaIsoLineType] = Field(default=None, alias='etaTE', json_schema_extra={"xml_kind": "element", "xml_name": 'etaTE'})
    xsi_le: XsiIsoLineType = Field(..., alias='xsiLE', json_schema_extra={"xml_kind": "element", "xml_name": 'xsiLE'})
    xsi_te: XsiIsoLineType = Field(..., alias='xsiTE', json_schema_extra={"xml_kind": "element", "xml_name": 'xsiTE'})
    rel_height_le: Optional[DoubleBaseType] = Field(default=None, alias='relHeightLE', json_schema_extra={"xml_kind": "element", "xml_name": 'relHeightLE'})
    leading_edge_shape: Optional[LeadingEdgeShapeType] = Field(default=None, alias='leadingEdgeShape', json_schema_extra={"xml_kind": "element", "xml_name": 'leadingEdgeShape'})
    airfoil: Optional[ContourReferenceType] = Field(default=None, alias='airfoil', json_schema_extra={"xml_kind": "element", "xml_name": 'airfoil'})

class ControlSurfaceBorderTrailingEdgeType(ComplexBaseType):
    """CPACS 3.5.1 controlSurfaceBorderTrailingEdgeType. """
    eta_le: EtaIsoLineType = Field(..., alias='etaLE', json_schema_extra={"xml_kind": "element", "xml_name": 'etaLE'})
    eta_te: Optional[EtaIsoLineType] = Field(default=None, alias='etaTE', json_schema_extra={"xml_kind": "element", "xml_name": 'etaTE'})
    xsi_le: XsiIsoLineType = Field(..., alias='xsiLE', json_schema_extra={"xml_kind": "element", "xml_name": 'xsiLE'})
    inner_shape: Optional[LeadingEdgeHollowType] = Field(default=None, alias='innerShape', json_schema_extra={"xml_kind": "element", "xml_name": 'innerShape'})
    leading_edge_shape: Optional[LeadingEdgeShapeType] = Field(default=None, alias='leadingEdgeShape', json_schema_extra={"xml_kind": "element", "xml_name": 'leadingEdgeShape'})
    airfoil: Optional[ContourReferenceType] = Field(default=None, alias='airfoil', json_schema_extra={"xml_kind": "element", "xml_name": 'airfoil'})

class ControlSurfaceContoursType(ComplexBaseType):
    """CPACS 3.5.1 controlSurfaceContoursType. """
    intermediate_airfoil: List[ControlSurfaceAirfoilType] = Field(default_factory=list, alias='intermediateAirfoil', json_schema_extra={"xml_kind": "element", "xml_name": 'intermediateAirfoil'})

class ControlSurfaceDeflectionVectorType(ComplexBaseType):
    """CPACS 3.5.1 controlSurfaceDeflectionVectorType. """
    control_surface_uid: StringUIDBaseType = Field(..., alias='controlSurfaceUID', json_schema_extra={"xml_kind": "element", "xml_name": 'controlSurfaceUID'})
    control_parameters: StringVectorBaseType = Field(..., alias='controlParameters', json_schema_extra={"xml_kind": "element", "xml_name": 'controlParameters'})

class ControlSurfaceDeflectionVectorsType(ComplexBaseType):
    """CPACS 3.5.1 controlSurfaceDeflectionVectorsType. """
    control_surface: List[ControlSurfaceDeflectionVectorType] = Field(default_factory=list, alias='controlSurface', json_schema_extra={"xml_kind": "element", "xml_name": 'controlSurface'})

class ControlSurfaceHingeMomentMapType(ComplexBaseType):
    """CPACS 3.5.1 controlSurfaceHingeMomentMapType. """
    control_surface_uid: StringUIDBaseType = Field(..., alias='controlSurfaceUID', json_schema_extra={"xml_kind": "element", "xml_name": 'controlSurfaceUID'})
    control_parameters: StringVectorBaseType = Field(..., alias='controlParameters', json_schema_extra={"xml_kind": "element", "xml_name": 'controlParameters'})
    dcd: Optional[StringArrayBaseType] = Field(default=None, alias='dcd', json_schema_extra={"xml_kind": "element", "xml_name": 'dcd'})
    dcs: Optional[StringArrayBaseType] = Field(default=None, alias='dcs', json_schema_extra={"xml_kind": "element", "xml_name": 'dcs'})
    dcl: Optional[StringArrayBaseType] = Field(default=None, alias='dcl', json_schema_extra={"xml_kind": "element", "xml_name": 'dcl'})
    dcmd: Optional[StringArrayBaseType] = Field(default=None, alias='dcmd', json_schema_extra={"xml_kind": "element", "xml_name": 'dcmd'})
    dcms: Optional[StringArrayBaseType] = Field(default=None, alias='dcms', json_schema_extra={"xml_kind": "element", "xml_name": 'dcms'})
    dcml: Optional[StringArrayBaseType] = Field(default=None, alias='dcml', json_schema_extra={"xml_kind": "element", "xml_name": 'dcml'})

class ControlSurfaceHingeMomentMapsType(ComplexBaseType):
    """CPACS 3.5.1 controlSurfaceHingeMomentMapsType. """
    control_surface: List[ControlSurfaceHingeMomentMapType] = Field(default_factory=list, alias='controlSurface', json_schema_extra={"xml_kind": "element", "xml_name": 'controlSurface'})

class ControlSurfaceHingePointType(ComplexBaseType):
    """CPACS 3.5.1 controlSurfaceHingePointType. """
    hinge_xsi: DoubleBaseType = Field(..., alias='hingeXsi', json_schema_extra={"xml_kind": "element", "xml_name": 'hingeXsi'})
    hinge_rel_height: DoubleBaseType = Field(..., alias='hingeRelHeight', json_schema_extra={"xml_kind": "element", "xml_name": 'hingeRelHeight'})
    translation: Optional[PointType] = Field(default=None, alias='translation', json_schema_extra={"xml_kind": "element", "xml_name": 'translation'})

class ControlSurfaceOuterShapeLeadingEdgeType(ComplexBaseType):
    """CPACS 3.5.1 controlSurfaceOuterShapeLeadingEdgeType. """
    inner_border: ControlSurfaceBorderLeadingEdgeType = Field(..., alias='innerBorder', json_schema_extra={"xml_kind": "element", "xml_name": 'innerBorder'})
    outer_border: ControlSurfaceBorderLeadingEdgeType = Field(..., alias='outerBorder', json_schema_extra={"xml_kind": "element", "xml_name": 'outerBorder'})
    intermediate_airfoils: Optional[ControlSurfaceContoursType] = Field(default=None, alias='intermediateAirfoils', json_schema_extra={"xml_kind": "element", "xml_name": 'intermediateAirfoils'})

class ControlSurfaceOuterShapeSpoilerType(ComplexBaseType):
    """CPACS 3.5.1 controlSurfaceOuterShapeSpoilerType. """
    inner_border: ControlSurfaceBorderSpoilerType = Field(..., alias='innerBorder', json_schema_extra={"xml_kind": "element", "xml_name": 'innerBorder'})
    outer_border: ControlSurfaceBorderSpoilerType = Field(..., alias='outerBorder', json_schema_extra={"xml_kind": "element", "xml_name": 'outerBorder'})
    intermediate_airfoils: Optional[ControlSurfaceContoursType] = Field(default=None, alias='intermediateAirfoils', json_schema_extra={"xml_kind": "element", "xml_name": 'intermediateAirfoils'})

class ControlSurfaceOuterShapeTrailingEdgeType(ComplexBaseType):
    """CPACS 3.5.1 controlSurfaceOuterShapeTrailingEdgeType. """
    inner_border: ControlSurfaceBorderTrailingEdgeType = Field(..., alias='innerBorder', json_schema_extra={"xml_kind": "element", "xml_name": 'innerBorder'})
    outer_border: ControlSurfaceBorderTrailingEdgeType = Field(..., alias='outerBorder', json_schema_extra={"xml_kind": "element", "xml_name": 'outerBorder'})
    intermediate_airfoils: Optional[ControlSurfaceContoursType] = Field(default=None, alias='intermediateAirfoils', json_schema_extra={"xml_kind": "element", "xml_name": 'intermediateAirfoils'})

class ControlSurfacePathType(ComplexBaseType):
    """CPACS 3.5.1 controlSurfacePathType. """
    inner_hinge_point: ControlSurfaceHingePointType = Field(..., alias='innerHingePoint', json_schema_extra={"xml_kind": "element", "xml_name": 'innerHingePoint'})
    outer_hinge_point: ControlSurfaceHingePointType = Field(..., alias='outerHingePoint', json_schema_extra={"xml_kind": "element", "xml_name": 'outerHingePoint'})
    steps: ControlSurfaceStepsType = Field(..., alias='steps', json_schema_extra={"xml_kind": "element", "xml_name": 'steps'})

class ControlSurfacePerformanceMapOldType(ComplexBaseType):
    """CPACS 3.5.1 controlSurfacePerformanceMapOldType. """
    control_surface_uid: StringUIDBaseType = Field(..., alias='controlSurfaceUID', json_schema_extra={"xml_kind": "element", "xml_name": 'controlSurfaceUID'})
    rel_deflection: StringVectorBaseType = Field(..., alias='relDeflection', json_schema_extra={"xml_kind": "element", "xml_name": 'relDeflection'})
    dcd: Optional[StringArrayBaseType] = Field(default=None, alias='dcd', json_schema_extra={"xml_kind": "element", "xml_name": 'dcd'})
    dcs: Optional[StringArrayBaseType] = Field(default=None, alias='dcs', json_schema_extra={"xml_kind": "element", "xml_name": 'dcs'})
    dcl: Optional[StringArrayBaseType] = Field(default=None, alias='dcl', json_schema_extra={"xml_kind": "element", "xml_name": 'dcl'})
    dcmd: Optional[StringArrayBaseType] = Field(default=None, alias='dcmd', json_schema_extra={"xml_kind": "element", "xml_name": 'dcmd'})
    dcms: Optional[StringArrayBaseType] = Field(default=None, alias='dcms', json_schema_extra={"xml_kind": "element", "xml_name": 'dcms'})
    dcml: Optional[StringArrayBaseType] = Field(default=None, alias='dcml', json_schema_extra={"xml_kind": "element", "xml_name": 'dcml'})

class ControlSurfacePerformanceMapsOldType(ComplexBaseType):
    """CPACS 3.5.1 controlSurfacePerformanceMapsOldType. """
    control_surface: List[ControlSurfacePerformanceMapOldType] = Field(default_factory=list, alias='controlSurface', json_schema_extra={"xml_kind": "element", "xml_name": 'controlSurface'})

class ControlSurfaceSkinCutOutBorderType(ComplexBaseType):
    """CPACS 3.5.1 controlSurfaceSkinCutOutBorderType. """
    rib_definition_uid: Optional[StringUIDBaseType] = Field(default=None, alias='ribDefinitionUID', json_schema_extra={"xml_kind": "element", "xml_name": 'ribDefinitionUID'})
    rib_number: Optional[IntegerBaseType] = Field(default=None, alias='ribNumber', json_schema_extra={"xml_kind": "element", "xml_name": 'ribNumber'})
    eta_le: Optional[EtaIsoLineType] = Field(default=None, alias='etaLE', json_schema_extra={"xml_kind": "element", "xml_name": 'etaLE'})
    eta_te: Optional[EtaIsoLineType] = Field(default=None, alias='etaTE', json_schema_extra={"xml_kind": "element", "xml_name": 'etaTE'})

class ControlSurfaceSkinCutOutType(ComplexBaseType):
    """CPACS 3.5.1 controlSurfaceSkinCutOutType. """
    xsi_inner_border: Optional[DoubleBaseType] = Field(default=None, alias='xsiInnerBorder', json_schema_extra={"xml_kind": "element", "xml_name": 'xsiInnerBorder'})
    xsi_outer_border: Optional[DoubleBaseType] = Field(default=None, alias='xsiOuterBorder', json_schema_extra={"xml_kind": "element", "xml_name": 'xsiOuterBorder'})
    spar_uid: Optional[StringUIDBaseType] = Field(default=None, alias='sparUID', json_schema_extra={"xml_kind": "element", "xml_name": 'sparUID'})

class ControlSurfaceStepType(ComplexBaseType):
    """CPACS 3.5.1 controlSurfaceStepType. """
    control_parameter: DoubleBaseType = Field(..., alias='controlParameter', json_schema_extra={"xml_kind": "element", "xml_name": 'controlParameter'})
    inner_hinge_translation: Optional[PointType] = Field(default=None, alias='innerHingeTranslation', json_schema_extra={"xml_kind": "element", "xml_name": 'innerHingeTranslation'})
    outer_hinge_translation: Optional[PointXZType] = Field(default=None, alias='outerHingeTranslation', json_schema_extra={"xml_kind": "element", "xml_name": 'outerHingeTranslation'})
    hinge_line_rotation: Optional[DoubleBaseType] = Field(default=None, alias='hingeLineRotation', json_schema_extra={"xml_kind": "element", "xml_name": 'hingeLineRotation'})

class ControlSurfaceStepsType(ComplexBaseType):
    """CPACS 3.5.1 controlSurfaceStepsType. """
    step: List[ControlSurfaceStepType] = Field(default_factory=list, alias='step', json_schema_extra={"xml_kind": "element", "xml_name": 'step'})

class ControlSurfaceTrackTypeType(ComplexBaseType):
    """CPACS 3.5.1 controlSurfaceTrackTypeType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    eta_position: EtaIsoLineType = Field(..., alias='etaPosition', json_schema_extra={"xml_kind": "element", "xml_name": 'etaPosition'})
    track_type: ControlSurfaceTrackTypeTypeTrackTypeInline = Field(..., alias='trackType', json_schema_extra={"xml_kind": "element", "xml_name": 'trackType'})
    track_sub_type: Optional[ControlSurfaceTrackTypeTypeTrackSubTypeInline] = Field(default=None, alias='trackSubType', json_schema_extra={"xml_kind": "element", "xml_name": 'trackSubType'})
    actuator: Optional[TrackActuatorType] = Field(default=None, alias='actuator', json_schema_extra={"xml_kind": "element", "xml_name": 'actuator'})
    track_structure: Optional[TrackStructureType] = Field(default=None, alias='trackStructure', json_schema_extra={"xml_kind": "element", "xml_name": 'trackStructure'})

class ControlSurfaceTracksType(ComplexBaseType):
    """CPACS 3.5.1 controlSurfaceTracksType. """
    track: List[ControlSurfaceTrackTypeType] = Field(default_factory=list, alias='track', json_schema_extra={"xml_kind": "element", "xml_name": 'track'})

class ControlSurfaceWingCutOutType(ComplexBaseType):
    """CPACS 3.5.1 controlSurfaceWingCutOutType. """
    upper_skin: ControlSurfaceSkinCutOutType = Field(..., alias='upperSkin', json_schema_extra={"xml_kind": "element", "xml_name": 'upperSkin'})
    lower_skin: ControlSurfaceSkinCutOutType = Field(..., alias='lowerSkin', json_schema_extra={"xml_kind": "element", "xml_name": 'lowerSkin'})
    cut_out_profile_control_point: Optional[CutOutControlPointsType] = Field(default=None, alias='cutOutProfileControlPoint', json_schema_extra={"xml_kind": "element", "xml_name": 'cutOutProfileControlPoint'})
    cut_out_profiles: Optional[CutOutProfilesType] = Field(default=None, alias='cutOutProfiles', json_schema_extra={"xml_kind": "element", "xml_name": 'cutOutProfiles'})
    inner_border: Optional[ControlSurfaceSkinCutOutBorderType] = Field(default=None, alias='innerBorder', json_schema_extra={"xml_kind": "element", "xml_name": 'innerBorder'})
    outer_border: Optional[ControlSurfaceSkinCutOutBorderType] = Field(default=None, alias='outerBorder', json_schema_extra={"xml_kind": "element", "xml_name": 'outerBorder'})

class ControlSurfacesType(ComplexBaseType):
    """CPACS 3.5.1 controlSurfacesType. """
    leading_edge_devices: Optional[LeadingEdgeDevicesType] = Field(default=None, alias='leadingEdgeDevices', json_schema_extra={"xml_kind": "element", "xml_name": 'leadingEdgeDevices'})
    trailing_edge_devices: Optional[TrailingEdgeDevicesType] = Field(default=None, alias='trailingEdgeDevices', json_schema_extra={"xml_kind": "element", "xml_name": 'trailingEdgeDevices'})
    spoilers: Optional[SpoilersType] = Field(default=None, alias='spoilers', json_schema_extra={"xml_kind": "element", "xml_name": 'spoilers'})

class ControllabilityReqsType(ComplexBaseType):
    """CPACS 3.5.1 controllabilityReqsType. """
    controllability_requirement: List[ControllabilityRequirementType] = Field(default_factory=list, alias='controllabilityRequirement', json_schema_extra={"xml_kind": "element", "xml_name": 'controllabilityRequirement'})

class ControllabilityRequirementType(ComplexBaseType):
    """CPACS 3.5.1 controllabilityRequirementType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    point_performance_uid: StringUIDBaseType = Field(..., alias='pointPerformanceUID', json_schema_extra={"xml_kind": "element", "xml_name": 'pointPerformanceUID'})
    weight_and_balance_uid: Optional[StringUIDBaseType] = Field(default=None, alias='weightAndBalanceUID', json_schema_extra={"xml_kind": "element", "xml_name": 'weightAndBalanceUID'})
    configurations: Optional[PerformanceRequirementConfigurationsType] = Field(default=None, alias='configurations', json_schema_extra={"xml_kind": "element", "xml_name": 'configurations'})
    performance_maps: Optional[PerformanceMapSelectionType] = Field(default=None, alias='performanceMaps', json_schema_extra={"xml_kind": "element", "xml_name": 'performanceMaps'})

class CostAirConditioningSystemsType(ComplexBaseType):
    """CPACS 3.5.1 costAirConditioningSystemsType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    air_conditioning_system: List[GenericCostType] = Field(default_factory=list, alias='airConditioningSystem', json_schema_extra={"xml_kind": "element", "xml_name": 'airConditioningSystem'})

class CostAutomaticFlightSystemsType(ComplexBaseType):
    """CPACS 3.5.1 costAutomaticFlightSystemsType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    automatic_flight_system: List[GenericCostType] = Field(default_factory=list, alias='automaticFlightSystem', json_schema_extra={"xml_kind": "element", "xml_name": 'automaticFlightSystem'})

class CostAuxilaryPowerUnitsType(ComplexBaseType):
    """CPACS 3.5.1 costAuxilaryPowerUnitsType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    auxilary_power_unit: List[GenericCostType] = Field(default_factory=list, alias='auxilaryPowerUnit', json_schema_extra={"xml_kind": "element", "xml_name": 'auxilaryPowerUnit'})

class CostBleedAirSystemsType(ComplexBaseType):
    """CPACS 3.5.1 costBleedAirSystemsType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    bleed_air_system: List[GenericCostType] = Field(default_factory=list, alias='bleedAirSystem', json_schema_extra={"xml_kind": "element", "xml_name": 'bleedAirSystem'})

class CostCommunicationSystemsType(ComplexBaseType):
    """CPACS 3.5.1 costCommunicationSystemsType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    communication_system: List[GenericCostType] = Field(default_factory=list, alias='communicationSystem', json_schema_extra={"xml_kind": "element", "xml_name": 'communicationSystem'})

class CostComponentsType(ComplexBaseType):
    """CPACS 3.5.1 costComponentsType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    wings: Optional[CostWingsType] = Field(default=None, alias='wings', json_schema_extra={"xml_kind": "element", "xml_name": 'wings'})
    fuselages: Optional[CostFuselagesType] = Field(default=None, alias='fuselages', json_schema_extra={"xml_kind": "element", "xml_name": 'fuselages'})
    engine_pylons: Optional[CostEnginePylonsType] = Field(default=None, alias='enginePylons', json_schema_extra={"xml_kind": "element", "xml_name": 'enginePylons'})
    landing_gear: Optional[CostLandingGearType] = Field(default=None, alias='landingGear', json_schema_extra={"xml_kind": "element", "xml_name": 'landingGear'})

class CostDeIcingSystemsType(ComplexBaseType):
    """CPACS 3.5.1 costDeIcingSystemsType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    de_icing_system: List[GenericCostType] = Field(default_factory=list, alias='deIcingSystem', json_schema_extra={"xml_kind": "element", "xml_name": 'deIcingSystem'})

class CostElectricalSystemsType(ComplexBaseType):
    """CPACS 3.5.1 costElectricalSystemsType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    electrical_system: List[GenericCostType] = Field(default_factory=list, alias='electricalSystem', json_schema_extra={"xml_kind": "element", "xml_name": 'electricalSystem'})

class CostEnginePylonsType(ComplexBaseType):
    """CPACS 3.5.1 costEnginePylonsType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    engine_pylon: List[GenericCostType] = Field(default_factory=list, alias='enginePylon', json_schema_extra={"xml_kind": "element", "xml_name": 'enginePylon'})

class CostEquippedEnginesType(ComplexBaseType):
    """CPACS 3.5.1 costEquippedEnginesType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    equipped_engine: List[GenericCostType] = Field(default_factory=list, alias='equippedEngine', json_schema_extra={"xml_kind": "element", "xml_name": 'equippedEngine'})

class CostFireProtectionSystemsType(ComplexBaseType):
    """CPACS 3.5.1 costFireProtectionSystemsType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    fire_protection_system: List[GenericCostType] = Field(default_factory=list, alias='fireProtectionSystem', json_schema_extra={"xml_kind": "element", "xml_name": 'fireProtectionSystem'})

class CostFixedEmergencyOxygenSystemsType(ComplexBaseType):
    """CPACS 3.5.1 costFixedEmergencyOxygenSystemsType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    fixed_emergency_oxygen_system: List[GenericCostType] = Field(default_factory=list, alias='fixedEmergencyOxygenSystem', json_schema_extra={"xml_kind": "element", "xml_name": 'fixedEmergencyOxygenSystem'})

class CostFlightControlSystemsType(ComplexBaseType):
    """CPACS 3.5.1 costFlightControlSystemsType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    flight_control_system: List[GenericCostType] = Field(default_factory=list, alias='flightControlSystem', json_schema_extra={"xml_kind": "element", "xml_name": 'flightControlSystem'})

class CostFuelSystemsType(ComplexBaseType):
    """CPACS 3.5.1 costFuelSystemsType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    fuel_system: List[GenericCostType] = Field(default_factory=list, alias='fuelSystem', json_schema_extra={"xml_kind": "element", "xml_name": 'fuelSystem'})

class CostFurnishingElementsType(ComplexBaseType):
    """CPACS 3.5.1 costFurnishingElementsType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    furnishing_element: List[GenericCostType] = Field(default_factory=list, alias='furnishingElement', json_schema_extra={"xml_kind": "element", "xml_name": 'furnishingElement'})

class CostFurnishingsType(ComplexBaseType):
    """CPACS 3.5.1 costFurnishingsType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    furnishing_elements: Optional[CostFurnishingElementsType] = Field(default=None, alias='furnishingElements', json_schema_extra={"xml_kind": "element", "xml_name": 'furnishingElements'})
    fixed_emergency_oxygen_systems: Optional[CostFixedEmergencyOxygenSystemsType] = Field(default=None, alias='fixedEmergencyOxygenSystems', json_schema_extra={"xml_kind": "element", "xml_name": 'fixedEmergencyOxygenSystems'})
    lighting_systems: Optional[CostLightingSystemsType] = Field(default=None, alias='lightingSystems', json_schema_extra={"xml_kind": "element", "xml_name": 'lightingSystems'})
    water_installation_systems: Optional[CostWaterInstallationSystemsType] = Field(default=None, alias='waterInstallationSystems', json_schema_extra={"xml_kind": "element", "xml_name": 'waterInstallationSystems'})

class CostFuselagesType(ComplexBaseType):
    """CPACS 3.5.1 costFuselagesType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    fuselage: List[GenericCostType] = Field(default_factory=list, alias='fuselage', json_schema_extra={"xml_kind": "element", "xml_name": 'fuselage'})

class CostHydraulicSystemsType(ComplexBaseType):
    """CPACS 3.5.1 costHydraulicSystemsType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    hydraulic_system: List[GenericCostType] = Field(default_factory=list, alias='hydraulicSystem', json_schema_extra={"xml_kind": "element", "xml_name": 'hydraulicSystem'})

class CostInstrumentSystemsType(ComplexBaseType):
    """CPACS 3.5.1 costInstrumentSystemsType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    instrument_system: List[GenericCostType] = Field(default_factory=list, alias='instrumentSystem', json_schema_extra={"xml_kind": "element", "xml_name": 'instrumentSystem'})

class CostLandingGearType(ComplexBaseType):
    """CPACS 3.5.1 costLandingGearType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    landing_gear: List[GenericCostType] = Field(default_factory=list, alias='landingGear', json_schema_extra={"xml_kind": "element", "xml_name": 'landingGear'})

class CostLightingSystemsType(ComplexBaseType):
    """CPACS 3.5.1 costLightingSystemsType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    lighting_system: List[GenericCostType] = Field(default_factory=list, alias='lightingSystem', json_schema_extra={"xml_kind": "element", "xml_name": 'lightingSystem'})

class CostNacellesType(ComplexBaseType):
    """CPACS 3.5.1 costNacellesType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    nacelle: List[GenericCostType] = Field(default_factory=list, alias='nacelle', json_schema_extra={"xml_kind": "element", "xml_name": 'nacelle'})

class CostNavigationSystemsType(ComplexBaseType):
    """CPACS 3.5.1 costNavigationSystemsType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    navigation_system: List[GenericCostType] = Field(default_factory=list, alias='navigationSystem', json_schema_extra={"xml_kind": "element", "xml_name": 'navigationSystem'})

class CostPowerUnitsType(ComplexBaseType):
    """CPACS 3.5.1 costPowerUnitsType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    equipped_engines: Optional[CostEquippedEnginesType] = Field(default=None, alias='equippedEngines', json_schema_extra={"xml_kind": "element", "xml_name": 'equippedEngines'})
    nacelles: Optional[CostNacellesType] = Field(default=None, alias='nacelles', json_schema_extra={"xml_kind": "element", "xml_name": 'nacelles'})
    bleed_air_systems: Optional[CostBleedAirSystemsType] = Field(default=None, alias='bleedAirSystems', json_schema_extra={"xml_kind": "element", "xml_name": 'bleedAirSystems'})
    fuel_systems: Optional[CostFuelSystemsType] = Field(default=None, alias='fuelSystems', json_schema_extra={"xml_kind": "element", "xml_name": 'fuelSystems'})

class CostSystemsType(ComplexBaseType):
    """CPACS 3.5.1 costSystemsType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    auxilary_power_units: Optional[CostAuxilaryPowerUnitsType] = Field(default=None, alias='auxilaryPowerUnits', json_schema_extra={"xml_kind": "element", "xml_name": 'auxilaryPowerUnits'})
    hydraulic_systems: Optional[CostHydraulicSystemsType] = Field(default=None, alias='hydraulicSystems', json_schema_extra={"xml_kind": "element", "xml_name": 'hydraulicSystems'})
    air_conditioning_systems: Optional[CostAirConditioningSystemsType] = Field(default=None, alias='airConditioningSystems', json_schema_extra={"xml_kind": "element", "xml_name": 'airConditioningSystems'})
    de_icing_systems: Optional[CostDeIcingSystemsType] = Field(default=None, alias='deIcingSystems', json_schema_extra={"xml_kind": "element", "xml_name": 'deIcingSystems'})
    fire_protection_systems: Optional[CostFireProtectionSystemsType] = Field(default=None, alias='fireProtectionSystems', json_schema_extra={"xml_kind": "element", "xml_name": 'fireProtectionSystems'})
    flight_control_systems: Optional[CostFlightControlSystemsType] = Field(default=None, alias='flightControlSystems', json_schema_extra={"xml_kind": "element", "xml_name": 'flightControlSystems'})
    instrument_systems: Optional[CostInstrumentSystemsType] = Field(default=None, alias='instrumentSystems', json_schema_extra={"xml_kind": "element", "xml_name": 'instrumentSystems'})
    automatic_flight_systems: Optional[CostAutomaticFlightSystemsType] = Field(default=None, alias='automaticFlightSystems', json_schema_extra={"xml_kind": "element", "xml_name": 'automaticFlightSystems'})
    navigation_systems: Optional[CostNavigationSystemsType] = Field(default=None, alias='navigationSystems', json_schema_extra={"xml_kind": "element", "xml_name": 'navigationSystems'})
    communication_systems: Optional[CostCommunicationSystemsType] = Field(default=None, alias='communicationSystems', json_schema_extra={"xml_kind": "element", "xml_name": 'communicationSystems'})
    electrical_systems: Optional[CostElectricalSystemsType] = Field(default=None, alias='electricalSystems', json_schema_extra={"xml_kind": "element", "xml_name": 'electricalSystems'})

class CostWaterInstallationSystemsType(ComplexBaseType):
    """CPACS 3.5.1 costWaterInstallationSystemsType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    water_installation_system: List[GenericCostType] = Field(default_factory=list, alias='waterInstallationSystem', json_schema_extra={"xml_kind": "element", "xml_name": 'waterInstallationSystem'})

class CostWingsType(ComplexBaseType):
    """CPACS 3.5.1 costWingsType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    wing: List[GenericCostType] = Field(default_factory=list, alias='wing', json_schema_extra={"xml_kind": "element", "xml_name": 'wing'})

class CpacsType(CPACSBaseModel):
    """CPACS 3.5.1 cpacsType. """
    header: HeaderType = Field(..., alias='header', json_schema_extra={"xml_kind": "element", "xml_name": 'header'})
    vehicles: Optional[VehiclesType] = Field(default=None, alias='vehicles', json_schema_extra={"xml_kind": "element", "xml_name": 'vehicles'})
    airports: Optional[AirportsType] = Field(default=None, alias='airports', json_schema_extra={"xml_kind": "element", "xml_name": 'airports'})
    flights: Optional[FlightsType] = Field(default=None, alias='flights', json_schema_extra={"xml_kind": "element", "xml_name": 'flights'})
    airlines: Optional[AirlinesType] = Field(default=None, alias='airlines', json_schema_extra={"xml_kind": "element", "xml_name": 'airlines'})
    studies: Optional[StudiesType] = Field(default=None, alias='studies', json_schema_extra={"xml_kind": "element", "xml_name": 'studies'})
    toolspecific: Optional[ToolspecificType] = Field(default=None, alias='toolspecific', json_schema_extra={"xml_kind": "element", "xml_name": 'toolspecific'})

class CrashLoadCasesType(ComplexBaseType):
    """CPACS 3.5.1 crashLoadCasesType. """
    crash_load_case: List[CrashLoadcaseType] = Field(default_factory=list, alias='crashLoadCase', json_schema_extra={"xml_kind": "element", "xml_name": 'crashLoadCase'})

class CrashLoadcaseType(ComplexBaseType):
    """CPACS 3.5.1 crashLoadcaseType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: Optional[StringBaseType] = Field(default=None, alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    crash_start_x: Optional[DoubleBaseType] = Field(default=None, alias='crashStartX', json_schema_extra={"xml_kind": "element", "xml_name": 'crashStartX'})
    crash_end_x: Optional[DoubleBaseType] = Field(default=None, alias='crashEndX', json_schema_extra={"xml_kind": "element", "xml_name": 'crashEndX'})
    crash_initial_velocity: PointXYZType = Field(..., alias='crashInitialVelocity', json_schema_extra={"xml_kind": "element", "xml_name": 'crashInitialVelocity'})
    crash_initial_rotation: Optional[PointXYZType] = Field(default=None, alias='crashInitialRotation', json_schema_extra={"xml_kind": "element", "xml_name": 'crashInitialRotation'})
    crash_initial_rotational_velocity: Optional[PointXYZType] = Field(default=None, alias='crashInitialRotationalVelocity', json_schema_extra={"xml_kind": "element", "xml_name": 'crashInitialRotationalVelocity'})
    reference_point_for_rotation: Optional[PointXYZType] = Field(default=None, alias='referencePointForRotation', json_schema_extra={"xml_kind": "element", "xml_name": 'referencePointForRotation'})
    crash_acceleration_field: Optional[PointXYZType] = Field(default=None, alias='crashAccelerationField', json_schema_extra={"xml_kind": "element", "xml_name": 'crashAccelerationField'})
    impact_surface_definition: Optional[CrashLoadcaseTypeImpactSurfaceDefinitionInline] = Field(default=None, alias='ImpactSurfaceDefinition', json_schema_extra={"xml_kind": "element", "xml_name": 'ImpactSurfaceDefinition'})

class CrewCostType(ComplexBaseType):
    """CPACS 3.5.1 crewCostType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    cockpit_crew: GenericCostType = Field(..., alias='cockpitCrew', json_schema_extra={"xml_kind": "element", "xml_name": 'cockpitCrew'})
    flight_attendants: GenericCostType = Field(..., alias='flightAttendants', json_schema_extra={"xml_kind": "element", "xml_name": 'flightAttendants'})

class CrossBeamAssemblyPositionType(ComplexBaseType):
    """CPACS 3.5.1 crossBeamAssemblyPositionType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    structural_element_uid: StringUIDBaseType = Field(..., alias='structuralElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralElementUID'})
    frame_uid: StringUIDBaseType = Field(..., alias='frameUID', json_schema_extra={"xml_kind": "element", "xml_name": 'frameUID'})
    position_z: DoubleBaseType = Field(..., alias='positionZ', json_schema_extra={"xml_kind": "element", "xml_name": 'positionZ'})
    alignment: Optional[AlignmentCrossBeamType] = Field(default=None, alias='alignment', json_schema_extra={"xml_kind": "element", "xml_name": 'alignment'})

class CrossBeamStrutAssemblyPositionType(ComplexBaseType):
    """CPACS 3.5.1 crossBeamStrutAssemblyPositionType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    structural_element_uid: StringUIDBaseType = Field(..., alias='structuralElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralElementUID'})
    frame_uid: StringUIDBaseType = Field(..., alias='frameUID', json_schema_extra={"xml_kind": "element", "xml_name": 'frameUID'})
    cross_beam_uid: StringUIDBaseType = Field(..., alias='crossBeamUID', json_schema_extra={"xml_kind": "element", "xml_name": 'crossBeamUID'})
    position_y_at_cross_beam: DoubleBaseType = Field(..., alias='positionYAtCrossBeam', json_schema_extra={"xml_kind": "element", "xml_name": 'positionYAtCrossBeam'})
    angle_x: Optional[DoubleBaseType] = Field(default=None, alias='angleX', json_schema_extra={"xml_kind": "element", "xml_name": 'angleX'})
    alignment: Optional[AlignmentCrossBeamType] = Field(default=None, alias='alignment', json_schema_extra={"xml_kind": "element", "xml_name": 'alignment'})

class CruiseRollerType(ComplexBaseType):
    """CPACS 3.5.1 cruiseRollerType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    position: EtaXsiRelHeightPointType = Field(..., alias='position', json_schema_extra={"xml_kind": "element", "xml_name": 'position'})
    parent_attachment: MaterialDefinitionType = Field(..., alias='parentAttachment', json_schema_extra={"xml_kind": "element", "xml_name": 'parentAttachment'})
    control_surface_attachment: MaterialDefinitionType = Field(..., alias='controlSurfaceAttachment', json_schema_extra={"xml_kind": "element", "xml_name": 'controlSurfaceAttachment'})
    blocked_dof: Optional[BlockedDOFType] = Field(default=None, alias='blockedDOF', json_schema_extra={"xml_kind": "element", "xml_name": 'blockedDOF'})

class CruiseRollersType(ComplexBaseType):
    """CPACS 3.5.1 cruiseRollersType. """
    cruise_roller: List[CruiseRollerType] = Field(default_factory=list, alias='cruiseRoller', json_schema_extra={"xml_kind": "element", "xml_name": 'cruiseRoller'})

class Cst2DType(ComplexBaseType):
    """CPACS 3.5.1 cst2DType. """
    psi: StringVectorBaseType = Field(..., alias='psi', json_schema_extra={"xml_kind": "element", "xml_name": 'psi'})
    upper_n1: DoubleBaseType = Field(..., alias='upperN1', json_schema_extra={"xml_kind": "element", "xml_name": 'upperN1'})
    upper_n2: DoubleBaseType = Field(..., alias='upperN2', json_schema_extra={"xml_kind": "element", "xml_name": 'upperN2'})
    upper_b: StringVectorBaseType = Field(..., alias='upperB', json_schema_extra={"xml_kind": "element", "xml_name": 'upperB'})
    lower_n1: DoubleBaseType = Field(..., alias='lowerN1', json_schema_extra={"xml_kind": "element", "xml_name": 'lowerN1'})
    lower_n2: DoubleBaseType = Field(..., alias='lowerN2', json_schema_extra={"xml_kind": "element", "xml_name": 'lowerN2'})
    lower_b: StringVectorBaseType = Field(..., alias='lowerB', json_schema_extra={"xml_kind": "element", "xml_name": 'lowerB'})
    trailing_edge_thickness: Optional[DoubleBaseType] = Field(default=None, alias='trailingEdgeThickness', json_schema_extra={"xml_kind": "element", "xml_name": 'trailingEdgeThickness'})

class CuboidType(ComplexBaseType):
    """CPACS 3.5.1 cuboidType. """
    length_x: DoubleBaseType = Field(..., alias='lengthX', json_schema_extra={"xml_kind": "element", "xml_name": 'lengthX'})
    depth_y: DoubleBaseType = Field(..., alias='depthY', json_schema_extra={"xml_kind": "element", "xml_name": 'depthY'})
    height_z: DoubleBaseType = Field(..., alias='heightZ', json_schema_extra={"xml_kind": "element", "xml_name": 'heightZ'})
    upper_face_xmin: Optional[DoubleBaseType] = Field(default=None, alias='upperFaceXmin', json_schema_extra={"xml_kind": "element", "xml_name": 'upperFaceXmin'})
    upper_face_xmax: Optional[DoubleBaseType] = Field(default=None, alias='upperFaceXmax', json_schema_extra={"xml_kind": "element", "xml_name": 'upperFaceXmax'})
    upper_face_ymin: Optional[DoubleBaseType] = Field(default=None, alias='upperFaceYmin', json_schema_extra={"xml_kind": "element", "xml_name": 'upperFaceYmin'})
    upper_face_ymax: Optional[DoubleBaseType] = Field(default=None, alias='upperFaceYmax', json_schema_extra={"xml_kind": "element", "xml_name": 'upperFaceYmax'})
    transformation: Optional[TransformationSE3Type] = Field(default=None, alias='transformation', json_schema_extra={"xml_kind": "element", "xml_name": 'transformation'})

class CuboidsType(ComplexBaseType):
    """CPACS 3.5.1 cuboidsType. """
    cuboid: List[CuboidType] = Field(default_factory=list, alias='cuboid', json_schema_extra={"xml_kind": "element", "xml_name": 'cuboid'})

class CurveParamPointMapType(ComplexBaseType):
    """CPACS 3.5.1 curveParamPointMapType. """
    point_indices: StringVectorBaseType = Field(..., alias='pointIndices', json_schema_extra={"xml_kind": "element", "xml_name": 'pointIndices'})
    param_on_curve: StringVectorBaseType = Field(..., alias='paramOnCurve', json_schema_extra={"xml_kind": "element", "xml_name": 'paramOnCurve'})

class PointListXYZVectorType(ComplexBaseType):
    """CPACS 3.5.1 pointListXYZVectorType. """
    x: StringVectorBaseType = Field(..., alias='x', json_schema_extra={"xml_kind": "element", "xml_name": 'x'})
    y: StringVectorBaseType = Field(..., alias='y', json_schema_extra={"xml_kind": "element", "xml_name": 'y'})
    z: StringVectorBaseType = Field(..., alias='z', json_schema_extra={"xml_kind": "element", "xml_name": 'z'})

class CurvePointListXYZType(PointListXYZVectorType):
    """CPACS 3.5.1 curvePointListXYZType. """
    kink_indices: Optional[StringVectorBaseType] = Field(default=None, alias='kinkIndices', json_schema_extra={"xml_kind": "element", "xml_name": 'kinkIndices'})
    parameter_map: Optional[CurveParamPointMapType] = Field(default=None, alias='parameterMap', json_schema_extra={"xml_kind": "element", "xml_name": 'parameterMap'})

class CurvePointType(ComplexBaseType):
    """CPACS 3.5.1 curvePointType. """
    eta: DoubleBaseType = Field(..., alias='eta', json_schema_extra={"xml_kind": "element", "xml_name": 'eta'})
    reference_uid: StringBaseType = Field(..., alias='referenceUID', json_schema_extra={"xml_kind": "element", "xml_name": 'referenceUID'})

class CurveProfilesType(ComplexBaseType):
    """CPACS 3.5.1 curveProfilesType. """
    curve_profile: List[ProfileGeometry2DType] = Field(default_factory=list, alias='curveProfile', json_schema_extra={"xml_kind": "element", "xml_name": 'curveProfile'})

class CutLoadPointsType(ComplexBaseType):
    """CPACS 3.5.1 cutLoadPointsType. """
    point_i_ds: PosIntVectorBaseType = Field(..., alias='pointIDs', json_schema_extra={"xml_kind": "element", "xml_name": 'pointIDs'})
    x: DoubleVectorBaseType = Field(..., alias='x', json_schema_extra={"xml_kind": "element", "xml_name": 'x'})
    y: DoubleVectorBaseType = Field(..., alias='y', json_schema_extra={"xml_kind": "element", "xml_name": 'y'})
    z: DoubleVectorBaseType = Field(..., alias='z', json_schema_extra={"xml_kind": "element", "xml_name": 'z'})
    orientation_x: Optional[DoubleVectorBaseType] = Field(default=None, alias='orientationX', json_schema_extra={"xml_kind": "element", "xml_name": 'orientationX'})
    orientation_y: Optional[DoubleVectorBaseType] = Field(default=None, alias='orientationY', json_schema_extra={"xml_kind": "element", "xml_name": 'orientationY'})
    orientation_z: Optional[DoubleVectorBaseType] = Field(default=None, alias='orientationZ', json_schema_extra={"xml_kind": "element", "xml_name": 'orientationZ'})

class CutOutControlPointType(ComplexBaseType):
    """CPACS 3.5.1 cutOutControlPointType. """
    rel_height: DoubleBaseType = Field(..., alias='relHeight', json_schema_extra={"xml_kind": "element", "xml_name": 'relHeight'})
    xsi: DoubleBaseType = Field(..., alias='xsi', json_schema_extra={"xml_kind": "element", "xml_name": 'xsi'})

class CutOutControlPointsType(ComplexBaseType):
    """CPACS 3.5.1 cutOutControlPointsType. """
    inner_border: CutOutControlPointType = Field(..., alias='innerBorder', json_schema_extra={"xml_kind": "element", "xml_name": 'innerBorder'})
    outer_border: CutOutControlPointType = Field(..., alias='outerBorder', json_schema_extra={"xml_kind": "element", "xml_name": 'outerBorder'})

class CutOutProfileType(ComplexBaseType):
    """CPACS 3.5.1 cutOutProfileType. """
    profile_uid: StringUIDBaseType = Field(..., alias='profileUID', json_schema_extra={"xml_kind": "element", "xml_name": 'profileUID'})
    eta: EtaIsoLineType = Field(..., alias='eta', json_schema_extra={"xml_kind": "element", "xml_name": 'eta'})
    rot_z: DoubleBaseType = Field(..., alias='rotZ', json_schema_extra={"xml_kind": "element", "xml_name": 'rotZ'})

class CutOutProfilesType(ComplexBaseType):
    """CPACS 3.5.1 cutOutProfilesType. """
    outer_cut_out_profile: OuterCutOutProfileType = Field(..., alias='outerCutOutProfile', json_schema_extra={"xml_kind": "element", "xml_name": 'outerCutOutProfile'})
    inner_cut_out_profile: OuterCutOutProfileType = Field(..., alias='innerCutOutProfile', json_schema_extra={"xml_kind": "element", "xml_name": 'innerCutOutProfile'})
    cut_out_profile: List[CutOutProfileType] = Field(default_factory=list, alias='cutOutProfile', json_schema_extra={"xml_kind": "element", "xml_name": 'cutOutProfile'})

class CutOutType(ComplexBaseType):
    """CPACS 3.5.1 cutOutType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: Optional[StringBaseType] = Field(default=None, alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    width: DoubleBaseType = Field(..., alias='width', json_schema_extra={"xml_kind": "element", "xml_name": 'width'})
    height: DoubleBaseType = Field(..., alias='height', json_schema_extra={"xml_kind": "element", "xml_name": 'height'})
    fillet_radius: DoubleBaseType = Field(..., alias='filletRadius', json_schema_extra={"xml_kind": "element", "xml_name": 'filletRadius'})
    reinforcement_element_uid: Optional[StringUIDBaseType] = Field(default=None, alias='reinforcementElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'reinforcementElementUID'})

class CylinderType(ComplexBaseType):
    """CPACS 3.5.1 cylinderType. """
    radius: DoubleBaseType = Field(..., alias='radius', json_schema_extra={"xml_kind": "element", "xml_name": 'radius'})
    height: DoubleBaseType = Field(..., alias='height', json_schema_extra={"xml_kind": "element", "xml_name": 'height'})
    transformation: Optional[TransformationSE3Type] = Field(default=None, alias='transformation', json_schema_extra={"xml_kind": "element", "xml_name": 'transformation'})

class CylindersType(ComplexBaseType):
    """CPACS 3.5.1 cylindersType. """
    cylinder: List[CylinderType] = Field(default_factory=list, alias='cylinder', json_schema_extra={"xml_kind": "element", "xml_name": 'cylinder'})

class DamTolBehaviourType(ComplexBaseType):
    """CPACS 3.5.1 damTolBehaviourType. """
    walker_damage_tolerance: Optional[DamTolWalkerType] = Field(default=None, alias='WalkerDamageTolerance', json_schema_extra={"xml_kind": "element", "xml_name": 'WalkerDamageTolerance'})
    forman_damage_tolerance: Optional[DamTolFormanType] = Field(default=None, alias='FormanDamageTolerance', json_schema_extra={"xml_kind": "element", "xml_name": 'FormanDamageTolerance'})

class DamTolFormanType(ComplexBaseType):
    """CPACS 3.5.1 damTolFormanType. """
    kc: DoubleBaseType = Field(..., alias='Kc', json_schema_extra={"xml_kind": "element", "xml_name": 'Kc'})
    c2: DoubleBaseType = Field(..., alias='C2', json_schema_extra={"xml_kind": "element", "xml_name": 'C2'})
    m2: DoubleBaseType = Field(..., alias='m2', json_schema_extra={"xml_kind": "element", "xml_name": 'm2'})

class DamTolWalkerType(ComplexBaseType):
    """CPACS 3.5.1 damTolWalkerType. """
    k_ic: DoubleBaseType = Field(..., alias='KIc', json_schema_extra={"xml_kind": "element", "xml_name": 'KIc'})
    c0: DoubleBaseType = Field(..., alias='C0', json_schema_extra={"xml_kind": "element", "xml_name": 'C0'})
    m: DoubleBaseType = Field(..., alias='m', json_schema_extra={"xml_kind": "element", "xml_name": 'm'})
    gamma: DoubleBaseType = Field(..., alias='gamma', json_schema_extra={"xml_kind": "element", "xml_name": 'gamma'})

class DampingDerivativesRatesArrayType(ComplexBaseType):
    """CPACS 3.5.1 dampingDerivativesRatesArrayType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    positive_rates: Optional[DampingDerivativesType] = Field(default=None, alias='positiveRates', json_schema_extra={"xml_kind": "element", "xml_name": 'positiveRates'})
    negative_rates: Optional[DampingDerivativesType] = Field(default=None, alias='negativeRates', json_schema_extra={"xml_kind": "element", "xml_name": 'negativeRates'})

class DampingDerivativesRatesType(ComplexBaseType):
    """CPACS 3.5.1 dampingDerivativesRatesType. """
    positive_rates: Optional[DampingDerivativesType] = Field(default=None, alias='positiveRates', json_schema_extra={"xml_kind": "element", "xml_name": 'positiveRates'})
    negative_rates: Optional[DampingDerivativesType] = Field(default=None, alias='negativeRates', json_schema_extra={"xml_kind": "element", "xml_name": 'negativeRates'})

class DampingDerivativesType(ComplexBaseType):
    """CPACS 3.5.1 dampingDerivativesType. """
    dcddp_star: Optional[DoubleVectorBaseType] = Field(default=None, alias='dcddpStar', json_schema_extra={"xml_kind": "element", "xml_name": 'dcddpStar'})
    dcddq_star: Optional[DoubleVectorBaseType] = Field(default=None, alias='dcddqStar', json_schema_extra={"xml_kind": "element", "xml_name": 'dcddqStar'})
    dcddr_star: Optional[DoubleVectorBaseType] = Field(default=None, alias='dcddrStar', json_schema_extra={"xml_kind": "element", "xml_name": 'dcddrStar'})
    dcsdp_star: Optional[DoubleVectorBaseType] = Field(default=None, alias='dcsdpStar', json_schema_extra={"xml_kind": "element", "xml_name": 'dcsdpStar'})
    dcsdq_star: Optional[DoubleVectorBaseType] = Field(default=None, alias='dcsdqStar', json_schema_extra={"xml_kind": "element", "xml_name": 'dcsdqStar'})
    dcsdr_star: Optional[DoubleVectorBaseType] = Field(default=None, alias='dcsdrStar', json_schema_extra={"xml_kind": "element", "xml_name": 'dcsdrStar'})
    dcldp_star: Optional[DoubleVectorBaseType] = Field(default=None, alias='dcldpStar', json_schema_extra={"xml_kind": "element", "xml_name": 'dcldpStar'})
    dcldq_star: Optional[DoubleVectorBaseType] = Field(default=None, alias='dcldqStar', json_schema_extra={"xml_kind": "element", "xml_name": 'dcldqStar'})
    dcldr_star: Optional[DoubleVectorBaseType] = Field(default=None, alias='dcldrStar', json_schema_extra={"xml_kind": "element", "xml_name": 'dcldrStar'})
    dcmddp_star: Optional[DoubleVectorBaseType] = Field(default=None, alias='dcmddpStar', json_schema_extra={"xml_kind": "element", "xml_name": 'dcmddpStar'})
    dcmddq_star: Optional[DoubleVectorBaseType] = Field(default=None, alias='dcmddqStar', json_schema_extra={"xml_kind": "element", "xml_name": 'dcmddqStar'})
    dcmddr_star: Optional[DoubleVectorBaseType] = Field(default=None, alias='dcmddrStar', json_schema_extra={"xml_kind": "element", "xml_name": 'dcmddrStar'})
    dcmsdp_star: Optional[DoubleVectorBaseType] = Field(default=None, alias='dcmsdpStar', json_schema_extra={"xml_kind": "element", "xml_name": 'dcmsdpStar'})
    dcmsdq_star: Optional[DoubleVectorBaseType] = Field(default=None, alias='dcmsdqStar', json_schema_extra={"xml_kind": "element", "xml_name": 'dcmsdqStar'})
    dcmsdr_star: Optional[DoubleVectorBaseType] = Field(default=None, alias='dcmsdrStar', json_schema_extra={"xml_kind": "element", "xml_name": 'dcmsdrStar'})
    dcmldp_star: Optional[DoubleVectorBaseType] = Field(default=None, alias='dcmldpStar', json_schema_extra={"xml_kind": "element", "xml_name": 'dcmldpStar'})
    dcmldq_star: Optional[DoubleVectorBaseType] = Field(default=None, alias='dcmldqStar', json_schema_extra={"xml_kind": "element", "xml_name": 'dcmldqStar'})
    dcmldr_star: Optional[DoubleVectorBaseType] = Field(default=None, alias='dcmldrStar', json_schema_extra={"xml_kind": "element", "xml_name": 'dcmldrStar'})

class DeckComponentBaseType(ComplexBaseType):
    """CPACS 3.5.1 deckComponentBaseType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    deck_element_uid: StringUIDBaseType = Field(..., alias='deckElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'deckElementUID'})
    structural_mounts: Optional[DeckStructuralMountsType] = Field(default=None, alias='structuralMounts', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralMounts'})
    transformation: Optional[TransformationType] = Field(default=None, alias='transformation', json_schema_extra={"xml_kind": "element", "xml_name": 'transformation'})

class DeckDoorType(ComplexBaseType):
    """CPACS 3.5.1 deckDoorType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    pax_capacity: IntegerBaseType = Field(..., alias='paxCapacity', json_schema_extra={"xml_kind": "element", "xml_name": 'paxCapacity'})
    opening: DoorOpeningType = Field(..., alias='opening', json_schema_extra={"xml_kind": "element", "xml_name": 'opening'})
    door_type: Optional[DeckDoorTypeDoorTypeInline] = Field(default=None, alias='doorType', json_schema_extra={"xml_kind": "element", "xml_name": 'doorType'})

class DeckDoorsType(ComplexBaseType):
    """CPACS 3.5.1 deckDoorsType. """
    deck_door: List[DeckDoorType] = Field(default_factory=list, alias='deckDoor', json_schema_extra={"xml_kind": "element", "xml_name": 'deckDoor'})

class DeckElementsType(ComplexBaseType):
    """CPACS 3.5.1 deckElementsType. """
    ceiling_panel_elements: Optional[CeilingPanelElementsType] = Field(default=None, alias='ceilingPanelElements', json_schema_extra={"xml_kind": "element", "xml_name": 'ceilingPanelElements'})
    class_divider_elements: Optional[ClassDividerElementsType] = Field(default=None, alias='classDividerElements', json_schema_extra={"xml_kind": "element", "xml_name": 'classDividerElements'})
    galley_elements: Optional[GalleyElementsType] = Field(default=None, alias='galleyElements', json_schema_extra={"xml_kind": "element", "xml_name": 'galleyElements'})
    generic_floor_elements: Optional[GenericFloorElementsType] = Field(default=None, alias='genericFloorElements', json_schema_extra={"xml_kind": "element", "xml_name": 'genericFloorElements'})
    lavatory_elements: Optional[LavatoryElementsType] = Field(default=None, alias='lavatoryElements', json_schema_extra={"xml_kind": "element", "xml_name": 'lavatoryElements'})
    luggage_compartment_elements: Optional[LuggageCompartmentElementsType] = Field(default=None, alias='luggageCompartmentElements', json_schema_extra={"xml_kind": "element", "xml_name": 'luggageCompartmentElements'})
    seat_elements: Optional[SeatElementsType] = Field(default=None, alias='seatElements', json_schema_extra={"xml_kind": "element", "xml_name": 'seatElements'})
    sidewall_panel_elements: Optional[SidewallPanelElementsType] = Field(default=None, alias='sidewallPanelElements', json_schema_extra={"xml_kind": "element", "xml_name": 'sidewallPanelElements'})
    cargo_container_elements: Optional[CargoContainerElementsType] = Field(default=None, alias='cargoContainerElements', json_schema_extra={"xml_kind": "element", "xml_name": 'cargoContainerElements'})

class DeckStructuralMountType(ComplexBaseType):
    """CPACS 3.5.1 deckStructuralMountType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    component_uid: StringUIDBaseType = Field(..., alias='componentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'componentUID'})

class DeckStructuralMountsType(ComplexBaseType):
    """CPACS 3.5.1 deckStructuralMountsType. """
    structural_mount: List[DeckStructuralMountType] = Field(default_factory=list, alias='structuralMount', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralMount'})

class DecksDeckType(ComplexBaseType):
    """CPACS 3.5.1 decksDeckType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    parent_uid: Optional[StringUIDBaseType] = Field(default=None, alias='parentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'parentUID'})
    floor_structure_uid: Optional[StringUIDBaseType] = Field(default=None, alias='floorStructureUID', json_schema_extra={"xml_kind": "element", "xml_name": 'floorStructureUID'})
    transformation: TransformationType = Field(..., alias='transformation', json_schema_extra={"xml_kind": "element", "xml_name": 'transformation'})
    deck_type: DecksDeckTypeDeckTypeInline = Field(..., alias='deckType', json_schema_extra={"xml_kind": "element", "xml_name": 'deckType'})
    cabin_geometry: Optional[CabinGeometryType] = Field(default=None, alias='cabinGeometry', json_schema_extra={"xml_kind": "element", "xml_name": 'cabinGeometry'})
    seat_modules: Optional[SeatModulesType] = Field(default=None, alias='seatModules', json_schema_extra={"xml_kind": "element", "xml_name": 'seatModules'})
    aisles: Optional[CabinAislesType] = Field(default=None, alias='aisles', json_schema_extra={"xml_kind": "element", "xml_name": 'aisles'})
    spaces: Optional[CabinSpacesType] = Field(default=None, alias='spaces', json_schema_extra={"xml_kind": "element", "xml_name": 'spaces'})
    sidewall_panels: Optional[SidewallPanelsType] = Field(default=None, alias='sidewallPanels', json_schema_extra={"xml_kind": "element", "xml_name": 'sidewallPanels'})
    luggage_compartments: Optional[LuggageCompartmentsType] = Field(default=None, alias='luggageCompartments', json_schema_extra={"xml_kind": "element", "xml_name": 'luggageCompartments'})
    ceiling_panels: Optional[CeilingPanelsType] = Field(default=None, alias='ceilingPanels', json_schema_extra={"xml_kind": "element", "xml_name": 'ceilingPanels'})
    galleys: Optional[GalleysType] = Field(default=None, alias='galleys', json_schema_extra={"xml_kind": "element", "xml_name": 'galleys'})
    generic_floor_modules: Optional[GenericFloorModulesType] = Field(default=None, alias='genericFloorModules', json_schema_extra={"xml_kind": "element", "xml_name": 'genericFloorModules'})
    lavatories: Optional[LavatoriesType] = Field(default=None, alias='lavatories', json_schema_extra={"xml_kind": "element", "xml_name": 'lavatories'})
    class_dividers: Optional[ClassDividersType] = Field(default=None, alias='classDividers', json_schema_extra={"xml_kind": "element", "xml_name": 'classDividers'})
    cargo_containers: Optional[CargoContainersType] = Field(default=None, alias='cargoContainers', json_schema_extra={"xml_kind": "element", "xml_name": 'cargoContainers'})
    deck_doors: Optional[DeckDoorsType] = Field(default=None, alias='deckDoors', json_schema_extra={"xml_kind": "element", "xml_name": 'deckDoors'})

class DecksType(ComplexBaseType):
    """CPACS 3.5.1 decksType. """
    deck: List[DecksDeckType] = Field(default_factory=list, alias='deck', json_schema_extra={"xml_kind": "element", "xml_name": 'deck'})

class DeltaTemperatureType(ComplexBaseType):
    """CPACS 3.5.1 deltaTemperatureType. """
    total: DoubleBaseType = Field(..., alias='total', json_schema_extra={"xml_kind": "element", "xml_name": 'total'})
    c_o2: DoubleBaseType = Field(..., alias='cO2', json_schema_extra={"xml_kind": "element", "xml_name": 'cO2'})
    h2_o: DoubleBaseType = Field(..., alias='h2O', json_schema_extra={"xml_kind": "element", "xml_name": 'h2O'})
    o3: DoubleBaseType = Field(..., alias='o3', json_schema_extra={"xml_kind": "element", "xml_name": 'o3'})
    c_h4: DoubleBaseType = Field(..., alias='cH4', json_schema_extra={"xml_kind": "element", "xml_name": 'cH4'})
    cont: DoubleBaseType = Field(..., alias='cont', json_schema_extra={"xml_kind": "element", "xml_name": 'cont'})
    pmo: DoubleBaseType = Field(..., alias='pmo', json_schema_extra={"xml_kind": "element", "xml_name": 'pmo'})

class DesignMassesType(ComplexBaseType):
    """CPACS 3.5.1 designMassesType. """
    m_tom: GenericMassType = Field(..., alias='mTOM', json_schema_extra={"xml_kind": "element", "xml_name": 'mTOM'})
    m_zfm: GenericMassType = Field(..., alias='mZFM', json_schema_extra={"xml_kind": "element", "xml_name": 'mZFM'})
    m_mlm: GenericMassType = Field(..., alias='mMLM', json_schema_extra={"xml_kind": "element", "xml_name": 'mMLM'})
    m_mrm: GenericMassType = Field(..., alias='mMRM', json_schema_extra={"xml_kind": "element", "xml_name": 'mMRM'})

class DesignParameterType(ComplexBaseType):
    """CPACS 3.5.1 designParameterType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    parameter_uid: StringUIDBaseType = Field(..., alias='parameterUID', json_schema_extra={"xml_kind": "element", "xml_name": 'parameterUID'})
    values: StringVectorBaseType = Field(..., alias='values', json_schema_extra={"xml_kind": "element", "xml_name": 'values'})

class DesignParametersType(ComplexBaseType):
    """CPACS 3.5.1 designParametersType. """
    design_parameter: List[DesignParameterType] = Field(default_factory=list, alias='designParameter', json_schema_extra={"xml_kind": "element", "xml_name": 'designParameter'})

class DesignSpaceType(ComplexBaseType):
    """CPACS 3.5.1 designSpaceType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    design_parameters: DesignParametersType = Field(..., alias='designParameters', json_schema_extra={"xml_kind": "element", "xml_name": 'designParameters'})
    state_parameters: StateParametersType = Field(..., alias='stateParameters', json_schema_extra={"xml_kind": "element", "xml_name": 'stateParameters'})
    status: StringVectorBaseType = Field(..., alias='status', json_schema_extra={"xml_kind": "element", "xml_name": 'status'})

class DesignStudiesType(ComplexBaseType):
    """CPACS 3.5.1 designStudiesType. """
    design_space: List[DesignSpaceType] = Field(default_factory=list, alias='designSpace', json_schema_extra={"xml_kind": "element", "xml_name": 'designSpace'})

class DirectOperatingCostType(ComplexBaseType):
    """CPACS 3.5.1 directOperatingCostType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    fuel: Optional[GenericCostType] = Field(default=None, alias='fuel', json_schema_extra={"xml_kind": "element", "xml_name": 'fuel'})
    charges: Optional[ChargesCostType] = Field(default=None, alias='charges', json_schema_extra={"xml_kind": "element", "xml_name": 'charges'})
    maintenance: Optional[MaintenanceCostType] = Field(default=None, alias='maintenance', json_schema_extra={"xml_kind": "element", "xml_name": 'maintenance'})
    crew: Optional[CrewCostType] = Field(default=None, alias='crew', json_schema_extra={"xml_kind": "element", "xml_name": 'crew'})
    depreciation: Optional[GenericCostType] = Field(default=None, alias='depreciation', json_schema_extra={"xml_kind": "element", "xml_name": 'depreciation'})
    insurance: Optional[GenericCostType] = Field(default=None, alias='insurance', json_schema_extra={"xml_kind": "element", "xml_name": 'insurance'})

class DivergenceCaseType(ComplexBaseType):
    """CPACS 3.5.1 divergenceCaseType. """
    ma: DoubleBaseType = Field(..., alias='ma', json_schema_extra={"xml_kind": "element", "xml_name": 'ma'})
    q_div: DoubleBaseType = Field(..., alias='qDiv', json_schema_extra={"xml_kind": "element", "xml_name": 'qDiv'})

class DivergenceCasesType(ComplexBaseType):
    """CPACS 3.5.1 divergenceCasesType. """
    case: List[DivergenceCaseType] = Field(default_factory=list, alias='case', json_schema_extra={"xml_kind": "element", "xml_name": 'case'})

class DomeTypeType(ComplexBaseType):
    """CPACS 3.5.1 domeTypeType. """
    ellipsoid: Optional[EllipsoidDomeType] = Field(default=None, alias='ellipsoid', json_schema_extra={"xml_kind": "element", "xml_name": 'ellipsoid'})
    torispherical: Optional[TorisphericalDomeType] = Field(default=None, alias='torispherical', json_schema_extra={"xml_kind": "element", "xml_name": 'torispherical'})
    isotensoid: Optional[IsotensoidDomeType] = Field(default=None, alias='isotensoid', json_schema_extra={"xml_kind": "element", "xml_name": 'isotensoid'})

class DoorAssemblyPositionType(ComplexBaseType):
    """CPACS 3.5.1 doorAssemblyPositionType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: Optional[StringBaseType] = Field(default=None, alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    door_type: Optional[DoorAssemblyPositionTypeDoorTypeInline] = Field(default=None, alias='doorType', json_schema_extra={"xml_kind": "element", "xml_name": 'doorType'})
    door_element_uid: StringUIDBaseType = Field(..., alias='doorElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'doorElementUID'})
    start_frame_uid: StringUIDBaseType = Field(..., alias='startFrameUID', json_schema_extra={"xml_kind": "element", "xml_name": 'startFrameUID'})
    end_frame_uid: StringUIDBaseType = Field(..., alias='endFrameUID', json_schema_extra={"xml_kind": "element", "xml_name": 'endFrameUID'})
    start_stringer_uid: StringUIDBaseType = Field(..., alias='startStringerUID', json_schema_extra={"xml_kind": "element", "xml_name": 'startStringerUID'})
    end_stringer_uid: StringUIDBaseType = Field(..., alias='endStringerUID', json_schema_extra={"xml_kind": "element", "xml_name": 'endStringerUID'})
    z_base: Optional[DoubleBaseType] = Field(default=None, alias='zBase', json_schema_extra={"xml_kind": "element", "xml_name": 'zBase'})
    min_width: Optional[DoubleBaseType] = Field(default=None, alias='minWidth', json_schema_extra={"xml_kind": "element", "xml_name": 'minWidth'})
    min_height: Optional[DoubleBaseType] = Field(default=None, alias='minHeight', json_schema_extra={"xml_kind": "element", "xml_name": 'minHeight'})
    y_sign: Optional[IntegerBaseType] = Field(default=None, alias='ySign', json_schema_extra={"xml_kind": "element", "xml_name": 'ySign'})

class DoorCutOutType(ComplexBaseType):
    """CPACS 3.5.1 doorCutOutType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: Optional[StringBaseType] = Field(default=None, alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    fillet_radius: Optional[DoubleBaseType] = Field(default=None, alias='filletRadius', json_schema_extra={"xml_kind": "element", "xml_name": 'filletRadius'})
    dss_design_uid: Optional[StringUIDBaseType] = Field(default=None, alias='dssDesignUID', json_schema_extra={"xml_kind": "element", "xml_name": 'dssDesignUID'})

class DoorOpeningLegacyType(ComplexBaseType):
    """CPACS 3.5.1 doorOpeningLegacyType. """
    x: DoubleBaseType = Field(..., alias='x', json_schema_extra={"xml_kind": "element", "xml_name": 'x'})
    z: DoubleBaseType = Field(..., alias='z', json_schema_extra={"xml_kind": "element", "xml_name": 'z'})
    width: DoubleBaseType = Field(..., alias='width', json_schema_extra={"xml_kind": "element", "xml_name": 'width'})
    height: DoubleBaseType = Field(..., alias='height', json_schema_extra={"xml_kind": "element", "xml_name": 'height'})
    side: DoorOpeningLegacyTypeSideInline = Field(..., alias='side', json_schema_extra={"xml_kind": "element", "xml_name": 'side'})

class DoorOpeningType(ComplexBaseType):
    """CPACS 3.5.1 doorOpeningType. """
    cut_out_uid: Optional[StringUIDBaseType] = Field(default=None, alias='cutOutUID', json_schema_extra={"xml_kind": "element", "xml_name": 'cutOutUID'})
    door_opening_legacy: Optional[DoorOpeningLegacyType] = Field(default=None, alias='doorOpeningLegacy', json_schema_extra={"xml_kind": "element", "xml_name": 'doorOpeningLegacy'})

class DoorSurroundStructurePositionType(ComplexBaseType):
    """CPACS 3.5.1 doorSurroundStructurePositionType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: Optional[StringBaseType] = Field(default=None, alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    frames_gap_front: IntegerBaseType = Field(..., alias='framesGapFront', json_schema_extra={"xml_kind": "element", "xml_name": 'framesGapFront'})
    frames_gap_rear: IntegerBaseType = Field(..., alias='framesGapRear', json_schema_extra={"xml_kind": "element", "xml_name": 'framesGapRear'})
    stringers_gap_primary: IntegerBaseType = Field(..., alias='stringersGapPrimary', json_schema_extra={"xml_kind": "element", "xml_name": 'stringersGapPrimary'})
    stringers_gap_secondary: IntegerBaseType = Field(..., alias='stringersGapSecondary', json_schema_extra={"xml_kind": "element", "xml_name": 'stringersGapSecondary'})

class DoorSurroundStructuresAssemblyType(ComplexBaseType):
    """CPACS 3.5.1 doorSurroundStructuresAssemblyType. """
    door_surround_structure: List[DoorSurroundStructurePositionType] = Field(default_factory=list, alias='doorSurroundStructure', json_schema_extra={"xml_kind": "element", "xml_name": 'doorSurroundStructure'})

class DoorsType(ComplexBaseType):
    """CPACS 3.5.1 doorsType. """
    door: List[DoorCutOutType] = Field(default_factory=list, alias='door', json_schema_extra={"xml_kind": "element", "xml_name": 'door'})

class DragContributionsType(ComplexBaseType):
    """CPACS 3.5.1 dragContributionsType. """
    cd_pressure: Optional[DoubleBaseType] = Field(default=None, alias='cdPressure', json_schema_extra={"xml_kind": "element", "xml_name": 'cdPressure'})
    cd_viscous: Optional[DoubleBaseType] = Field(default=None, alias='cdViscous', json_schema_extra={"xml_kind": "element", "xml_name": 'cdViscous'})
    cd_friction: Optional[DoubleBaseType] = Field(default=None, alias='cdFriction', json_schema_extra={"xml_kind": "element", "xml_name": 'cdFriction'})
    cd_induced: Optional[DoubleBaseType] = Field(default=None, alias='cdInduced', json_schema_extra={"xml_kind": "element", "xml_name": 'cdInduced'})
    cd_interference: Optional[DoubleBaseType] = Field(default=None, alias='cdInterference', json_schema_extra={"xml_kind": "element", "xml_name": 'cdInterference'})
    cd_wave: Optional[DoubleBaseType] = Field(default=None, alias='cdWave', json_schema_extra={"xml_kind": "element", "xml_name": 'cdWave'})
    cd_trim: Optional[DoubleBaseType] = Field(default=None, alias='cdTrim', json_schema_extra={"xml_kind": "element", "xml_name": 'cdTrim'})

class DriveSystemType(ComplexBaseType):
    """CPACS 3.5.1 driveSystemType. """
    transmissions: Optional[TransmissionsType] = Field(default=None, alias='transmissions', json_schema_extra={"xml_kind": "element", "xml_name": 'transmissions'})
    shafts: Optional[ShaftsType] = Field(default=None, alias='shafts', json_schema_extra={"xml_kind": "element", "xml_name": 'shafts'})
    states: Optional[StringBaseType] = Field(default=None, alias='states', json_schema_extra={"xml_kind": "element", "xml_name": 'states'})

class DriveSystemsType(ComplexBaseType):
    """CPACS 3.5.1 driveSystemsType. """
    drive_system: List[DriveSystemType] = Field(default_factory=list, alias='driveSystem', json_schema_extra={"xml_kind": "element", "xml_name": 'driveSystem'})

class DuctAssemblyType(ComplexBaseType):
    """CPACS 3.5.1 ductAssemblyType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    parent_uid: Optional[StringUIDBaseType] = Field(default=None, alias='parentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'parentUID'})
    transformation: Optional[TransformationType] = Field(default=None, alias='transformation', json_schema_extra={"xml_kind": "element", "xml_name": 'transformation'})
    exclude_object_ui_ds: Optional[UIDSequenceType] = Field(default=None, alias='excludeObjectUIDs', json_schema_extra={"xml_kind": "element", "xml_name": 'excludeObjectUIDs'})
    duct_ui_ds: UIDSequenceType = Field(..., alias='ductUIDs', json_schema_extra={"xml_kind": "element", "xml_name": 'ductUIDs'})

class DuctStructureType(ComplexBaseType):
    """CPACS 3.5.1 ductStructureType. """
    skin: Optional[SkinType] = Field(default=None, alias='skin', json_schema_extra={"xml_kind": "element", "xml_name": 'skin'})
    stringers: Optional[StringersAssemblyType] = Field(default=None, alias='stringers', json_schema_extra={"xml_kind": "element", "xml_name": 'stringers'})
    frames: Optional[FramesAssemblyType] = Field(default=None, alias='frames', json_schema_extra={"xml_kind": "element", "xml_name": 'frames'})

class DuctType(ComplexBaseType):
    """CPACS 3.5.1 ductType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    symmetry: Optional[SymmetryXyXzYzType] = Field(default=None, alias='symmetry', json_schema_extra={"xml_kind": "attribute", "xml_name": 'symmetry'})
    loft_continuity: Optional[LoftContinuityType] = Field(default=None, alias='loftContinuity', json_schema_extra={"xml_kind": "attribute", "xml_name": 'loftContinuity'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    transformation: Optional[TransformationType] = Field(default=None, alias='transformation', json_schema_extra={"xml_kind": "element", "xml_name": 'transformation'})
    sections: FuselageSectionsType = Field(..., alias='sections', json_schema_extra={"xml_kind": "element", "xml_name": 'sections'})
    positionings: Optional[PositioningsType] = Field(default=None, alias='positionings', json_schema_extra={"xml_kind": "element", "xml_name": 'positionings'})
    segments: FuselageSegmentsType = Field(..., alias='segments', json_schema_extra={"xml_kind": "element", "xml_name": 'segments'})
    structure: Optional[DuctStructureType] = Field(default=None, alias='structure', json_schema_extra={"xml_kind": "element", "xml_name": 'structure'})

class DuctsType(ComplexBaseType):
    """CPACS 3.5.1 ductsType. """
    duct: List[DuctType] = Field(default_factory=list, alias='duct', json_schema_extra={"xml_kind": "element", "xml_name": 'duct'})
    duct_assembly: List[DuctAssemblyType] = Field(default_factory=list, alias='ductAssembly', json_schema_extra={"xml_kind": "element", "xml_name": 'ductAssembly'})

class DynamicAircraftModelAnalysisType(ComplexBaseType):
    """CPACS 3.5.1 dynamicAircraftModelAnalysisType. """
    topology_entries: Optional[TopologyEntriesType] = Field(default=None, alias='topologyEntries', json_schema_extra={"xml_kind": "element", "xml_name": 'topologyEntries'})

class ElectricPowerTrajectoryType(ComplexBaseType):
    """CPACS 3.5.1 electricPowerTrajectoryType. """
    electric_power_value: DoubleVectorBaseType = Field(..., alias='electricPowerValue', json_schema_extra={"xml_kind": "element", "xml_name": 'electricPowerValue'})
    direct_current: Optional[DoubleVectorBaseType] = Field(default=None, alias='directCurrent', json_schema_extra={"xml_kind": "element", "xml_name": 'directCurrent'})
    alternating_current: Optional[AlternatingCurrentTrajectoryType] = Field(default=None, alias='alternatingCurrent', json_schema_extra={"xml_kind": "element", "xml_name": 'alternatingCurrent'})

class ElectricPowerType(ComplexBaseType):
    """CPACS 3.5.1 electricPowerType. """
    electric_power_value: DoubleBaseType = Field(..., alias='electricPowerValue', json_schema_extra={"xml_kind": "element", "xml_name": 'electricPowerValue'})
    direct_current: Optional[DoubleBaseType] = Field(default=None, alias='directCurrent', json_schema_extra={"xml_kind": "element", "xml_name": 'directCurrent'})
    alternating_current: Optional[AlternatingCurrentType] = Field(default=None, alias='alternatingCurrent', json_schema_extra={"xml_kind": "element", "xml_name": 'alternatingCurrent'})

class ElementGeometryType(ComplexBaseType):
    """CPACS 3.5.1 elementGeometryType. """
    representation: Optional[GeometryRepresentationType] = Field(default=GeometryRepresentationType('physical'), alias='representation', json_schema_extra={"xml_kind": "attribute", "xml_name": 'representation'})
    cuboids: Optional[CuboidsType] = Field(default=None, alias='cuboids', json_schema_extra={"xml_kind": "element", "xml_name": 'cuboids'})
    cylinders: Optional[CylindersType] = Field(default=None, alias='cylinders', json_schema_extra={"xml_kind": "element", "xml_name": 'cylinders'})
    cones: Optional[ConesType] = Field(default=None, alias='cones', json_schema_extra={"xml_kind": "element", "xml_name": 'cones'})
    ellipsoids: Optional[EllipsoidsType] = Field(default=None, alias='ellipsoids', json_schema_extra={"xml_kind": "element", "xml_name": 'ellipsoids'})
    tori: Optional[ToriType] = Field(default=None, alias='tori', json_schema_extra={"xml_kind": "element", "xml_name": 'tori'})
    multi_segment_shapes: Optional[MultiSegmentShapesType] = Field(default=None, alias='multiSegmentShapes', json_schema_extra={"xml_kind": "element", "xml_name": 'multiSegmentShapes'})
    externals: Optional[ExternalGeometriesType] = Field(default=None, alias='externals', json_schema_extra={"xml_kind": "element", "xml_name": 'externals'})
    transformation: Optional[TransformationType] = Field(default=None, alias='transformation', json_schema_extra={"xml_kind": "element", "xml_name": 'transformation'})

class ElementMassType(ComplexBaseType):
    """CPACS 3.5.1 elementMassType. """
    density: Optional[DoubleBaseType] = Field(default=None, alias='density', json_schema_extra={"xml_kind": "element", "xml_name": 'density'})
    mass: Optional[DoubleBaseType] = Field(default=None, alias='mass', json_schema_extra={"xml_kind": "element", "xml_name": 'mass'})
    location: Optional[PointType] = Field(default=None, alias='location', json_schema_extra={"xml_kind": "element", "xml_name": 'location'})
    mass_inertia: Optional[MassInertiaType] = Field(default=None, alias='massInertia', json_schema_extra={"xml_kind": "element", "xml_name": 'massInertia'})

class EllipsoidDomeType(ComplexBaseType):
    """CPACS 3.5.1 ellipsoidDomeType. """
    half_axis_fraction: DoubleBaseType = Field(..., alias='halfAxisFraction', json_schema_extra={"xml_kind": "element", "xml_name": 'halfAxisFraction'})

class EllipsoidType(ComplexBaseType):
    """CPACS 3.5.1 ellipsoidType. """
    radius_x: DoubleBaseType = Field(..., alias='radiusX', json_schema_extra={"xml_kind": "element", "xml_name": 'radiusX'})
    radius_y: Optional[DoubleBaseType] = Field(default=None, alias='radiusY', json_schema_extra={"xml_kind": "element", "xml_name": 'radiusY'})
    radius_z: Optional[DoubleBaseType] = Field(default=None, alias='radiusZ', json_schema_extra={"xml_kind": "element", "xml_name": 'radiusZ'})
    revolution_angle: Optional[DoubleBaseType] = Field(default=None, alias='revolutionAngle', json_schema_extra={"xml_kind": "element", "xml_name": 'revolutionAngle'})
    transformation: Optional[TransformationSE3Type] = Field(default=None, alias='transformation', json_schema_extra={"xml_kind": "element", "xml_name": 'transformation'})

class EllipsoidsType(ComplexBaseType):
    """CPACS 3.5.1 ellipsoidsType. """
    ellipsoid: List[EllipsoidType] = Field(default_factory=list, alias='ellipsoid', json_schema_extra={"xml_kind": "element", "xml_name": 'ellipsoid'})

class EmissivityMapType(ComplexBaseType):
    """CPACS 3.5.1 emissivityMapType. """
    wave_length: StringVectorBaseType = Field(..., alias='waveLength', json_schema_extra={"xml_kind": "element", "xml_name": 'waveLength'})
    diffuse_emissivity: StringVectorBaseType = Field(..., alias='diffuseEmissivity', json_schema_extra={"xml_kind": "element", "xml_name": 'diffuseEmissivity'})

class EnergyCarriersType(ComplexBaseType):
    """CPACS 3.5.1 energyCarriersType. """
    fuels: Optional[FuelsType] = Field(default=None, alias='fuels', json_schema_extra={"xml_kind": "element", "xml_name": 'fuels'})

class EngineAnalysisType(ComplexBaseType):
    """CPACS 3.5.1 engineAnalysisType. """
    thrust00: Optional[DoubleBaseType] = Field(default=None, alias='thrust00', json_schema_extra={"xml_kind": "element", "xml_name": 'thrust00'})
    fpr00: Optional[DoubleBaseType] = Field(default=None, alias='fpr00', json_schema_extra={"xml_kind": "element", "xml_name": 'fpr00'})
    bpr00: Optional[DoubleBaseType] = Field(default=None, alias='bpr00', json_schema_extra={"xml_kind": "element", "xml_name": 'bpr00'})
    opr00: Optional[DoubleBaseType] = Field(default=None, alias='opr00', json_schema_extra={"xml_kind": "element", "xml_name": 'opr00'})
    n1_max: Optional[DoubleBaseType] = Field(default=None, alias='n1Max', json_schema_extra={"xml_kind": "element", "xml_name": 'n1Max'})
    n2_max: Optional[DoubleBaseType] = Field(default=None, alias='n2Max', json_schema_extra={"xml_kind": "element", "xml_name": 'n2Max'})
    m_tr_d: Optional[DoubleBaseType] = Field(default=None, alias='mTrD', json_schema_extra={"xml_kind": "element", "xml_name": 'mTrD'})
    mass: Optional[GenericMassType] = Field(default=None, alias='mass', json_schema_extra={"xml_kind": "element", "xml_name": 'mass'})
    performance_maps: Optional[EnginePerformanceMapsType] = Field(default=None, alias='performanceMaps', json_schema_extra={"xml_kind": "element", "xml_name": 'performanceMaps'})

class EngineFanType(ComplexBaseType):
    """CPACS 3.5.1 engineFanType. """
    inner_radius: DoubleBaseType = Field(..., alias='innerRadius', json_schema_extra={"xml_kind": "element", "xml_name": 'innerRadius'})
    outer_radius: DoubleBaseType = Field(..., alias='outerRadius', json_schema_extra={"xml_kind": "element", "xml_name": 'outerRadius'})

class EngineGeometryType(ComplexBaseType):
    """CPACS 3.5.1 engineGeometryType. """
    length: Optional[DoubleBaseType] = Field(default=None, alias='length', json_schema_extra={"xml_kind": "element", "xml_name": 'length'})
    diameter: Optional[DoubleBaseType] = Field(default=None, alias='diameter', json_schema_extra={"xml_kind": "element", "xml_name": 'diameter'})
    diameter_prop: Optional[DoubleBaseType] = Field(default=None, alias='diameterProp', json_schema_extra={"xml_kind": "element", "xml_name": 'diameterProp'})
    chordlength: Optional[DoubleBaseType] = Field(default=None, alias='chordlength', json_schema_extra={"xml_kind": "element", "xml_name": 'chordlength'})
    fan: Optional[EngineFanType] = Field(default=None, alias='fan', json_schema_extra={"xml_kind": "element", "xml_name": 'fan'})
    spinner: Optional[EngineSpinnerType] = Field(default=None, alias='spinner', json_schema_extra={"xml_kind": "element", "xml_name": 'spinner'})
    engine_mounts: Optional[EngineMountsType] = Field(default=None, alias='engineMounts', json_schema_extra={"xml_kind": "element", "xml_name": 'engineMounts'})
    liner: Optional[LinerType] = Field(default=None, alias='liner', json_schema_extra={"xml_kind": "element", "xml_name": 'liner'})

class EngineGlobalType(ComplexBaseType):
    """CPACS 3.5.1 engineGlobalType. """
    engine_concept: Optional[EngineGlobalTypeEngineConceptInline] = Field(default=None, alias='engineConcept', json_schema_extra={"xml_kind": "element", "xml_name": 'engineConcept'})
    certification_year: Optional[IntegerBaseType] = Field(default=None, alias='certificationYear', json_schema_extra={"xml_kind": "element", "xml_name": 'certificationYear'})
    rot_direction: Optional[EngineGlobalTypeRotDirectionInline] = Field(default=None, alias='rotDirection', json_schema_extra={"xml_kind": "element", "xml_name": 'rotDirection'})
    h2t_r: Optional[DoubleBaseType] = Field(default=None, alias='h2tR', json_schema_extra={"xml_kind": "element", "xml_name": 'h2tR'})
    no_bla: Optional[DoubleBaseType] = Field(default=None, alias='noBla', json_schema_extra={"xml_kind": "element", "xml_name": 'noBla'})
    no_ogv: Optional[DoubleBaseType] = Field(default=None, alias='noOGV', json_schema_extra={"xml_kind": "element", "xml_name": 'noOGV'})
    r_ss: Optional[DoubleBaseType] = Field(default=None, alias='rSS', json_schema_extra={"xml_kind": "element", "xml_name": 'rSS'})

class EngineMountType(ComplexBaseType):
    """CPACS 3.5.1 engineMountType. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: Optional[StringBaseType] = Field(default=None, alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    position: PointType = Field(..., alias='position', json_schema_extra={"xml_kind": "element", "xml_name": 'position'})

class EngineMountsType(ComplexBaseType):
    """CPACS 3.5.1 engineMountsType. """
    engine_mount: List[EngineMountType] = Field(default_factory=list, alias='engineMount', json_schema_extra={"xml_kind": "element", "xml_name": 'engineMount'})

class EngineNacelleType(ComplexBaseType):
    """CPACS 3.5.1 engineNacelleType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    fan_cowl: NacelleCowlType = Field(..., alias='fanCowl', json_schema_extra={"xml_kind": "element", "xml_name": 'fanCowl'})
    core_cowl: Optional[NacelleCowlType] = Field(default=None, alias='coreCowl', json_schema_extra={"xml_kind": "element", "xml_name": 'coreCowl'})
    center_cowl: Optional[NacelleCenterCowlType] = Field(default=None, alias='centerCowl', json_schema_extra={"xml_kind": "element", "xml_name": 'centerCowl'})

class EnginePerformanceMapType(ComplexBaseType):
    """CPACS 3.5.1 enginePerformanceMapType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    bleed_air_offtake: DoubleBaseType = Field(..., alias='bleedAirOfftake', json_schema_extra={"xml_kind": "element", "xml_name": 'bleedAirOfftake'})
    power_offtake: DoubleBaseType = Field(..., alias='powerOfftake', json_schema_extra={"xml_kind": "element", "xml_name": 'powerOfftake'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    flight_level: Optional[StringVectorBaseType] = Field(default=None, alias='flightLevel', json_schema_extra={"xml_kind": "element", "xml_name": 'flightLevel'})
    mach_number: Optional[StringVectorBaseType] = Field(default=None, alias='machNumber', json_schema_extra={"xml_kind": "element", "xml_name": 'machNumber'})
    thrust: Optional[StringVectorBaseType] = Field(default=None, alias='thrust', json_schema_extra={"xml_kind": "element", "xml_name": 'thrust'})
    m_dot_fuel: Optional[StringVectorBaseType] = Field(default=None, alias='mDotFuel', json_schema_extra={"xml_kind": "element", "xml_name": 'mDotFuel'})
    v8: Optional[StringVectorBaseType] = Field(default=None, alias='v8', json_schema_extra={"xml_kind": "element", "xml_name": 'v8'})
    t8: Optional[StringVectorBaseType] = Field(default=None, alias='t8', json_schema_extra={"xml_kind": "element", "xml_name": 't8'})
    m_dot8: Optional[StringVectorBaseType] = Field(default=None, alias='mDot8', json_schema_extra={"xml_kind": "element", "xml_name": 'mDot8'})
    v18: Optional[StringVectorBaseType] = Field(default=None, alias='v18', json_schema_extra={"xml_kind": "element", "xml_name": 'v18'})
    t18: Optional[StringVectorBaseType] = Field(default=None, alias='t18', json_schema_extra={"xml_kind": "element", "xml_name": 't18'})
    m_dot18: Optional[StringVectorBaseType] = Field(default=None, alias='mDot18', json_schema_extra={"xml_kind": "element", "xml_name": 'mDot18'})
    n1: Optional[StringVectorBaseType] = Field(default=None, alias='n1', json_schema_extra={"xml_kind": "element", "xml_name": 'n1'})
    n2: Optional[StringVectorBaseType] = Field(default=None, alias='n2', json_schema_extra={"xml_kind": "element", "xml_name": 'n2'})
    pi_fan: Optional[StringVectorBaseType] = Field(default=None, alias='piFan', json_schema_extra={"xml_kind": "element", "xml_name": 'piFan'})
    eta_p_fan: Optional[StringVectorBaseType] = Field(default=None, alias='etaPFan', json_schema_extra={"xml_kind": "element", "xml_name": 'etaPFan'})
    t_et: Optional[StringVectorBaseType] = Field(default=None, alias='tET', json_schema_extra={"xml_kind": "element", "xml_name": 'tET'})
    ei_co: Optional[StringVectorBaseType] = Field(default=None, alias='eiCO', json_schema_extra={"xml_kind": "element", "xml_name": 'eiCO'})
    ei_n_ox: Optional[StringVectorBaseType] = Field(default=None, alias='eiNOx', json_schema_extra={"xml_kind": "element", "xml_name": 'eiNOx'})
    ei_s_ox: Optional[StringVectorBaseType] = Field(default=None, alias='eiSOx', json_schema_extra={"xml_kind": "element", "xml_name": 'eiSOx'})
    ei_soot: Optional[StringVectorBaseType] = Field(default=None, alias='eiSoot', json_schema_extra={"xml_kind": "element", "xml_name": 'eiSoot'})
    ei_hc: Optional[StringVectorBaseType] = Field(default=None, alias='eiHC', json_schema_extra={"xml_kind": "element", "xml_name": 'eiHC'})
    rho8: Optional[StringVectorBaseType] = Field(default=None, alias='rho8', json_schema_extra={"xml_kind": "element", "xml_name": 'rho8'})
    rho18: Optional[StringVectorBaseType] = Field(default=None, alias='rho18', json_schema_extra={"xml_kind": "element", "xml_name": 'rho18'})
    nozz_a8: Optional[StringVectorBaseType] = Field(default=None, alias='nozzA8', json_schema_extra={"xml_kind": "element", "xml_name": 'nozzA8'})
    nozz_a18: Optional[StringVectorBaseType] = Field(default=None, alias='nozzA18', json_schema_extra={"xml_kind": "element", "xml_name": 'nozzA18'})

class EnginePerformanceMapsType(ComplexBaseType):
    """CPACS 3.5.1 enginePerformanceMapsType. """
    performance_map: List[EnginePerformanceMapType] = Field(default_factory=list, alias='performanceMap', json_schema_extra={"xml_kind": "element", "xml_name": 'performanceMap'})

class EnginePositionType(ComplexBaseType):
    """CPACS 3.5.1 enginePositionType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    symmetry: Optional[SymmetryXyXzYzType] = Field(default=None, alias='symmetry', json_schema_extra={"xml_kind": "attribute", "xml_name": 'symmetry'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    engine_uid: StringUIDBaseType = Field(..., alias='engineUID', json_schema_extra={"xml_kind": "element", "xml_name": 'engineUID'})
    parent_uid: StringUIDBaseType = Field(..., alias='parentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'parentUID'})
    transformation: TransformationType = Field(..., alias='transformation', json_schema_extra={"xml_kind": "element", "xml_name": 'transformation'})

class EnginePositionsType(ComplexBaseType):
    """CPACS 3.5.1 enginePositionsType. """
    engine: List[EnginePositionType] = Field(default_factory=list, alias='engine', json_schema_extra={"xml_kind": "element", "xml_name": 'engine'})

class EnginePylonType(ComplexBaseType):
    """CPACS 3.5.1 enginePylonType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    symmetry: Optional[SymmetryXyXzYzType] = Field(default=None, alias='symmetry', json_schema_extra={"xml_kind": "attribute", "xml_name": 'symmetry'})
    name: Optional[StringBaseType] = Field(default=None, alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    parent_uid: StringUIDBaseType = Field(..., alias='parentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'parentUID'})
    transformation: TransformationType = Field(..., alias='transformation', json_schema_extra={"xml_kind": "element", "xml_name": 'transformation'})
    sections: Optional[WingSectionsType] = Field(default=None, alias='sections', json_schema_extra={"xml_kind": "element", "xml_name": 'sections'})
    segments: Optional[WingSegmentsType] = Field(default=None, alias='segments', json_schema_extra={"xml_kind": "element", "xml_name": 'segments'})
    positionings: Optional[PositioningsType] = Field(default=None, alias='positionings', json_schema_extra={"xml_kind": "element", "xml_name": 'positionings'})
    load_carrying_structure: Optional[PylonStructureType] = Field(default=None, alias='loadCarryingStructure', json_schema_extra={"xml_kind": "element", "xml_name": 'loadCarryingStructure'})

class EnginePylonsType(ComplexBaseType):
    """CPACS 3.5.1 enginePylonsType. """
    engine_pylon: List[EnginePylonType] = Field(default_factory=list, alias='enginePylon', json_schema_extra={"xml_kind": "element", "xml_name": 'enginePylon'})

class EngineSpinnerType(ComplexBaseType):
    """CPACS 3.5.1 engineSpinnerType. """
    nose_pos: PointXType = Field(..., alias='nosePos', json_schema_extra={"xml_kind": "element", "xml_name": 'nosePos'})
    base_pos: PointXType = Field(..., alias='basePos', json_schema_extra={"xml_kind": "element", "xml_name": 'basePos'})
    base_radius: PointYType = Field(..., alias='baseRadius', json_schema_extra={"xml_kind": "element", "xml_name": 'baseRadius'})

class EngineType(ComplexBaseType):
    """CPACS 3.5.1 engineType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    thrust00_scaling: Optional[DoubleBaseType] = Field(default=None, alias='thrust00Scaling', json_schema_extra={"xml_kind": "element", "xml_name": 'thrust00Scaling'})
    geometry: Optional[EngineGeometryType] = Field(default=None, alias='geometry', json_schema_extra={"xml_kind": "element", "xml_name": 'geometry'})
    nacelle: Optional[EngineNacelleType] = Field(default=None, alias='nacelle', json_schema_extra={"xml_kind": "element", "xml_name": 'nacelle'})
    global_: Optional[EngineGlobalType] = Field(default=None, alias='global', json_schema_extra={"xml_kind": "element", "xml_name": 'global'})
    analysis: Optional[EngineAnalysisType] = Field(default=None, alias='analysis', json_schema_extra={"xml_kind": "element", "xml_name": 'analysis'})

class EnginesType(ComplexBaseType):
    """CPACS 3.5.1 enginesType. """
    engine: List[EngineType] = Field(default_factory=list, alias='engine', json_schema_extra={"xml_kind": "element", "xml_name": 'engine'})

class EnvironmentType(ComplexBaseType):
    """CPACS 3.5.1 environmentType. """
    atmospheric_model: AtmosphericModelType = Field(..., alias='atmosphericModel', json_schema_extra={"xml_kind": "element", "xml_name": 'atmosphericModel'})
    delta_temperature: Optional[DoubleBaseType] = Field(default=None, alias='deltaTemperature', json_schema_extra={"xml_kind": "element", "xml_name": 'deltaTemperature'})

class EtaIsoLineType(ComplexBaseType):
    """CPACS 3.5.1 etaIsoLineType. """
    eta: DoubleBaseType = Field(..., alias='eta', json_schema_extra={"xml_kind": "element", "xml_name": 'eta'})
    reference_uid: StringUIDBaseType = Field(..., alias='referenceUID', json_schema_extra={"xml_kind": "element", "xml_name": 'referenceUID'})

class EtaXsiPointType(ComplexBaseType):
    """CPACS 3.5.1 etaXsiPointType. """
    eta: DoubleBaseType = Field(..., alias='eta', json_schema_extra={"xml_kind": "element", "xml_name": 'eta'})
    xsi: DoubleBaseType = Field(..., alias='xsi', json_schema_extra={"xml_kind": "element", "xml_name": 'xsi'})
    reference_uid: StringUIDBaseType = Field(..., alias='referenceUID', json_schema_extra={"xml_kind": "element", "xml_name": 'referenceUID'})

class EtaXsiRelHeightPointType(ComplexBaseType):
    """CPACS 3.5.1 etaXsiRelHeightPointType. """
    eta: DoubleBaseType = Field(..., alias='eta', json_schema_extra={"xml_kind": "element", "xml_name": 'eta'})
    xsi: DoubleBaseType = Field(..., alias='xsi', json_schema_extra={"xml_kind": "element", "xml_name": 'xsi'})
    rel_height: Optional[DoubleBaseType] = Field(default=None, alias='relHeight', json_schema_extra={"xml_kind": "element", "xml_name": 'relHeight'})
    reference_uid: StringUIDBaseType = Field(..., alias='referenceUID', json_schema_extra={"xml_kind": "element", "xml_name": 'referenceUID'})

class ExternalGeometriesType(ComplexBaseType):
    """CPACS 3.5.1 externalGeometriesType. """
    external: List[ExternalGeometryType] = Field(default_factory=list, alias='external', json_schema_extra={"xml_kind": "element", "xml_name": 'external'})

class ExternalGeometryType(ComplexBaseType):
    """CPACS 3.5.1 externalGeometryType. """
    link_to_file: LinkToFileType = Field(..., alias='linkToFile', json_schema_extra={"xml_kind": "element", "xml_name": 'linkToFile'})
    transformation: Optional[TransformationType] = Field(default=None, alias='transformation', json_schema_extra={"xml_kind": "element", "xml_name": 'transformation'})

class FatigueBehaviourType(ComplexBaseType):
    """CPACS 3.5.1 fatigueBehaviourType. """
    stress_based_brown_miller_fatigue: FatigueStressBasedBrownMillerType = Field(..., alias='stressBasedBrownMillerFatigue', json_schema_extra={"xml_kind": "element", "xml_name": 'stressBasedBrownMillerFatigue'})

class FatigueStressBasedBrownMillerType(ComplexBaseType):
    """CPACS 3.5.1 fatigueStressBasedBrownMillerType. """
    sigma_f: DoubleBaseType = Field(..., alias='sigmaF', json_schema_extra={"xml_kind": "element", "xml_name": 'sigmaF'})
    b: DoubleBaseType = Field(..., alias='b', json_schema_extra={"xml_kind": "element", "xml_name": 'b'})
    epsilon_f: DoubleBaseType = Field(..., alias='epsilonF', json_schema_extra={"xml_kind": "element", "xml_name": 'epsilonF'})
    c: DoubleBaseType = Field(..., alias='c', json_schema_extra={"xml_kind": "element", "xml_name": 'c'})

class FleetType(ComplexBaseType):
    """CPACS 3.5.1 fleetType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    sub_fleets: Optional[SubFleetsType] = Field(default=None, alias='subFleets', json_schema_extra={"xml_kind": "element", "xml_name": 'subFleets'})

class FlightAnalysisType(ComplexBaseType):
    """CPACS 3.5.1 flightAnalysisType. """
    total_operating_cost: Optional[TotalOperatingCostType] = Field(default=None, alias='totalOperatingCost', json_schema_extra={"xml_kind": "element", "xml_name": 'totalOperatingCost'})
    revenue: Optional[DoubleBaseType] = Field(default=None, alias='revenue', json_schema_extra={"xml_kind": "element", "xml_name": 'revenue'})

class FlightDynamicsAnalysisType(ComplexBaseType):
    """CPACS 3.5.1 flightDynamicsAnalysisType. """
    trim: Optional[TrimType] = Field(default=None, alias='trim', json_schema_extra={"xml_kind": "element", "xml_name": 'trim'})
    flying_qualities: Optional[FlyingQualitiesCasesType] = Field(default=None, alias='flyingQualities', json_schema_extra={"xml_kind": "element", "xml_name": 'flyingQualities'})
    flight_performance: Optional[FlightPerformanceCasesType] = Field(default=None, alias='flightPerformance', json_schema_extra={"xml_kind": "element", "xml_name": 'flightPerformance'})

class FlightDynamicsLinearModelType(ComplexBaseType):
    """CPACS 3.5.1 flightDynamicsLinearModelType. """
    a_lon: StringVectorBaseType = Field(..., alias='aLon', json_schema_extra={"xml_kind": "element", "xml_name": 'aLon'})
    b_lon: StringVectorBaseType = Field(..., alias='bLon', json_schema_extra={"xml_kind": "element", "xml_name": 'bLon'})
    c_lon: StringVectorBaseType = Field(..., alias='cLon', json_schema_extra={"xml_kind": "element", "xml_name": 'cLon'})
    d_lon: StringVectorBaseType = Field(..., alias='dLon', json_schema_extra={"xml_kind": "element", "xml_name": 'dLon'})
    a_lat: StringVectorBaseType = Field(..., alias='aLat', json_schema_extra={"xml_kind": "element", "xml_name": 'aLat'})
    b_lat: StringVectorBaseType = Field(..., alias='bLat', json_schema_extra={"xml_kind": "element", "xml_name": 'bLat'})
    c_lat: StringVectorBaseType = Field(..., alias='cLat', json_schema_extra={"xml_kind": "element", "xml_name": 'cLat'})
    d_lat: StringVectorBaseType = Field(..., alias='dLat', json_schema_extra={"xml_kind": "element", "xml_name": 'dLat'})

class FlightDynamicsTrimResultType(ComplexBaseType):
    """CPACS 3.5.1 flightDynamicsTrimResultType. """
    mach_number: DoubleBaseType = Field(..., alias='machNumber', json_schema_extra={"xml_kind": "element", "xml_name": 'machNumber'})
    true_air_speed: DoubleBaseType = Field(..., alias='trueAirSpeed', json_schema_extra={"xml_kind": "element", "xml_name": 'trueAirSpeed'})
    angle_of_attack: DoubleBaseType = Field(..., alias='angleOfAttack', json_schema_extra={"xml_kind": "element", "xml_name": 'angleOfAttack'})
    altitude: DoubleBaseType = Field(..., alias='altitude', json_schema_extra={"xml_kind": "element", "xml_name": 'altitude'})

class FlightEnvelopeSpeedType(ComplexBaseType):
    """CPACS 3.5.1 flightEnvelopeSpeedType. """
    speed_name: SpeedDesignatorsType = Field(..., alias='speedName', json_schema_extra={"xml_kind": "element", "xml_name": 'speedName'})
    altitude: DoubleVectorBaseType = Field(..., alias='altitude', json_schema_extra={"xml_kind": "element", "xml_name": 'altitude'})
    true_air_speed: DoubleVectorBaseType = Field(..., alias='trueAirSpeed', json_schema_extra={"xml_kind": "element", "xml_name": 'trueAirSpeed'})

class FlightEnvelopeType(ComplexBaseType):
    """CPACS 3.5.1 flightEnvelopeType. """
    atmospheric_model: AtmosphericModelType = Field(..., alias='atmosphericModel', json_schema_extra={"xml_kind": "element", "xml_name": 'atmosphericModel'})
    delta_temperature: Optional[DoubleBaseType] = Field(default=None, alias='deltaTemperature', json_schema_extra={"xml_kind": "element", "xml_name": 'deltaTemperature'})
    speed: List[FlightEnvelopeSpeedType] = Field(default_factory=list, alias='speed', json_schema_extra={"xml_kind": "element", "xml_name": 'speed'})

class FlightEnvelopesType(ComplexBaseType):
    """CPACS 3.5.1 flightEnvelopesType. """
    flight_envelope: List[FlightEnvelopeType] = Field(default_factory=list, alias='flightEnvelope', json_schema_extra={"xml_kind": "element", "xml_name": 'flightEnvelope'})

class FlightLoadCasesType(ComplexBaseType):
    """CPACS 3.5.1 flightLoadCasesType. """
    flight_load_case: List[LoadCaseType] = Field(default_factory=list, alias='flightLoadCase', json_schema_extra={"xml_kind": "element", "xml_name": 'flightLoadCase'})

class FlightLoadConditionsType(ComplexBaseType):
    """CPACS 3.5.1 flightLoadConditionsType. """
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    safety_factor: DoubleBaseType = Field(..., alias='safetyFactor', json_schema_extra={"xml_kind": "element", "xml_name": 'safetyFactor'})
    accelerations: Optional[LoadCaseAccelerationsType] = Field(default=None, alias='accelerations', json_schema_extra={"xml_kind": "element", "xml_name": 'accelerations'})
    rotation_rates: Optional[PointXYZType] = Field(default=None, alias='rotationRates', json_schema_extra={"xml_kind": "element", "xml_name": 'rotationRates'})
    sizing_type: Optional[Literal['limitLoad', 'ultimateLoad']] = Field(default=None, alias='sizingType', json_schema_extra={"xml_kind": "element", "xml_name": 'sizingType'})
    angle_of_sideslip: Optional[DoubleBaseType] = Field(default=None, alias='angleOfSideslip', json_schema_extra={"xml_kind": "element", "xml_name": 'angleOfSideslip'})
    angle_of_attack: Optional[DoubleBaseType] = Field(default=None, alias='angleOfAttack', json_schema_extra={"xml_kind": "element", "xml_name": 'angleOfAttack'})
    gust: Optional[LoadCaseGustType] = Field(default=None, alias='gust', json_schema_extra={"xml_kind": "element", "xml_name": 'gust'})
    design_speed: Optional[SpeedDesignatorsType] = Field(default=None, alias='designSpeed', json_schema_extra={"xml_kind": "element", "xml_name": 'designSpeed'})

class FlightLoadDataType(ComplexBaseType):
    """CPACS 3.5.1 flightLoadDataType. """
    nodal_load_sets: Optional[LoadSetsType] = Field(default=None, alias='nodalLoadSets', json_schema_extra={"xml_kind": "element", "xml_name": 'nodalLoadSets'})
    cut_load_sets: Optional[LoadSetsType] = Field(default=None, alias='cutLoadSets', json_schema_extra={"xml_kind": "element", "xml_name": 'cutLoadSets'})

class FlightPathType(ComplexBaseType):
    """CPACS 3.5.1 flightPathType. """
    way_points: StringVectorBaseType = Field(..., alias='wayPoints', json_schema_extra={"xml_kind": "element", "xml_name": 'wayPoints'})
    latitude: DoubleVectorBaseType = Field(..., alias='latitude', json_schema_extra={"xml_kind": "element", "xml_name": 'latitude'})
    longitude: DoubleVectorBaseType = Field(..., alias='longitude', json_schema_extra={"xml_kind": "element", "xml_name": 'longitude'})
    way_point_type: FlightPathTypeWayPointTypeInline = Field(..., alias='wayPointType', json_schema_extra={"xml_kind": "element", "xml_name": 'wayPointType'})

class FlightPerformanceCaseType(ComplexBaseType):
    """CPACS 3.5.1 flightPerformanceCaseType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    flight_performance_req_uid: StringUIDBaseType = Field(..., alias='flightPerformanceReqUID', json_schema_extra={"xml_kind": "element", "xml_name": 'flightPerformanceReqUID'})
    takeoff: Optional[FlightPerformanceTakeoffType] = Field(default=None, alias='takeoff', json_schema_extra={"xml_kind": "element", "xml_name": 'takeoff'})
    landing: Optional[FlightPerformanceLandingType] = Field(default=None, alias='landing', json_schema_extra={"xml_kind": "element", "xml_name": 'landing'})
    turn: Optional[FlightPerformanceTurnType] = Field(default=None, alias='turn', json_schema_extra={"xml_kind": "element", "xml_name": 'turn'})
    level_flight: Optional[FlightPerformanceLevelType] = Field(default=None, alias='levelFlight', json_schema_extra={"xml_kind": "element", "xml_name": 'levelFlight'})

class FlightPerformanceCasesType(ComplexBaseType):
    """CPACS 3.5.1 flightPerformanceCasesType. """
    flight_performance_case: List[FlightPerformanceCaseType] = Field(default_factory=list, alias='flightPerformanceCase', json_schema_extra={"xml_kind": "element", "xml_name": 'flightPerformanceCase'})

class FlightPerformanceLandingType(ComplexBaseType):
    """CPACS 3.5.1 flightPerformanceLandingType. """
    ldg_distance: DoubleBaseType = Field(..., alias='ldgDistance', json_schema_extra={"xml_kind": "element", "xml_name": 'ldgDistance'})
    grd_phase_dist: DoubleBaseType = Field(..., alias='grdPhaseDist', json_schema_extra={"xml_kind": "element", "xml_name": 'grdPhaseDist'})

class FlightPerformanceLevelType(ComplexBaseType):
    """CPACS 3.5.1 flightPerformanceLevelType. """
    specific_excess_power: DoubleBaseType = Field(..., alias='specificExcessPower', json_schema_extra={"xml_kind": "element", "xml_name": 'specificExcessPower'})

class FlightPerformanceRequirementType(ComplexBaseType):
    """CPACS 3.5.1 flightPerformanceRequirementType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    requirement_classification: Optional[RequirementClassificationType] = Field(default=None, alias='requirementClassification', json_schema_extra={"xml_kind": "element", "xml_name": 'requirementClassification'})
    weight_and_balance_uid: Optional[StringUIDBaseType] = Field(default=None, alias='weightAndBalanceUID', json_schema_extra={"xml_kind": "element", "xml_name": 'weightAndBalanceUID'})
    mission_uid: Optional[StringUIDBaseType] = Field(default=None, alias='missionUID', json_schema_extra={"xml_kind": "element", "xml_name": 'missionUID'})
    point_performance_ui_ds: Optional[UIDSequenceType] = Field(default=None, alias='pointPerformanceUIDs', json_schema_extra={"xml_kind": "element", "xml_name": 'pointPerformanceUIDs'})
    configurations: Optional[PerformanceRequirementConfigurationsType] = Field(default=None, alias='configurations', json_schema_extra={"xml_kind": "element", "xml_name": 'configurations'})
    performance_maps: Optional[PerformanceMapSelectionType] = Field(default=None, alias='performanceMaps', json_schema_extra={"xml_kind": "element", "xml_name": 'performanceMaps'})

class FlightPerformanceRequirementsType(ComplexBaseType):
    """CPACS 3.5.1 flightPerformanceRequirementsType. """
    flight_performance_requirement: List[FlightPerformanceRequirementType] = Field(default_factory=list, alias='flightPerformanceRequirement', json_schema_extra={"xml_kind": "element", "xml_name": 'flightPerformanceRequirement'})

class FlightPerformanceTakeoffType(ComplexBaseType):
    """CPACS 3.5.1 flightPerformanceTakeoffType. """
    v_min_lof: TakeoffPerformanceParametersType = Field(..., alias='vMinLOF', json_schema_extra={"xml_kind": "element", "xml_name": 'vMinLOF'})
    v2_min: TakeoffPerformanceParametersType = Field(..., alias='v2Min', json_schema_extra={"xml_kind": "element", "xml_name": 'v2Min'})

class FlightPerformanceTurnType(ComplexBaseType):
    """CPACS 3.5.1 flightPerformanceTurnType. """
    sustainable_load_factor: DoubleBaseType = Field(..., alias='sustainableLoadFactor', json_schema_extra={"xml_kind": "element", "xml_name": 'sustainableLoadFactor'})
    instantaneous_load_factor: DoubleBaseType = Field(..., alias='instantaneousLoadFactor', json_schema_extra={"xml_kind": "element", "xml_name": 'instantaneousLoadFactor'})

class FlightPointType(ComplexBaseType):
    """CPACS 3.5.1 flightPointType. """
    index: StringVectorBaseType = Field(..., alias='index', json_schema_extra={"xml_kind": "element", "xml_name": 'index'})
    segment_uid: StringVectorBaseType = Field(..., alias='segmentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'segmentUID'})
    flight_time: Optional[StringVectorBaseType] = Field(default=None, alias='flightTime', json_schema_extra={"xml_kind": "element", "xml_name": 'flightTime'})
    flight_distance: Optional[StringVectorBaseType] = Field(default=None, alias='flightDistance', json_schema_extra={"xml_kind": "element", "xml_name": 'flightDistance'})
    ground_distance: Optional[StringVectorBaseType] = Field(default=None, alias='groundDistance', json_schema_extra={"xml_kind": "element", "xml_name": 'groundDistance'})
    static_pressure: Optional[StringVectorBaseType] = Field(default=None, alias='staticPressure', json_schema_extra={"xml_kind": "element", "xml_name": 'staticPressure'})
    t_as: Optional[StringVectorBaseType] = Field(default=None, alias='tAS', json_schema_extra={"xml_kind": "element", "xml_name": 'tAS'})
    c_as: Optional[StringVectorBaseType] = Field(default=None, alias='cAS', json_schema_extra={"xml_kind": "element", "xml_name": 'cAS'})
    angle_of_attack: Optional[StringVectorBaseType] = Field(default=None, alias='angleOfAttack', json_schema_extra={"xml_kind": "element", "xml_name": 'angleOfAttack'})
    angle_of_sideslip: Optional[StringVectorBaseType] = Field(default=None, alias='angleOfSideslip', json_schema_extra={"xml_kind": "element", "xml_name": 'angleOfSideslip'})
    angle_of_roll: Optional[StringVectorBaseType] = Field(default=None, alias='angleOfRoll', json_schema_extra={"xml_kind": "element", "xml_name": 'angleOfRoll'})
    mass: Optional[StringVectorBaseType] = Field(default=None, alias='mass', json_schema_extra={"xml_kind": "element", "xml_name": 'mass'})
    fuel_flows: Optional[FuelFlowsType] = Field(default=None, alias='fuelFlows', json_schema_extra={"xml_kind": "element", "xml_name": 'fuelFlows'})
    c_o_flow: Optional[StringVectorBaseType] = Field(default=None, alias='cOFlow', json_schema_extra={"xml_kind": "element", "xml_name": 'cOFlow'})
    c_o2_flow: Optional[StringVectorBaseType] = Field(default=None, alias='cO2Flow', json_schema_extra={"xml_kind": "element", "xml_name": 'cO2Flow'})
    n_ox_flow: Optional[StringVectorBaseType] = Field(default=None, alias='nOXFlow', json_schema_extra={"xml_kind": "element", "xml_name": 'nOXFlow'})
    soot_flow: Optional[StringVectorBaseType] = Field(default=None, alias='sootFlow', json_schema_extra={"xml_kind": "element", "xml_name": 'sootFlow'})
    h_c_flow: Optional[StringVectorBaseType] = Field(default=None, alias='hCFlow', json_schema_extra={"xml_kind": "element", "xml_name": 'hCFlow'})
    s_o2_flow: Optional[StringVectorBaseType] = Field(default=None, alias='sO2Flow', json_schema_extra={"xml_kind": "element", "xml_name": 'sO2Flow'})
    gear_deflections: Optional[GearDeflectionVectorsType] = Field(default=None, alias='gearDeflections', json_schema_extra={"xml_kind": "element", "xml_name": 'gearDeflections'})
    control_surface_deflections: Optional[ControlSurfaceDeflectionVectorsType] = Field(default=None, alias='controlSurfaceDeflections', json_schema_extra={"xml_kind": "element", "xml_name": 'controlSurfaceDeflections'})
    thrust: Optional[StringVectorBaseType] = Field(default=None, alias='thrust', json_schema_extra={"xml_kind": "element", "xml_name": 'thrust'})
    n1: Optional[StringVectorBaseType] = Field(default=None, alias='n1', json_schema_extra={"xml_kind": "element", "xml_name": 'n1'})
    ref_location: Optional[PointListXYZVectorType] = Field(default=None, alias='refLocation', json_schema_extra={"xml_kind": "element", "xml_name": 'refLocation'})
    current_location: Optional[PointListXYZVectorType] = Field(default=None, alias='currentLocation', json_schema_extra={"xml_kind": "element", "xml_name": 'currentLocation'})
    latitude: Optional[StringVectorBaseType] = Field(default=None, alias='latitude', json_schema_extra={"xml_kind": "element", "xml_name": 'latitude'})
    longitude: Optional[StringVectorBaseType] = Field(default=None, alias='longitude', json_schema_extra={"xml_kind": "element", "xml_name": 'longitude'})
    altitude: Optional[StringVectorBaseType] = Field(default=None, alias='altitude', json_schema_extra={"xml_kind": "element", "xml_name": 'altitude'})

class FlightPointsType(ComplexBaseType):
    """CPACS 3.5.1 flightPointsType. """
    flight_point: List[GlobalFlightPointType] = Field(default_factory=list, alias='flightPoint', json_schema_extra={"xml_kind": "element", "xml_name": 'flightPoint'})

class FlightSystemsType(ComplexBaseType):
    """CPACS 3.5.1 flightSystemsType. """
    hinge_moment_map: Optional[HingeMomentsMapType] = Field(default=None, alias='hingeMomentMap', json_schema_extra={"xml_kind": "element", "xml_name": 'hingeMomentMap'})

class FlightType(ComplexBaseType):
    """CPACS 3.5.1 flightType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    mission_uid: StringUIDBaseType = Field(..., alias='missionUID', json_schema_extra={"xml_kind": "element", "xml_name": 'missionUID'})
    model_uid: StringUIDBaseType = Field(..., alias='modelUID', json_schema_extra={"xml_kind": "element", "xml_name": 'modelUID'})
    departure_date: DateBaseType = Field(..., alias='departureDate', json_schema_extra={"xml_kind": "element", "xml_name": 'departureDate'})
    departure_time: TimeBaseType = Field(..., alias='departureTime', json_schema_extra={"xml_kind": "element", "xml_name": 'departureTime'})
    arrival_date: DateBaseType = Field(..., alias='arrivalDate', json_schema_extra={"xml_kind": "element", "xml_name": 'arrivalDate'})
    arrival_time: TimeBaseType = Field(..., alias='arrivalTime', json_schema_extra={"xml_kind": "element", "xml_name": 'arrivalTime'})
    operating_airline: StringUIDBaseType = Field(..., alias='operatingAirline', json_schema_extra={"xml_kind": "element", "xml_name": 'operatingAirline'})
    analysis: Optional[FlightAnalysisType] = Field(default=None, alias='analysis', json_schema_extra={"xml_kind": "element", "xml_name": 'analysis'})

class FlightsType(ComplexBaseType):
    """CPACS 3.5.1 flightsType. """
    flight: List[FlightType] = Field(default_factory=list, alias='flight', json_schema_extra={"xml_kind": "element", "xml_name": 'flight'})

class FloorPanelType(ComplexBaseType):
    """CPACS 3.5.1 floorPanelType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    start_x: DoubleBaseType = Field(..., alias='startX', json_schema_extra={"xml_kind": "element", "xml_name": 'startX'})
    end_x: DoubleBaseType = Field(..., alias='endX', json_schema_extra={"xml_kind": "element", "xml_name": 'endX'})
    long_floor_beam1_uid: StringUIDBaseType = Field(..., alias='longFloorBeam1UID', json_schema_extra={"xml_kind": "element", "xml_name": 'longFloorBeam1UID'})
    long_floor_beam2_uid: StringUIDBaseType = Field(..., alias='longFloorBeam2UID', json_schema_extra={"xml_kind": "element", "xml_name": 'longFloorBeam2UID'})
    sheet_element_uid: StringUIDBaseType = Field(..., alias='sheetElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'sheetElementUID'})
    alignment: Optional[AlignmentFloorPanelType] = Field(default=None, alias='alignment', json_schema_extra={"xml_kind": "element", "xml_name": 'alignment'})

class FloorPanelsType(ComplexBaseType):
    """CPACS 3.5.1 floorPanelsType. """
    floor_panel: List[FloorPanelType] = Field(default_factory=list, alias='floorPanel', json_schema_extra={"xml_kind": "element", "xml_name": 'floorPanel'})

class FlyingQualitiesCaseType(ComplexBaseType):
    """CPACS 3.5.1 flyingQualitiesCaseType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    class_: IntegerBaseType = Field(..., alias='class', json_schema_extra={"xml_kind": "element", "xml_name": 'class'})
    category: StringBaseType = Field(..., alias='category', json_schema_extra={"xml_kind": "element", "xml_name": 'category'})
    longitudinal: Optional[FqLongitudinalType] = Field(default=None, alias='longitudinal', json_schema_extra={"xml_kind": "element", "xml_name": 'longitudinal'})
    lateral: Optional[FqLateralType] = Field(default=None, alias='lateral', json_schema_extra={"xml_kind": "element", "xml_name": 'lateral'})
    char_parameters: Optional[FqCharParametersType] = Field(default=None, alias='charParameters', json_schema_extra={"xml_kind": "element", "xml_name": 'charParameters'})
    ratings: Optional[FqRatingsType] = Field(default=None, alias='ratings', json_schema_extra={"xml_kind": "element", "xml_name": 'ratings'})

class FlyingQualitiesCasesType(ComplexBaseType):
    """CPACS 3.5.1 flyingQualitiesCasesType. """
    flying_qualities_case: List[FlyingQualitiesCaseType] = Field(default_factory=list, alias='flyingQualitiesCase', json_schema_extra={"xml_kind": "element", "xml_name": 'flyingQualitiesCase'})

class FqCharParametersType(ComplexBaseType):
    """CPACS 3.5.1 fqCharParametersType. """
    static_margin: StringBaseType = Field(..., alias='staticMargin', json_schema_extra={"xml_kind": "element", "xml_name": 'staticMargin'})
    phugoid: FqPhugoidType = Field(..., alias='phugoid', json_schema_extra={"xml_kind": "element", "xml_name": 'phugoid'})
    short_period: FqShortPeriodType = Field(..., alias='shortPeriod', json_schema_extra={"xml_kind": "element", "xml_name": 'shortPeriod'})
    rolosc: FqRoloscType = Field(..., alias='rolosc', json_schema_extra={"xml_kind": "element", "xml_name": 'rolosc'})
    roll_spiral: StringBaseType = Field(..., alias='rollSpiral', json_schema_extra={"xml_kind": "element", "xml_name": 'rollSpiral'})
    eiglat: FqEiglatType = Field(..., alias='eiglat', json_schema_extra={"xml_kind": "element", "xml_name": 'eiglat'})
    treff: FqTreffType = Field(..., alias='treff', json_schema_extra={"xml_kind": "element", "xml_name": 'treff'})
    roll_perf: FqRollPerfType = Field(..., alias='rollPerf', json_schema_extra={"xml_kind": "element", "xml_name": 'rollPerf'})

class FqEiglatType(ComplexBaseType):
    """CPACS 3.5.1 fqEiglatType. """
    dutch_roll_frequency: Optional[DoubleBaseType] = Field(default=None, alias='dutchRollFrequency', json_schema_extra={"xml_kind": "element", "xml_name": 'dutchRollFrequency'})
    dutch_roll_damping: Optional[DoubleBaseType] = Field(default=None, alias='dutchRollDamping', json_schema_extra={"xml_kind": "element", "xml_name": 'dutchRollDamping'})
    roll_time_constant: Optional[DoubleBaseType] = Field(default=None, alias='rollTimeConstant', json_schema_extra={"xml_kind": "element", "xml_name": 'rollTimeConstant'})
    spiral_doubling_time: Optional[DoubleBaseType] = Field(default=None, alias='spiralDoublingTime', json_schema_extra={"xml_kind": "element", "xml_name": 'spiralDoublingTime'})
    ratio_phi_beta: Optional[DoubleBaseType] = Field(default=None, alias='ratioPhiBeta', json_schema_extra={"xml_kind": "element", "xml_name": 'ratioPhiBeta'})
    roll_frequency: Optional[DoubleBaseType] = Field(default=None, alias='rollFrequency', json_schema_extra={"xml_kind": "element", "xml_name": 'rollFrequency'})
    roll_spiral_damping: Optional[DoubleBaseType] = Field(default=None, alias='rollSpiralDamping', json_schema_extra={"xml_kind": "element", "xml_name": 'rollSpiralDamping'})
    roll_spiral_product: Optional[DoubleBaseType] = Field(default=None, alias='rollSpiralProduct', json_schema_extra={"xml_kind": "element", "xml_name": 'rollSpiralProduct'})
    durchroll: Optional[DoubleBaseType] = Field(default=None, alias='durchroll', json_schema_extra={"xml_kind": "element", "xml_name": 'durchroll'})
    roll: Optional[DoubleBaseType] = Field(default=None, alias='roll', json_schema_extra={"xml_kind": "element", "xml_name": 'roll'})

class FqLateralType(ComplexBaseType):
    """CPACS 3.5.1 fqLateralType. """
    num_phi_das: StringVectorBaseType = Field(..., alias='numPhiDas', json_schema_extra={"xml_kind": "element", "xml_name": 'numPhiDas'})
    num_r_das: StringVectorBaseType = Field(..., alias='numRDas', json_schema_extra={"xml_kind": "element", "xml_name": 'numRDas'})
    num_beta_das: StringVectorBaseType = Field(..., alias='numBetaDas', json_schema_extra={"xml_kind": "element", "xml_name": 'numBetaDas'})
    num_phi_das_red: StringVectorBaseType = Field(..., alias='numPhiDasRed', json_schema_extra={"xml_kind": "element", "xml_name": 'numPhiDasRed'})
    num_beta_das_red: StringVectorBaseType = Field(..., alias='numBetaDasRed', json_schema_extra={"xml_kind": "element", "xml_name": 'numBetaDasRed'})
    num_r_drp: StringVectorBaseType = Field(..., alias='numRDrp', json_schema_extra={"xml_kind": "element", "xml_name": 'numRDrp'})
    num_beta_drp: StringVectorBaseType = Field(..., alias='numBetaDrp', json_schema_extra={"xml_kind": "element", "xml_name": 'numBetaDrp'})
    num_p_fas: StringVectorBaseType = Field(..., alias='numPFas', json_schema_extra={"xml_kind": "element", "xml_name": 'numPFas'})
    num_r_fas: StringVectorBaseType = Field(..., alias='numRFas', json_schema_extra={"xml_kind": "element", "xml_name": 'numRFas'})
    num_phi_fas: StringVectorBaseType = Field(..., alias='numPhiFas', json_schema_extra={"xml_kind": "element", "xml_name": 'numPhiFas'})
    num_beta_fas: StringVectorBaseType = Field(..., alias='numBetaFas', json_schema_extra={"xml_kind": "element", "xml_name": 'numBetaFas'})
    num_p_frp: StringVectorBaseType = Field(..., alias='numPFrp', json_schema_extra={"xml_kind": "element", "xml_name": 'numPFrp'})
    num_r_frp: StringVectorBaseType = Field(..., alias='numRFrp', json_schema_extra={"xml_kind": "element", "xml_name": 'numRFrp'})
    num_phi_frp: StringVectorBaseType = Field(..., alias='numPhiFrp', json_schema_extra={"xml_kind": "element", "xml_name": 'numPhiFrp'})
    num_beta_frp: StringVectorBaseType = Field(..., alias='numBetaFrp', json_schema_extra={"xml_kind": "element", "xml_name": 'numBetaFrp'})
    den_lat: StringVectorBaseType = Field(..., alias='denLat', json_schema_extra={"xml_kind": "element", "xml_name": 'denLat'})
    den_lat_red: StringVectorBaseType = Field(..., alias='denLatRed', json_schema_extra={"xml_kind": "element", "xml_name": 'denLatRed'})

class FqLongitudinalType(ComplexBaseType):
    """CPACS 3.5.1 fqLongitudinalType. """
    num_q_fes: StringVectorBaseType = Field(..., alias='numQFes', json_schema_extra={"xml_kind": "element", "xml_name": 'numQFes'})
    num_the: StringVectorBaseType = Field(..., alias='numThe', json_schema_extra={"xml_kind": "element", "xml_name": 'numThe'})
    num_the_fes: StringVectorBaseType = Field(..., alias='numTheFes', json_schema_extra={"xml_kind": "element", "xml_name": 'numTheFes'})
    num_al_fes: StringVectorBaseType = Field(..., alias='numAlFes', json_schema_extra={"xml_kind": "element", "xml_name": 'numAlFes'})
    num_nz_fes: StringVectorBaseType = Field(..., alias='numNzFes', json_schema_extra={"xml_kind": "element", "xml_name": 'numNzFes'})
    den_lon: StringVectorBaseType = Field(..., alias='denLon', json_schema_extra={"xml_kind": "element", "xml_name": 'denLon'})

class FqPhugoidType(ComplexBaseType):
    """CPACS 3.5.1 fqPhugoidType. """
    ph_damping: DoubleBaseType = Field(..., alias='phDamping', json_schema_extra={"xml_kind": "element", "xml_name": 'phDamping'})
    ph_doubling_time: DoubleBaseType = Field(..., alias='phDoublingTime', json_schema_extra={"xml_kind": "element", "xml_name": 'phDoublingTime'})

class FqRatingsType(ComplexBaseType):
    """CPACS 3.5.1 fqRatingsType. """
    phugoid: StringBaseType = Field(..., alias='phugoid', json_schema_extra={"xml_kind": "element", "xml_name": 'phugoid'})
    c_star: StringBaseType = Field(..., alias='cStar', json_schema_extra={"xml_kind": "element", "xml_name": 'cStar'})
    short_period: FqShortPeriodType = Field(..., alias='shortPeriod', json_schema_extra={"xml_kind": "element", "xml_name": 'shortPeriod'})
    rolosc: FqRoloscType = Field(..., alias='rolosc', json_schema_extra={"xml_kind": "element", "xml_name": 'rolosc'})
    eiglat: FqEiglatType = Field(..., alias='eiglat', json_schema_extra={"xml_kind": "element", "xml_name": 'eiglat'})
    treff: StringBaseType = Field(..., alias='treff', json_schema_extra={"xml_kind": "element", "xml_name": 'treff'})
    roll_perf: StringBaseType = Field(..., alias='rollPerf', json_schema_extra={"xml_kind": "element", "xml_name": 'rollPerf'})

class FqRollPerfType(ComplexBaseType):
    """CPACS 3.5.1 fqRollPerfType. """
    t_phi: Optional[DoubleBaseType] = Field(default=None, alias='tPhi', json_schema_extra={"xml_kind": "element", "xml_name": 'tPhi'})
    phi_crit: Optional[DoubleBaseType] = Field(default=None, alias='phiCrit', json_schema_extra={"xml_kind": "element", "xml_name": 'phiCrit'})

class FqRoloscType(ComplexBaseType):
    """CPACS 3.5.1 fqRoloscType. """
    ratio_posc_pav: Optional[DoubleBaseType] = Field(default=None, alias='ratioPoscPav', json_schema_extra={"xml_kind": "element", "xml_name": 'ratioPoscPav'})
    phase_psi_beta: Optional[DoubleBaseType] = Field(default=None, alias='phasePsiBeta', json_schema_extra={"xml_kind": "element", "xml_name": 'phasePsiBeta'})
    pase_p_beta: Optional[DoubleBaseType] = Field(default=None, alias='pasePBeta', json_schema_extra={"xml_kind": "element", "xml_name": 'pasePBeta'})
    ratio_p2_p1: Optional[DoubleBaseType] = Field(default=None, alias='ratioP2P1', json_schema_extra={"xml_kind": "element", "xml_name": 'ratioP2P1'})
    roll_rate_osc: Optional[DoubleBaseType] = Field(default=None, alias='rollRateOsc', json_schema_extra={"xml_kind": "element", "xml_name": 'rollRateOsc'})

class FqShortPeriodType(ComplexBaseType):
    """CPACS 3.5.1 fqShortPeriodType. """
    n_alpha: Optional[DoubleBaseType] = Field(default=None, alias='nAlpha', json_schema_extra={"xml_kind": "element", "xml_name": 'nAlpha'})
    sp_frequency: Optional[DoubleBaseType] = Field(default=None, alias='spFrequency', json_schema_extra={"xml_kind": "element", "xml_name": 'spFrequency'})
    sp_damping: Optional[DoubleBaseType] = Field(default=None, alias='spDamping', json_schema_extra={"xml_kind": "element", "xml_name": 'spDamping'})
    sp_tau_red: Optional[DoubleBaseType] = Field(default=None, alias='spTauRed', json_schema_extra={"xml_kind": "element", "xml_name": 'spTauRed'})
    cap: Optional[DoubleBaseType] = Field(default=None, alias='cap', json_schema_extra={"xml_kind": "element", "xml_name": 'cap'})

class FqTreffType(ComplexBaseType):
    """CPACS 3.5.1 fqTreffType. """
    treff: Optional[DoubleBaseType] = Field(default=None, alias='treff', json_schema_extra={"xml_kind": "element", "xml_name": 'treff'})
    ttan: Optional[DoubleBaseType] = Field(default=None, alias='ttan', json_schema_extra={"xml_kind": "element", "xml_name": 'ttan'})

class FrameType(ComplexBaseType):
    """CPACS 3.5.1 frameType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    frame_position: List[StringerFramePositionType] = Field(default_factory=list, alias='framePosition', json_schema_extra={"xml_kind": "element", "xml_name": 'framePosition'})

class FramesAssemblyType(ComplexBaseType):
    """CPACS 3.5.1 framesAssemblyType. """
    frame: List[FrameType] = Field(default_factory=list, alias='frame', json_schema_extra={"xml_kind": "element", "xml_name": 'frame'})

class FreePathType(ComplexBaseType):
    """CPACS 3.5.1 freePathType. """
    positive: DoubleBaseType = Field(..., alias='positive', json_schema_extra={"xml_kind": "element", "xml_name": 'positive'})
    negative: DoubleBaseType = Field(..., alias='negative', json_schema_extra={"xml_kind": "element", "xml_name": 'negative'})

class FuelFlowType(ComplexBaseType):
    """CPACS 3.5.1 fuelFlowType. """
    stored_fuel_uid: Optional[StringUIDBaseType] = Field(default=None, alias='storedFuelUID', json_schema_extra={"xml_kind": "element", "xml_name": 'storedFuelUID'})
    storage_component_uid: Optional[StringUIDBaseType] = Field(default=None, alias='storageComponentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'storageComponentUID'})
    mass_flow: List[DoubleVectorBaseType] = Field(default_factory=list, alias='massFlow', json_schema_extra={"xml_kind": "element", "xml_name": 'massFlow'})

class FuelFlowsType(ComplexBaseType):
    """CPACS 3.5.1 fuelFlowsType. """
    fuel_flow: List[FuelFlowType] = Field(default_factory=list, alias='fuelFlow', json_schema_extra={"xml_kind": "element", "xml_name": 'fuelFlow'})

class FuelMassFractionType(ComplexBaseType):
    """CPACS 3.5.1 fuelMassFractionType. """
    from_segment_uid: StringUIDBaseType = Field(..., alias='fromSegmentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'fromSegmentUID'})
    to_segment_uid: StringUIDBaseType = Field(..., alias='toSegmentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'toSegmentUID'})
    fraction: DoubleBaseType = Field(..., alias='fraction', json_schema_extra={"xml_kind": "element", "xml_name": 'fraction'})

class FuelStorageConditionsType(ComplexBaseType):
    """CPACS 3.5.1 fuelStorageConditionsType. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    temperature: DoubleBaseType = Field(..., alias='temperature', json_schema_extra={"xml_kind": "element", "xml_name": 'temperature'})
    density: DoubleBaseType = Field(..., alias='density', json_schema_extra={"xml_kind": "element", "xml_name": 'density'})
    pressure: Optional[DoubleBaseType] = Field(default=None, alias='pressure', json_schema_extra={"xml_kind": "element", "xml_name": 'pressure'})

class FuelTankType(ComplexBaseType):
    """CPACS 3.5.1 fuelTankType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    symmetry: Optional[SymmetryXyXzYzType] = Field(default=None, alias='symmetry', json_schema_extra={"xml_kind": "attribute", "xml_name": 'symmetry'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    parent_uid: Optional[StringUIDBaseType] = Field(default=None, alias='parentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'parentUID'})
    transformation: TransformationType = Field(..., alias='transformation', json_schema_extra={"xml_kind": "element", "xml_name": 'transformation'})
    vessels: VesselsType = Field(..., alias='vessels', json_schema_extra={"xml_kind": "element", "xml_name": 'vessels'})

class FuelTankVolumeType(ComplexBaseType):
    """CPACS 3.5.1 fuelTankVolumeType. """
    optimal_volume: DoubleBaseType = Field(..., alias='optimalVolume', json_schema_extra={"xml_kind": "element", "xml_name": 'optimalVolume'})
    usable_volume: Optional[DoubleBaseType] = Field(default=None, alias='usableVolume', json_schema_extra={"xml_kind": "element", "xml_name": 'usableVolume'})
    real_volume: Optional[DoubleBaseType] = Field(default=None, alias='realVolume', json_schema_extra={"xml_kind": "element", "xml_name": 'realVolume'})
    useable_volume_factor: Optional[DoubleBaseType] = Field(default=None, alias='useableVolumeFactor', json_schema_extra={"xml_kind": "element", "xml_name": 'useableVolumeFactor'})
    real_volume_factor: Optional[DoubleBaseType] = Field(default=None, alias='realVolumeFactor', json_schema_extra={"xml_kind": "element", "xml_name": 'realVolumeFactor'})

class FuelTanksType(ComplexBaseType):
    """CPACS 3.5.1 fuelTanksType. """
    fuel_tank: List[FuelTankType] = Field(default_factory=list, alias='fuelTank', json_schema_extra={"xml_kind": "element", "xml_name": 'fuelTank'})

class FuelType(ComplexBaseType):
    """CPACS 3.5.1 fuelType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    type: FuelTypeTypeInline = Field(..., alias='type', json_schema_extra={"xml_kind": "element", "xml_name": 'type'})
    lower_heating_value: Optional[DoubleBaseType] = Field(default=None, alias='lowerHeatingValue', json_schema_extra={"xml_kind": "element", "xml_name": 'lowerHeatingValue'})
    density: Optional[DoubleBaseType] = Field(default=None, alias='density', json_schema_extra={"xml_kind": "element", "xml_name": 'density'})
    co2_emission_index: Optional[DoubleBaseType] = Field(default=None, alias='co2EmissionIndex', json_schema_extra={"xml_kind": "element", "xml_name": 'co2EmissionIndex'})
    h2o_emission_index: Optional[DoubleBaseType] = Field(default=None, alias='h2oEmissionIndex', json_schema_extra={"xml_kind": "element", "xml_name": 'h2oEmissionIndex'})
    n2_emission_index: Optional[DoubleBaseType] = Field(default=None, alias='n2EmissionIndex', json_schema_extra={"xml_kind": "element", "xml_name": 'n2EmissionIndex'})
    energy_specific_cost: Optional[DoubleBaseType] = Field(default=None, alias='energySpecificCost', json_schema_extra={"xml_kind": "element", "xml_name": 'energySpecificCost'})
    freezing_point: Optional[DoubleBaseType] = Field(default=None, alias='freezingPoint', json_schema_extra={"xml_kind": "element", "xml_name": 'freezingPoint'})

class FuelsType(ComplexBaseType):
    """CPACS 3.5.1 fuelsType. """
    fuel: List[FuelType] = Field(default_factory=list, alias='fuel', json_schema_extra={"xml_kind": "element", "xml_name": 'fuel'})

class FuselageAeroPerformanceType(ComplexBaseType):
    """CPACS 3.5.1 fuselageAeroPerformanceType. """
    fuselage_uid: StringUIDBaseType = Field(..., alias='fuselageUID', json_schema_extra={"xml_kind": "element", "xml_name": 'fuselageUID'})
    reference: Optional[ReferenceType] = Field(default=None, alias='reference', json_schema_extra={"xml_kind": "element", "xml_name": 'reference'})
    aero_performance_maps: AeroPerformanceMapsRCType = Field(..., alias='aeroPerformanceMaps', json_schema_extra={"xml_kind": "element", "xml_name": 'aeroPerformanceMaps'})

class FuselageCutOutType(ComplexBaseType):
    """CPACS 3.5.1 fuselageCutOutType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: Optional[StringBaseType] = Field(default=None, alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    position_x: DoubleBaseType = Field(..., alias='positionX', json_schema_extra={"xml_kind": "element", "xml_name": 'positionX'})
    reference_y: DoubleBaseType = Field(..., alias='referenceY', json_schema_extra={"xml_kind": "element", "xml_name": 'referenceY'})
    reference_z: DoubleBaseType = Field(..., alias='referenceZ', json_schema_extra={"xml_kind": "element", "xml_name": 'referenceZ'})
    reference_angle: DoubleBaseType = Field(..., alias='referenceAngle', json_schema_extra={"xml_kind": "element", "xml_name": 'referenceAngle'})
    orientation_vector: PointXYZType = Field(..., alias='orientationVector', json_schema_extra={"xml_kind": "element", "xml_name": 'orientationVector'})
    alignment_vector: Optional[PointXYZType] = Field(default=None, alias='alignmentVector', json_schema_extra={"xml_kind": "element", "xml_name": 'alignmentVector'})
    delta_y: DoubleBaseType = Field(..., alias='deltaY', json_schema_extra={"xml_kind": "element", "xml_name": 'deltaY'})
    delta_z: DoubleBaseType = Field(..., alias='deltaZ', json_schema_extra={"xml_kind": "element", "xml_name": 'deltaZ'})
    delta_y1: Optional[DoubleBaseType] = Field(default=None, alias='deltaY1', json_schema_extra={"xml_kind": "element", "xml_name": 'deltaY1'})
    delta_z1: Optional[DoubleBaseType] = Field(default=None, alias='deltaZ1', json_schema_extra={"xml_kind": "element", "xml_name": 'deltaZ1'})
    fillet_radius: DoubleBaseType = Field(..., alias='filletRadius', json_schema_extra={"xml_kind": "element", "xml_name": 'filletRadius'})
    cutout_type: FuselageCutOutTypeCutoutTypeInline = Field(..., alias='cutoutType', json_schema_extra={"xml_kind": "element", "xml_name": 'cutoutType'})

class FuselageCutOutsType(ComplexBaseType):
    """CPACS 3.5.1 fuselageCutOutsType. """
    element: List[FuselageCutOutType] = Field(default_factory=list, alias='element', json_schema_extra={"xml_kind": "element", "xml_name": 'element'})

class FuselageElementType(ComplexBaseType):
    """CPACS 3.5.1 fuselageElementType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    profile_uid: StringUIDBaseType = Field(..., alias='profileUID', json_schema_extra={"xml_kind": "element", "xml_name": 'profileUID'})
    transformation: TransformationType = Field(..., alias='transformation', json_schema_extra={"xml_kind": "element", "xml_name": 'transformation'})

class FuselageElementsType(ComplexBaseType):
    """CPACS 3.5.1 fuselageElementsType. """
    element: List[FuselageElementType] = Field(default_factory=list, alias='element', json_schema_extra={"xml_kind": "element", "xml_name": 'element'})

class FuselageFuelTankType(ComplexBaseType):
    """CPACS 3.5.1 fuselageFuelTankType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: Optional[StringBaseType] = Field(default=None, alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    compartment_uid: StringUIDBaseType = Field(..., alias='compartmentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'compartmentUID'})
    volume: Optional[FuelTankVolumeType] = Field(default=None, alias='volume', json_schema_extra={"xml_kind": "element", "xml_name": 'volume'})

class FuselageFuelTanksType(ComplexBaseType):
    """CPACS 3.5.1 fuselageFuelTanksType. """
    fuselage_fuel_tank: List[FuselageFuelTankType] = Field(default_factory=list, alias='fuselageFuelTank', json_schema_extra={"xml_kind": "element", "xml_name": 'fuselageFuelTank'})

class FuselageProfilesType(ComplexBaseType):
    """CPACS 3.5.1 fuselageProfilesType. """
    fuselage_profile: List[ProfileGeometryType] = Field(default_factory=list, alias='fuselageProfile', json_schema_extra={"xml_kind": "element", "xml_name": 'fuselageProfile'})

class FuselageSectionType(ComplexBaseType):
    """CPACS 3.5.1 fuselageSectionType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    transformation: TransformationType = Field(..., alias='transformation', json_schema_extra={"xml_kind": "element", "xml_name": 'transformation'})
    elements: FuselageElementsType = Field(..., alias='elements', json_schema_extra={"xml_kind": "element", "xml_name": 'elements'})

class FuselageSectionsType(ComplexBaseType):
    """CPACS 3.5.1 fuselageSectionsType. """
    section: List[FuselageSectionType] = Field(default_factory=list, alias='section', json_schema_extra={"xml_kind": "element", "xml_name": 'section'})

class FuselageSegmentType(ComplexBaseType):
    """CPACS 3.5.1 fuselageSegmentType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    from_element_uid: StringUIDBaseType = Field(..., alias='fromElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'fromElementUID'})
    to_element_uid: StringUIDBaseType = Field(..., alias='toElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'toElementUID'})
    guide_curves: Optional[GuideCurvesType] = Field(default=None, alias='guideCurves', json_schema_extra={"xml_kind": "element", "xml_name": 'guideCurves'})

class FuselageSegmentsType(ComplexBaseType):
    """CPACS 3.5.1 fuselageSegmentsType. """
    segment: List[FuselageSegmentType] = Field(default_factory=list, alias='segment', json_schema_extra={"xml_kind": "element", "xml_name": 'segment'})

class FuselageStructuralMountsType(ComplexBaseType):
    """CPACS 3.5.1 fuselageStructuralMountsType. """
    fuselage_structural_mount: List[StructuralMountType] = Field(default_factory=list, alias='fuselageStructuralMount', json_schema_extra={"xml_kind": "element", "xml_name": 'fuselageStructuralMount'})

class FuselageStructureType(ComplexBaseType):
    """CPACS 3.5.1 fuselageStructureType. """
    skin: Optional[SkinType] = Field(default=None, alias='skin', json_schema_extra={"xml_kind": "element", "xml_name": 'skin'})
    stringers: Optional[StringersAssemblyType] = Field(default=None, alias='stringers', json_schema_extra={"xml_kind": "element", "xml_name": 'stringers'})
    frames: Optional[FramesAssemblyType] = Field(default=None, alias='frames', json_schema_extra={"xml_kind": "element", "xml_name": 'frames'})
    pax_cross_beams: Optional[PaxCrossBeamsAssemblyType] = Field(default=None, alias='paxCrossBeams', json_schema_extra={"xml_kind": "element", "xml_name": 'paxCrossBeams'})
    pax_cross_beam_struts: Optional[PaxCrossBeamStrutsAssemblyType] = Field(default=None, alias='paxCrossBeamStruts', json_schema_extra={"xml_kind": "element", "xml_name": 'paxCrossBeamStruts'})
    cargo_cross_beams: Optional[CargoCrossBeamsAssemblyType] = Field(default=None, alias='cargoCrossBeams', json_schema_extra={"xml_kind": "element", "xml_name": 'cargoCrossBeams'})
    cargo_cross_beam_struts: Optional[CargoCrossBeamStrutsAssemblyType] = Field(default=None, alias='cargoCrossBeamStruts', json_schema_extra={"xml_kind": "element", "xml_name": 'cargoCrossBeamStruts'})
    long_floor_beams: Optional[LongFloorBeamsAssemblyType] = Field(default=None, alias='longFloorBeams', json_schema_extra={"xml_kind": "element", "xml_name": 'longFloorBeams'})
    general_structural_members: Optional[GeneralStructuralMembersAssemblyType] = Field(default=None, alias='generalStructuralMembers', json_schema_extra={"xml_kind": "element", "xml_name": 'generalStructuralMembers'})
    floor_panels: Optional[FloorPanelsType] = Field(default=None, alias='floorPanels', json_schema_extra={"xml_kind": "element", "xml_name": 'floorPanels'})
    pressure_bulkheads: Optional[PressureBulkheadAssemblyType] = Field(default=None, alias='pressureBulkheads', json_schema_extra={"xml_kind": "element", "xml_name": 'pressureBulkheads'})
    windows: Optional[WindowsAssemblyType] = Field(default=None, alias='windows', json_schema_extra={"xml_kind": "element", "xml_name": 'windows'})
    walls: Optional[WallsType] = Field(default=None, alias='walls', json_schema_extra={"xml_kind": "element", "xml_name": 'walls'})
    pax_doors: Optional[PaxDoorsAssemblyType] = Field(default=None, alias='paxDoors', json_schema_extra={"xml_kind": "element", "xml_name": 'paxDoors'})
    cargo_doors: Optional[CargoDoorsAssemblyType] = Field(default=None, alias='cargoDoors', json_schema_extra={"xml_kind": "element", "xml_name": 'cargoDoors'})
    intercostals: Optional[IntercostalsAssemblyType] = Field(default=None, alias='intercostals', json_schema_extra={"xml_kind": "element", "xml_name": 'intercostals'})
    center_fuselage_areas: Optional[CenterFuselageAreasAssemblyType] = Field(default=None, alias='centerFuselageAreas', json_schema_extra={"xml_kind": "element", "xml_name": 'centerFuselageAreas'})
    tailplane_attachment_area: Optional[TailplaneAttachmentAreaType] = Field(default=None, alias='tailplaneAttachmentArea', json_schema_extra={"xml_kind": "element", "xml_name": 'tailplaneAttachmentArea'})
    interface_definitions: Optional[InterfaceDefinitionsType] = Field(default=None, alias='interfaceDefinitions', json_schema_extra={"xml_kind": "element", "xml_name": 'interfaceDefinitions'})
    uid_group_definitions: Optional[UIDGroupDefinitionsType] = Field(default=None, alias='UIDGroupDefinitions', json_schema_extra={"xml_kind": "element", "xml_name": 'UIDGroupDefinitions'})
    fuselage_structural_mounts: Optional[FuselageStructuralMountsType] = Field(default=None, alias='fuselageStructuralMounts', json_schema_extra={"xml_kind": "element", "xml_name": 'fuselageStructuralMounts'})

class FuselageType(ComplexBaseType):
    """CPACS 3.5.1 fuselageType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    symmetry: Optional[SymmetryXyXzYzType] = Field(default=None, alias='symmetry', json_schema_extra={"xml_kind": "attribute", "xml_name": 'symmetry'})
    loft_continuity: Optional[LoftContinuityType] = Field(default=None, alias='loftContinuity', json_schema_extra={"xml_kind": "attribute", "xml_name": 'loftContinuity'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    parent_uid: Optional[StringUIDBaseType] = Field(default=None, alias='parentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'parentUID'})
    transformation: TransformationType = Field(..., alias='transformation', json_schema_extra={"xml_kind": "element", "xml_name": 'transformation'})
    sections: FuselageSectionsType = Field(..., alias='sections', json_schema_extra={"xml_kind": "element", "xml_name": 'sections'})
    positionings: Optional[PositioningsType] = Field(default=None, alias='positionings', json_schema_extra={"xml_kind": "element", "xml_name": 'positionings'})
    segments: FuselageSegmentsType = Field(..., alias='segments', json_schema_extra={"xml_kind": "element", "xml_name": 'segments'})
    structure: Optional[FuselageStructureType] = Field(default=None, alias='structure', json_schema_extra={"xml_kind": "element", "xml_name": 'structure'})
    compartments: Optional[CompartmentsType] = Field(default=None, alias='compartments', json_schema_extra={"xml_kind": "element", "xml_name": 'compartments'})
    decks: Optional[DecksType] = Field(default=None, alias='decks', json_schema_extra={"xml_kind": "element", "xml_name": 'decks'})
    fuel_tanks: Optional[FuselageFuelTanksType] = Field(default=None, alias='fuelTanks', json_schema_extra={"xml_kind": "element", "xml_name": 'fuelTanks'})
    cut_outs: Optional[FuselageCutOutsType] = Field(default=None, alias='cutOuts', json_schema_extra={"xml_kind": "element", "xml_name": 'cutOuts'})

class FuselagesAeroPerformanceType(ComplexBaseType):
    """CPACS 3.5.1 fuselagesAeroPerformanceType. """
    fuselage_aero_performance: List[FuselageAeroPerformanceType] = Field(default_factory=list, alias='fuselageAeroPerformance', json_schema_extra={"xml_kind": "element", "xml_name": 'fuselageAeroPerformance'})

class FuselagesType(ComplexBaseType):
    """CPACS 3.5.1 fuselagesType. """
    fuselage: List[FuselageType] = Field(default_factory=list, alias='fuselage', json_schema_extra={"xml_kind": "element", "xml_name": 'fuselage'})

class VehicleElementBaseType(ComplexBaseType):
    """CPACS 3.5.1 vehicleElementBaseType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    geometry: ElementGeometryType = Field(..., alias='geometry', json_schema_extra={"xml_kind": "element", "xml_name": 'geometry'})
    mass: Optional[ElementMassType] = Field(default=None, alias='mass', json_schema_extra={"xml_kind": "element", "xml_name": 'mass'})

class GalleyElementType(VehicleElementBaseType):
    """CPACS 3.5.1 galleyElementType. """
    number_of_trolleys: Optional[PosExcl0IntBaseType] = Field(default=None, alias='numberOfTrolleys', json_schema_extra={"xml_kind": "element", "xml_name": 'numberOfTrolleys'})

class GalleyElementsType(ComplexBaseType):
    """CPACS 3.5.1 galleyElementsType. """
    galley_element: List[GalleyElementType] = Field(default_factory=list, alias='galleyElement', json_schema_extra={"xml_kind": "element", "xml_name": 'galleyElement'})

class GalleysType(ComplexBaseType):
    """CPACS 3.5.1 galleysType. """
    galley: List[DeckComponentBaseType] = Field(default_factory=list, alias='galley', json_schema_extra={"xml_kind": "element", "xml_name": 'galley'})

class GearDeflectionVectorType(ComplexBaseType):
    """CPACS 3.5.1 gearDeflectionVectorType. """
    gear_uid: StringUIDBaseType = Field(..., alias='gearUID', json_schema_extra={"xml_kind": "element", "xml_name": 'gearUID'})
    control_parameters: StringVectorBaseType = Field(..., alias='controlParameters', json_schema_extra={"xml_kind": "element", "xml_name": 'controlParameters'})

class GearDeflectionVectorsType(ComplexBaseType):
    """CPACS 3.5.1 gearDeflectionVectorsType. """
    gear: List[GearDeflectionVectorType] = Field(default_factory=list, alias='gear', json_schema_extra={"xml_kind": "element", "xml_name": 'gear'})

class GeneralStructuralMemberPositionType(ComplexBaseType):
    """CPACS 3.5.1 generalStructuralMemberPositionType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    structural_element_uid: Optional[StringUIDBaseType] = Field(default=None, alias='structuralElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralElementUID'})
    position_x: Optional[DoubleBaseType] = Field(default=None, alias='positionX', json_schema_extra={"xml_kind": "element", "xml_name": 'positionX'})
    position_x_uid_start: Optional[StringUIDBaseType] = Field(default=None, alias='positionXUidStart', json_schema_extra={"xml_kind": "element", "xml_name": 'positionXUidStart'})
    position_x_uid_end: Optional[StringUIDBaseType] = Field(default=None, alias='positionXUidEnd', json_schema_extra={"xml_kind": "element", "xml_name": 'positionXUidEnd'})
    position_x_uid_min: Optional[StringUIDBaseType] = Field(default=None, alias='positionXUidMin', json_schema_extra={"xml_kind": "element", "xml_name": 'positionXUidMin'})
    position_x_uid_mid: Optional[StringUIDBaseType] = Field(default=None, alias='positionXUidMid', json_schema_extra={"xml_kind": "element", "xml_name": 'positionXUidMid'})
    position_x_uid_max: Optional[StringUIDBaseType] = Field(default=None, alias='positionXUidMax', json_schema_extra={"xml_kind": "element", "xml_name": 'positionXUidMax'})
    position_x_angle: Optional[DoubleBaseType] = Field(default=None, alias='positionXAngle', json_schema_extra={"xml_kind": "element", "xml_name": 'positionXAngle'})
    position_x_fact: Optional[DoubleBaseType] = Field(default=None, alias='positionXFact', json_schema_extra={"xml_kind": "element", "xml_name": 'positionXFact'})
    position_xoffset: Optional[DoubleBaseType] = Field(default=None, alias='positionXoffset', json_schema_extra={"xml_kind": "element", "xml_name": 'positionXoffset'})
    alignment: Optional[AlignmentStringFrameType] = Field(default=None, alias='alignment', json_schema_extra={"xml_kind": "element", "xml_name": 'alignment'})
    continuity: Optional[GeneralStructuralMemberPositionTypeContinuityInline] = Field(default=None, alias='continuity', json_schema_extra={"xml_kind": "element", "xml_name": 'continuity'})
    interpolation: Optional[GeneralStructuralMemberPositionTypeInterpolationInline] = Field(default=None, alias='interpolation', json_schema_extra={"xml_kind": "element", "xml_name": 'interpolation'})

class GeneralStructuralMemberType(ComplexBaseType):
    """CPACS 3.5.1 generalStructuralMemberType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    standard_member_position: Optional[GeneralStructuralMemberPositionType] = Field(default=None, alias='standardMemberPosition', json_schema_extra={"xml_kind": "element", "xml_name": 'standardMemberPosition'})
    structural_member_position: List[GeneralStructuralMemberPositionType] = Field(default_factory=list, alias='structuralMemberPosition', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralMemberPosition'})

class GeneralStructuralMembersAssemblyType(ComplexBaseType):
    """CPACS 3.5.1 generalStructuralMembersAssemblyType. """
    general_structural_member: List[GeneralStructuralMemberType] = Field(default_factory=list, alias='generalStructuralMember', json_schema_extra={"xml_kind": "element", "xml_name": 'generalStructuralMember'})

class GenericCostType(ComplexBaseType):
    """CPACS 3.5.1 genericCostType. """
    name: Optional[StringBaseType] = Field(default=None, alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    cost: DoubleBaseType = Field(..., alias='cost', json_schema_extra={"xml_kind": "element", "xml_name": 'cost'})

class GenericFloorElementsType(ComplexBaseType):
    """CPACS 3.5.1 genericFloorElementsType. """
    generic_floor_element: List[VehicleElementBaseType] = Field(default_factory=list, alias='genericFloorElement', json_schema_extra={"xml_kind": "element", "xml_name": 'genericFloorElement'})

class GenericFloorModulesType(ComplexBaseType):
    """CPACS 3.5.1 genericFloorModulesType. """
    generic_floor_module: List[DeckComponentBaseType] = Field(default_factory=list, alias='genericFloorModule', json_schema_extra={"xml_kind": "element", "xml_name": 'genericFloorModule'})

class GenericGeometricComponentType(ComplexBaseType):
    """CPACS 3.5.1 genericGeometricComponentType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    symmetry: Optional[SymmetryXyXzYzType] = Field(default=None, alias='symmetry', json_schema_extra={"xml_kind": "attribute", "xml_name": 'symmetry'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    parent_uid: Optional[StringUIDBaseType] = Field(default=None, alias='parentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'parentUID'})
    transformation: TransformationType = Field(..., alias='transformation', json_schema_extra={"xml_kind": "element", "xml_name": 'transformation'})
    link_to_file: LinkToFileType = Field(..., alias='linkToFile', json_schema_extra={"xml_kind": "element", "xml_name": 'linkToFile'})

class GenericGeometryComponentsType(ComplexBaseType):
    """CPACS 3.5.1 genericGeometryComponentsType. """
    generic_geometry_component: List[GenericGeometricComponentType] = Field(default_factory=list, alias='genericGeometryComponent', json_schema_extra={"xml_kind": "element", "xml_name": 'genericGeometryComponent'})

class GenericMassType(ComplexBaseType):
    """CPACS 3.5.1 genericMassType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: Optional[StringBaseType] = Field(default=None, alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    parent_uid: Optional[StringUIDBaseType] = Field(default=None, alias='parentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'parentUID'})
    component_uid: Optional[StringUIDBaseType] = Field(default=None, alias='componentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'componentUID'})
    mass: DoubleBaseType = Field(..., alias='mass', json_schema_extra={"xml_kind": "element", "xml_name": 'mass'})
    location: Optional[PointAbsRelType] = Field(default=None, alias='location', json_schema_extra={"xml_kind": "element", "xml_name": 'location'})
    orientation: Optional[PointType] = Field(default=None, alias='orientation', json_schema_extra={"xml_kind": "element", "xml_name": 'orientation'})
    mass_inertia: Optional[MassInertiaType] = Field(default=None, alias='massInertia', json_schema_extra={"xml_kind": "element", "xml_name": 'massInertia'})

class GenericSystemType(ComplexBaseType):
    """CPACS 3.5.1 genericSystemType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    components: Optional[ComponentsType] = Field(default=None, alias='components', json_schema_extra={"xml_kind": "element", "xml_name": 'components'})

class GenericSystemsType(ComplexBaseType):
    """CPACS 3.5.1 genericSystemsType. """
    generic_system: List[GenericSystemType] = Field(default_factory=list, alias='genericSystem', json_schema_extra={"xml_kind": "element", "xml_name": 'genericSystem'})

class GeographicPointConstraintType(ComplexBaseType):
    """CPACS 3.5.1 geographicPointConstraintType. """
    longitude: Optional[GeographicPointConstraintTypeLongitudeInline] = Field(default=None, alias='longitude', json_schema_extra={"xml_kind": "element", "xml_name": 'longitude'})
    latitude: Optional[GeographicPointConstraintTypeLatitudeInline] = Field(default=None, alias='latitude', json_schema_extra={"xml_kind": "element", "xml_name": 'latitude'})
    altitude: Optional[GeographicPointConstraintTypeAltitudeInline] = Field(default=None, alias='altitude', json_schema_extra={"xml_kind": "element", "xml_name": 'altitude'})

class GeographicPointType(ComplexBaseType):
    """CPACS 3.5.1 geographicPointType. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    longitude: Optional[DoubleBaseType] = Field(default=None, alias='longitude', json_schema_extra={"xml_kind": "element", "xml_name": 'longitude'})
    latitude: Optional[DoubleBaseType] = Field(default=None, alias='latitude', json_schema_extra={"xml_kind": "element", "xml_name": 'latitude'})
    altitude: Optional[DoubleBaseType] = Field(default=None, alias='altitude', json_schema_extra={"xml_kind": "element", "xml_name": 'altitude'})

class GlobalAeroPerformanceType(ComplexBaseType):
    """CPACS 3.5.1 globalAeroPerformanceType. """
    reference: Optional[ReferenceType] = Field(default=None, alias='reference', json_schema_extra={"xml_kind": "element", "xml_name": 'reference'})
    aero_performance_maps: AeroPerformanceMapsRCType = Field(..., alias='aeroPerformanceMaps', json_schema_extra={"xml_kind": "element", "xml_name": 'aeroPerformanceMaps'})

class GlobalBeamPropertiesType(ComplexBaseType):
    """CPACS 3.5.1 globalBeamPropertiesType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    material_uid: StringUIDBaseType = Field(..., alias='materialUID', json_schema_extra={"xml_kind": "element", "xml_name": 'materialUID'})
    source: StringBaseType = Field(..., alias='source', json_schema_extra={"xml_kind": "element", "xml_name": 'source'})
    consistency: BooleanBaseType = Field(..., alias='consistency', json_schema_extra={"xml_kind": "element", "xml_name": 'consistency'})
    beam_cross_section: BeamCrossSectionType = Field(..., alias='beamCrossSection', json_schema_extra={"xml_kind": "element", "xml_name": 'beamCrossSection'})
    beam_cog: PointXYType = Field(..., alias='beamCOG', json_schema_extra={"xml_kind": "element", "xml_name": 'beamCOG'})
    beam_shear_center: Optional[PointXYType] = Field(default=None, alias='beamShearCenter', json_schema_extra={"xml_kind": "element", "xml_name": 'beamShearCenter'})
    beam_stiffness: Optional[BeamStiffnessType] = Field(default=None, alias='beamStiffness', json_schema_extra={"xml_kind": "element", "xml_name": 'beamStiffness'})
    beam_specific_mass: Optional[DoubleBaseType] = Field(default=None, alias='beamSpecificMass', json_schema_extra={"xml_kind": "element", "xml_name": 'beamSpecificMass'})

class GlobalFlightPointType(ComplexBaseType):
    """CPACS 3.5.1 globalFlightPointType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    altitude: DoubleBaseType = Field(..., alias='altitude', json_schema_extra={"xml_kind": "element", "xml_name": 'altitude'})
    mach_number: Optional[DoubleBaseType] = Field(default=None, alias='machNumber', json_schema_extra={"xml_kind": "element", "xml_name": 'machNumber'})
    calibrated_air_speed: Optional[DoubleBaseType] = Field(default=None, alias='calibratedAirSpeed', json_schema_extra={"xml_kind": "element", "xml_name": 'calibratedAirSpeed'})
    true_air_speed: Optional[DoubleBaseType] = Field(default=None, alias='trueAirSpeed', json_schema_extra={"xml_kind": "element", "xml_name": 'trueAirSpeed'})
    environment: EnvironmentType = Field(..., alias='environment', json_schema_extra={"xml_kind": "element", "xml_name": 'environment'})

class GlobalPerformanceCasesType(ComplexBaseType):
    """CPACS 3.5.1 globalPerformanceCasesType. """
    mission_definitions: Optional[MissionDefinitionsType] = Field(default=None, alias='missionDefinitions', json_schema_extra={"xml_kind": "element", "xml_name": 'missionDefinitions'})
    point_performance_definitions: Optional[PointPerformanceDefinitionsType] = Field(default=None, alias='pointPerformanceDefinitions', json_schema_extra={"xml_kind": "element", "xml_name": 'pointPerformanceDefinitions'})

class GroundLoadCasesType(ComplexBaseType):
    """CPACS 3.5.1 groundLoadCasesType. """
    ground_load_case: List[LoadCaseType] = Field(default_factory=list, alias='groundLoadCase', json_schema_extra={"xml_kind": "element", "xml_name": 'groundLoadCase'})

class GuideCurveProfileGeometryType(ComplexBaseType):
    """CPACS 3.5.1 guideCurveProfileGeometryType. """
    symmetry: Optional[SymmetryXyXzYzType] = Field(default=None, alias='symmetry', json_schema_extra={"xml_kind": "attribute", "xml_name": 'symmetry'})
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    point_list: PointListRelXYZVectorType = Field(..., alias='pointList', json_schema_extra={"xml_kind": "element", "xml_name": 'pointList'})

class GuideCurveProfilesType(ComplexBaseType):
    """CPACS 3.5.1 guideCurveProfilesType. """
    guide_curve_profile: List[GuideCurveProfileGeometryType] = Field(default_factory=list, alias='guideCurveProfile', json_schema_extra={"xml_kind": "element", "xml_name": 'guideCurveProfile'})

class GuideCurveType(ComplexBaseType):
    """CPACS 3.5.1 guideCurveType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    guide_curve_profile_uid: StringBaseType = Field(..., alias='guideCurveProfileUID', json_schema_extra={"xml_kind": "element", "xml_name": 'guideCurveProfileUID'})
    from_guide_curve_uid: Optional[StringUIDBaseType] = Field(default=None, alias='fromGuideCurveUID', json_schema_extra={"xml_kind": "element", "xml_name": 'fromGuideCurveUID'})
    continuity: Optional[GuideCurveTypeContinuityInline] = Field(default=None, alias='continuity', json_schema_extra={"xml_kind": "element", "xml_name": 'continuity'})
    from_relative_circumference: Optional[DoubleBaseType] = Field(default=None, alias='fromRelativeCircumference', json_schema_extra={"xml_kind": "element", "xml_name": 'fromRelativeCircumference'})
    from_parameter: Optional[DoubleBaseType] = Field(default=None, alias='fromParameter', json_schema_extra={"xml_kind": "element", "xml_name": 'fromParameter'})
    tangent: Optional[PointXYZType] = Field(default=None, alias='tangent', json_schema_extra={"xml_kind": "element", "xml_name": 'tangent'})
    to_relative_circumference: Optional[DoubleBaseType] = Field(default=None, alias='toRelativeCircumference', json_schema_extra={"xml_kind": "element", "xml_name": 'toRelativeCircumference'})
    to_parameter: Optional[DoubleBaseType] = Field(default=None, alias='toParameter', json_schema_extra={"xml_kind": "element", "xml_name": 'toParameter'})
    r_x_direction: Optional[PointXYZType] = Field(default=None, alias='rXDirection', json_schema_extra={"xml_kind": "element", "xml_name": 'rXDirection'})

class GuideCurvesType(ComplexBaseType):
    """CPACS 3.5.1 guideCurvesType. """
    guide_curve: List[GuideCurveType] = Field(default_factory=list, alias='guideCurve', json_schema_extra={"xml_kind": "element", "xml_name": 'guideCurve'})

class HeaderType(ComplexBaseType):
    """CPACS 3.5.1 headerType. """
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    version: str = Field(..., alias='version', json_schema_extra={"xml_kind": "element", "xml_name": 'version'})
    cpacs_version: Optional[str] = Field(default=None, alias='cpacsVersion', json_schema_extra={"xml_kind": "element", "xml_name": 'cpacsVersion'})
    version_infos: VersionInfosType = Field(..., alias='versionInfos', json_schema_extra={"xml_kind": "element", "xml_name": 'versionInfos'})

class HeatFlowTrajectoryType(ComplexBaseType):
    """CPACS 3.5.1 heatFlowTrajectoryType. """
    heat_flow_value: DoubleVectorBaseType = Field(..., alias='heatFlowValue', json_schema_extra={"xml_kind": "element", "xml_name": 'heatFlowValue'})
    source_temperature: Optional[DoubleVectorBaseType] = Field(default=None, alias='sourceTemperature', json_schema_extra={"xml_kind": "element", "xml_name": 'sourceTemperature'})
    sink_temperature: Optional[DoubleVectorBaseType] = Field(default=None, alias='sinkTemperature', json_schema_extra={"xml_kind": "element", "xml_name": 'sinkTemperature'})

class HeatFlowType(ComplexBaseType):
    """CPACS 3.5.1 heatFlowType. """
    heat_flow_value: DoubleBaseType = Field(..., alias='heatFlowValue', json_schema_extra={"xml_kind": "element", "xml_name": 'heatFlowValue'})
    source_temperature: Optional[DoubleBaseType] = Field(default=None, alias='sourceTemperature', json_schema_extra={"xml_kind": "element", "xml_name": 'sourceTemperature'})
    sink_temperature: Optional[DoubleBaseType] = Field(default=None, alias='sinkTemperature', json_schema_extra={"xml_kind": "element", "xml_name": 'sinkTemperature'})

class HingeMomentsMapType(ComplexBaseType):
    """CPACS 3.5.1 hingeMomentsMapType. """
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    mach_number: StringVectorBaseType = Field(..., alias='machNumber', json_schema_extra={"xml_kind": "element", "xml_name": 'machNumber'})
    reynolds_number: StringVectorBaseType = Field(..., alias='reynoldsNumber', json_schema_extra={"xml_kind": "element", "xml_name": 'reynoldsNumber'})
    angle_of_sideslip: StringVectorBaseType = Field(..., alias='angleOfSideslip', json_schema_extra={"xml_kind": "element", "xml_name": 'angleOfSideslip'})
    angle_of_attack: StringVectorBaseType = Field(..., alias='angleOfAttack', json_schema_extra={"xml_kind": "element", "xml_name": 'angleOfAttack'})
    control_surfaces: ControlSurfaceHingeMomentMapsType = Field(..., alias='controlSurfaces', json_schema_extra={"xml_kind": "element", "xml_name": 'controlSurfaces'})

class HtpFwdInterfaceDefType(ComplexBaseType):
    """CPACS 3.5.1 htpFwdInterfaceDefType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    htp_fwd_reinf_rel_width: DoubleBaseType = Field(..., alias='htpFwdReinfRelWidth', json_schema_extra={"xml_kind": "element", "xml_name": 'htpFwdReinfRelWidth'})
    htp_fwd_plate_width: DoubleBaseType = Field(..., alias='htpFwdPlateWidth', json_schema_extra={"xml_kind": "element", "xml_name": 'htpFwdPlateWidth'})
    htp_fwd_plate_x_elem_uid: StringUIDBaseType = Field(..., alias='htpFwdPlateXElemUID', json_schema_extra={"xml_kind": "element", "xml_name": 'htpFwdPlateXElemUID'})
    htp_fwd_plate_z_elem_uid: StringUIDBaseType = Field(..., alias='htpFwdPlateZElemUID', json_schema_extra={"xml_kind": "element", "xml_name": 'htpFwdPlateZElemUID'})
    htp_fwd_plate_z_reinf_struct_elem_uid: StringUIDBaseType = Field(..., alias='htpFwdPlateZReinfStructElemUID', json_schema_extra={"xml_kind": "element", "xml_name": 'htpFwdPlateZReinfStructElemUID'})
    htp_fwd_attachment_struct_elem_uid: StringUIDBaseType = Field(..., alias='htpFwdAttachmentStructElemUID', json_schema_extra={"xml_kind": "element", "xml_name": 'htpFwdAttachmentStructElemUID'})

class HtpInterfaceDefType(ComplexBaseType):
    """CPACS 3.5.1 htpInterfaceDefType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    htp_frame1_uid: StringUIDBaseType = Field(..., alias='htpFrame1UID', json_schema_extra={"xml_kind": "element", "xml_name": 'htpFrame1UID'})
    htp_frame2_uid: StringUIDBaseType = Field(..., alias='htpFrame2UID', json_schema_extra={"xml_kind": "element", "xml_name": 'htpFrame2UID'})
    htp_alpha_up: DoubleBaseType = Field(..., alias='htpAlphaUp', json_schema_extra={"xml_kind": "element", "xml_name": 'htpAlphaUp'})
    htp_alpha_down: DoubleBaseType = Field(..., alias='htpAlphaDown', json_schema_extra={"xml_kind": "element", "xml_name": 'htpAlphaDown'})
    htp_reinf_angle: DoubleBaseType = Field(..., alias='htpReinfAngle', json_schema_extra={"xml_kind": "element", "xml_name": 'htpReinfAngle'})
    htp_area_tolerance_x: Optional[DoubleBaseType] = Field(default=None, alias='htpAreaToleranceX', json_schema_extra={"xml_kind": "element", "xml_name": 'htpAreaToleranceX'})
    htp_area_tolerance_y: Optional[DoubleBaseType] = Field(default=None, alias='htpAreaToleranceY', json_schema_extra={"xml_kind": "element", "xml_name": 'htpAreaToleranceY'})
    htp_area_tolerance_z: Optional[DoubleBaseType] = Field(default=None, alias='htpAreaToleranceZ', json_schema_extra={"xml_kind": "element", "xml_name": 'htpAreaToleranceZ'})
    htp_structural_element_definitions: HtpStructElemDefType = Field(..., alias='htpStructuralElementDefinitions', json_schema_extra={"xml_kind": "element", "xml_name": 'htpStructuralElementDefinitions'})
    htp_forward_interface_definitions: HtpFwdInterfaceDefType = Field(..., alias='htpForwardInterfaceDefinitions', json_schema_extra={"xml_kind": "element", "xml_name": 'htpForwardInterfaceDefinitions'})

class HtpStructElemDefType(ComplexBaseType):
    """CPACS 3.5.1 htpStructElemDefType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    htp_crossbeams_front_struct_elem_uid: StringUIDBaseType = Field(..., alias='htpCrossbeamsFrontStructElemUID', json_schema_extra={"xml_kind": "element", "xml_name": 'htpCrossbeamsFrontStructElemUID'})
    htp_crossbeams_rear_struct_elem_uid: StringUIDBaseType = Field(..., alias='htpCrossbeamsRearStructElemUID', json_schema_extra={"xml_kind": "element", "xml_name": 'htpCrossbeamsRearStructElemUID'})
    htp_diagonal_beams_struct_elem_uid: StringUIDBaseType = Field(..., alias='htpDiagonalBeamsStructElemUID', json_schema_extra={"xml_kind": "element", "xml_name": 'htpDiagonalBeamsStructElemUID'})
    htp_side_beams_struct_elem_uid: StringUIDBaseType = Field(..., alias='htpSideBeamsStructElemUID', json_schema_extra={"xml_kind": "element", "xml_name": 'htpSideBeamsStructElemUID'})
    htp_cutout_reinf_upper_struct_elem_uid: StringUIDBaseType = Field(..., alias='htpCutoutReinfUpperStructElemUID', json_schema_extra={"xml_kind": "element", "xml_name": 'htpCutoutReinfUpperStructElemUID'})
    htp_cutout_reinf_lower_struct_elem_uid: Optional[StringUIDBaseType] = Field(default=None, alias='htpCutoutReinfLowerStructElemUID', json_schema_extra={"xml_kind": "element", "xml_name": 'htpCutoutReinfLowerStructElemUID'})

class IndirectOperatingCostType(ComplexBaseType):
    """CPACS 3.5.1 indirectOperatingCostType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})

class InterConnectionStrutAttachmentType(ComplexBaseType):
    """CPACS 3.5.1 interConnectionStrutAttachmentType. """
    position: EtaXsiRelHeightPointType = Field(..., alias='position', json_schema_extra={"xml_kind": "element", "xml_name": 'position'})
    material: MaterialDefinitionType = Field(..., alias='material', json_schema_extra={"xml_kind": "element", "xml_name": 'material'})

class InterconnectionStrutType(ComplexBaseType):
    """CPACS 3.5.1 interconnectionStrutType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    to_control_surface_uid: StringUIDBaseType = Field(..., alias='toControlSurfaceUID', json_schema_extra={"xml_kind": "element", "xml_name": 'toControlSurfaceUID'})
    material: MaterialDefinitionType = Field(..., alias='material', json_schema_extra={"xml_kind": "element", "xml_name": 'material'})
    from_attachment: InterConnectionStrutAttachmentType = Field(..., alias='fromAttachment', json_schema_extra={"xml_kind": "element", "xml_name": 'fromAttachment'})
    to_attachment: InterConnectionStrutAttachmentType = Field(..., alias='toAttachment', json_schema_extra={"xml_kind": "element", "xml_name": 'toAttachment'})
    free_path: Optional[FreePathType] = Field(default=None, alias='freePath', json_schema_extra={"xml_kind": "element", "xml_name": 'freePath'})

class InterconnectionStrutsType(ComplexBaseType):
    """CPACS 3.5.1 interconnectionStrutsType. """
    interconnection_strut: List[InterconnectionStrutType] = Field(default_factory=list, alias='interconnectionStrut', json_schema_extra={"xml_kind": "element", "xml_name": 'interconnectionStrut'})

class IntercostalPositionType(ComplexBaseType):
    """CPACS 3.5.1 intercostalPositionType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: Optional[StringBaseType] = Field(default=None, alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    front_frame_uid: StringUIDBaseType = Field(..., alias='frontFrameUID', json_schema_extra={"xml_kind": "element", "xml_name": 'frontFrameUID'})
    rear_frame_uid: StringUIDBaseType = Field(..., alias='rearFrameUID', json_schema_extra={"xml_kind": "element", "xml_name": 'rearFrameUID'})
    door_uid: StringUIDBaseType = Field(..., alias='doorUID', json_schema_extra={"xml_kind": "element", "xml_name": 'doorUID'})
    position_rel_z: DoubleBaseType = Field(..., alias='positionRelZ', json_schema_extra={"xml_kind": "element", "xml_name": 'positionRelZ'})
    structural_element_uid: StringUIDBaseType = Field(..., alias='structuralElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralElementUID'})

class IntercostalsAssemblyType(ComplexBaseType):
    """CPACS 3.5.1 intercostalsAssemblyType. """
    intercostal: List[IntercostalPositionType] = Field(default_factory=list, alias='intercostal', json_schema_extra={"xml_kind": "element", "xml_name": 'intercostal'})

class InterfaceDefinitionsType(ComplexBaseType):
    """CPACS 3.5.1 interfaceDefinitionsType. """
    automatic_interface_generation: Optional[BooleanBaseType] = Field(default=None, alias='automaticInterfaceGeneration', json_schema_extra={"xml_kind": "element", "xml_name": 'automaticInterfaceGeneration'})
    rivet_joint_areas: Optional[RivetJointAreasAssemblyType] = Field(default=None, alias='rivetJointAreas', json_schema_extra={"xml_kind": "element", "xml_name": 'rivetJointAreas'})
    tied_interfaces: Optional[TiedInterfacesType] = Field(default=None, alias='tiedInterfaces', json_schema_extra={"xml_kind": "element", "xml_name": 'tiedInterfaces'})

class IsotensoidDomeType(ComplexBaseType):
    """CPACS 3.5.1 isotensoidDomeType. """
    polar_opening_radius: DoubleBaseType = Field(..., alias='polarOpeningRadius', json_schema_extra={"xml_kind": "element", "xml_name": 'polarOpeningRadius'})

class IsotropicPropertiesType(ComplexBaseType):
    """CPACS 3.5.1 isotropicPropertiesType. """
    e: DoubleBaseType = Field(..., alias='E', json_schema_extra={"xml_kind": "element", "xml_name": 'E'})
    g: Optional[DoubleBaseType] = Field(default=None, alias='G', json_schema_extra={"xml_kind": "element", "xml_name": 'G'})
    nu: Optional[DoubleBaseType] = Field(default=None, alias='nu', json_schema_extra={"xml_kind": "element", "xml_name": 'nu'})
    thermal_expansion_coeff: Optional[DoubleBaseType] = Field(default=None, alias='thermalExpansionCoeff', json_schema_extra={"xml_kind": "element", "xml_name": 'thermalExpansionCoeff'})
    thermal_conductivity: Optional[DoubleBaseType] = Field(default=None, alias='thermalConductivity', json_schema_extra={"xml_kind": "element", "xml_name": 'thermalConductivity'})
    sigt: Optional[DoubleBaseType] = Field(default=None, alias='sigt', json_schema_extra={"xml_kind": "element", "xml_name": 'sigt'})
    sigc: Optional[DoubleBaseType] = Field(default=None, alias='sigc', json_schema_extra={"xml_kind": "element", "xml_name": 'sigc'})
    tau12: Optional[DoubleBaseType] = Field(default=None, alias='tau12', json_schema_extra={"xml_kind": "element", "xml_name": 'tau12'})
    epst: Optional[DoubleBaseType] = Field(default=None, alias='epst', json_schema_extra={"xml_kind": "element", "xml_name": 'epst'})
    epsc: Optional[DoubleBaseType] = Field(default=None, alias='epsc', json_schema_extra={"xml_kind": "element", "xml_name": 'epsc'})
    gamma12: Optional[DoubleBaseType] = Field(default=None, alias='gamma12', json_schema_extra={"xml_kind": "element", "xml_name": 'gamma12'})
    yield_strength_t: Optional[DoubleBaseType] = Field(default=None, alias='yieldStrengthT', json_schema_extra={"xml_kind": "element", "xml_name": 'yieldStrengthT'})
    yield_strength_c: Optional[DoubleBaseType] = Field(default=None, alias='yieldStrengthC', json_schema_extra={"xml_kind": "element", "xml_name": 'yieldStrengthC'})
    plasticity_curves: Optional[PlasticityCurvesType] = Field(default=None, alias='plasticityCurves', json_schema_extra={"xml_kind": "element", "xml_name": 'plasticityCurves'})
    fatigue_factor: Optional[DoubleBaseType] = Field(default=None, alias='fatigueFactor', json_schema_extra={"xml_kind": "element", "xml_name": 'fatigueFactor'})
    fatigue_behaviour: Optional[FatigueBehaviourType] = Field(default=None, alias='fatigueBehaviour', json_schema_extra={"xml_kind": "element", "xml_name": 'fatigueBehaviour'})
    damage_tolerance_behaviour: Optional[DamTolBehaviourType] = Field(default=None, alias='damageToleranceBehaviour', json_schema_extra={"xml_kind": "element", "xml_name": 'damageToleranceBehaviour'})

class LandingGearBaseType(ComplexBaseType):
    """CPACS 3.5.1 landingGearBaseType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    symmetry: Optional[SymmetryXyXzYzType] = Field(default=None, alias='symmetry', json_schema_extra={"xml_kind": "attribute", "xml_name": 'symmetry'})
    name: Optional[StringBaseType] = Field(default=None, alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    parent_uid: Optional[StringUIDBaseType] = Field(default=None, alias='parentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'parentUID'})
    control: Optional[LandingGearControlType] = Field(default=None, alias='control', json_schema_extra={"xml_kind": "element", "xml_name": 'control'})
    component_assembly: Optional[LandingGearComponentAssemblyType] = Field(default=None, alias='componentAssembly', json_schema_extra={"xml_kind": "element", "xml_name": 'componentAssembly'})
    total_length: Optional[DoubleBaseType] = Field(default=None, alias='totalLength', json_schema_extra={"xml_kind": "element", "xml_name": 'totalLength'})
    static_suspension_travel: Optional[DoubleBaseType] = Field(default=None, alias='staticSuspensionTravel', json_schema_extra={"xml_kind": "element", "xml_name": 'staticSuspensionTravel'})
    compressed_suspension_travel: Optional[DoubleBaseType] = Field(default=None, alias='compressedSuspensionTravel', json_schema_extra={"xml_kind": "element", "xml_name": 'compressedSuspensionTravel'})
    transformation: TransformationType = Field(..., alias='transformation', json_schema_extra={"xml_kind": "element", "xml_name": 'transformation'})

class LandingGearBrakingStateType(CPACSBaseModel):
    """CPACS 3.5.1 landingGearBrakingStateType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    control_parameter_braked: DoubleBaseType = Field(..., alias='controlParameterBraked', json_schema_extra={"xml_kind": "element", "xml_name": 'controlParameterBraked'})
    control_parameter_released: DoubleBaseType = Field(..., alias='controlParameterReleased', json_schema_extra={"xml_kind": "element", "xml_name": 'controlParameterReleased'})

class LandingGearComponentAssemblyType(CPACSBaseModel):
    """CPACS 3.5.1 landingGearComponentAssemblyType. """
    main_strut: StrutType = Field(..., alias='mainStrut', json_schema_extra={"xml_kind": "element", "xml_name": 'mainStrut'})
    piston: PistonType = Field(..., alias='piston', json_schema_extra={"xml_kind": "element", "xml_name": 'piston'})
    axle: Optional[AxleType] = Field(default=None, alias='axle', json_schema_extra={"xml_kind": "element", "xml_name": 'axle'})
    bogie: Optional[BogieType] = Field(default=None, alias='bogie', json_schema_extra={"xml_kind": "element", "xml_name": 'bogie'})
    drag_strut: Optional[StrutAssemblyType] = Field(default=None, alias='dragStrut', json_schema_extra={"xml_kind": "element", "xml_name": 'dragStrut'})
    pintle_struts: Optional[PintleStrutsType] = Field(default=None, alias='pintleStruts', json_schema_extra={"xml_kind": "element", "xml_name": 'pintleStruts'})
    side_struts: Optional[SideStrutsType] = Field(default=None, alias='sideStruts', json_schema_extra={"xml_kind": "element", "xml_name": 'sideStruts'})
    main_actuator: Optional[MainActuatorType] = Field(default=None, alias='mainActuator', json_schema_extra={"xml_kind": "element", "xml_name": 'mainActuator'})

class LandingGearControlFunctionsType(CPACSBaseModel):
    """CPACS 3.5.1 landingGearControlFunctionsType. """
    extension_path: Optional[LandingGearExtensionFunctionType] = Field(default=None, alias='extensionPath', json_schema_extra={"xml_kind": "element", "xml_name": 'extensionPath'})
    steering_path: Optional[LandingGearSteeringFunctionType] = Field(default=None, alias='steeringPath', json_schema_extra={"xml_kind": "element", "xml_name": 'steeringPath'})
    braking_state: Optional[LandingGearBrakingStateType] = Field(default=None, alias='brakingState', json_schema_extra={"xml_kind": "element", "xml_name": 'brakingState'})

class LandingGearControlType(ComplexBaseType):
    """CPACS 3.5.1 landingGearControlType. """
    retract_angle: Optional[DoubleBaseType] = Field(default=None, alias='retractAngle', json_schema_extra={"xml_kind": "element", "xml_name": 'retractAngle'})
    control_functions: Optional[LandingGearControlFunctionsType] = Field(default=None, alias='controlFunctions', json_schema_extra={"xml_kind": "element", "xml_name": 'controlFunctions'})
    offset: Optional[DoubleBaseType] = Field(default=None, alias='offset', json_schema_extra={"xml_kind": "element", "xml_name": 'offset'})

class LandingGearExtensionFunctionStepType(CPACSBaseModel):
    """CPACS 3.5.1 landingGearExtensionFunctionStepType. """
    step_type: Literal['retracted', 'intermediate', 'extracted'] = Field(..., alias='stepType', json_schema_extra={"xml_kind": "element", "xml_name": 'stepType'})
    control_parameter: DoubleBaseType = Field(..., alias='controlParameter', json_schema_extra={"xml_kind": "element", "xml_name": 'controlParameter'})
    extension_angle: DoubleBaseType = Field(..., alias='extensionAngle', json_schema_extra={"xml_kind": "element", "xml_name": 'extensionAngle'})

class LandingGearExtensionFunctionType(CPACSBaseModel):
    """CPACS 3.5.1 landingGearExtensionFunctionType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    step: List[LandingGearExtensionFunctionStepType] = Field(default_factory=list, alias='step', json_schema_extra={"xml_kind": "element", "xml_name": 'step'})

class LandingGearInterfaceDefinitionsType(ComplexBaseType):
    """CPACS 3.5.1 landingGearInterfaceDefinitionsType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    landing_gear_interface_main_frames: LandingGearInterfaceMainFramesType = Field(..., alias='landingGearInterfaceMainFrames', json_schema_extra={"xml_kind": "element", "xml_name": 'landingGearInterfaceMainFrames'})
    landing_gear_interface_pressure_floor: LandingGearInterfacePressureFloorType = Field(..., alias='landingGearInterfacePressureFloor', json_schema_extra={"xml_kind": "element", "xml_name": 'landingGearInterfacePressureFloor'})
    landing_gear_interface_sidebox: LandingGearInterfaceSideboxType = Field(..., alias='landingGearInterfaceSidebox', json_schema_extra={"xml_kind": "element", "xml_name": 'landingGearInterfaceSidebox'})
    landing_gear_interface_lateral_panels: LandingGearInterfaceLateralPanelsType = Field(..., alias='landingGearInterfaceLateralPanels', json_schema_extra={"xml_kind": "element", "xml_name": 'landingGearInterfaceLateralPanels'})
    landing_gear_interface_keelbeam: LandingGearInterfaceKeelbeamType = Field(..., alias='landingGearInterfaceKeelbeam', json_schema_extra={"xml_kind": "element", "xml_name": 'landingGearInterfaceKeelbeam'})
    landing_gear_interface_long_floor_beams_connection: LandingGearInterfaceLongFloorBeamsConnectionType = Field(..., alias='landingGearInterfaceLongFloorBeamsConnection', json_schema_extra={"xml_kind": "element", "xml_name": 'landingGearInterfaceLongFloorBeamsConnection'})

class LandingGearInterfaceKeelbeamType(ComplexBaseType):
    """CPACS 3.5.1 landingGearInterfaceKeelbeamType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    sheet_element_uid: StringUIDBaseType = Field(..., alias='sheetElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'sheetElementUID'})
    keel_width_stringer_uid: StringUIDBaseType = Field(..., alias='keelWidthStringerUID', json_schema_extra={"xml_kind": "element", "xml_name": 'keelWidthStringerUID'})
    keel_height_stringer_uid: StringUIDBaseType = Field(..., alias='keelHeightStringerUID', json_schema_extra={"xml_kind": "element", "xml_name": 'keelHeightStringerUID'})
    h_fwd_con_length_frame_uid: Optional[StringUIDBaseType] = Field(default=None, alias='hFwdConLengthFrameUID', json_schema_extra={"xml_kind": "element", "xml_name": 'hFwdConLengthFrameUID'})
    h_fwd_con_height_stringer_uid: Optional[StringUIDBaseType] = Field(default=None, alias='hFwdConHeightStringerUID', json_schema_extra={"xml_kind": "element", "xml_name": 'hFwdConHeightStringerUID'})
    h_rear_con_length_frame_uid: Optional[StringUIDBaseType] = Field(default=None, alias='hRearConLengthFrameUID', json_schema_extra={"xml_kind": "element", "xml_name": 'hRearConLengthFrameUID'})
    h_rear_con_height_stringer_uid: Optional[StringUIDBaseType] = Field(default=None, alias='hRearConHeightStringerUID', json_schema_extra={"xml_kind": "element", "xml_name": 'hRearConHeightStringerUID'})
    v_fwd_con_length_frame_uid: Optional[StringUIDBaseType] = Field(default=None, alias='vFwdConLengthFrameUID', json_schema_extra={"xml_kind": "element", "xml_name": 'vFwdConLengthFrameUID'})
    v_rear_con_length_frame_uid: Optional[StringUIDBaseType] = Field(default=None, alias='vRearConLengthFrameUID', json_schema_extra={"xml_kind": "element", "xml_name": 'vRearConLengthFrameUID'})
    h_fwd_reinfocement_element_uid: Optional[StringUIDBaseType] = Field(default=None, alias='hFwdReinfocementElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'hFwdReinfocementElementUID'})
    h_rear_reinfocement_element_uid: Optional[StringUIDBaseType] = Field(default=None, alias='hRearReinfocementElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'hRearReinfocementElementUID'})
    v_fwd_reinfocement_element_uid: Optional[StringUIDBaseType] = Field(default=None, alias='vFwdReinfocementElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'vFwdReinfocementElementUID'})
    v_rear_reinfocement_element_uid: Optional[StringUIDBaseType] = Field(default=None, alias='vRearReinfocementElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'vRearReinfocementElementUID'})

class LandingGearInterfaceLateralPanelsType(ComplexBaseType):
    """CPACS 3.5.1 landingGearInterfaceLateralPanelsType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    transition_frame_uid: StringUIDBaseType = Field(..., alias='transitionFrameUID', json_schema_extra={"xml_kind": "element", "xml_name": 'transitionFrameUID'})
    fwd_lat_panel_low_y: DoubleBaseType = Field(..., alias='fwdLatPanelLowY', json_schema_extra={"xml_kind": "element", "xml_name": 'fwdLatPanelLowY'})
    fwd_lat_panel_sheet_uid: StringUIDBaseType = Field(..., alias='fwdLatPanelSheetUID', json_schema_extra={"xml_kind": "element", "xml_name": 'fwdLatPanelSheetUID'})
    fwd_lat_panel_reinforcement_uid: StringUIDBaseType = Field(..., alias='fwdLatPanelReinforcementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'fwdLatPanelReinforcementUID'})
    rear_lat_panel_height_stringer_uid: StringUIDBaseType = Field(..., alias='rearLatPanelHeightStringerUID', json_schema_extra={"xml_kind": "element", "xml_name": 'rearLatPanelHeightStringerUID'})
    rear_lat_panel_sheet_uid: StringUIDBaseType = Field(..., alias='rearLatPanelSheetUID', json_schema_extra={"xml_kind": "element", "xml_name": 'rearLatPanelSheetUID'})
    rear_lat_panel_reinforcement_uid: StringUIDBaseType = Field(..., alias='rearLatPanelReinforcementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'rearLatPanelReinforcementUID'})

class LandingGearInterfaceLongFloorBeamsConnectionType(ComplexBaseType):
    """CPACS 3.5.1 landingGearInterfaceLongFloorBeamsConnectionType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    connection_profile_uid: StringUIDBaseType = Field(..., alias='connectionProfileUID', json_schema_extra={"xml_kind": "element", "xml_name": 'connectionProfileUID'})

class LandingGearInterfaceMainFramesType(ComplexBaseType):
    """CPACS 3.5.1 landingGearInterfaceMainFramesType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    main_frame1_uid: StringUIDBaseType = Field(..., alias='mainFrame1UID', json_schema_extra={"xml_kind": "element", "xml_name": 'mainFrame1UID'})
    main_frame1_pressure_bulkhead_uid: Optional[StringUIDBaseType] = Field(default=None, alias='mainFrame1PressureBulkheadUID', json_schema_extra={"xml_kind": "element", "xml_name": 'mainFrame1PressureBulkheadUID'})
    main_frame2_uid: StringUIDBaseType = Field(..., alias='mainFrame2UID', json_schema_extra={"xml_kind": "element", "xml_name": 'mainFrame2UID'})
    main_frame2_pressure_bulkhead_uid: Optional[StringUIDBaseType] = Field(default=None, alias='mainFrame2PressureBulkheadUID', json_schema_extra={"xml_kind": "element", "xml_name": 'mainFrame2PressureBulkheadUID'})

class LandingGearInterfacePressureFloorType(ComplexBaseType):
    """CPACS 3.5.1 landingGearInterfacePressureFloorType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    position_z_stringer_uid: StringUIDBaseType = Field(..., alias='positionZStringerUID', json_schema_extra={"xml_kind": "element", "xml_name": 'positionZStringerUID'})
    membrane_radius: DoubleBaseType = Field(..., alias='membraneRadius', json_schema_extra={"xml_kind": "element", "xml_name": 'membraneRadius'})
    sheet_element_uid: StringUIDBaseType = Field(..., alias='sheetElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'sheetElementUID'})
    reinforcement_element_uid: StringUIDBaseType = Field(..., alias='reinforcementElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'reinforcementElementUID'})

class LandingGearInterfaceSideboxType(ComplexBaseType):
    """CPACS 3.5.1 landingGearInterfaceSideboxType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    sidebox_width_factor: DoubleBaseType = Field(..., alias='sideboxWidthFactor', json_schema_extra={"xml_kind": "element", "xml_name": 'sideboxWidthFactor'})
    sidebox_height_stringer_uid: StringUIDBaseType = Field(..., alias='sideboxHeightStringerUID', json_schema_extra={"xml_kind": "element", "xml_name": 'sideboxHeightStringerUID'})
    sheet_element_uid: StringUIDBaseType = Field(..., alias='sheetElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'sheetElementUID'})

class LandingGearPositionSafetyMarginsType(ComplexBaseType):
    """CPACS 3.5.1 landingGearPositionSafetyMarginsType. """
    take_off: Optional[DoubleBaseType] = Field(default=None, alias='takeOff', json_schema_extra={"xml_kind": "element", "xml_name": 'takeOff'})
    touch_down: Optional[DoubleBaseType] = Field(default=None, alias='touchDown', json_schema_extra={"xml_kind": "element", "xml_name": 'touchDown'})
    turn_over: Optional[DoubleBaseType] = Field(default=None, alias='turnOver', json_schema_extra={"xml_kind": "element", "xml_name": 'turnOver'})
    roll_angle: Optional[DoubleBaseType] = Field(default=None, alias='rollAngle', json_schema_extra={"xml_kind": "element", "xml_name": 'rollAngle'})

class LandingGearSteeringFunctionStepType(CPACSBaseModel):
    """CPACS 3.5.1 landingGearSteeringFunctionStepType. """
    step_type: Literal['centered', 'fullBackboard', 'fullStarboard'] = Field(..., alias='stepType', json_schema_extra={"xml_kind": "element", "xml_name": 'stepType'})
    control_parameter: DoubleBaseType = Field(..., alias='controlParameter', json_schema_extra={"xml_kind": "element", "xml_name": 'controlParameter'})
    steering_angle: DoubleBaseType = Field(..., alias='steeringAngle', json_schema_extra={"xml_kind": "element", "xml_name": 'steeringAngle'})

class LandingGearSteeringFunctionType(CPACSBaseModel):
    """CPACS 3.5.1 landingGearSteeringFunctionType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    step: List[LandingGearSteeringFunctionStepType] = Field(default_factory=list, alias='step', json_schema_extra={"xml_kind": "element", "xml_name": 'step'})

class LandingGearStrutAttachmentType(ComplexBaseType):
    """CPACS 3.5.1 landingGearStrutAttachmentType. """
    spar_segment_uid: Optional[StringUIDBaseType] = Field(default=None, alias='sparSegmentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'sparSegmentUID'})
    rib_definition_uid: Optional[StringUIDBaseType] = Field(default=None, alias='ribDefinitionUID', json_schema_extra={"xml_kind": "element", "xml_name": 'ribDefinitionUID'})
    rib_number: Optional[IntegerBaseType] = Field(default=None, alias='ribNumber', json_schema_extra={"xml_kind": "element", "xml_name": 'ribNumber'})
    support_beam: Optional[SupportBeamType] = Field(default=None, alias='supportBeam', json_schema_extra={"xml_kind": "element", "xml_name": 'supportBeam'})
    stringer_frame_position_ui_ds: Optional[StringerFramePositionUIDsType] = Field(default=None, alias='stringerFramePositionUIDs', json_schema_extra={"xml_kind": "element", "xml_name": 'stringerFramePositionUIDs'})
    structural_mount_ui_ds: Optional[UIDSequenceType] = Field(default=None, alias='structuralMountUIDs', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralMountUIDs'})
    positioning: Optional[WingAttachmentPositioningType] = Field(default=None, alias='positioning', json_schema_extra={"xml_kind": "element", "xml_name": 'positioning'})

class LandingGearSupportBeamPositionType(ComplexBaseType):
    """CPACS 3.5.1 landingGearSupportBeamPositionType. """
    xsi_inside: XsiIsoLineType = Field(..., alias='xsiInside', json_schema_extra={"xml_kind": "element", "xml_name": 'xsiInside'})
    eta_outside: EtaIsoLineType = Field(..., alias='etaOutside', json_schema_extra={"xml_kind": "element", "xml_name": 'etaOutside'})

class LandingGearType(ComplexBaseType):
    """CPACS 3.5.1 landingGearType. """
    nose_gears: Optional[NoseGearsType] = Field(default=None, alias='noseGears', json_schema_extra={"xml_kind": "element", "xml_name": 'noseGears'})
    main_gears: Optional[MainGearsType] = Field(default=None, alias='mainGears', json_schema_extra={"xml_kind": "element", "xml_name": 'mainGears'})
    skid_gears: Optional[SkidGearsType] = Field(default=None, alias='skidGears', json_schema_extra={"xml_kind": "element", "xml_name": 'skidGears'})

class LandingGearsType(ComplexBaseType):
    """CPACS 3.5.1 landingGearsType. """
    landing_gear: List[LandingGearBaseType] = Field(default_factory=list, alias='landingGear', json_schema_extra={"xml_kind": "element", "xml_name": 'landingGear'})

class LateralCapType(CapType):
    """CPACS 3.5.1 lateralCapType. """
    placement: Literal['all', 'start', 'end', 'startEnd'] = Field(..., alias='placement', json_schema_extra={"xml_kind": "element", "xml_name": 'placement'})

class LavatoriesType(ComplexBaseType):
    """CPACS 3.5.1 lavatoriesType. """
    lavatory: List[DeckComponentBaseType] = Field(default_factory=list, alias='lavatory', json_schema_extra={"xml_kind": "element", "xml_name": 'lavatory'})

class LavatoryElementsType(ComplexBaseType):
    """CPACS 3.5.1 lavatoryElementsType. """
    lavatory_element: List[VehicleElementBaseType] = Field(default_factory=list, alias='lavatoryElement', json_schema_extra={"xml_kind": "element", "xml_name": 'lavatoryElement'})

class LeadingEdgeDeviceType(ComplexBaseType):
    """CPACS 3.5.1 leadingEdgeDeviceType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    parent_uid: StringUIDBaseType = Field(..., alias='parentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'parentUID'})
    outer_shape: ControlSurfaceOuterShapeLeadingEdgeType = Field(..., alias='outerShape', json_schema_extra={"xml_kind": "element", "xml_name": 'outerShape'})
    wing_cut_out: Optional[ControlSurfaceWingCutOutType] = Field(default=None, alias='wingCutOut', json_schema_extra={"xml_kind": "element", "xml_name": 'wingCutOut'})
    structure: Optional[WingComponentSegmentStructureType] = Field(default=None, alias='structure', json_schema_extra={"xml_kind": "element", "xml_name": 'structure'})
    path: ControlSurfacePathType = Field(..., alias='path', json_schema_extra={"xml_kind": "element", "xml_name": 'path'})
    tracks: Optional[ControlSurfaceTracksType] = Field(default=None, alias='tracks', json_schema_extra={"xml_kind": "element", "xml_name": 'tracks'})
    actuators: Optional[ControlSurfaceActuatorsType] = Field(default=None, alias='actuators', json_schema_extra={"xml_kind": "element", "xml_name": 'actuators'})

class LeadingEdgeDevicesType(ComplexBaseType):
    """CPACS 3.5.1 leadingEdgeDevicesType. """
    leading_edge_device: List[LeadingEdgeDeviceType] = Field(default_factory=list, alias='leadingEdgeDevice', json_schema_extra={"xml_kind": "element", "xml_name": 'leadingEdgeDevice'})

class LeadingEdgeHollowType(ComplexBaseType):
    """CPACS 3.5.1 leadingEdgeHollowType. """
    rel_height_te: DoubleBaseType = Field(..., alias='relHeightTE', json_schema_extra={"xml_kind": "element", "xml_name": 'relHeightTE'})
    xsi_te: DoubleBaseType = Field(..., alias='xsiTE', json_schema_extra={"xml_kind": "element", "xml_name": 'xsiTE'})

class LeadingEdgeShapeType(ComplexBaseType):
    """CPACS 3.5.1 leadingEdgeShapeType. """
    rel_height_le: DoubleBaseType = Field(..., alias='relHeightLE', json_schema_extra={"xml_kind": "element", "xml_name": 'relHeightLE'})
    xsi_upper_skin: DoubleBaseType = Field(..., alias='xsiUpperSkin', json_schema_extra={"xml_kind": "element", "xml_name": 'xsiUpperSkin'})
    xsi_lower_skin: DoubleBaseType = Field(..., alias='xsiLowerSkin', json_schema_extra={"xml_kind": "element", "xml_name": 'xsiLowerSkin'})

class LinerType(ComplexBaseType):
    """CPACS 3.5.1 linerType. """
    type: LinerTypeTypeInline = Field(..., alias='type', json_schema_extra={"xml_kind": "element", "xml_name": 'type'})
    intake_length: Optional[DoubleBaseType] = Field(default=None, alias='intakeLength', json_schema_extra={"xml_kind": "element", "xml_name": 'intakeLength'})
    bypass_length: Optional[DoubleBaseType] = Field(default=None, alias='bypassLength', json_schema_extra={"xml_kind": "element", "xml_name": 'bypassLength'})

class LoadAnalysisType(ComplexBaseType):
    """CPACS 3.5.1 loadAnalysisType. """
    load_cases: Optional[LoadCasesType] = Field(default=None, alias='loadCases', json_schema_extra={"xml_kind": "element", "xml_name": 'loadCases'})
    load_envelopes: Optional[LoadEnvelopesType] = Field(default=None, alias='loadEnvelopes', json_schema_extra={"xml_kind": "element", "xml_name": 'loadEnvelopes'})

class LoadApplicationPointSetType(ComplexBaseType):
    """CPACS 3.5.1 loadApplicationPointSetType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    component_uid: StringUIDBaseType = Field(..., alias='componentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'componentUID'})
    load_reference_line: Optional[LoadReferenceLineType] = Field(default=None, alias='loadReferenceLine', json_schema_extra={"xml_kind": "element", "xml_name": 'loadReferenceLine'})
    load_application_points: Optional[LoadApplicationPointsType] = Field(default=None, alias='loadApplicationPoints', json_schema_extra={"xml_kind": "element", "xml_name": 'loadApplicationPoints'})
    cut_load_integration_points: Optional[CutLoadPointsType] = Field(default=None, alias='cutLoadIntegrationPoints', json_schema_extra={"xml_kind": "element", "xml_name": 'cutLoadIntegrationPoints'})
    connectivities: Optional[ConnectivitiesType] = Field(default=None, alias='connectivities', json_schema_extra={"xml_kind": "element", "xml_name": 'connectivities'})

class LoadApplicationPointSetsType(ComplexBaseType):
    """CPACS 3.5.1 loadApplicationPointSetsType. """
    load_application_point_set: List[LoadApplicationPointSetType] = Field(default_factory=list, alias='loadApplicationPointSet', json_schema_extra={"xml_kind": "element", "xml_name": 'loadApplicationPointSet'})

class LoadApplicationPointsType(ComplexBaseType):
    """CPACS 3.5.1 loadApplicationPointsType. """
    point_i_ds: PosIntVectorBaseType = Field(..., alias='pointIDs', json_schema_extra={"xml_kind": "element", "xml_name": 'pointIDs'})
    x: DoubleVectorBaseType = Field(..., alias='x', json_schema_extra={"xml_kind": "element", "xml_name": 'x'})
    y: DoubleVectorBaseType = Field(..., alias='y', json_schema_extra={"xml_kind": "element", "xml_name": 'y'})
    z: DoubleVectorBaseType = Field(..., alias='z', json_schema_extra={"xml_kind": "element", "xml_name": 'z'})

class LoadBreakdownType(ComplexBaseType):
    """CPACS 3.5.1 loadBreakdownType. """
    inertial_loads: Optional[SubLoadType] = Field(default=None, alias='inertialLoads', json_schema_extra={"xml_kind": "element", "xml_name": 'inertialLoads'})
    aero_loads: Optional[SubLoadType] = Field(default=None, alias='aeroLoads', json_schema_extra={"xml_kind": "element", "xml_name": 'aeroLoads'})
    propulsion_loads: Optional[SubLoadType] = Field(default=None, alias='propulsionLoads', json_schema_extra={"xml_kind": "element", "xml_name": 'propulsionLoads'})
    landing_gear_loads: Optional[SubLoadType] = Field(default=None, alias='landingGearLoads', json_schema_extra={"xml_kind": "element", "xml_name": 'landingGearLoads'})
    remaining_loads: Optional[SubLoadType] = Field(default=None, alias='remainingLoads', json_schema_extra={"xml_kind": "element", "xml_name": 'remainingLoads'})

class LoadCaseAccelerationsType(ComplexBaseType):
    """CPACS 3.5.1 loadCaseAccelerationsType. """
    load_factors: LoadCaseLoadFactorsType = Field(..., alias='loadFactors', json_schema_extra={"xml_kind": "element", "xml_name": 'loadFactors'})
    rotation: PointXYZType = Field(..., alias='rotation', json_schema_extra={"xml_kind": "element", "xml_name": 'rotation'})

class LoadCaseGustType(ComplexBaseType):
    """CPACS 3.5.1 loadCaseGustType. """
    gust_shape: LoadCaseGustTypeGustShapeInline = Field(..., alias='gustShape', json_schema_extra={"xml_kind": "element", "xml_name": 'gustShape'})
    gust_angle: Optional[DoubleBaseType] = Field(default=None, alias='gustAngle', json_schema_extra={"xml_kind": "element", "xml_name": 'gustAngle'})
    gust_length: Optional[DoubleBaseType] = Field(default=None, alias='gustLength', json_schema_extra={"xml_kind": "element", "xml_name": 'gustLength'})
    gust_velocity: Optional[DoubleBaseType] = Field(default=None, alias='gustVelocity', json_schema_extra={"xml_kind": "element", "xml_name": 'gustVelocity'})

class LoadCaseLoadFactorsType(ComplexBaseType):
    """CPACS 3.5.1 loadCaseLoadFactorsType. """
    n_x: Optional[DoubleBaseType] = Field(default=None, alias='nX', json_schema_extra={"xml_kind": "element", "xml_name": 'nX'})
    n_y: Optional[DoubleBaseType] = Field(default=None, alias='nY', json_schema_extra={"xml_kind": "element", "xml_name": 'nY'})
    n_z: Optional[DoubleBaseType] = Field(default=None, alias='nZ', json_schema_extra={"xml_kind": "element", "xml_name": 'nZ'})

class LoadCaseSpecificationType(ComplexBaseType):
    """CPACS 3.5.1 loadCaseSpecificationType. """
    environment: EnvironmentType = Field(..., alias='environment', json_schema_extra={"xml_kind": "element", "xml_name": 'environment'})
    altitude: DoubleBaseType = Field(..., alias='altitude', json_schema_extra={"xml_kind": "element", "xml_name": 'altitude'})
    mach_number: DoubleBaseType = Field(..., alias='machNumber', json_schema_extra={"xml_kind": "element", "xml_name": 'machNumber'})
    aero_case_uid: Optional[StringUIDBaseType] = Field(default=None, alias='aeroCaseUID', json_schema_extra={"xml_kind": "element", "xml_name": 'aeroCaseUID'})
    controller_description: Optional[StringBaseType] = Field(default=None, alias='controllerDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'controllerDescription'})
    load_case_superposition: Optional[LoadCaseSuperpositionType] = Field(default=None, alias='loadCaseSuperposition', json_schema_extra={"xml_kind": "element", "xml_name": 'loadCaseSuperposition'})
    load_conditions: FlightLoadConditionsType = Field(..., alias='loadConditions', json_schema_extra={"xml_kind": "element", "xml_name": 'loadConditions'})
    configuration: Optional[ConfigurationType] = Field(default=None, alias='configuration', json_schema_extra={"xml_kind": "element", "xml_name": 'configuration'})
    weight_and_balance_uid: StringUIDBaseType = Field(..., alias='weightAndBalanceUID', json_schema_extra={"xml_kind": "element", "xml_name": 'weightAndBalanceUID'})

class LoadCaseSuperpositionType(ComplexBaseType):
    """CPACS 3.5.1 loadCaseSuperpositionType. """
    load_case_uid: List[StringUIDBaseType] = Field(default_factory=list, alias='loadCaseUID', json_schema_extra={"xml_kind": "element", "xml_name": 'loadCaseUID'})

class LoadCaseType(ComplexBaseType):
    """CPACS 3.5.1 loadCaseType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    specification: LoadCaseSpecificationType = Field(..., alias='specification', json_schema_extra={"xml_kind": "element", "xml_name": 'specification'})
    load_data: Optional[FlightLoadDataType] = Field(default=None, alias='loadData', json_schema_extra={"xml_kind": "element", "xml_name": 'loadData'})

class LoadCasesType(ComplexBaseType):
    """CPACS 3.5.1 loadCasesType. """
    crash_load_cases: Optional[CrashLoadCasesType] = Field(default=None, alias='crashLoadCases', json_schema_extra={"xml_kind": "element", "xml_name": 'crashLoadCases'})
    flight_load_cases: Optional[FlightLoadCasesType] = Field(default=None, alias='flightLoadCases', json_schema_extra={"xml_kind": "element", "xml_name": 'flightLoadCases'})
    ground_load_cases: Optional[GroundLoadCasesType] = Field(default=None, alias='groundLoadCases', json_schema_extra={"xml_kind": "element", "xml_name": 'groundLoadCases'})
    aero_cases: Optional[AeroCasesType] = Field(default=None, alias='aeroCases', json_schema_extra={"xml_kind": "element", "xml_name": 'aeroCases'})

class LoadEnvelopeType(ComplexBaseType):
    """CPACS 3.5.1 loadEnvelopeType. """
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    point_set_uid: StringUIDBaseType = Field(..., alias='pointSetUID', json_schema_extra={"xml_kind": "element", "xml_name": 'pointSetUID'})
    load_case_ui_ds: UIDSequenceType = Field(..., alias='loadCaseUIDs', json_schema_extra={"xml_kind": "element", "xml_name": 'loadCaseUIDs'})

class LoadEnvelopesType(ComplexBaseType):
    """CPACS 3.5.1 loadEnvelopesType. """
    load_envelope: List[LoadEnvelopeType] = Field(default_factory=list, alias='loadEnvelope', json_schema_extra={"xml_kind": "element", "xml_name": 'loadEnvelope'})

class LoadReferenceLineType(ComplexBaseType):
    """CPACS 3.5.1 loadReferenceLineType. """
    load_reference_point: List[LoadReferencePointType] = Field(default_factory=list, alias='loadReferencePoint', json_schema_extra={"xml_kind": "element", "xml_name": 'loadReferencePoint'})

class LoadReferencePointType(ComplexBaseType):
    """CPACS 3.5.1 loadReferencePointType. """
    x: Optional[DoubleBaseType] = Field(default=None, alias='x', json_schema_extra={"xml_kind": "element", "xml_name": 'x'})
    y: Optional[DoubleBaseType] = Field(default=None, alias='y', json_schema_extra={"xml_kind": "element", "xml_name": 'y'})
    z: Optional[DoubleBaseType] = Field(default=None, alias='z', json_schema_extra={"xml_kind": "element", "xml_name": 'z'})
    eta: Optional[DoubleBaseType] = Field(default=None, alias='eta', json_schema_extra={"xml_kind": "element", "xml_name": 'eta'})
    xsi: Optional[DoubleBaseType] = Field(default=None, alias='xsi', json_schema_extra={"xml_kind": "element", "xml_name": 'xsi'})
    rel_height: Optional[DoubleBaseType] = Field(default=None, alias='relHeight', json_schema_extra={"xml_kind": "element", "xml_name": 'relHeight'})
    reference_uid: Optional[StringUIDBaseType] = Field(default=None, alias='referenceUID', json_schema_extra={"xml_kind": "element", "xml_name": 'referenceUID'})

class LoadSetType(ComplexBaseType):
    """CPACS 3.5.1 loadSetType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    point_set_uid: StringUIDBaseType = Field(..., alias='pointSetUID', json_schema_extra={"xml_kind": "element", "xml_name": 'pointSetUID'})
    fx: DoubleVectorBaseType = Field(..., alias='fx', json_schema_extra={"xml_kind": "element", "xml_name": 'fx'})
    fy: DoubleVectorBaseType = Field(..., alias='fy', json_schema_extra={"xml_kind": "element", "xml_name": 'fy'})
    fz: DoubleVectorBaseType = Field(..., alias='fz', json_schema_extra={"xml_kind": "element", "xml_name": 'fz'})
    mx: DoubleVectorBaseType = Field(..., alias='mx', json_schema_extra={"xml_kind": "element", "xml_name": 'mx'})
    my: DoubleVectorBaseType = Field(..., alias='my', json_schema_extra={"xml_kind": "element", "xml_name": 'my'})
    mz: DoubleVectorBaseType = Field(..., alias='mz', json_schema_extra={"xml_kind": "element", "xml_name": 'mz'})
    dx: Optional[DoubleVectorBaseType] = Field(default=None, alias='dx', json_schema_extra={"xml_kind": "element", "xml_name": 'dx'})
    dy: Optional[DoubleVectorBaseType] = Field(default=None, alias='dy', json_schema_extra={"xml_kind": "element", "xml_name": 'dy'})
    dz: Optional[DoubleVectorBaseType] = Field(default=None, alias='dz', json_schema_extra={"xml_kind": "element", "xml_name": 'dz'})
    phix: Optional[DoubleVectorBaseType] = Field(default=None, alias='phix', json_schema_extra={"xml_kind": "element", "xml_name": 'phix'})
    phiy: Optional[DoubleVectorBaseType] = Field(default=None, alias='phiy', json_schema_extra={"xml_kind": "element", "xml_name": 'phiy'})
    phiz: Optional[DoubleVectorBaseType] = Field(default=None, alias='phiz', json_schema_extra={"xml_kind": "element", "xml_name": 'phiz'})
    load_breakdown: Optional[LoadBreakdownType] = Field(default=None, alias='loadBreakdown', json_schema_extra={"xml_kind": "element", "xml_name": 'loadBreakdown'})

class LoadSetsType(ComplexBaseType):
    """CPACS 3.5.1 loadSetsType. """
    load_set: List[LoadSetType] = Field(default_factory=list, alias='loadSet', json_schema_extra={"xml_kind": "element", "xml_name": 'loadSet'})

class LogEntryType(ComplexBaseType):
    """CPACS 3.5.1 logEntryType. """
    description: StringBaseType = Field(..., alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    timestamp: DateTimeBaseType = Field(..., alias='timestamp', json_schema_extra={"xml_kind": "element", "xml_name": 'timestamp'})
    creator: StringBaseType = Field(..., alias='creator', json_schema_extra={"xml_kind": "element", "xml_name": 'creator'})

class LongFloorBeamPositionType(ComplexBaseType):
    """CPACS 3.5.1 longFloorBeamPositionType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    structural_element_uid: StringUIDBaseType = Field(..., alias='structuralElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralElementUID'})
    cross_beam_uid: StringUIDBaseType = Field(..., alias='crossBeamUID', json_schema_extra={"xml_kind": "element", "xml_name": 'crossBeamUID'})
    position_y: DoubleBaseType = Field(..., alias='positionY', json_schema_extra={"xml_kind": "element", "xml_name": 'positionY'})
    alignment: Optional[AlignmentStructMemberType] = Field(default=None, alias='alignment', json_schema_extra={"xml_kind": "element", "xml_name": 'alignment'})
    continuity: Optional[LongFloorBeamPositionTypeContinuityInline] = Field(default=None, alias='continuity', json_schema_extra={"xml_kind": "element", "xml_name": 'continuity'})
    interpolation: Optional[LongFloorBeamPositionTypeInterpolationInline] = Field(default=None, alias='interpolation', json_schema_extra={"xml_kind": "element", "xml_name": 'interpolation'})

class LongFloorBeamType(ComplexBaseType):
    """CPACS 3.5.1 longFloorBeamType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    long_floor_beam_position: List[LongFloorBeamPositionType] = Field(default_factory=list, alias='longFloorBeamPosition', json_schema_extra={"xml_kind": "element", "xml_name": 'longFloorBeamPosition'})

class LongFloorBeamsAssemblyType(ComplexBaseType):
    """CPACS 3.5.1 longFloorBeamsAssemblyType. """
    long_floor_beam: List[LongFloorBeamType] = Field(default_factory=list, alias='longFloorBeam', json_schema_extra={"xml_kind": "element", "xml_name": 'longFloorBeam'})

class LuggageCompartmentElementsType(ComplexBaseType):
    """CPACS 3.5.1 luggageCompartmentElementsType. """
    luggage_compartment_element: List[VehicleElementBaseType] = Field(default_factory=list, alias='luggageCompartmentElement', json_schema_extra={"xml_kind": "element", "xml_name": 'luggageCompartmentElement'})

class LuggageCompartmentsType(ComplexBaseType):
    """CPACS 3.5.1 luggageCompartmentsType. """
    luggage_compartment: List[DeckComponentBaseType] = Field(default_factory=list, alias='luggageCompartment', json_schema_extra={"xml_kind": "element", "xml_name": 'luggageCompartment'})

class MAdditionalCenterTanksType(ComplexBaseType):
    """CPACS 3.5.1 mAdditionalCenterTanksType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_additional_center_tank: List[SingleGenericMassType] = Field(default_factory=list, alias='mAdditionalCenterTank', json_schema_extra={"xml_kind": "element", "xml_name": 'mAdditionalCenterTank'})

class MAirConditioningType(ComplexBaseType):
    """CPACS 3.5.1 mAirConditioningType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})

class MAutomaticFlightSystemType(ComplexBaseType):
    """CPACS 3.5.1 mAutomaticFlightSystemType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})

class MAuxillaryPowerUnitType(ComplexBaseType):
    """CPACS 3.5.1 mAuxillaryPowerUnitType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})

class MAxleType(ComplexBaseType):
    """CPACS 3.5.1 mAxleType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_shaft: Optional[SingleGenericMassType] = Field(default=None, alias='mShaft', json_schema_extra={"xml_kind": "element", "xml_name": 'mShaft'})
    m_wheels: Optional[MWheelsType] = Field(default=None, alias='mWheels', json_schema_extra={"xml_kind": "element", "xml_name": 'mWheels'})

class MBellyFairingsType(ComplexBaseType):
    """CPACS 3.5.1 mBellyFairingsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_belly_fairing: List[SingleGenericMassType] = Field(default_factory=list, alias='mBellyFairing', json_schema_extra={"xml_kind": "element", "xml_name": 'mBellyFairing'})

class MBleedAirSystemType(ComplexBaseType):
    """CPACS 3.5.1 mBleedAirSystemType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})

class MBogieType(ComplexBaseType):
    """CPACS 3.5.1 mBogieType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_axle: Optional[MAxleType] = Field(default=None, alias='mAxle', json_schema_extra={"xml_kind": "element", "xml_name": 'mAxle'})
    m_strut: Optional[MWheelsType] = Field(default=None, alias='mStrut', json_schema_extra={"xml_kind": "element", "xml_name": 'mStrut'})

class MBulkCargoType(ComplexBaseType):
    """CPACS 3.5.1 mBulkCargoType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})

class MBulkCargosType(ComplexBaseType):
    """CPACS 3.5.1 mBulkCargosType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_bulk_cargo: List[MBulkCargoType] = Field(default_factory=list, alias='mBulkCargo', json_schema_extra={"xml_kind": "element", "xml_name": 'mBulkCargo'})

class MBulkheadsType(ComplexBaseType):
    """CPACS 3.5.1 mBulkheadsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_bulkhead: List[SingleGenericMassType] = Field(default_factory=list, alias='mBulkhead', json_schema_extra={"xml_kind": "element", "xml_name": 'mBulkhead'})

class MCabinFloorsType(ComplexBaseType):
    """CPACS 3.5.1 mCabinFloorsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_cabin_floor: List[SingleGenericMassType] = Field(default_factory=list, alias='mCabinFloor', json_schema_extra={"xml_kind": "element", "xml_name": 'mCabinFloor'})

class MCabinLightingsType(ComplexBaseType):
    """CPACS 3.5.1 mCabinLightingsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_cabin_lighting: List[SingleGenericMassType] = Field(default_factory=list, alias='mCabinLighting', json_schema_extra={"xml_kind": "element", "xml_name": 'mCabinLighting'})

class MCargoFloorsType(ComplexBaseType):
    """CPACS 3.5.1 mCargoFloorsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_cargo_floor: List[SingleGenericMassType] = Field(default_factory=list, alias='mCargoFloor', json_schema_extra={"xml_kind": "element", "xml_name": 'mCargoFloor'})

class MCargoLiningsType(ComplexBaseType):
    """CPACS 3.5.1 mCargoLiningsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_cargo_lining: List[SingleGenericMassType] = Field(default_factory=list, alias='mCargoLining', json_schema_extra={"xml_kind": "element", "xml_name": 'mCargoLining'})

class MCargoLoadingsType(ComplexBaseType):
    """CPACS 3.5.1 mCargoLoadingsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_cargo_loading: List[SingleGenericMassType] = Field(default_factory=list, alias='mCargoLoading', json_schema_extra={"xml_kind": "element", "xml_name": 'mCargoLoading'})

class MCargoType(ComplexBaseType):
    """CPACS 3.5.1 mCargoType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_empty_ul_ds: Optional[MEmptyULDsType] = Field(default=None, alias='mEmptyULDs', json_schema_extra={"xml_kind": "element", "xml_name": 'mEmptyULDs'})
    m_uld_contents: Optional[MULDContentsType] = Field(default=None, alias='mULDContents', json_schema_extra={"xml_kind": "element", "xml_name": 'mULDContents'})
    m_bulk_cargos: Optional[MBulkCargosType] = Field(default=None, alias='mBulkCargos', json_schema_extra={"xml_kind": "element", "xml_name": 'mBulkCargos'})

class MCarriagesType(ComplexBaseType):
    """CPACS 3.5.1 mCarriagesType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_carriage: List[SingleGenericMassType] = Field(default_factory=list, alias='mCarriage', json_schema_extra={"xml_kind": "element", "xml_name": 'mCarriage'})

class MCarryOnType(ComplexBaseType):
    """CPACS 3.5.1 mCarryOnType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})

class MCarryOnsType(ComplexBaseType):
    """CPACS 3.5.1 mCarryOnsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_carry_on: List[MCarryOnType] = Field(default_factory=list, alias='mCarryOn', json_schema_extra={"xml_kind": "element", "xml_name": 'mCarryOn'})

class MCateringsType(ComplexBaseType):
    """CPACS 3.5.1 mCateringsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_catering: List[SingleGenericMassType] = Field(default_factory=list, alias='mCatering', json_schema_extra={"xml_kind": "element", "xml_name": 'mCatering'})

class MCellsType(ComplexBaseType):
    """CPACS 3.5.1 mCellsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_cell: List[SingleGenericMassType] = Field(default_factory=list, alias='mCell', json_schema_extra={"xml_kind": "element", "xml_name": 'mCell'})

class MCockpitLightingsType(ComplexBaseType):
    """CPACS 3.5.1 mCockpitLightingsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_cockpit_lighting: List[SingleGenericMassType] = Field(default_factory=list, alias='mCockpitLighting', json_schema_extra={"xml_kind": "element", "xml_name": 'mCockpitLighting'})

class MCommunicationType(ComplexBaseType):
    """CPACS 3.5.1 mCommunicationType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})

class MComponentSegmentType(ComplexBaseType):
    """CPACS 3.5.1 mComponentSegmentType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_pylon_attachments: Optional[MPylonAttachmentsType] = Field(default=None, alias='mPylonAttachments', json_schema_extra={"xml_kind": "element", "xml_name": 'mPylonAttachments'})
    m_landing_gear_supports: Optional[MLandingGearSupportsType] = Field(default=None, alias='mLandingGearSupports', json_schema_extra={"xml_kind": "element", "xml_name": 'mLandingGearSupports'})
    m_miscellaneous: Optional[SingleGenericMassType] = Field(default=None, alias='mMiscellaneous', json_schema_extra={"xml_kind": "element", "xml_name": 'mMiscellaneous'})
    m_wing_box: Optional[MWingBoxType] = Field(default=None, alias='mWingBox', json_schema_extra={"xml_kind": "element", "xml_name": 'mWingBox'})
    m_moveables: Optional[MMoveablesType] = Field(default=None, alias='mMoveables', json_schema_extra={"xml_kind": "element", "xml_name": 'mMoveables'})
    m_fixed_leading_edges: Optional[MFixedLeadingEdgesType] = Field(default=None, alias='mFixedLeadingEdges', json_schema_extra={"xml_kind": "element", "xml_name": 'mFixedLeadingEdges'})
    m_fixed_trailing_edges: Optional[MFixedTrailingEdgesType] = Field(default=None, alias='mFixedTrailingEdges', json_schema_extra={"xml_kind": "element", "xml_name": 'mFixedTrailingEdges'})

class MComponentSegmentsType(ComplexBaseType):
    """CPACS 3.5.1 mComponentSegmentsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_component_segment: List[MComponentSegmentType] = Field(default_factory=list, alias='mComponentSegment', json_schema_extra={"xml_kind": "element", "xml_name": 'mComponentSegment'})

class MControlSurfaceSupportType(ComplexBaseType):
    """CPACS 3.5.1 mControlSurfaceSupportType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_structure: Optional[SingleGenericMassType] = Field(default=None, alias='mStructure', json_schema_extra={"xml_kind": "element", "xml_name": 'mStructure'})
    m_fairing: Optional[SingleGenericMassType] = Field(default=None, alias='mFairing', json_schema_extra={"xml_kind": "element", "xml_name": 'mFairing'})
    m_parent_attachment: Optional[SingleGenericMassType] = Field(default=None, alias='mParentAttachment', json_schema_extra={"xml_kind": "element", "xml_name": 'mParentAttachment'})

class MControlSurfaceSupportsType(ComplexBaseType):
    """CPACS 3.5.1 mControlSurfaceSupportsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_control_surface_support: List[MControlSurfaceSupportType] = Field(default_factory=list, alias='mControlSurfaceSupport', json_schema_extra={"xml_kind": "element", "xml_name": 'mControlSurfaceSupport'})

class MCrewMembersType(ComplexBaseType):
    """CPACS 3.5.1 mCrewMembersType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_crew_member: List[SingleGenericMassType] = Field(default_factory=list, alias='mCrewMember', json_schema_extra={"xml_kind": "element", "xml_name": 'mCrewMember'})

class MCrewSeatsType(ComplexBaseType):
    """CPACS 3.5.1 mCrewSeatsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_crew_seat: List[SingleGenericMassType] = Field(default_factory=list, alias='mCrewSeat', json_schema_extra={"xml_kind": "element", "xml_name": 'mCrewSeat'})

class MDeIcingType(ComplexBaseType):
    """CPACS 3.5.1 mDeIcingType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})

class MDocumentsToolsType(ComplexBaseType):
    """CPACS 3.5.1 mDocumentsToolsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_documents_tool: List[SingleGenericMassType] = Field(default_factory=list, alias='mDocumentsTool', json_schema_extra={"xml_kind": "element", "xml_name": 'mDocumentsTool'})

class MDoorsType(ComplexBaseType):
    """CPACS 3.5.1 mDoorsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_door: List[SingleGenericMassType] = Field(default_factory=list, alias='mDoor', json_schema_extra={"xml_kind": "element", "xml_name": 'mDoor'})

class MElectricalDistributionType(ComplexBaseType):
    """CPACS 3.5.1 mElectricalDistributionType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})

class MElectricalGenerationType(ComplexBaseType):
    """CPACS 3.5.1 mElectricalGenerationType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})

class MEmergencyEquipmentsType(ComplexBaseType):
    """CPACS 3.5.1 mEmergencyEquipmentsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_emergency_equipment: List[SingleGenericMassType] = Field(default_factory=list, alias='mEmergencyEquipment', json_schema_extra={"xml_kind": "element", "xml_name": 'mEmergencyEquipment'})

class MEmergencyOxygenSystemsType(ComplexBaseType):
    """CPACS 3.5.1 mEmergencyOxygenSystemsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_emergency_oxygen_system: List[SingleGenericMassType] = Field(default_factory=list, alias='mEmergencyOxygenSystem', json_schema_extra={"xml_kind": "element", "xml_name": 'mEmergencyOxygenSystem'})

class MEmptyULDType(ComplexBaseType):
    """CPACS 3.5.1 mEmptyULDType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})

class MEmptyULDsType(ComplexBaseType):
    """CPACS 3.5.1 mEmptyULDsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_empty_uld: List[MEmptyULDType] = Field(default_factory=list, alias='mEmptyULD', json_schema_extra={"xml_kind": "element", "xml_name": 'mEmptyULD'})

class MEngineAPUOilsType(ComplexBaseType):
    """CPACS 3.5.1 mEngineAPUOilsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_engine_apu_oil: List[SingleGenericMassType] = Field(default_factory=list, alias='mEngineAPUOil', json_schema_extra={"xml_kind": "element", "xml_name": 'mEngineAPUOil'})

class MEngineControlType(ComplexBaseType):
    """CPACS 3.5.1 mEngineControlType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})

class MEquippedEnginesType(ComplexBaseType):
    """CPACS 3.5.1 mEquippedEnginesType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_engine: List[SingleGenericMassType] = Field(default_factory=list, alias='mEngine', json_schema_extra={"xml_kind": "element", "xml_name": 'mEngine'})

class MExtLightingsType(ComplexBaseType):
    """CPACS 3.5.1 mExtLightingsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_ext_lighting: List[SingleGenericMassType] = Field(default_factory=list, alias='mExtLighting', json_schema_extra={"xml_kind": "element", "xml_name": 'mExtLighting'})

class MFireProtectionType(ComplexBaseType):
    """CPACS 3.5.1 mFireProtectionType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})

class MFixedGalleysType(ComplexBaseType):
    """CPACS 3.5.1 mFixedGalleysType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_fixed_galley: List[SingleGenericMassType] = Field(default_factory=list, alias='mFixedGalley', json_schema_extra={"xml_kind": "element", "xml_name": 'mFixedGalley'})

class MFixedLeadingEdgeType(ComplexBaseType):
    """CPACS 3.5.1 mFixedLeadingEdgeType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})

class MFixedLeadingEdgesType(ComplexBaseType):
    """CPACS 3.5.1 mFixedLeadingEdgesType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_fixed_leading_edge: List[MFixedLeadingEdgeType] = Field(default_factory=list, alias='mFixedLeadingEdge', json_schema_extra={"xml_kind": "element", "xml_name": 'mFixedLeadingEdge'})

class MFixedTrailingEdgeType(ComplexBaseType):
    """CPACS 3.5.1 mFixedTrailingEdgeType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_panels_and_falsework: Optional[SingleGenericMassType] = Field(default=None, alias='mPanelsAndFalsework', json_schema_extra={"xml_kind": "element", "xml_name": 'mPanelsAndFalsework'})
    m_control_surface_supports: Optional[MControlSurfaceSupportsType] = Field(default=None, alias='mControlSurfaceSupports', json_schema_extra={"xml_kind": "element", "xml_name": 'mControlSurfaceSupports'})

class MFixedTrailingEdgesType(ComplexBaseType):
    """CPACS 3.5.1 mFixedTrailingEdgesType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_fixed_trailing_edge: List[MFixedTrailingEdgeType] = Field(default_factory=list, alias='mFixedTrailingEdge', json_schema_extra={"xml_kind": "element", "xml_name": 'mFixedTrailingEdge'})

class MFlightControlsType(ComplexBaseType):
    """CPACS 3.5.1 mFlightControlsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})

class MFloorCoveringsType(ComplexBaseType):
    """CPACS 3.5.1 mFloorCoveringsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_floor_covering: List[SingleGenericMassType] = Field(default_factory=list, alias='mFloorCovering', json_schema_extra={"xml_kind": "element", "xml_name": 'mFloorCovering'})

class MFramesType(ComplexBaseType):
    """CPACS 3.5.1 mFramesType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_frame: List[SingleGenericMassType] = Field(default_factory=list, alias='mFrame', json_schema_extra={"xml_kind": "element", "xml_name": 'mFrame'})

class MFreshWaterSystemsType(ComplexBaseType):
    """CPACS 3.5.1 mFreshWaterSystemsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_fresh_water_system: List[SingleGenericMassType] = Field(default_factory=list, alias='mFreshWaterSystem', json_schema_extra={"xml_kind": "element", "xml_name": 'mFreshWaterSystem'})

class MFuelInTanksType(ComplexBaseType):
    """CPACS 3.5.1 mFuelInTanksType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    fuel_in_tank: List[SingleGenericMassType] = Field(default_factory=list, alias='fuelInTank', json_schema_extra={"xml_kind": "element", "xml_name": 'fuelInTank'})

class MFuelSystemType(ComplexBaseType):
    """CPACS 3.5.1 mFuelSystemType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})

class MFuelType(ComplexBaseType):
    """CPACS 3.5.1 mFuelType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    fuel_in_tanks: List[MFuelInTanksType] = Field(default_factory=list, alias='fuelInTanks', json_schema_extra={"xml_kind": "element", "xml_name": 'fuelInTanks'})

class MFurnishingType(ComplexBaseType):
    """CPACS 3.5.1 mFurnishingType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_insulations: Optional[MInsulationsType] = Field(default=None, alias='mInsulations', json_schema_extra={"xml_kind": "element", "xml_name": 'mInsulations'})
    m_linings: Optional[MLiningsType] = Field(default=None, alias='mLinings', json_schema_extra={"xml_kind": "element", "xml_name": 'mLinings'})
    m_crew_seats: Optional[MCrewSeatsType] = Field(default=None, alias='mCrewSeats', json_schema_extra={"xml_kind": "element", "xml_name": 'mCrewSeats'})
    m_part_stow_doors: Optional[MPartStowDoorsType] = Field(default=None, alias='mPartStowDoors', json_schema_extra={"xml_kind": "element", "xml_name": 'mPartStowDoors'})
    m_lavatories: Optional[MLavatoriesType] = Field(default=None, alias='mLavatories', json_schema_extra={"xml_kind": "element", "xml_name": 'mLavatories'})
    m_overhead_bins: Optional[MOverheadBinsType] = Field(default=None, alias='mOverheadBins', json_schema_extra={"xml_kind": "element", "xml_name": 'mOverheadBins'})
    m_floor_coverings: Optional[MFloorCoveringsType] = Field(default=None, alias='mFloorCoverings', json_schema_extra={"xml_kind": "element", "xml_name": 'mFloorCoverings'})
    m_cargo_linings: Optional[MCargoLiningsType] = Field(default=None, alias='mCargoLinings', json_schema_extra={"xml_kind": "element", "xml_name": 'mCargoLinings'})
    m_cargo_loadings: Optional[MCargoLoadingsType] = Field(default=None, alias='mCargoLoadings', json_schema_extra={"xml_kind": "element", "xml_name": 'mCargoLoadings'})
    m_emergency_oxygen_systems: Optional[MEmergencyOxygenSystemsType] = Field(default=None, alias='mEmergencyOxygenSystems', json_schema_extra={"xml_kind": "element", "xml_name": 'mEmergencyOxygenSystems'})
    m_cockpit_lightings: Optional[MCockpitLightingsType] = Field(default=None, alias='mCockpitLightings', json_schema_extra={"xml_kind": "element", "xml_name": 'mCockpitLightings'})
    m_cabin_lightings: Optional[MCabinLightingsType] = Field(default=None, alias='mCabinLightings', json_schema_extra={"xml_kind": "element", "xml_name": 'mCabinLightings'})
    m_ext_lightings: Optional[MExtLightingsType] = Field(default=None, alias='mExtLightings', json_schema_extra={"xml_kind": "element", "xml_name": 'mExtLightings'})
    m_waste_water_systems: Optional[MWasteWaterSystemsType] = Field(default=None, alias='mWasteWaterSystems', json_schema_extra={"xml_kind": "element", "xml_name": 'mWasteWaterSystems'})
    m_fresh_water_systems: Optional[MFreshWaterSystemsType] = Field(default=None, alias='mFreshWaterSystems', json_schema_extra={"xml_kind": "element", "xml_name": 'mFreshWaterSystems'})
    m_vacuum_waste_systems: Optional[MVacuumWasteSystemsType] = Field(default=None, alias='mVacuumWasteSystems', json_schema_extra={"xml_kind": "element", "xml_name": 'mVacuumWasteSystems'})
    m_miscellaneous: Optional[SingleGenericMassType] = Field(default=None, alias='mMiscellaneous', json_schema_extra={"xml_kind": "element", "xml_name": 'mMiscellaneous'})

class MFuselageStructureType(ComplexBaseType):
    """CPACS 3.5.1 mFuselageStructureType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_skin_panels: Optional[MSkinPanelsType] = Field(default=None, alias='mSkinPanels', json_schema_extra={"xml_kind": "element", "xml_name": 'mSkinPanels'})
    m_bulkheads: Optional[MBulkheadsType] = Field(default=None, alias='mBulkheads', json_schema_extra={"xml_kind": "element", "xml_name": 'mBulkheads'})
    m_walls: Optional[MWallsType] = Field(default=None, alias='mWalls', json_schema_extra={"xml_kind": "element", "xml_name": 'mWalls'})
    m_doors: Optional[MDoorsType] = Field(default=None, alias='mDoors', json_schema_extra={"xml_kind": "element", "xml_name": 'mDoors'})
    m_windows: Optional[MWindowsType] = Field(default=None, alias='mWindows', json_schema_extra={"xml_kind": "element", "xml_name": 'mWindows'})
    m_cabin_floors: Optional[MCabinFloorsType] = Field(default=None, alias='mCabinFloors', json_schema_extra={"xml_kind": "element", "xml_name": 'mCabinFloors'})
    m_cargo_floors: Optional[MCargoFloorsType] = Field(default=None, alias='mCargoFloors', json_schema_extra={"xml_kind": "element", "xml_name": 'mCargoFloors'})
    m_special_structures: Optional[MSpecialStructuresType] = Field(default=None, alias='mSpecialStructures', json_schema_extra={"xml_kind": "element", "xml_name": 'mSpecialStructures'})
    m_belly_fairings: Optional[MBellyFairingsType] = Field(default=None, alias='mBellyFairings', json_schema_extra={"xml_kind": "element", "xml_name": 'mBellyFairings'})
    m_stringers: Optional[MStringersType] = Field(default=None, alias='mStringers', json_schema_extra={"xml_kind": "element", "xml_name": 'mStringers'})
    m_frames: Optional[MFramesType] = Field(default=None, alias='mFrames', json_schema_extra={"xml_kind": "element", "xml_name": 'mFrames'})
    m_generic_fuel_tanks: Optional[MGenericFuelTanksType] = Field(default=None, alias='mGenericFuelTanks', json_schema_extra={"xml_kind": "element", "xml_name": 'mGenericFuelTanks'})
    m_miscellaneous: Optional[SingleGenericMassType] = Field(default=None, alias='mMiscellaneous', json_schema_extra={"xml_kind": "element", "xml_name": 'mMiscellaneous'})

class MFuselagesStructureType(ComplexBaseType):
    """CPACS 3.5.1 mFuselagesStructureType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_fuselage_structure: List[MFuselageStructureType] = Field(default_factory=list, alias='mFuselageStructure', json_schema_extra={"xml_kind": "element", "xml_name": 'mFuselageStructure'})

class MGenericFuelTanksType(ComplexBaseType):
    """CPACS 3.5.1 mGenericFuelTanksType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_generic_fuel_tank: List[SingleGenericMassType] = Field(default_factory=list, alias='mGenericFuelTank', json_schema_extra={"xml_kind": "element", "xml_name": 'mGenericFuelTank'})

class MHydraulicDistributionType(ComplexBaseType):
    """CPACS 3.5.1 mHydraulicDistributionType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})

class MHydraulicGenerationType(ComplexBaseType):
    """CPACS 3.5.1 mHydraulicGenerationType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})

class MIFESystemsType(ComplexBaseType):
    """CPACS 3.5.1 mIFESystemsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_ife: List[SingleGenericMassType] = Field(default_factory=list, alias='mIFE', json_schema_extra={"xml_kind": "element", "xml_name": 'mIFE'})

class MInstrumentPanelType(ComplexBaseType):
    """CPACS 3.5.1 mInstrumentPanelType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})

class MInsulationsType(ComplexBaseType):
    """CPACS 3.5.1 mInsulationsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_insulation: List[SingleGenericMassType] = Field(default_factory=list, alias='mInsulation', json_schema_extra={"xml_kind": "element", "xml_name": 'mInsulation'})

class MIntegratedModularAvionicsType(ComplexBaseType):
    """CPACS 3.5.1 mIntegratedModularAvionicsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})

class MInterGasSystemType(ComplexBaseType):
    """CPACS 3.5.1 mInterGasSystemType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})

class MLandingGearSupportsType(ComplexBaseType):
    """CPACS 3.5.1 mLandingGearSupportsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_landing_gear_support: List[SingleGenericMassType] = Field(default_factory=list, alias='mLandingGearSupport', json_schema_extra={"xml_kind": "element", "xml_name": 'mLandingGearSupport'})

class MLandingGearType(ComplexBaseType):
    """CPACS 3.5.1 mLandingGearType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_main_strut: Optional[SingleGenericMassType] = Field(default=None, alias='mMainStrut', json_schema_extra={"xml_kind": "element", "xml_name": 'mMainStrut'})
    m_piston: Optional[SingleGenericMassType] = Field(default=None, alias='mPiston', json_schema_extra={"xml_kind": "element", "xml_name": 'mPiston'})
    m_drag_strut: Optional[SingleGenericMassType] = Field(default=None, alias='mDragStrut', json_schema_extra={"xml_kind": "element", "xml_name": 'mDragStrut'})
    m_pintle_struts: Optional[MPintleStrutsType] = Field(default=None, alias='mPintleStruts', json_schema_extra={"xml_kind": "element", "xml_name": 'mPintleStruts'})
    m_side_struts: Optional[MSideStrutsType] = Field(default=None, alias='mSideStruts', json_schema_extra={"xml_kind": "element", "xml_name": 'mSideStruts'})
    m_main_actuator: Optional[SingleGenericMassType] = Field(default=None, alias='mMainActuator', json_schema_extra={"xml_kind": "element", "xml_name": 'mMainActuator'})
    m_axle: Optional[MAxleType] = Field(default=None, alias='mAxle', json_schema_extra={"xml_kind": "element", "xml_name": 'mAxle'})
    m_bogie: Optional[MBogieType] = Field(default=None, alias='mBogie', json_schema_extra={"xml_kind": "element", "xml_name": 'mBogie'})

class MLandingGearsType(ComplexBaseType):
    """CPACS 3.5.1 mLandingGearsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_landing_gear: List[MLandingGearType] = Field(default_factory=list, alias='mLandingGear', json_schema_extra={"xml_kind": "element", "xml_name": 'mLandingGear'})

class MLavatoriesType(ComplexBaseType):
    """CPACS 3.5.1 mLavatoriesType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_lavatory: List[SingleGenericMassType] = Field(default_factory=list, alias='mLavatory', json_schema_extra={"xml_kind": "element", "xml_name": 'mLavatory'})

class MLiningsType(ComplexBaseType):
    """CPACS 3.5.1 mLiningsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_lining: List[SingleGenericMassType] = Field(default_factory=list, alias='mLining', json_schema_extra={"xml_kind": "element", "xml_name": 'mLining'})

class MManufacturerEmptyType(ComplexBaseType):
    """CPACS 3.5.1 mManufacturerEmptyType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_structure: Optional[MStructureType] = Field(default=None, alias='mStructure', json_schema_extra={"xml_kind": "element", "xml_name": 'mStructure'})
    m_power_units: Optional[MPowerUnitsType] = Field(default=None, alias='mPowerUnits', json_schema_extra={"xml_kind": "element", "xml_name": 'mPowerUnits'})
    m_systems: Optional[MSystemsType] = Field(default=None, alias='mSystems', json_schema_extra={"xml_kind": "element", "xml_name": 'mSystems'})
    m_furnishing: Optional[MFurnishingType] = Field(default=None, alias='mFurnishing', json_schema_extra={"xml_kind": "element", "xml_name": 'mFurnishing'})

class MMillitarySystemsType(ComplexBaseType):
    """CPACS 3.5.1 mMillitarySystemsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})

class MMoveableLeadingEdgeType(ComplexBaseType):
    """CPACS 3.5.1 mMoveableLeadingEdgeType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_body: List[SingleGenericMassType] = Field(default_factory=list, alias='mBody', json_schema_extra={"xml_kind": "element", "xml_name": 'mBody'})
    m_support: List[SingleGenericMassType] = Field(default_factory=list, alias='mSupport', json_schema_extra={"xml_kind": "element", "xml_name": 'mSupport'})

class MMoveableLeadingEdgesType(ComplexBaseType):
    """CPACS 3.5.1 mMoveableLeadingEdgesType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_moveable_leading_edge: List[MMoveableLeadingEdgeType] = Field(default_factory=list, alias='mMoveableLeadingEdge', json_schema_extra={"xml_kind": "element", "xml_name": 'mMoveableLeadingEdge'})

class MMoveableTrailingEdgeType(ComplexBaseType):
    """CPACS 3.5.1 mMoveableTrailingEdgeType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_spoilers: Optional[MSpoilersType] = Field(default=None, alias='mSpoilers', json_schema_extra={"xml_kind": "element", "xml_name": 'mSpoilers'})
    m_trailing_edge_devices: Optional[MTrailingEdgeDevicesType] = Field(default=None, alias='mTrailingEdgeDevices', json_schema_extra={"xml_kind": "element", "xml_name": 'mTrailingEdgeDevices'})

class MMoveablesType(ComplexBaseType):
    """CPACS 3.5.1 mMoveablesType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_moveable_leading_edges: Optional[MMoveableLeadingEdgesType] = Field(default=None, alias='mMoveableLeadingEdges', json_schema_extra={"xml_kind": "element", "xml_name": 'mMoveableLeadingEdges'})
    m_moveable_trailing_edge: Optional[MMoveableTrailingEdgeType] = Field(default=None, alias='mMoveableTrailingEdge', json_schema_extra={"xml_kind": "element", "xml_name": 'mMoveableTrailingEdge'})

class MNavigationType(ComplexBaseType):
    """CPACS 3.5.1 mNavigationType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})

class MOperatorItemsType(ComplexBaseType):
    """CPACS 3.5.1 mOperatorItemsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_documents_tools: Optional[MDocumentsToolsType] = Field(default=None, alias='mDocumentsTools', json_schema_extra={"xml_kind": "element", "xml_name": 'mDocumentsTools'})
    m_fixed_galleys: Optional[MFixedGalleysType] = Field(default=None, alias='mFixedGalleys', json_schema_extra={"xml_kind": "element", "xml_name": 'mFixedGalleys'})
    m_seats: Optional[MSeatsType] = Field(default=None, alias='mSeats', json_schema_extra={"xml_kind": "element", "xml_name": 'mSeats'})
    m_if_es: Optional[MIFESystemsType] = Field(default=None, alias='mIFEs', json_schema_extra={"xml_kind": "element", "xml_name": 'mIFEs'})
    m_emergency_equipments: Optional[MEmergencyEquipmentsType] = Field(default=None, alias='mEmergencyEquipments', json_schema_extra={"xml_kind": "element", "xml_name": 'mEmergencyEquipments'})
    m_caterings: Optional[MCateringsType] = Field(default=None, alias='mCaterings', json_schema_extra={"xml_kind": "element", "xml_name": 'mCaterings'})
    m_crew_members: Optional[MCrewMembersType] = Field(default=None, alias='mCrewMembers', json_schema_extra={"xml_kind": "element", "xml_name": 'mCrewMembers'})
    m_additional_center_tanks: Optional[MAdditionalCenterTanksType] = Field(default=None, alias='mAdditionalCenterTanks', json_schema_extra={"xml_kind": "element", "xml_name": 'mAdditionalCenterTanks'})
    m_engine_apu_oils: Optional[MEngineAPUOilsType] = Field(default=None, alias='mEngineAPUOils', json_schema_extra={"xml_kind": "element", "xml_name": 'mEngineAPUOils'})
    m_removable_crew_rests: Optional[MRemovableCrewRestsType] = Field(default=None, alias='mRemovableCrewRests', json_schema_extra={"xml_kind": "element", "xml_name": 'mRemovableCrewRests'})
    m_toilet_fluids: Optional[MToiletFluidsType] = Field(default=None, alias='mToiletFluids', json_schema_extra={"xml_kind": "element", "xml_name": 'mToiletFluids'})
    m_unusable_fuels: Optional[MUnusableFuelsType] = Field(default=None, alias='mUnusableFuels', json_schema_extra={"xml_kind": "element", "xml_name": 'mUnusableFuels'})
    m_water_reservoirs: Optional[MWaterReservoirsType] = Field(default=None, alias='mWaterReservoirs', json_schema_extra={"xml_kind": "element", "xml_name": 'mWaterReservoirs'})
    m_miscellaneous: Optional[SingleGenericMassType] = Field(default=None, alias='mMiscellaneous', json_schema_extra={"xml_kind": "element", "xml_name": 'mMiscellaneous'})

class MOverheadBinsType(ComplexBaseType):
    """CPACS 3.5.1 mOverheadBinsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_overhead_bin: List[SingleGenericMassType] = Field(default_factory=list, alias='mOverheadBin', json_schema_extra={"xml_kind": "element", "xml_name": 'mOverheadBin'})

class MPartStowDoorsType(ComplexBaseType):
    """CPACS 3.5.1 mPartStowDoorsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_part_stow_door: List[SingleGenericMassType] = Field(default_factory=list, alias='mPartStowDoor', json_schema_extra={"xml_kind": "element", "xml_name": 'mPartStowDoor'})

class MPassengerType(ComplexBaseType):
    """CPACS 3.5.1 mPassengerType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})

class MPassengersType(ComplexBaseType):
    """CPACS 3.5.1 mPassengersType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_passenger: List[MPassengerType] = Field(default_factory=list, alias='mPassenger', json_schema_extra={"xml_kind": "element", "xml_name": 'mPassenger'})

class MPaxType(ComplexBaseType):
    """CPACS 3.5.1 mPaxType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_passengers: Optional[MPassengersType] = Field(default=None, alias='mPassengers', json_schema_extra={"xml_kind": "element", "xml_name": 'mPassengers'})
    m_carry_ons: Optional[MCarryOnsType] = Field(default=None, alias='mCarryOns', json_schema_extra={"xml_kind": "element", "xml_name": 'mCarryOns'})

class MPayloadType(ComplexBaseType):
    """CPACS 3.5.1 mPayloadType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_pax: Optional[MPaxType] = Field(default=None, alias='mPax', json_schema_extra={"xml_kind": "element", "xml_name": 'mPax'})
    m_cargo: Optional[MCargoType] = Field(default=None, alias='mCargo', json_schema_extra={"xml_kind": "element", "xml_name": 'mCargo'})

class MPintleStrutsType(ComplexBaseType):
    """CPACS 3.5.1 mPintleStrutsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_pintle_strut: List[SingleGenericMassType] = Field(default_factory=list, alias='mPintleStrut', json_schema_extra={"xml_kind": "element", "xml_name": 'mPintleStrut'})

class MPowerUnitsType(ComplexBaseType):
    """CPACS 3.5.1 mPowerUnitsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_engines: Optional[MEquippedEnginesType] = Field(default=None, alias='mEngines', json_schema_extra={"xml_kind": "element", "xml_name": 'mEngines'})
    m_bleed_air_system: Optional[MBleedAirSystemType] = Field(default=None, alias='mBleedAirSystem', json_schema_extra={"xml_kind": "element", "xml_name": 'mBleedAirSystem'})
    m_engine_control: Optional[MEngineControlType] = Field(default=None, alias='mEngineControl', json_schema_extra={"xml_kind": "element", "xml_name": 'mEngineControl'})
    m_fuel_system: Optional[MFuelSystemType] = Field(default=None, alias='mFuelSystem', json_schema_extra={"xml_kind": "element", "xml_name": 'mFuelSystem'})
    m_inter_gas_system: Optional[MInterGasSystemType] = Field(default=None, alias='mInterGasSystem', json_schema_extra={"xml_kind": "element", "xml_name": 'mInterGasSystem'})
    m_miscellaneous: Optional[SingleGenericMassType] = Field(default=None, alias='mMiscellaneous', json_schema_extra={"xml_kind": "element", "xml_name": 'mMiscellaneous'})

class MPylonAttachmentsType(ComplexBaseType):
    """CPACS 3.5.1 mPylonAttachmentsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_pylon_attachment: List[SingleGenericMassType] = Field(default_factory=list, alias='mPylonAttachment', json_schema_extra={"xml_kind": "element", "xml_name": 'mPylonAttachment'})

class MPylonsType(ComplexBaseType):
    """CPACS 3.5.1 mPylonsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_pylon: List[SingleGenericMassType] = Field(default_factory=list, alias='mPylon', json_schema_extra={"xml_kind": "element", "xml_name": 'mPylon'})

class MRemovableCrewRestsType(ComplexBaseType):
    """CPACS 3.5.1 mRemovableCrewRestsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_removable_crew_rest: List[SingleGenericMassType] = Field(default_factory=list, alias='mRemovableCrewRest', json_schema_extra={"xml_kind": "element", "xml_name": 'mRemovableCrewRest'})

class MRibType(GenericMassType):
    """CPACS 3.5.1 mRibType. """
    rib_number: IntegerBaseType = Field(..., alias='ribNumber', json_schema_extra={"xml_kind": "element", "xml_name": 'ribNumber'})

class MRibsType(ComplexBaseType):
    """CPACS 3.5.1 mRibsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_rib: List[MRibType] = Field(default_factory=list, alias='mRib', json_schema_extra={"xml_kind": "element", "xml_name": 'mRib'})

class MSeatsType(ComplexBaseType):
    """CPACS 3.5.1 mSeatsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_seat: List[SingleGenericMassType] = Field(default_factory=list, alias='mSeat', json_schema_extra={"xml_kind": "element", "xml_name": 'mSeat'})

class MShellType(ComplexBaseType):
    """CPACS 3.5.1 mShellType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_skins: Optional[MSkinsType] = Field(default=None, alias='mSkins', json_schema_extra={"xml_kind": "element", "xml_name": 'mSkins'})
    m_cells: Optional[MCellsType] = Field(default=None, alias='mCells', json_schema_extra={"xml_kind": "element", "xml_name": 'mCells'})
    m_stringers: Optional[MStringersType] = Field(default=None, alias='mStringers', json_schema_extra={"xml_kind": "element", "xml_name": 'mStringers'})

class MShellsType(ComplexBaseType):
    """CPACS 3.5.1 mShellsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_upper_shell: Optional[MShellType] = Field(default=None, alias='mUpperShell', json_schema_extra={"xml_kind": "element", "xml_name": 'mUpperShell'})
    m_lower_shell: Optional[MShellType] = Field(default=None, alias='mLowerShell', json_schema_extra={"xml_kind": "element", "xml_name": 'mLowerShell'})

class MSideStrutsType(ComplexBaseType):
    """CPACS 3.5.1 mSideStrutsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_side_strut: List[SingleGenericMassType] = Field(default_factory=list, alias='mSideStrut', json_schema_extra={"xml_kind": "element", "xml_name": 'mSideStrut'})

class MSkinPanelsType(ComplexBaseType):
    """CPACS 3.5.1 mSkinPanelsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_skin_panel: List[SingleGenericMassType] = Field(default_factory=list, alias='mSkinPanel', json_schema_extra={"xml_kind": "element", "xml_name": 'mSkinPanel'})

class MSkinsType(ComplexBaseType):
    """CPACS 3.5.1 mSkinsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_skin: List[SingleGenericMassType] = Field(default_factory=list, alias='mSkin', json_schema_extra={"xml_kind": "element", "xml_name": 'mSkin'})

class MSparCellsType(ComplexBaseType):
    """CPACS 3.5.1 mSparCellsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_spar_cell: List[SingleGenericMassType] = Field(default_factory=list, alias='mSparCell', json_schema_extra={"xml_kind": "element", "xml_name": 'mSparCell'})

class MSparSkinsType(ComplexBaseType):
    """CPACS 3.5.1 mSparSkinsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_spar_skin: List[SingleGenericMassType] = Field(default_factory=list, alias='mSparSkin', json_schema_extra={"xml_kind": "element", "xml_name": 'mSparSkin'})

class MSparType(ComplexBaseType):
    """CPACS 3.5.1 mSparType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_spar_skins: Optional[MSparSkinsType] = Field(default=None, alias='mSparSkins', json_schema_extra={"xml_kind": "element", "xml_name": 'mSparSkins'})
    m_spar_cells: Optional[MSparCellsType] = Field(default=None, alias='mSparCells', json_schema_extra={"xml_kind": "element", "xml_name": 'mSparCells'})

class MSparsType(ComplexBaseType):
    """CPACS 3.5.1 mSparsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_spar: List[MSparType] = Field(default_factory=list, alias='mSpar', json_schema_extra={"xml_kind": "element", "xml_name": 'mSpar'})

class MSpecialStructuresType(ComplexBaseType):
    """CPACS 3.5.1 mSpecialStructuresType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_special_structure: List[SingleGenericMassType] = Field(default_factory=list, alias='mSpecialStructure', json_schema_extra={"xml_kind": "element", "xml_name": 'mSpecialStructure'})

class MSpoilersType(ComplexBaseType):
    """CPACS 3.5.1 mSpoilersType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_spoiler: List[SingleGenericMassType] = Field(default_factory=list, alias='mSpoiler', json_schema_extra={"xml_kind": "element", "xml_name": 'mSpoiler'})

class MStringersType(ComplexBaseType):
    """CPACS 3.5.1 mStringersType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_stringer: List[SingleGenericMassType] = Field(default_factory=list, alias='mStringer', json_schema_extra={"xml_kind": "element", "xml_name": 'mStringer'})

class MStructureType(ComplexBaseType):
    """CPACS 3.5.1 mStructureType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_wings_structure: Optional[MWingsStructureType] = Field(default=None, alias='mWingsStructure', json_schema_extra={"xml_kind": "element", "xml_name": 'mWingsStructure'})
    m_fuselages_structure: Optional[MFuselagesStructureType] = Field(default=None, alias='mFuselagesStructure', json_schema_extra={"xml_kind": "element", "xml_name": 'mFuselagesStructure'})
    m_landing_gears: Optional[MLandingGearsType] = Field(default=None, alias='mLandingGears', json_schema_extra={"xml_kind": "element", "xml_name": 'mLandingGears'})
    m_pylons: Optional[MPylonsType] = Field(default=None, alias='mPylons', json_schema_extra={"xml_kind": "element", "xml_name": 'mPylons'})

class MSystemsType(ComplexBaseType):
    """CPACS 3.5.1 mSystemsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_auxillary_power_unit: Optional[MAuxillaryPowerUnitType] = Field(default=None, alias='mAuxillaryPowerUnit', json_schema_extra={"xml_kind": "element", "xml_name": 'mAuxillaryPowerUnit'})
    m_hydraulic_generation: Optional[MHydraulicGenerationType] = Field(default=None, alias='mHydraulicGeneration', json_schema_extra={"xml_kind": "element", "xml_name": 'mHydraulicGeneration'})
    m_hydraulic_distribution: Optional[MHydraulicDistributionType] = Field(default=None, alias='mHydraulicDistribution', json_schema_extra={"xml_kind": "element", "xml_name": 'mHydraulicDistribution'})
    m_air_conditioning: Optional[MAirConditioningType] = Field(default=None, alias='mAirConditioning', json_schema_extra={"xml_kind": "element", "xml_name": 'mAirConditioning'})
    m_de_icing: Optional[MDeIcingType] = Field(default=None, alias='mDeIcing', json_schema_extra={"xml_kind": "element", "xml_name": 'mDeIcing'})
    m_fire_protection: Optional[MFireProtectionType] = Field(default=None, alias='mFireProtection', json_schema_extra={"xml_kind": "element", "xml_name": 'mFireProtection'})
    m_flight_controls: Optional[MFlightControlsType] = Field(default=None, alias='mFlightControls', json_schema_extra={"xml_kind": "element", "xml_name": 'mFlightControls'})
    m_instrument_panel: Optional[MInstrumentPanelType] = Field(default=None, alias='mInstrumentPanel', json_schema_extra={"xml_kind": "element", "xml_name": 'mInstrumentPanel'})
    m_automatic_flight_system: Optional[MAutomaticFlightSystemType] = Field(default=None, alias='mAutomaticFlightSystem', json_schema_extra={"xml_kind": "element", "xml_name": 'mAutomaticFlightSystem'})
    m_communication: Optional[MCommunicationType] = Field(default=None, alias='mCommunication', json_schema_extra={"xml_kind": "element", "xml_name": 'mCommunication'})
    m_electrical_generation: Optional[MElectricalGenerationType] = Field(default=None, alias='mElectricalGeneration', json_schema_extra={"xml_kind": "element", "xml_name": 'mElectricalGeneration'})
    m_electrical_distribution: Optional[MElectricalDistributionType] = Field(default=None, alias='mElectricalDistribution', json_schema_extra={"xml_kind": "element", "xml_name": 'mElectricalDistribution'})
    m_integrated_modular_avionics: Optional[MIntegratedModularAvionicsType] = Field(default=None, alias='mIntegratedModularAvionics', json_schema_extra={"xml_kind": "element", "xml_name": 'mIntegratedModularAvionics'})
    m_millitary_systems: Optional[MMillitarySystemsType] = Field(default=None, alias='mMillitarySystems', json_schema_extra={"xml_kind": "element", "xml_name": 'mMillitarySystems'})
    m_navigation: Optional[MNavigationType] = Field(default=None, alias='mNavigation', json_schema_extra={"xml_kind": "element", "xml_name": 'mNavigation'})
    m_miscellaneous: Optional[SingleGenericMassType] = Field(default=None, alias='mMiscellaneous', json_schema_extra={"xml_kind": "element", "xml_name": 'mMiscellaneous'})

class MToiletFluidsType(ComplexBaseType):
    """CPACS 3.5.1 mToiletFluidsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_toilet_fluid: List[SingleGenericMassType] = Field(default_factory=list, alias='mToiletFluid', json_schema_extra={"xml_kind": "element", "xml_name": 'mToiletFluid'})

class MTrailingEdgeDeviceType(ComplexBaseType):
    """CPACS 3.5.1 mTrailingEdgeDeviceType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_body: Optional[SingleGenericMassType] = Field(default=None, alias='mBody', json_schema_extra={"xml_kind": "element", "xml_name": 'mBody'})
    m_carriages: Optional[MCarriagesType] = Field(default=None, alias='mCarriages', json_schema_extra={"xml_kind": "element", "xml_name": 'mCarriages'})

class MTrailingEdgeDevicesType(ComplexBaseType):
    """CPACS 3.5.1 mTrailingEdgeDevicesType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_trailing_edge_device: List[MTrailingEdgeDeviceType] = Field(default_factory=list, alias='mTrailingEdgeDevice', json_schema_extra={"xml_kind": "element", "xml_name": 'mTrailingEdgeDevice'})

class MULDContentType(ComplexBaseType):
    """CPACS 3.5.1 mULDContentType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})

class MULDContentsType(ComplexBaseType):
    """CPACS 3.5.1 mULDContentsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_uld_content: List[MULDContentType] = Field(default_factory=list, alias='mULDContent', json_schema_extra={"xml_kind": "element", "xml_name": 'mULDContent'})

class MUnusableFuelsType(ComplexBaseType):
    """CPACS 3.5.1 mUnusableFuelsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_unusable_fuel: List[SingleGenericMassType] = Field(default_factory=list, alias='mUnusableFuel', json_schema_extra={"xml_kind": "element", "xml_name": 'mUnusableFuel'})

class MVacuumWasteSystemsType(ComplexBaseType):
    """CPACS 3.5.1 mVacuumWasteSystemsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_vacuum_waste_system: List[SingleGenericMassType] = Field(default_factory=list, alias='mVacuumWasteSystem', json_schema_extra={"xml_kind": "element", "xml_name": 'mVacuumWasteSystem'})

class MWallsType(ComplexBaseType):
    """CPACS 3.5.1 mWallsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_wall: List[SingleGenericMassType] = Field(default_factory=list, alias='mWall', json_schema_extra={"xml_kind": "element", "xml_name": 'mWall'})

class MWasteWaterSystemsType(ComplexBaseType):
    """CPACS 3.5.1 mWasteWaterSystemsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_waste_water_system: List[SingleGenericMassType] = Field(default_factory=list, alias='mWasteWaterSystem', json_schema_extra={"xml_kind": "element", "xml_name": 'mWasteWaterSystem'})

class MWaterReservoirsType(ComplexBaseType):
    """CPACS 3.5.1 mWaterReservoirsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_water_reservoir: List[SingleGenericMassType] = Field(default_factory=list, alias='mWaterReservoir', json_schema_extra={"xml_kind": "element", "xml_name": 'mWaterReservoir'})

class MWheelsType(ComplexBaseType):
    """CPACS 3.5.1 mWheelsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_wheel: List[SingleGenericMassType] = Field(default_factory=list, alias='mWheel', json_schema_extra={"xml_kind": "element", "xml_name": 'mWheel'})

class MWindowsType(ComplexBaseType):
    """CPACS 3.5.1 mWindowsType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_window: List[SingleGenericMassType] = Field(default_factory=list, alias='mWindow', json_schema_extra={"xml_kind": "element", "xml_name": 'mWindow'})

class MWingBoxType(ComplexBaseType):
    """CPACS 3.5.1 mWingBoxType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_shells: Optional[MShellsType] = Field(default=None, alias='mShells', json_schema_extra={"xml_kind": "element", "xml_name": 'mShells'})
    m_spars: Optional[MSparsType] = Field(default=None, alias='mSpars', json_schema_extra={"xml_kind": "element", "xml_name": 'mSpars'})
    m_ribs: Optional[MRibsType] = Field(default=None, alias='mRibs', json_schema_extra={"xml_kind": "element", "xml_name": 'mRibs'})

class MWingStructureType(ComplexBaseType):
    """CPACS 3.5.1 mWingStructureType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_component_segments: Optional[MComponentSegmentsType] = Field(default=None, alias='mComponentSegments', json_schema_extra={"xml_kind": "element", "xml_name": 'mComponentSegments'})

class MWingsStructureType(ComplexBaseType):
    """CPACS 3.5.1 mWingsStructureType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_wing_structure: List[MWingStructureType] = Field(default_factory=list, alias='mWingStructure', json_schema_extra={"xml_kind": "element", "xml_name": 'mWingStructure'})

class MainActuatorType(ComplexBaseType):
    """CPACS 3.5.1 mainActuatorType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    actuator_uid: StringUIDBaseType = Field(..., alias='actuatorUID', json_schema_extra={"xml_kind": "element", "xml_name": 'actuatorUID'})

class MainGearsType(ComplexBaseType):
    """CPACS 3.5.1 mainGearsType. """
    main_gear: List[LandingGearBaseType] = Field(default_factory=list, alias='mainGear', json_schema_extra={"xml_kind": "element", "xml_name": 'mainGear'})

class MainStrutInterfaceDefinitionsType(ComplexBaseType):
    """CPACS 3.5.1 mainStrutInterfaceDefinitionsType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    main_strut_wing_uid: StringUIDBaseType = Field(..., alias='mainStrutWingUID', json_schema_extra={"xml_kind": "element", "xml_name": 'mainStrutWingUID'})
    main_strut_wing_fuselage_attachment: List[MainStrutWingFuselageAttachmentType] = Field(default_factory=list, alias='mainStrutWingFuselageAttachment', json_schema_extra={"xml_kind": "element", "xml_name": 'mainStrutWingFuselageAttachment'})

class MainStrutWingFuselageAttachmentType(ComplexBaseType):
    """CPACS 3.5.1 mainStrutWingFuselageAttachmentType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    main_strut_wing_attachment_pin_uid: StringUIDBaseType = Field(..., alias='mainStrutWingAttachmentPinUID', json_schema_extra={"xml_kind": "element", "xml_name": 'mainStrutWingAttachmentPinUID'})
    fuselage_attachment_frame_uid: StringUIDBaseType = Field(..., alias='fuselageAttachmentFrameUID', json_schema_extra={"xml_kind": "element", "xml_name": 'fuselageAttachmentFrameUID'})
    fuselage_attachment_stringer_uid: StringUIDBaseType = Field(..., alias='fuselageAttachmentStringerUID', json_schema_extra={"xml_kind": "element", "xml_name": 'fuselageAttachmentStringerUID'})
    structural_element_uid: Optional[StringBaseType] = Field(default=None, alias='structuralElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralElementUID'})

class MaintenanceCostType(ComplexBaseType):
    """CPACS 3.5.1 maintenanceCostType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    airframe: Optional[AirframeMaintenanceCostType] = Field(default=None, alias='airframe', json_schema_extra={"xml_kind": "element", "xml_name": 'airframe'})
    engine: Optional[GenericCostType] = Field(default=None, alias='engine', json_schema_extra={"xml_kind": "element", "xml_name": 'engine'})

class MassBreakdownType(ComplexBaseType):
    """CPACS 3.5.1 massBreakdownType. """
    design_masses: DesignMassesType = Field(..., alias='designMasses', json_schema_extra={"xml_kind": "element", "xml_name": 'designMasses'})
    payload: MPayloadType = Field(..., alias='payload', json_schema_extra={"xml_kind": "element", "xml_name": 'payload'})
    fuel: MFuelType = Field(..., alias='fuel', json_schema_extra={"xml_kind": "element", "xml_name": 'fuel'})
    m_oem: OEMType = Field(..., alias='mOEM', json_schema_extra={"xml_kind": "element", "xml_name": 'mOEM'})

class MassCompositionType(ComplexBaseType):
    """CPACS 3.5.1 massCompositionType. """
    species: List[SpeciesType] = Field(default_factory=list, alias='species', json_schema_extra={"xml_kind": "element", "xml_name": 'species'})

class MassFlowTrajectoryType(ComplexBaseType):
    """CPACS 3.5.1 massFlowTrajectoryType. """
    mass_flow_value: DoubleVectorBaseType = Field(..., alias='massFlowValue', json_schema_extra={"xml_kind": "element", "xml_name": 'massFlowValue'})
    single_phase_mass_flow: Optional[PhaseMassFlowTrajectoryType] = Field(default=None, alias='singlePhaseMassFlow', json_schema_extra={"xml_kind": "element", "xml_name": 'singlePhaseMassFlow'})
    multi_phase_mass_flow: Optional[PhaseMassFlowTrajectoryType] = Field(default=None, alias='multiPhaseMassFlow', json_schema_extra={"xml_kind": "element", "xml_name": 'multiPhaseMassFlow'})

class MassFlowType(ComplexBaseType):
    """CPACS 3.5.1 massFlowType. """
    mass_flow_value: DoubleBaseType = Field(..., alias='massFlowValue', json_schema_extra={"xml_kind": "element", "xml_name": 'massFlowValue'})
    single_phase_mass_flow: Optional[PhaseMassFlowType] = Field(default=None, alias='singlePhaseMassFlow', json_schema_extra={"xml_kind": "element", "xml_name": 'singlePhaseMassFlow'})
    multi_phase_mass_flow: Optional[PhaseMassFlowType] = Field(default=None, alias='multiPhaseMassFlow', json_schema_extra={"xml_kind": "element", "xml_name": 'multiPhaseMassFlow'})

class MassInertiaType(ComplexBaseType):
    """CPACS 3.5.1 massInertiaType. """
    jxx: DoubleBaseType = Field(..., alias='Jxx', json_schema_extra={"xml_kind": "element", "xml_name": 'Jxx'})
    jyy: DoubleBaseType = Field(..., alias='Jyy', json_schema_extra={"xml_kind": "element", "xml_name": 'Jyy'})
    jzz: DoubleBaseType = Field(..., alias='Jzz', json_schema_extra={"xml_kind": "element", "xml_name": 'Jzz'})
    jxy: Optional[DoubleBaseType] = Field(default=None, alias='Jxy', json_schema_extra={"xml_kind": "element", "xml_name": 'Jxy'})
    jxz: Optional[DoubleBaseType] = Field(default=None, alias='Jxz', json_schema_extra={"xml_kind": "element", "xml_name": 'Jxz'})
    jyz: Optional[DoubleBaseType] = Field(default=None, alias='Jyz', json_schema_extra={"xml_kind": "element", "xml_name": 'Jyz'})

class MassInertiaVectorType(ComplexBaseType):
    """CPACS 3.5.1 massInertiaVectorType. """
    jxx: StringVectorBaseType = Field(..., alias='Jxx', json_schema_extra={"xml_kind": "element", "xml_name": 'Jxx'})
    jyy: StringVectorBaseType = Field(..., alias='Jyy', json_schema_extra={"xml_kind": "element", "xml_name": 'Jyy'})
    jzz: StringVectorBaseType = Field(..., alias='Jzz', json_schema_extra={"xml_kind": "element", "xml_name": 'Jzz'})
    jxy: Optional[StringVectorBaseType] = Field(default=None, alias='Jxy', json_schema_extra={"xml_kind": "element", "xml_name": 'Jxy'})
    jxz: Optional[StringVectorBaseType] = Field(default=None, alias='Jxz', json_schema_extra={"xml_kind": "element", "xml_name": 'Jxz'})
    jyz: Optional[StringVectorBaseType] = Field(default=None, alias='Jyz', json_schema_extra={"xml_kind": "element", "xml_name": 'Jyz'})

class MaterialDefinitionForProfileBasedPointType(ComplexBaseType):
    """CPACS 3.5.1 materialDefinitionForProfileBasedPointType. """
    point_uid: Optional[StringUIDBaseType] = Field(default=None, alias='pointUID', json_schema_extra={"xml_kind": "element", "xml_name": 'pointUID'})
    material_uid: StringUIDBaseType = Field(..., alias='materialUID', json_schema_extra={"xml_kind": "element", "xml_name": 'materialUID'})
    cross_section_area: DoubleBaseType = Field(..., alias='crossSectionArea', json_schema_extra={"xml_kind": "element", "xml_name": 'crossSectionArea'})
    optional_aux1: Optional[DoubleBaseType] = Field(default=None, alias='optionalAux1', json_schema_extra={"xml_kind": "element", "xml_name": 'optionalAux1'})
    optional_aux2: Optional[DoubleBaseType] = Field(default=None, alias='optionalAux2', json_schema_extra={"xml_kind": "element", "xml_name": 'optionalAux2'})

class MaterialDefinitionForProfileBasedType(ComplexBaseType):
    """CPACS 3.5.1 materialDefinitionForProfileBasedType. """
    sheet_uid: Optional[StringUIDBaseType] = Field(default=None, alias='sheetUID', json_schema_extra={"xml_kind": "element", "xml_name": 'sheetUID'})
    standard_profile_sheet_id: Optional[MaterialDefinitionForProfileBasedTypeStandardProfileSheetIDInline] = Field(default=None, alias='standardProfileSheetID', json_schema_extra={"xml_kind": "element", "xml_name": 'standardProfileSheetID'})
    length: Optional[DoubleBaseType] = Field(default=None, alias='length', json_schema_extra={"xml_kind": "element", "xml_name": 'length'})
    composite_uid: Optional[StringUIDBaseType] = Field(default=None, alias='compositeUID', json_schema_extra={"xml_kind": "element", "xml_name": 'compositeUID'})
    orthotropy_direction: Optional[DoubleBaseType] = Field(default=None, alias='orthotropyDirection', json_schema_extra={"xml_kind": "element", "xml_name": 'orthotropyDirection'})
    thickness_scaling: Optional[DoubleBaseType] = Field(default=None, alias='thicknessScaling', json_schema_extra={"xml_kind": "element", "xml_name": 'thicknessScaling'})
    material_uid: Optional[StringUIDBaseType] = Field(default=None, alias='materialUID', json_schema_extra={"xml_kind": "element", "xml_name": 'materialUID'})
    thickness: Optional[DoubleBaseType] = Field(default=None, alias='thickness', json_schema_extra={"xml_kind": "element", "xml_name": 'thickness'})

class MaterialDefinitionType(ComplexBaseType):
    """CPACS 3.5.1 materialDefinitionType. """
    composite_uid: Optional[StringUIDBaseType] = Field(default=None, alias='compositeUID', json_schema_extra={"xml_kind": "element", "xml_name": 'compositeUID'})
    orthotropy_direction: Optional[DoubleBaseType] = Field(default=None, alias='orthotropyDirection', json_schema_extra={"xml_kind": "element", "xml_name": 'orthotropyDirection'})
    thickness_scaling: Optional[DoubleBaseType] = Field(default=None, alias='thicknessScaling', json_schema_extra={"xml_kind": "element", "xml_name": 'thicknessScaling'})
    material_uid: Optional[StringUIDBaseType] = Field(default=None, alias='materialUID', json_schema_extra={"xml_kind": "element", "xml_name": 'materialUID'})
    thickness: Optional[DoubleBaseType] = Field(default=None, alias='thickness', json_schema_extra={"xml_kind": "element", "xml_name": 'thickness'})

class MaterialType(ComplexBaseType):
    """CPACS 3.5.1 materialType. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    rho: DoubleBaseType = Field(..., alias='rho', json_schema_extra={"xml_kind": "element", "xml_name": 'rho'})
    isotropic_properties: Optional[IsotropicPropertiesType] = Field(default=None, alias='isotropicProperties', json_schema_extra={"xml_kind": "element", "xml_name": 'isotropicProperties'})
    orthotropic_shell_properties: Optional[OrthotropicShellPropertiesType] = Field(default=None, alias='orthotropicShellProperties', json_schema_extra={"xml_kind": "element", "xml_name": 'orthotropicShellProperties'})
    anisotropic_shell_properties: Optional[AnisotropicShellPropertiesType] = Field(default=None, alias='anisotropicShellProperties', json_schema_extra={"xml_kind": "element", "xml_name": 'anisotropicShellProperties'})
    orthotropic_solid_properties: Optional[OrthotropicSolidPropertiesType] = Field(default=None, alias='orthotropicSolidProperties', json_schema_extra={"xml_kind": "element", "xml_name": 'orthotropicSolidProperties'})
    anisotropic_solid_properties: Optional[AnisotropicSolidPropertiesType] = Field(default=None, alias='anisotropicSolidProperties', json_schema_extra={"xml_kind": "element", "xml_name": 'anisotropicSolidProperties'})
    reference_temperature: Optional[DoubleBaseType] = Field(default=None, alias='referenceTemperature', json_schema_extra={"xml_kind": "element", "xml_name": 'referenceTemperature'})
    specific_heat_map: Optional[SpecificHeatMapType] = Field(default=None, alias='specificHeatMap', json_schema_extra={"xml_kind": "element", "xml_name": 'specificHeatMap'})
    emissivity_map: Optional[EmissivityMapType] = Field(default=None, alias='emissivityMap', json_schema_extra={"xml_kind": "element", "xml_name": 'emissivityMap'})

class MaterialsType(ComplexBaseType):
    """CPACS 3.5.1 materialsType. """
    material: List[MaterialType] = Field(default_factory=list, alias='material', json_schema_extra={"xml_kind": "element", "xml_name": 'material'})
    composites: Optional[CompositesType] = Field(default=None, alias='composites', json_schema_extra={"xml_kind": "element", "xml_name": 'composites'})

class MechanicalPowerTrajectoryType(ComplexBaseType):
    """CPACS 3.5.1 mechanicalPowerTrajectoryType. """
    mechanical_power_value: DoubleVectorBaseType = Field(..., alias='mechanicalPowerValue', json_schema_extra={"xml_kind": "element", "xml_name": 'mechanicalPowerValue'})
    torque: Optional[DoubleBaseType] = Field(default=None, alias='torque', json_schema_extra={"xml_kind": "element", "xml_name": 'torque'})
    force: Optional[DoubleBaseType] = Field(default=None, alias='force', json_schema_extra={"xml_kind": "element", "xml_name": 'force'})

class MechanicalPowerType(ComplexBaseType):
    """CPACS 3.5.1 mechanicalPowerType. """
    mechanical_power_value: DoubleBaseType = Field(..., alias='mechanicalPowerValue', json_schema_extra={"xml_kind": "element", "xml_name": 'mechanicalPowerValue'})
    torque: Optional[DoubleBaseType] = Field(default=None, alias='torque', json_schema_extra={"xml_kind": "element", "xml_name": 'torque'})
    force: Optional[DoubleBaseType] = Field(default=None, alias='force', json_schema_extra={"xml_kind": "element", "xml_name": 'force'})

class MissionDefinitionsType(ComplexBaseType):
    """CPACS 3.5.1 missionDefinitionsType. """
    missions: MissionsType = Field(..., alias='missions', json_schema_extra={"xml_kind": "element", "xml_name": 'missions'})
    segment_blocks: MissionSegmentBlocksType = Field(..., alias='segmentBlocks', json_schema_extra={"xml_kind": "element", "xml_name": 'segmentBlocks'})
    segments: MissionSegmentsType = Field(..., alias='segments', json_schema_extra={"xml_kind": "element", "xml_name": 'segments'})

class MissionEndRunwayType(ComplexBaseType):
    """CPACS 3.5.1 missionEndRunwayType. """
    runway_uid: StringUIDBaseType = Field(..., alias='runwayUID', json_schema_extra={"xml_kind": "element", "xml_name": 'runwayUID'})
    runway_end_position: Optional[PointXYZType] = Field(default=None, alias='runwayEndPosition', json_schema_extra={"xml_kind": "element", "xml_name": 'runwayEndPosition'})

class MissionPerformanceMapDefinitionType(ComplexBaseType):
    """CPACS 3.5.1 missionPerformanceMapDefinitionType. """
    default_performance_map_uid: StringUIDBaseType = Field(..., alias='defaultPerformanceMapUID', json_schema_extra={"xml_kind": "element", "xml_name": 'defaultPerformanceMapUID'})
    specific_performance_maps: Optional[SpecificPerformanceMapsType] = Field(default=None, alias='specificPerformanceMaps', json_schema_extra={"xml_kind": "element", "xml_name": 'specificPerformanceMaps'})

class MissionSegmentBlockConstraintsType(ComplexBaseType):
    """CPACS 3.5.1 missionSegmentBlockConstraintsType. """
    end_condition: Optional[MissionSegmentEndConditionType] = Field(default=None, alias='endCondition', json_schema_extra={"xml_kind": "element", "xml_name": 'endCondition'})
    flight_path: Optional[FlightPathType] = Field(default=None, alias='flightPath', json_schema_extra={"xml_kind": "element", "xml_name": 'flightPath'})

class MissionSegmentBlockType(ComplexBaseType):
    """CPACS 3.5.1 missionSegmentBlockType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    segment_block_constraints: Optional[MissionSegmentBlockConstraintsType] = Field(default=None, alias='segmentBlockConstraints', json_schema_extra={"xml_kind": "element", "xml_name": 'segmentBlockConstraints'})
    segment_direction: Optional[MissionSegmentBlockTypeSegmentDirectionInline] = Field(default=None, alias='segmentDirection', json_schema_extra={"xml_kind": "element", "xml_name": 'segmentDirection'})
    segment_ui_ds: UIDSequenceType = Field(..., alias='segmentUIDs', json_schema_extra={"xml_kind": "element", "xml_name": 'segmentUIDs'})
    variable_segments: Optional[VariableSegmentsType] = Field(default=None, alias='variableSegments', json_schema_extra={"xml_kind": "element", "xml_name": 'variableSegments'})
    fuel_planning_type: Optional[MissionSegmentBlockTypeFuelPlanningTypeInline] = Field(default=None, alias='fuelPlanningType', json_schema_extra={"xml_kind": "element", "xml_name": 'fuelPlanningType'})
    number_of_repetitions: Optional[IntegerBaseType] = Field(default=None, alias='numberOfRepetitions', json_schema_extra={"xml_kind": "element", "xml_name": 'numberOfRepetitions'})

class MissionSegmentBlocksType(ComplexBaseType):
    """CPACS 3.5.1 missionSegmentBlocksType. """
    segment_block: List[MissionSegmentBlockType] = Field(default_factory=list, alias='segmentBlock', json_schema_extra={"xml_kind": "element", "xml_name": 'segmentBlock'})

class MissionSegmentEndConditionType(ComplexBaseType):
    """CPACS 3.5.1 missionSegmentEndConditionType. """
    calibrated_air_speed: Optional[MissionSegmentEndConditionTypeCalibratedAirSpeedInline] = Field(default=None, alias='calibratedAirSpeed', json_schema_extra={"xml_kind": "element", "xml_name": 'calibratedAirSpeed'})
    mach_number: Optional[MissionSegmentEndConditionTypeMachNumberInline] = Field(default=None, alias='machNumber', json_schema_extra={"xml_kind": "element", "xml_name": 'machNumber'})
    position_xyz: Optional[PointConstraintType] = Field(default=None, alias='positionXYZ', json_schema_extra={"xml_kind": "element", "xml_name": 'positionXYZ'})
    position_geo: Optional[GeographicPointConstraintType] = Field(default=None, alias='positionGeo', json_schema_extra={"xml_kind": "element", "xml_name": 'positionGeo'})
    runway: Optional[MissionSegmentEndConditionTypeRunwayInline] = Field(default=None, alias='runway', json_schema_extra={"xml_kind": "element", "xml_name": 'runway'})
    mass_fraction: Optional[MissionSegmentEndConditionTypeMassFractionInline] = Field(default=None, alias='massFraction', json_schema_extra={"xml_kind": "element", "xml_name": 'massFraction'})
    fuel_fraction: Optional[MissionSegmentEndConditionTypeFuelFractionInline] = Field(default=None, alias='fuelFraction', json_schema_extra={"xml_kind": "element", "xml_name": 'fuelFraction'})
    fuel_remaining: Optional[MissionSegmentEndConditionTypeFuelRemainingInline] = Field(default=None, alias='fuelRemaining', json_schema_extra={"xml_kind": "element", "xml_name": 'fuelRemaining'})
    fuel_consumed: Optional[MissionSegmentEndConditionTypeFuelConsumedInline] = Field(default=None, alias='fuelConsumed', json_schema_extra={"xml_kind": "element", "xml_name": 'fuelConsumed'})
    power_fraction: Optional[MissionSegmentEndConditionTypePowerFractionInline] = Field(default=None, alias='powerFraction', json_schema_extra={"xml_kind": "element", "xml_name": 'powerFraction'})
    power_remaining: Optional[MissionSegmentEndConditionTypePowerRemainingInline] = Field(default=None, alias='powerRemaining', json_schema_extra={"xml_kind": "element", "xml_name": 'powerRemaining'})
    power_consumed: Optional[MissionSegmentEndConditionTypePowerConsumedInline] = Field(default=None, alias='powerConsumed', json_schema_extra={"xml_kind": "element", "xml_name": 'powerConsumed'})
    heading: Optional[MissionSegmentEndConditionTypeHeadingInline] = Field(default=None, alias='heading', json_schema_extra={"xml_kind": "element", "xml_name": 'heading'})
    turn_angle: Optional[MissionSegmentEndConditionTypeTurnAngleInline] = Field(default=None, alias='turnAngle', json_schema_extra={"xml_kind": "element", "xml_name": 'turnAngle'})
    range: Optional[MissionSegmentEndConditionTypeRangeInline] = Field(default=None, alias='range', json_schema_extra={"xml_kind": "element", "xml_name": 'range'})
    duration: Optional[MissionSegmentEndConditionTypeDurationInline] = Field(default=None, alias='duration', json_schema_extra={"xml_kind": "element", "xml_name": 'duration'})
    end_time_utc: Optional[MissionSegmentEndConditionTypeEndTimeUTCInline] = Field(default=None, alias='endTimeUTC', json_schema_extra={"xml_kind": "element", "xml_name": 'endTimeUTC'})
    specific_excess_power: Optional[MissionSegmentEndConditionTypeSpecificExcessPowerInline] = Field(default=None, alias='specificExcessPower', json_schema_extra={"xml_kind": "element", "xml_name": 'specificExcessPower'})
    rate_of_climb: Optional[MissionSegmentEndConditionTypeRateOfClimbInline] = Field(default=None, alias='rateOfClimb', json_schema_extra={"xml_kind": "element", "xml_name": 'rateOfClimb'})
    flight_path_angle: Optional[MissionSegmentEndConditionTypeFlightPathAngleInline] = Field(default=None, alias='flightPathAngle', json_schema_extra={"xml_kind": "element", "xml_name": 'flightPathAngle'})
    released_stores: Optional[ReleasedStoresType] = Field(default=None, alias='releasedStores', json_schema_extra={"xml_kind": "element", "xml_name": 'releasedStores'})

class MissionSegmentType(ComplexBaseType):
    """CPACS 3.5.1 missionSegmentType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    segment_type: MissionSegmentTypeSegmentTypeInline = Field(..., alias='segmentType', json_schema_extra={"xml_kind": "element", "xml_name": 'segmentType'})
    credit_distance: Optional[BooleanBaseType] = Field(default=None, alias='creditDistance', json_schema_extra={"xml_kind": "element", "xml_name": 'creditDistance'})
    environment: Optional[EnvironmentType] = Field(default=None, alias='environment', json_schema_extra={"xml_kind": "element", "xml_name": 'environment'})
    fuel_mass: Optional[DoubleBaseType] = Field(default=None, alias='fuelMass', json_schema_extra={"xml_kind": "element", "xml_name": 'fuelMass'})
    fuel_mass_fraction: Optional[FuelMassFractionType] = Field(default=None, alias='fuelMassFraction', json_schema_extra={"xml_kind": "element", "xml_name": 'fuelMassFraction'})
    end_condition: Optional[MissionSegmentEndConditionType] = Field(default=None, alias='endCondition', json_schema_extra={"xml_kind": "element", "xml_name": 'endCondition'})
    constraints: Optional[ConstraintsType] = Field(default=None, alias='constraints', json_schema_extra={"xml_kind": "element", "xml_name": 'constraints'})

class MissionSegmentsType(ComplexBaseType):
    """CPACS 3.5.1 missionSegmentsType. """
    segment: List[MissionSegmentType] = Field(default_factory=list, alias='segment', json_schema_extra={"xml_kind": "element", "xml_name": 'segment'})

class MissionStartConditionType(ComplexBaseType):
    """CPACS 3.5.1 missionStartConditionType. """
    calibrated_air_speed: Optional[DoubleBaseType] = Field(default=None, alias='calibratedAirSpeed', json_schema_extra={"xml_kind": "element", "xml_name": 'calibratedAirSpeed'})
    mach_number: Optional[DoubleBaseType] = Field(default=None, alias='machNumber', json_schema_extra={"xml_kind": "element", "xml_name": 'machNumber'})
    position_xyz: Optional[PointXYZType] = Field(default=None, alias='positionXYZ', json_schema_extra={"xml_kind": "element", "xml_name": 'positionXYZ'})
    position_geo: Optional[GeographicPointType] = Field(default=None, alias='positionGeo', json_schema_extra={"xml_kind": "element", "xml_name": 'positionGeo'})
    runway: Optional[MissionStartRunwayType] = Field(default=None, alias='runway', json_schema_extra={"xml_kind": "element", "xml_name": 'runway'})
    heading: Optional[DoubleBaseType] = Field(default=None, alias='heading', json_schema_extra={"xml_kind": "element", "xml_name": 'heading'})
    start_time_utc: Optional[TimeBaseType] = Field(default=None, alias='startTimeUTC', json_schema_extra={"xml_kind": "element", "xml_name": 'startTimeUTC'})
    environment: EnvironmentType = Field(..., alias='environment', json_schema_extra={"xml_kind": "element", "xml_name": 'environment'})

class MissionStartRunwayType(ComplexBaseType):
    """CPACS 3.5.1 missionStartRunwayType. """
    runway_uid: StringUIDBaseType = Field(..., alias='runwayUID', json_schema_extra={"xml_kind": "element", "xml_name": 'runwayUID'})
    runway_start_position: Optional[RunwayStartPositionType] = Field(default=None, alias='runwayStartPosition', json_schema_extra={"xml_kind": "element", "xml_name": 'runwayStartPosition'})

class MissionType(ComplexBaseType):
    """CPACS 3.5.1 missionType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    start_condition: MissionStartConditionType = Field(..., alias='startCondition', json_schema_extra={"xml_kind": "element", "xml_name": 'startCondition'})
    segment_block_ui_ds: UIDSequenceType = Field(..., alias='segmentBlockUIDs', json_schema_extra={"xml_kind": "element", "xml_name": 'segmentBlockUIDs'})

class MissionsType(ComplexBaseType):
    """CPACS 3.5.1 missionsType. """
    mission: List[MissionType] = Field(default_factory=list, alias='mission', json_schema_extra={"xml_kind": "element", "xml_name": 'mission'})

class MonetaryValuesAnalysisType(ComplexBaseType):
    """CPACS 3.5.1 monetaryValuesAnalysisType. """
    non_recurring_cost: Optional[DoubleBaseType] = Field(default=None, alias='nonRecurringCost', json_schema_extra={"xml_kind": "element", "xml_name": 'nonRecurringCost'})
    recurring_cost: Optional[RecurringCostType] = Field(default=None, alias='recurringCost', json_schema_extra={"xml_kind": "element", "xml_name": 'recurringCost'})

class MultiSegmentShapeType(ComplexBaseType):
    """CPACS 3.5.1 multiSegmentShapeType. """
    smooth: Optional[bool] = Field(default=True, alias='smooth', json_schema_extra={"xml_kind": "attribute", "xml_name": 'smooth'})
    sections: FuselageSectionsType = Field(..., alias='sections', json_schema_extra={"xml_kind": "element", "xml_name": 'sections'})
    segments: FuselageSegmentsType = Field(..., alias='segments', json_schema_extra={"xml_kind": "element", "xml_name": 'segments'})
    transformation: Optional[TransformationSE3Type] = Field(default=None, alias='transformation', json_schema_extra={"xml_kind": "element", "xml_name": 'transformation'})

class MultiSegmentShapesType(ComplexBaseType):
    """CPACS 3.5.1 multiSegmentShapesType. """
    multi_segment_shape: List[MultiSegmentShapeType] = Field(default_factory=list, alias='multiSegmentShape', json_schema_extra={"xml_kind": "element", "xml_name": 'multiSegmentShape'})

class NacelleCenterCowlType(ComplexBaseType):
    """CPACS 3.5.1 nacelleCenterCowlType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    x_offset: DoubleBaseType = Field(..., alias='xOffset', json_schema_extra={"xml_kind": "element", "xml_name": 'xOffset'})
    curve_uid: StringUIDBaseType = Field(..., alias='curveUID', json_schema_extra={"xml_kind": "element", "xml_name": 'curveUID'})

class NacelleCowlType(ComplexBaseType):
    """CPACS 3.5.1 nacelleCowlType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    sections: NacelleSectionsType = Field(..., alias='sections', json_schema_extra={"xml_kind": "element", "xml_name": 'sections'})
    guide_curves: Optional[NacelleGuideCurvesType] = Field(default=None, alias='guideCurves', json_schema_extra={"xml_kind": "element", "xml_name": 'guideCurves'})
    rotation_curve: RotationCurveType = Field(..., alias='rotationCurve', json_schema_extra={"xml_kind": "element", "xml_name": 'rotationCurve'})

class NacelleGuideCurveType(ComplexBaseType):
    """CPACS 3.5.1 nacelleGuideCurveType. """
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    guide_curve_profile_uid: StringUIDBaseType = Field(..., alias='guideCurveProfileUID', json_schema_extra={"xml_kind": "element", "xml_name": 'guideCurveProfileUID'})
    start_section_uid: StringUIDBaseType = Field(..., alias='startSectionUID', json_schema_extra={"xml_kind": "element", "xml_name": 'startSectionUID'})
    from_zeta: DoubleBaseType = Field(..., alias='fromZeta', json_schema_extra={"xml_kind": "element", "xml_name": 'fromZeta'})
    to_zeta: DoubleBaseType = Field(..., alias='toZeta', json_schema_extra={"xml_kind": "element", "xml_name": 'toZeta'})

class NacelleGuideCurvesType(ComplexBaseType):
    """CPACS 3.5.1 nacelleGuideCurvesType. """
    nacelle_guide_curve: List[NacelleGuideCurveType] = Field(default_factory=list, alias='nacelleGuideCurve', json_schema_extra={"xml_kind": "element", "xml_name": 'nacelleGuideCurve'})

class NacelleProfilesType(ComplexBaseType):
    """CPACS 3.5.1 nacelleProfilesType. """
    nacelle_profile: List[ProfileGeometry2DType] = Field(default_factory=list, alias='nacelleProfile', json_schema_extra={"xml_kind": "element", "xml_name": 'nacelleProfile'})

class NacelleSectionType(ComplexBaseType):
    """CPACS 3.5.1 nacelleSectionType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    transformation: TransformationType = Field(..., alias='transformation', json_schema_extra={"xml_kind": "element", "xml_name": 'transformation'})
    profile_uid: StringUIDBaseType = Field(..., alias='profileUID', json_schema_extra={"xml_kind": "element", "xml_name": 'profileUID'})

class NacelleSectionsType(ComplexBaseType):
    """CPACS 3.5.1 nacelleSectionsType. """
    section: List[NacelleSectionType] = Field(default_factory=list, alias='section', json_schema_extra={"xml_kind": "element", "xml_name": 'section'})

class NoiseAnalysisType(ComplexBaseType):
    """CPACS 3.5.1 noiseAnalysisType. """
    noise_level_approach: Optional[DoubleBaseType] = Field(default=None, alias='noiseLevelApproach', json_schema_extra={"xml_kind": "element", "xml_name": 'noiseLevelApproach'})
    noise_level_sideline: Optional[DoubleBaseType] = Field(default=None, alias='noiseLevelSideline', json_schema_extra={"xml_kind": "element", "xml_name": 'noiseLevelSideline'})
    noise_level_take_off: Optional[DoubleBaseType] = Field(default=None, alias='noiseLevelTakeOff', json_schema_extra={"xml_kind": "element", "xml_name": 'noiseLevelTakeOff'})

class NoseGearsType(ComplexBaseType):
    """CPACS 3.5.1 noseGearsType. """
    nose_gear: List[LandingGearBaseType] = Field(default_factory=list, alias='noseGear', json_schema_extra={"xml_kind": "element", "xml_name": 'noseGear'})

class OEMType(ComplexBaseType):
    """CPACS 3.5.1 oEMType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_em: Optional[MManufacturerEmptyType] = Field(default=None, alias='mEM', json_schema_extra={"xml_kind": "element", "xml_name": 'mEM'})
    m_operator_items: Optional[MOperatorItemsType] = Field(default=None, alias='mOperatorItems', json_schema_extra={"xml_kind": "element", "xml_name": 'mOperatorItems'})

class OperationLimitIncrementsType(ComplexBaseType):
    """CPACS 3.5.1 operationLimitIncrementsType. """
    delta_angle_of_attack_min: DoubleArrayBaseType = Field(..., alias='deltaAngleOfAttackMin', json_schema_extra={"xml_kind": "element", "xml_name": 'deltaAngleOfAttackMin'})
    delta_angle_of_attack_max: DoubleArrayBaseType = Field(..., alias='deltaAngleOfAttackMax', json_schema_extra={"xml_kind": "element", "xml_name": 'deltaAngleOfAttackMax'})

class OperationalCaseType(ComplexBaseType):
    """CPACS 3.5.1 operationalCaseType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: Optional[StringBaseType] = Field(default=None, alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    configurations: Optional[ConfigurationReferencesType] = Field(default=None, alias='configurations', json_schema_extra={"xml_kind": "element", "xml_name": 'configurations'})
    mass: StringVectorBaseType = Field(..., alias='mass', json_schema_extra={"xml_kind": "element", "xml_name": 'mass'})
    co_g: PointListXYZVectorType = Field(..., alias='coG', json_schema_extra={"xml_kind": "element", "xml_name": 'coG'})
    mass_inertia: Optional[MassInertiaVectorType] = Field(default=None, alias='massInertia', json_schema_extra={"xml_kind": "element", "xml_name": 'massInertia'})
    m_fuel: Optional[WeightAndBalanceFuelType] = Field(default=None, alias='mFuel', json_schema_extra={"xml_kind": "element", "xml_name": 'mFuel'})
    m_payload: Optional[WeightAndBalancePayloadType] = Field(default=None, alias='mPayload', json_schema_extra={"xml_kind": "element", "xml_name": 'mPayload'})

class OperationalCasesType(ComplexBaseType):
    """CPACS 3.5.1 operationalCasesType. """
    operational_case: List[OperationalCaseType] = Field(default_factory=list, alias='operationalCase', json_schema_extra={"xml_kind": "element", "xml_name": 'operationalCase'})

class OrthotropicShellPropertiesType(ComplexBaseType):
    """CPACS 3.5.1 orthotropicShellPropertiesType. """
    e1: DoubleBaseType = Field(..., alias='E1', json_schema_extra={"xml_kind": "element", "xml_name": 'E1'})
    e2: DoubleBaseType = Field(..., alias='E2', json_schema_extra={"xml_kind": "element", "xml_name": 'E2'})
    g23: Optional[DoubleBaseType] = Field(default=None, alias='G23', json_schema_extra={"xml_kind": "element", "xml_name": 'G23'})
    g31: Optional[DoubleBaseType] = Field(default=None, alias='G31', json_schema_extra={"xml_kind": "element", "xml_name": 'G31'})
    g12: Optional[DoubleBaseType] = Field(default=None, alias='G12', json_schema_extra={"xml_kind": "element", "xml_name": 'G12'})
    nu: Optional[DoubleBaseType] = Field(default=None, alias='nu', json_schema_extra={"xml_kind": "element", "xml_name": 'nu'})
    thermal_expansion_coeff1: Optional[DoubleBaseType] = Field(default=None, alias='thermalExpansionCoeff1', json_schema_extra={"xml_kind": "element", "xml_name": 'thermalExpansionCoeff1'})
    thermal_expansion_coeff2: Optional[DoubleBaseType] = Field(default=None, alias='thermalExpansionCoeff2', json_schema_extra={"xml_kind": "element", "xml_name": 'thermalExpansionCoeff2'})
    thermal_conductivity1: Optional[DoubleBaseType] = Field(default=None, alias='thermalConductivity1', json_schema_extra={"xml_kind": "element", "xml_name": 'thermalConductivity1'})
    thermal_conductivity2: Optional[DoubleBaseType] = Field(default=None, alias='thermalConductivity2', json_schema_extra={"xml_kind": "element", "xml_name": 'thermalConductivity2'})
    sig1t: Optional[DoubleBaseType] = Field(default=None, alias='sig1t', json_schema_extra={"xml_kind": "element", "xml_name": 'sig1t'})
    sig1c: Optional[DoubleBaseType] = Field(default=None, alias='sig1c', json_schema_extra={"xml_kind": "element", "xml_name": 'sig1c'})
    sig2t: Optional[DoubleBaseType] = Field(default=None, alias='sig2t', json_schema_extra={"xml_kind": "element", "xml_name": 'sig2t'})
    sig2c: Optional[DoubleBaseType] = Field(default=None, alias='sig2c', json_schema_extra={"xml_kind": "element", "xml_name": 'sig2c'})
    tau12: Optional[DoubleBaseType] = Field(default=None, alias='tau12', json_schema_extra={"xml_kind": "element", "xml_name": 'tau12'})
    eps1t: Optional[DoubleBaseType] = Field(default=None, alias='eps1t', json_schema_extra={"xml_kind": "element", "xml_name": 'eps1t'})
    eps1c: Optional[DoubleBaseType] = Field(default=None, alias='eps1c', json_schema_extra={"xml_kind": "element", "xml_name": 'eps1c'})
    eps2t: Optional[DoubleBaseType] = Field(default=None, alias='eps2t', json_schema_extra={"xml_kind": "element", "xml_name": 'eps2t'})
    eps2c: Optional[DoubleBaseType] = Field(default=None, alias='eps2c', json_schema_extra={"xml_kind": "element", "xml_name": 'eps2c'})
    gamma12: Optional[DoubleBaseType] = Field(default=None, alias='gamma12', json_schema_extra={"xml_kind": "element", "xml_name": 'gamma12'})

class OrthotropicSolidPropertiesType(ComplexBaseType):
    """CPACS 3.5.1 orthotropicSolidPropertiesType. """
    e1: DoubleBaseType = Field(..., alias='E1', json_schema_extra={"xml_kind": "element", "xml_name": 'E1'})
    e2: DoubleBaseType = Field(..., alias='E2', json_schema_extra={"xml_kind": "element", "xml_name": 'E2'})
    e3: DoubleBaseType = Field(..., alias='E3', json_schema_extra={"xml_kind": "element", "xml_name": 'E3'})
    g23: Optional[DoubleBaseType] = Field(default=None, alias='G23', json_schema_extra={"xml_kind": "element", "xml_name": 'G23'})
    g31: Optional[DoubleBaseType] = Field(default=None, alias='G31', json_schema_extra={"xml_kind": "element", "xml_name": 'G31'})
    g12: Optional[DoubleBaseType] = Field(default=None, alias='G12', json_schema_extra={"xml_kind": "element", "xml_name": 'G12'})
    nu23: Optional[DoubleBaseType] = Field(default=None, alias='nu23', json_schema_extra={"xml_kind": "element", "xml_name": 'nu23'})
    nu31: Optional[DoubleBaseType] = Field(default=None, alias='nu31', json_schema_extra={"xml_kind": "element", "xml_name": 'nu31'})
    nu12: Optional[DoubleBaseType] = Field(default=None, alias='nu12', json_schema_extra={"xml_kind": "element", "xml_name": 'nu12'})
    thermal_expansion_coeff1: Optional[DoubleBaseType] = Field(default=None, alias='thermalExpansionCoeff1', json_schema_extra={"xml_kind": "element", "xml_name": 'thermalExpansionCoeff1'})
    thermal_expansion_coeff2: Optional[DoubleBaseType] = Field(default=None, alias='thermalExpansionCoeff2', json_schema_extra={"xml_kind": "element", "xml_name": 'thermalExpansionCoeff2'})
    thermal_expansion_coeff3: Optional[DoubleBaseType] = Field(default=None, alias='thermalExpansionCoeff3', json_schema_extra={"xml_kind": "element", "xml_name": 'thermalExpansionCoeff3'})
    thermal_conductivity23: Optional[DoubleBaseType] = Field(default=None, alias='thermalConductivity23', json_schema_extra={"xml_kind": "element", "xml_name": 'thermalConductivity23'})
    thermal_conductivity31: Optional[DoubleBaseType] = Field(default=None, alias='thermalConductivity31', json_schema_extra={"xml_kind": "element", "xml_name": 'thermalConductivity31'})
    thermal_conductivity12: Optional[DoubleBaseType] = Field(default=None, alias='thermalConductivity12', json_schema_extra={"xml_kind": "element", "xml_name": 'thermalConductivity12'})
    sig1t: Optional[DoubleBaseType] = Field(default=None, alias='sig1t', json_schema_extra={"xml_kind": "element", "xml_name": 'sig1t'})
    sig1c: Optional[DoubleBaseType] = Field(default=None, alias='sig1c', json_schema_extra={"xml_kind": "element", "xml_name": 'sig1c'})
    sig2t: Optional[DoubleBaseType] = Field(default=None, alias='sig2t', json_schema_extra={"xml_kind": "element", "xml_name": 'sig2t'})
    sig2c: Optional[DoubleBaseType] = Field(default=None, alias='sig2c', json_schema_extra={"xml_kind": "element", "xml_name": 'sig2c'})
    sig3t: Optional[DoubleBaseType] = Field(default=None, alias='sig3t', json_schema_extra={"xml_kind": "element", "xml_name": 'sig3t'})
    sig3c: Optional[DoubleBaseType] = Field(default=None, alias='sig3c', json_schema_extra={"xml_kind": "element", "xml_name": 'sig3c'})
    tau23: Optional[DoubleBaseType] = Field(default=None, alias='tau23', json_schema_extra={"xml_kind": "element", "xml_name": 'tau23'})
    tau31: Optional[DoubleBaseType] = Field(default=None, alias='tau31', json_schema_extra={"xml_kind": "element", "xml_name": 'tau31'})
    tau12: Optional[DoubleBaseType] = Field(default=None, alias='tau12', json_schema_extra={"xml_kind": "element", "xml_name": 'tau12'})
    eps1t: Optional[DoubleBaseType] = Field(default=None, alias='eps1t', json_schema_extra={"xml_kind": "element", "xml_name": 'eps1t'})
    eps1c: Optional[DoubleBaseType] = Field(default=None, alias='eps1c', json_schema_extra={"xml_kind": "element", "xml_name": 'eps1c'})
    eps2t: Optional[DoubleBaseType] = Field(default=None, alias='eps2t', json_schema_extra={"xml_kind": "element", "xml_name": 'eps2t'})
    eps2c: Optional[DoubleBaseType] = Field(default=None, alias='eps2c', json_schema_extra={"xml_kind": "element", "xml_name": 'eps2c'})
    eps3t: Optional[DoubleBaseType] = Field(default=None, alias='eps3t', json_schema_extra={"xml_kind": "element", "xml_name": 'eps3t'})
    eps3c: Optional[DoubleBaseType] = Field(default=None, alias='eps3c', json_schema_extra={"xml_kind": "element", "xml_name": 'eps3c'})
    gamma23: Optional[DoubleBaseType] = Field(default=None, alias='gamma23', json_schema_extra={"xml_kind": "element", "xml_name": 'gamma23'})
    gamma31: Optional[DoubleBaseType] = Field(default=None, alias='gamma31', json_schema_extra={"xml_kind": "element", "xml_name": 'gamma31'})
    gamma12: Optional[DoubleBaseType] = Field(default=None, alias='gamma12', json_schema_extra={"xml_kind": "element", "xml_name": 'gamma12'})

class OuterCutOutProfileType(ComplexBaseType):
    """CPACS 3.5.1 outerCutOutProfileType. """
    profile_uid: StringUIDBaseType = Field(..., alias='profileUID', json_schema_extra={"xml_kind": "element", "xml_name": 'profileUID'})
    rot_z: DoubleBaseType = Field(..., alias='rotZ', json_schema_extra={"xml_kind": "element", "xml_name": 'rotZ'})

class ParameterType(ComplexBaseType):
    """CPACS 3.5.1 parameterType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})

class ParametersType(ComplexBaseType):
    """CPACS 3.5.1 parametersType. """
    parameter: List[ParameterType] = Field(default_factory=list, alias='parameter', json_schema_extra={"xml_kind": "element", "xml_name": 'parameter'})

class PaxCrossBeamStrutsAssemblyType(ComplexBaseType):
    """CPACS 3.5.1 paxCrossBeamStrutsAssemblyType. """
    pax_cross_beam_strut: List[CrossBeamStrutAssemblyPositionType] = Field(default_factory=list, alias='paxCrossBeamStrut', json_schema_extra={"xml_kind": "element", "xml_name": 'paxCrossBeamStrut'})

class PaxCrossBeamsAssemblyType(ComplexBaseType):
    """CPACS 3.5.1 paxCrossBeamsAssemblyType. """
    pax_cross_beam: List[CrossBeamAssemblyPositionType] = Field(default_factory=list, alias='paxCrossBeam', json_schema_extra={"xml_kind": "element", "xml_name": 'paxCrossBeam'})

class PaxDoorsAssemblyType(ComplexBaseType):
    """CPACS 3.5.1 paxDoorsAssemblyType. """
    pax_door: List[DoorAssemblyPositionType] = Field(default_factory=list, alias='paxDoor', json_schema_extra={"xml_kind": "element", "xml_name": 'paxDoor'})

class PayloadGlobalType(ComplexBaseType):
    """CPACS 3.5.1 payloadGlobalType. """
    pax_seats: Optional[RequirementType] = Field(default=None, alias='paxSeats', json_schema_extra={"xml_kind": "element", "xml_name": 'paxSeats'})
    cargo_capacity: Optional[RequirementType] = Field(default=None, alias='cargoCapacity', json_schema_extra={"xml_kind": "element", "xml_name": 'cargoCapacity'})

class PerformanceMapSelectionType(ComplexBaseType):
    """CPACS 3.5.1 performanceMapSelectionType. """
    engine: Optional[MissionPerformanceMapDefinitionType] = Field(default=None, alias='engine', json_schema_extra={"xml_kind": "element", "xml_name": 'engine'})
    aerodynamic: Optional[MissionPerformanceMapDefinitionType] = Field(default=None, alias='aerodynamic', json_schema_extra={"xml_kind": "element", "xml_name": 'aerodynamic'})

class PerformanceRequirementConfigurationsType(ComplexBaseType):
    """CPACS 3.5.1 performanceRequirementConfigurationsType. """
    default_configuration_uid: Optional[StringUIDBaseType] = Field(default=None, alias='defaultConfigurationUID', json_schema_extra={"xml_kind": "element", "xml_name": 'defaultConfigurationUID'})
    specific_configuration_ui_ds: Optional[SpecificConfigurationUIDsType] = Field(default=None, alias='specificConfigurationUIDs', json_schema_extra={"xml_kind": "element", "xml_name": 'specificConfigurationUIDs'})

class PerformanceRequirementsType(ComplexBaseType):
    """CPACS 3.5.1 performanceRequirementsType. """
    flight_performance_requirements: Optional[FlightPerformanceRequirementsType] = Field(default=None, alias='flightPerformanceRequirements', json_schema_extra={"xml_kind": "element", "xml_name": 'flightPerformanceRequirements'})
    controllability_requirements: Optional[ControllabilityReqsType] = Field(default=None, alias='controllabilityRequirements', json_schema_extra={"xml_kind": "element", "xml_name": 'controllabilityRequirements'})
    trim_requirements: Optional[TrimRequirementsType] = Field(default=None, alias='trimRequirements', json_schema_extra={"xml_kind": "element", "xml_name": 'trimRequirements'})

class PerformanceTargetsGlobalType(ComplexBaseType):
    """CPACS 3.5.1 performanceTargetsGlobalType. """
    cruise_mach: Optional[RequirementType] = Field(default=None, alias='cruiseMach', json_schema_extra={"xml_kind": "element", "xml_name": 'cruiseMach'})
    maximum_operating_velocity: Optional[RequirementType] = Field(default=None, alias='maximumOperatingVelocity', json_schema_extra={"xml_kind": "element", "xml_name": 'maximumOperatingVelocity'})
    maximum_operating_mach: Optional[RequirementType] = Field(default=None, alias='maximumOperatingMach', json_schema_extra={"xml_kind": "element", "xml_name": 'maximumOperatingMach'})
    initial_cruise_altitude: Optional[RequirementType] = Field(default=None, alias='initialCruiseAltitude', json_schema_extra={"xml_kind": "element", "xml_name": 'initialCruiseAltitude'})
    time_to_climb: Optional[RequirementType] = Field(default=None, alias='timeToClimb', json_schema_extra={"xml_kind": "element", "xml_name": 'timeToClimb'})
    max_operating_altitude: Optional[RequirementType] = Field(default=None, alias='maxOperatingAltitude', json_schema_extra={"xml_kind": "element", "xml_name": 'maxOperatingAltitude'})
    approach_speed: Optional[RequirementType] = Field(default=None, alias='approachSpeed', json_schema_extra={"xml_kind": "element", "xml_name": 'approachSpeed'})

class PhaseMassFlowTrajectoryType(ComplexBaseType):
    """CPACS 3.5.1 phaseMassFlowTrajectoryType. """
    pressure: DoubleVectorBaseType = Field(..., alias='pressure', json_schema_extra={"xml_kind": "element", "xml_name": 'pressure'})
    temperature: DoubleVectorBaseType = Field(..., alias='temperature', json_schema_extra={"xml_kind": "element", "xml_name": 'temperature'})
    mass_composition: Optional[MassCompositionType] = Field(default=None, alias='massComposition', json_schema_extra={"xml_kind": "element", "xml_name": 'massComposition'})

class PhaseMassFlowType(ComplexBaseType):
    """CPACS 3.5.1 phaseMassFlowType. """
    pressure: DoubleBaseType = Field(..., alias='pressure', json_schema_extra={"xml_kind": "element", "xml_name": 'pressure'})
    temperature: DoubleBaseType = Field(..., alias='temperature', json_schema_extra={"xml_kind": "element", "xml_name": 'temperature'})
    mass_composition: Optional[MassCompositionType] = Field(default=None, alias='massComposition', json_schema_extra={"xml_kind": "element", "xml_name": 'massComposition'})

class PintleStrutsType(CPACSBaseModel):
    """CPACS 3.5.1 pintleStrutsType. Pintle strut(s) (Assumption: one end of the strut will connect to the main strut and the other end will be given as endPoint)"""
    pintle_strut: List[StrutAssemblyType] = Field(default_factory=list, alias='pintleStrut', json_schema_extra={"xml_kind": "element", "xml_name": 'pintleStrut'})

class PistonType(ComplexBaseType):
    """CPACS 3.5.1 pistonType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    length: DoubleBaseType = Field(..., alias='length', json_schema_extra={"xml_kind": "element", "xml_name": 'length'})
    strut_properties: StrutPropertiesType = Field(..., alias='strutProperties', json_schema_extra={"xml_kind": "element", "xml_name": 'strutProperties'})
    max_spring_deflection: DoubleBaseType = Field(..., alias='maxSpringDeflection', json_schema_extra={"xml_kind": "element", "xml_name": 'maxSpringDeflection'})
    compressed_external_length: DoubleBaseType = Field(..., alias='compressedExternalLength', json_schema_extra={"xml_kind": "element", "xml_name": 'compressedExternalLength'})

class PlasticityCurvePointType(ComplexBaseType):
    """CPACS 3.5.1 plasticityCurvePointType. """
    tangent_modulus: DoubleBaseType = Field(..., alias='tangentModulus', json_schema_extra={"xml_kind": "element", "xml_name": 'tangentModulus'})
    true_stress: DoubleBaseType = Field(..., alias='trueStress', json_schema_extra={"xml_kind": "element", "xml_name": 'trueStress'})

class PlasticityCurvePointsType(CPACSBaseModel):
    """CPACS 3.5.1 plasticityCurvePointsType. """
    plasticity_curve_point: List[PlasticityCurvePointType] = Field(default_factory=list, alias='plasticityCurvePoint', json_schema_extra={"xml_kind": "element", "xml_name": 'plasticityCurvePoint'})

class PlasticityCurveType(ComplexBaseType):
    """CPACS 3.5.1 plasticityCurveType. """
    name: Optional[StringBaseType] = Field(default=None, alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    strain_rate: Optional[DoubleBaseType] = Field(default=None, alias='strainRate', json_schema_extra={"xml_kind": "element", "xml_name": 'strainRate'})
    plasticity_curve_points: Optional[PlasticityCurvePointsType] = Field(default=None, alias='plasticityCurvePoints', json_schema_extra={"xml_kind": "element", "xml_name": 'plasticityCurvePoints'})
    plastic_elimination_strain: Optional[DoubleBaseType] = Field(default=None, alias='plasticEliminationStrain', json_schema_extra={"xml_kind": "element", "xml_name": 'plasticEliminationStrain'})

class PlasticityCurvesType(ComplexBaseType):
    """CPACS 3.5.1 plasticityCurvesType. Plastification curve incl. element elimination (isotropic materials). The data may be used to describe the plastic behavior of isotropic materials in non-linear analysis, such as c"""
    plasticity_curve: List[PlasticityCurveType] = Field(default_factory=list, alias='plasticityCurve', json_schema_extra={"xml_kind": "element", "xml_name": 'plasticityCurve'})

class PointAbsRelType(ComplexBaseType):
    """CPACS 3.5.1 pointAbsRelType. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    ref_type: Optional[Literal['absGlobal', 'absLocal']] = Field(default='absLocal', alias='refType', json_schema_extra={"xml_kind": "attribute", "xml_name": 'refType'})
    x: Optional[DoubleBaseType] = Field(default=None, alias='x', json_schema_extra={"xml_kind": "element", "xml_name": 'x'})
    y: Optional[DoubleBaseType] = Field(default=None, alias='y', json_schema_extra={"xml_kind": "element", "xml_name": 'y'})
    z: Optional[DoubleBaseType] = Field(default=None, alias='z', json_schema_extra={"xml_kind": "element", "xml_name": 'z'})

class PointConstraintType(ComplexBaseType):
    """CPACS 3.5.1 pointConstraintType. """
    x: Optional[DoubleConstraintBaseType] = Field(default=None, alias='x', json_schema_extra={"xml_kind": "element", "xml_name": 'x'})
    y: Optional[DoubleConstraintBaseType] = Field(default=None, alias='y', json_schema_extra={"xml_kind": "element", "xml_name": 'y'})
    z: Optional[DoubleConstraintBaseType] = Field(default=None, alias='z', json_schema_extra={"xml_kind": "element", "xml_name": 'z'})

class PointListRelXYZVectorType(ComplexBaseType):
    """CPACS 3.5.1 pointListRelXYZVectorType. """
    r_x: StringVectorBaseType = Field(..., alias='rX', json_schema_extra={"xml_kind": "element", "xml_name": 'rX'})
    r_y: StringVectorBaseType = Field(..., alias='rY', json_schema_extra={"xml_kind": "element", "xml_name": 'rY'})
    r_z: StringVectorBaseType = Field(..., alias='rZ', json_schema_extra={"xml_kind": "element", "xml_name": 'rZ'})

class PointListType(ComplexBaseType):
    """CPACS 3.5.1 pointListType. """
    point: List[PointType] = Field(default_factory=list, alias='point', json_schema_extra={"xml_kind": "element", "xml_name": 'point'})

class PointListXYType(ComplexBaseType):
    """CPACS 3.5.1 pointListXYType. """
    point: List[PointXYType] = Field(default_factory=list, alias='point', json_schema_extra={"xml_kind": "element", "xml_name": 'point'})

class PointListXYVectorType(ComplexBaseType):
    """CPACS 3.5.1 pointListXYVectorType. """
    x: StringVectorBaseType = Field(..., alias='x', json_schema_extra={"xml_kind": "element", "xml_name": 'x'})
    y: StringVectorBaseType = Field(..., alias='y', json_schema_extra={"xml_kind": "element", "xml_name": 'y'})

class PointPerformanceConstraintsType(ComplexBaseType):
    """CPACS 3.5.1 pointPerformanceConstraintsType. """
    calibrated_air_speed: Optional[DoubleConstraintBaseType] = Field(default=None, alias='calibratedAirSpeed', json_schema_extra={"xml_kind": "element", "xml_name": 'calibratedAirSpeed'})
    mach_number: Optional[DoubleConstraintBaseType] = Field(default=None, alias='machNumber', json_schema_extra={"xml_kind": "element", "xml_name": 'machNumber'})
    climb_angle: Optional[DoubleConstraintBaseType] = Field(default=None, alias='climbAngle', json_schema_extra={"xml_kind": "element", "xml_name": 'climbAngle'})
    rate_of_climb: Optional[DoubleConstraintBaseType] = Field(default=None, alias='rateOfClimb', json_schema_extra={"xml_kind": "element", "xml_name": 'rateOfClimb'})
    rate_of_turn: Optional[DoubleConstraintBaseType] = Field(default=None, alias='rateOfTurn', json_schema_extra={"xml_kind": "element", "xml_name": 'rateOfTurn'})
    thrust_setting: Optional[DoubleConstraintBaseType] = Field(default=None, alias='thrustSetting', json_schema_extra={"xml_kind": "element", "xml_name": 'thrustSetting'})
    acceleration: Optional[DoubleConstraintBaseType] = Field(default=None, alias='acceleration', json_schema_extra={"xml_kind": "element", "xml_name": 'acceleration'})
    duration: Optional[DoubleConstraintBaseType] = Field(default=None, alias='duration', json_schema_extra={"xml_kind": "element", "xml_name": 'duration'})
    angle_of_attack: Optional[DoubleConstraintBaseType] = Field(default=None, alias='angleOfAttack', json_schema_extra={"xml_kind": "element", "xml_name": 'angleOfAttack'})
    altitude: Optional[DoubleConstraintBaseType] = Field(default=None, alias='altitude', json_schema_extra={"xml_kind": "element", "xml_name": 'altitude'})

class PointPerformanceDefinitionType(ComplexBaseType):
    """CPACS 3.5.1 pointPerformanceDefinitionType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    segment_uid: Optional[StringUIDBaseType] = Field(default=None, alias='segmentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'segmentUID'})
    mass_fraction: Optional[DoubleBaseType] = Field(default=None, alias='massFraction', json_schema_extra={"xml_kind": "element", "xml_name": 'massFraction'})
    fuel_fraction: Optional[DoubleBaseType] = Field(default=None, alias='fuelFraction', json_schema_extra={"xml_kind": "element", "xml_name": 'fuelFraction'})
    type_of_point_performance: PointPerformanceDefinitionTypeTypeOfPointPerformanceInline = Field(..., alias='typeOfPointPerformance', json_schema_extra={"xml_kind": "element", "xml_name": 'typeOfPointPerformance'})
    constraints: Optional[PointPerformanceConstraintsType] = Field(default=None, alias='constraints', json_schema_extra={"xml_kind": "element", "xml_name": 'constraints'})
    requirements: Optional[PointPerformanceRequirementsType] = Field(default=None, alias='requirements', json_schema_extra={"xml_kind": "element", "xml_name": 'requirements'})
    environment: Optional[EnvironmentType] = Field(default=None, alias='environment', json_schema_extra={"xml_kind": "element", "xml_name": 'environment'})

class PointPerformanceDefinitionsType(ComplexBaseType):
    """CPACS 3.5.1 pointPerformanceDefinitionsType. """
    point_performance_definition: List[PointPerformanceDefinitionType] = Field(default_factory=list, alias='pointPerformanceDefinition', json_schema_extra={"xml_kind": "element", "xml_name": 'pointPerformanceDefinition'})

class PointPerformanceRequirementsType(ComplexBaseType):
    """CPACS 3.5.1 pointPerformanceRequirementsType. """
    sustained_load_factor: Optional[DoubleBaseType] = Field(default=None, alias='sustainedLoadFactor', json_schema_extra={"xml_kind": "element", "xml_name": 'sustainedLoadFactor'})
    instantaneous_load_factor: Optional[DoubleBaseType] = Field(default=None, alias='instantaneousLoadFactor', json_schema_extra={"xml_kind": "element", "xml_name": 'instantaneousLoadFactor'})
    specific_excess_power: Optional[DoubleBaseType] = Field(default=None, alias='specificExcessPower', json_schema_extra={"xml_kind": "element", "xml_name": 'specificExcessPower'})
    roll_rate: Optional[DoubleBaseType] = Field(default=None, alias='rollRate', json_schema_extra={"xml_kind": "element", "xml_name": 'rollRate'})
    roll_acceleration_onset: Optional[DoubleBaseType] = Field(default=None, alias='rollAccelerationOnset', json_schema_extra={"xml_kind": "element", "xml_name": 'rollAccelerationOnset'})
    roll_acceleration_stop: Optional[DoubleBaseType] = Field(default=None, alias='rollAccelerationStop', json_schema_extra={"xml_kind": "element", "xml_name": 'rollAccelerationStop'})

class PointType(ComplexBaseType):
    """CPACS 3.5.1 pointType. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    x: Optional[DoubleBaseType] = Field(default=None, alias='x', json_schema_extra={"xml_kind": "element", "xml_name": 'x'})
    y: Optional[DoubleBaseType] = Field(default=None, alias='y', json_schema_extra={"xml_kind": "element", "xml_name": 'y'})
    z: Optional[DoubleBaseType] = Field(default=None, alias='z', json_schema_extra={"xml_kind": "element", "xml_name": 'z'})

class PointXType(ComplexBaseType):
    """CPACS 3.5.1 pointXType. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    x: DoubleBaseType = Field(..., alias='x', json_schema_extra={"xml_kind": "element", "xml_name": 'x'})

class PointXYType(ComplexBaseType):
    """CPACS 3.5.1 pointXYType. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    x: DoubleBaseType = Field(..., alias='x', json_schema_extra={"xml_kind": "element", "xml_name": 'x'})
    y: DoubleBaseType = Field(..., alias='y', json_schema_extra={"xml_kind": "element", "xml_name": 'y'})

class PointXYZType(ComplexBaseType):
    """CPACS 3.5.1 pointXYZType. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    x: DoubleBaseType = Field(..., alias='x', json_schema_extra={"xml_kind": "element", "xml_name": 'x'})
    y: DoubleBaseType = Field(..., alias='y', json_schema_extra={"xml_kind": "element", "xml_name": 'y'})
    z: DoubleBaseType = Field(..., alias='z', json_schema_extra={"xml_kind": "element", "xml_name": 'z'})

class PointXZType(ComplexBaseType):
    """CPACS 3.5.1 pointXZType. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    x: DoubleBaseType = Field(..., alias='x', json_schema_extra={"xml_kind": "element", "xml_name": 'x'})
    z: DoubleBaseType = Field(..., alias='z', json_schema_extra={"xml_kind": "element", "xml_name": 'z'})

class PointYType(ComplexBaseType):
    """CPACS 3.5.1 pointYType. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    y: DoubleBaseType = Field(..., alias='y', json_schema_extra={"xml_kind": "element", "xml_name": 'y'})

class PointYZType(ComplexBaseType):
    """CPACS 3.5.1 pointYZType. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    y: DoubleBaseType = Field(..., alias='y', json_schema_extra={"xml_kind": "element", "xml_name": 'y'})
    z: DoubleBaseType = Field(..., alias='z', json_schema_extra={"xml_kind": "element", "xml_name": 'z'})

class PointZType(ComplexBaseType):
    """CPACS 3.5.1 pointZType. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    z: DoubleBaseType = Field(..., alias='z', json_schema_extra={"xml_kind": "element", "xml_name": 'z'})

class PositioningType(ComplexBaseType):
    """CPACS 3.5.1 positioningType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    length: DoubleBaseType = Field(..., alias='length', json_schema_extra={"xml_kind": "element", "xml_name": 'length'})
    sweep_angle: DoubleBaseType = Field(..., alias='sweepAngle', json_schema_extra={"xml_kind": "element", "xml_name": 'sweepAngle'})
    dihedral_angle: DoubleBaseType = Field(..., alias='dihedralAngle', json_schema_extra={"xml_kind": "element", "xml_name": 'dihedralAngle'})
    from_section_uid: Optional[StringUIDBaseType] = Field(default=None, alias='fromSectionUID', json_schema_extra={"xml_kind": "element", "xml_name": 'fromSectionUID'})
    to_section_uid: StringUIDBaseType = Field(..., alias='toSectionUID', json_schema_extra={"xml_kind": "element", "xml_name": 'toSectionUID'})

class PositioningsType(ComplexBaseType):
    """CPACS 3.5.1 positioningsType. """
    positioning: List[PositioningType] = Field(default_factory=list, alias='positioning', json_schema_extra={"xml_kind": "element", "xml_name": 'positioning'})

class PowerBreakdownSpecificationType(ComplexBaseType):
    """CPACS 3.5.1 powerBreakdownSpecificationType. """
    altitude: Optional[DoubleBaseType] = Field(default=None, alias='altitude', json_schema_extra={"xml_kind": "element", "xml_name": 'altitude'})
    mach_number: Optional[DoubleBaseType] = Field(default=None, alias='machNumber', json_schema_extra={"xml_kind": "element", "xml_name": 'machNumber'})
    calibrated_air_speed: Optional[DoubleBaseType] = Field(default=None, alias='calibratedAirSpeed', json_schema_extra={"xml_kind": "element", "xml_name": 'calibratedAirSpeed'})
    true_air_speed: Optional[DoubleBaseType] = Field(default=None, alias='trueAirSpeed', json_schema_extra={"xml_kind": "element", "xml_name": 'trueAirSpeed'})
    environment: Optional[EnvironmentType] = Field(default=None, alias='environment', json_schema_extra={"xml_kind": "element", "xml_name": 'environment'})
    flight_point_uid: Optional[StringUIDBaseType] = Field(default=None, alias='flightPointUID', json_schema_extra={"xml_kind": "element", "xml_name": 'flightPointUID'})
    configuration: Optional[ConfigurationType] = Field(default=None, alias='configuration', json_schema_extra={"xml_kind": "element", "xml_name": 'configuration'})

class PowerBreakdownsType(ComplexBaseType):
    """CPACS 3.5.1 powerBreakdownsType. """
    static_cases: Optional[StaticCasesType] = Field(default=None, alias='staticCases', json_schema_extra={"xml_kind": "element", "xml_name": 'staticCases'})
    transient_cases: Optional[TransientCasesType] = Field(default=None, alias='transientCases', json_schema_extra={"xml_kind": "element", "xml_name": 'transientCases'})

class PowerFlowBaseType(ComplexBaseType):
    """CPACS 3.5.1 powerFlowBaseType. """
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    connection_uid: StringUIDBaseType = Field(..., alias='connectionUID', json_schema_extra={"xml_kind": "element", "xml_name": 'connectionUID'})

class PowerFlowTrajectoryType(PowerFlowBaseType):
    """CPACS 3.5.1 powerFlowTrajectoryType. """
    mass_flow: Optional[MassFlowTrajectoryType] = Field(default=None, alias='massFlow', json_schema_extra={"xml_kind": "element", "xml_name": 'massFlow'})
    heat_flow: Optional[HeatFlowTrajectoryType] = Field(default=None, alias='heatFlow', json_schema_extra={"xml_kind": "element", "xml_name": 'heatFlow'})
    electric_power: Optional[ElectricPowerTrajectoryType] = Field(default=None, alias='electricPower', json_schema_extra={"xml_kind": "element", "xml_name": 'electricPower'})
    mechanical_power: Optional[MechanicalPowerTrajectoryType] = Field(default=None, alias='mechanicalPower', json_schema_extra={"xml_kind": "element", "xml_name": 'mechanicalPower'})

class PowerFlowType(PowerFlowBaseType):
    """CPACS 3.5.1 powerFlowType. """
    mass_flow: Optional[MassFlowType] = Field(default=None, alias='massFlow', json_schema_extra={"xml_kind": "element", "xml_name": 'massFlow'})
    heat_flow: Optional[HeatFlowType] = Field(default=None, alias='heatFlow', json_schema_extra={"xml_kind": "element", "xml_name": 'heatFlow'})
    electric_power: Optional[ElectricPowerType] = Field(default=None, alias='electricPower', json_schema_extra={"xml_kind": "element", "xml_name": 'electricPower'})
    mechanical_power: Optional[MechanicalPowerType] = Field(default=None, alias='mechanicalPower', json_schema_extra={"xml_kind": "element", "xml_name": 'mechanicalPower'})

class PressureBulkheadAssemblyPositionType(ComplexBaseType):
    """CPACS 3.5.1 pressureBulkheadAssemblyPositionType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    frame_uid: StringUIDBaseType = Field(..., alias='frameUID', json_schema_extra={"xml_kind": "element", "xml_name": 'frameUID'})
    pressure_bulkhead_element_uid: StringUIDBaseType = Field(..., alias='pressureBulkheadElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'pressureBulkheadElementUID'})

class PressureBulkheadAssemblyType(ComplexBaseType):
    """CPACS 3.5.1 pressureBulkheadAssemblyType. """
    pressure_bulkhead: List[PressureBulkheadAssemblyPositionType] = Field(default_factory=list, alias='pressureBulkhead', json_schema_extra={"xml_kind": "element", "xml_name": 'pressureBulkhead'})

class PressureBulkheadType(ComplexBaseType):
    """CPACS 3.5.1 pressureBulkheadType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: Optional[StringBaseType] = Field(default=None, alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    sheet_element_uid: StringUIDBaseType = Field(..., alias='sheetElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'sheetElementUID'})
    reinforcement_number_vertical: Optional[IntegerBaseType] = Field(default=None, alias='reinforcementNumberVertical', json_schema_extra={"xml_kind": "element", "xml_name": 'reinforcementNumberVertical'})
    structural_element_vertical_uid: Optional[StringUIDBaseType] = Field(default=None, alias='structuralElementVerticalUID', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralElementVerticalUID'})
    reinforcement_number_horizontal: Optional[IntegerBaseType] = Field(default=None, alias='reinforcementNumberHorizontal', json_schema_extra={"xml_kind": "element", "xml_name": 'reinforcementNumberHorizontal'})
    structural_element_horizontal_uid: Optional[StringUIDBaseType] = Field(default=None, alias='structuralElementHorizontalUID', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralElementHorizontalUID'})
    bulkhead_calotte_radius_at_frame: Optional[DoubleBaseType] = Field(default=None, alias='bulkheadCalotteRadiusAtFrame', json_schema_extra={"xml_kind": "element", "xml_name": 'bulkheadCalotteRadiusAtFrame'})
    max_flection_depth: Optional[DoubleBaseType] = Field(default=None, alias='maxFlectionDepth', json_schema_extra={"xml_kind": "element", "xml_name": 'maxFlectionDepth'})
    reinforcement_number_radial: Optional[IntegerBaseType] = Field(default=None, alias='reinforcementNumberRadial', json_schema_extra={"xml_kind": "element", "xml_name": 'reinforcementNumberRadial'})
    structural_element_radial_uid: Optional[StringUIDBaseType] = Field(default=None, alias='structuralElementRadialUID', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralElementRadialUID'})

class PressureBulkheadsType(ComplexBaseType):
    """CPACS 3.5.1 pressureBulkheadsType. """
    pressure_bulkhead: List[PressureBulkheadType] = Field(default_factory=list, alias='pressureBulkhead', json_schema_extra={"xml_kind": "element", "xml_name": 'pressureBulkhead'})

class ProfileBasedStructuralElementType(ComplexBaseType):
    """CPACS 3.5.1 profileBasedStructuralElementType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: Optional[StringBaseType] = Field(default=None, alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    sheet_properties: List[MaterialDefinitionForProfileBasedType] = Field(default_factory=list, alias='sheetProperties', json_schema_extra={"xml_kind": "element", "xml_name": 'sheetProperties'})
    structural_profile_uid: Optional[StringUIDBaseType] = Field(default=None, alias='structuralProfileUID', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralProfileUID'})
    point_properties: List[MaterialDefinitionForProfileBasedPointType] = Field(default_factory=list, alias='pointProperties', json_schema_extra={"xml_kind": "element", "xml_name": 'pointProperties'})
    reference_point_uid: Optional[StringUIDBaseType] = Field(default=None, alias='referencePointUID', json_schema_extra={"xml_kind": "element", "xml_name": 'referencePointUID'})
    standard_profile_type: Optional[ProfileBasedStructuralElementTypeStandardProfileTypeInline] = Field(default=None, alias='standardProfileType', json_schema_extra={"xml_kind": "element", "xml_name": 'standardProfileType'})
    global_beam_properties: Optional[GlobalBeamPropertiesType] = Field(default=None, alias='globalBeamProperties', json_schema_extra={"xml_kind": "element", "xml_name": 'globalBeamProperties'})
    transformation: Optional[Transformation2DType] = Field(default=None, alias='transformation', json_schema_extra={"xml_kind": "element", "xml_name": 'transformation'})

class ProfileBasedStructuralElementsType(ComplexBaseType):
    """CPACS 3.5.1 profileBasedStructuralElementsType. """
    profile_based_structural_element: List[ProfileBasedStructuralElementType] = Field(default_factory=list, alias='profileBasedStructuralElement', json_schema_extra={"xml_kind": "element", "xml_name": 'profileBasedStructuralElement'})

class ProfileGeometry2DType(ComplexBaseType):
    """CPACS 3.5.1 profileGeometry2DType. """
    symmetry: Optional[Literal['none', 'inherit', 'x-axis', 'y-axis']] = Field(default=None, alias='symmetry', json_schema_extra={"xml_kind": "attribute", "xml_name": 'symmetry'})
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    point_list: Optional[PointListXYVectorType] = Field(default=None, alias='pointList', json_schema_extra={"xml_kind": "element", "xml_name": 'pointList'})
    cst2_d: Optional[Cst2DType] = Field(default=None, alias='cst2D', json_schema_extra={"xml_kind": "element", "xml_name": 'cst2D'})

class ProfileGeometryType(ComplexBaseType):
    """CPACS 3.5.1 profileGeometryType. """
    symmetry: Optional[SymmetryXyXzYzType] = Field(default=None, alias='symmetry', json_schema_extra={"xml_kind": "attribute", "xml_name": 'symmetry'})
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    point_list: Optional[CurvePointListXYZType] = Field(default=None, alias='pointList', json_schema_extra={"xml_kind": "element", "xml_name": 'pointList'})
    cst2_d: Optional[Cst2DType] = Field(default=None, alias='cst2D', json_schema_extra={"xml_kind": "element", "xml_name": 'cst2D'})
    standard_profile: Optional[StandardProfileType] = Field(default=None, alias='standardProfile', json_schema_extra={"xml_kind": "element", "xml_name": 'standardProfile'})

class ProfilesType(ComplexBaseType):
    """CPACS 3.5.1 profilesType. """
    fuselage_profiles: Optional[FuselageProfilesType] = Field(default=None, alias='fuselageProfiles', json_schema_extra={"xml_kind": "element", "xml_name": 'fuselageProfiles'})
    wing_airfoils: Optional[WingAirfoilsType] = Field(default=None, alias='wingAirfoils', json_schema_extra={"xml_kind": "element", "xml_name": 'wingAirfoils'})
    guide_curves: Optional[GuideCurveProfilesType] = Field(default=None, alias='guideCurves', json_schema_extra={"xml_kind": "element", "xml_name": 'guideCurves'})
    rotor_airfoils: Optional[RotorAirfoilsType] = Field(default=None, alias='rotorAirfoils', json_schema_extra={"xml_kind": "element", "xml_name": 'rotorAirfoils'})
    structural_profiles: Optional[StructuralProfilesType] = Field(default=None, alias='structuralProfiles', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralProfiles'})
    nacelle_profiles: Optional[NacelleProfilesType] = Field(default=None, alias='nacelleProfiles', json_schema_extra={"xml_kind": "element", "xml_name": 'nacelleProfiles'})
    curve_profiles: Optional[CurveProfilesType] = Field(default=None, alias='curveProfiles', json_schema_extra={"xml_kind": "element", "xml_name": 'curveProfiles'})

class PylonAttachmentType(ComplexBaseType):
    """CPACS 3.5.1 pylonAttachmentType. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    material: MaterialDefinitionType = Field(..., alias='material', json_schema_extra={"xml_kind": "element", "xml_name": 'material'})
    structural_profile_uid: Optional[StringUIDBaseType] = Field(default=None, alias='structuralProfileUID', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralProfileUID'})

class PylonAttachmentsType(ComplexBaseType):
    """CPACS 3.5.1 pylonAttachmentsType. """
    front_attachment: List[PylonAttachmentType] = Field(default_factory=list, alias='frontAttachment', json_schema_extra={"xml_kind": "element", "xml_name": 'frontAttachment'})
    rear_attachment: List[PylonAttachmentType] = Field(default_factory=list, alias='rearAttachment', json_schema_extra={"xml_kind": "element", "xml_name": 'rearAttachment'})

class PylonBoxType(ComplexBaseType):
    """CPACS 3.5.1 pylonBoxType. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    inner_side_shell: PylonShellType = Field(..., alias='innerSideShell', json_schema_extra={"xml_kind": "element", "xml_name": 'innerSideShell'})
    outer_side_shell: PylonShellType = Field(..., alias='outerSideShell', json_schema_extra={"xml_kind": "element", "xml_name": 'outerSideShell'})
    lower_shell: PylonShellType = Field(..., alias='lowerShell', json_schema_extra={"xml_kind": "element", "xml_name": 'lowerShell'})
    upper_shell: PylonShellType = Field(..., alias='upperShell', json_schema_extra={"xml_kind": "element", "xml_name": 'upperShell'})
    ribs_definitions: Optional[PylonRibsDefinitionsType] = Field(default=None, alias='ribsDefinitions', json_schema_extra={"xml_kind": "element", "xml_name": 'ribsDefinitions'})

class PylonPinType(ComplexBaseType):
    """CPACS 3.5.1 pylonPinType. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    first_attachment_uid: StringUIDBaseType = Field(..., alias='firstAttachmentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'firstAttachmentUID'})
    second_attachment_uid: StringUIDBaseType = Field(..., alias='secondAttachmentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'secondAttachmentUID'})
    rel_position: PointXYZType = Field(..., alias='relPosition', json_schema_extra={"xml_kind": "element", "xml_name": 'relPosition'})
    orientation: Optional[PointYZType] = Field(default=None, alias='orientation', json_schema_extra={"xml_kind": "element", "xml_name": 'orientation'})
    blocked_dof: Optional[PointXYZType] = Field(default=None, alias='blockedDOF', json_schema_extra={"xml_kind": "element", "xml_name": 'blockedDOF'})
    bolt: Optional[StrutType] = Field(default=None, alias='bolt', json_schema_extra={"xml_kind": "element", "xml_name": 'bolt'})

class PylonPinsType(ComplexBaseType):
    """CPACS 3.5.1 pylonPinsType. """
    pylon_pin: List[PylonPinType] = Field(default_factory=list, alias='pylonPin', json_schema_extra={"xml_kind": "element", "xml_name": 'pylonPin'})

class PylonRibsDefinitionType(ComplexBaseType):
    """CPACS 3.5.1 pylonRibsDefinitionType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: Optional[StringBaseType] = Field(default=None, alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    rib_cross_section: Optional[WingRibCrossSectionType] = Field(default=None, alias='ribCrossSection', json_schema_extra={"xml_kind": "element", "xml_name": 'ribCrossSection'})
    ribs_positioning: Optional[PylonRibsPositioningType] = Field(default=None, alias='ribsPositioning', json_schema_extra={"xml_kind": "element", "xml_name": 'ribsPositioning'})

class PylonRibsDefinitionsType(ComplexBaseType):
    """CPACS 3.5.1 pylonRibsDefinitionsType. """
    ribs_definition: PylonRibsDefinitionType = Field(..., alias='ribsDefinition', json_schema_extra={"xml_kind": "element", "xml_name": 'ribsDefinition'})

class PylonRibsPositioningType(ComplexBaseType):
    """CPACS 3.5.1 pylonRibsPositioningType. """
    rel_depth_start: DoubleBaseType = Field(..., alias='relDepthStart', json_schema_extra={"xml_kind": "element", "xml_name": 'relDepthStart'})
    rel_depth_end: DoubleBaseType = Field(..., alias='relDepthEnd', json_schema_extra={"xml_kind": "element", "xml_name": 'relDepthEnd'})
    rib_rotation: Optional[PointYType] = Field(default=None, alias='ribRotation', json_schema_extra={"xml_kind": "element", "xml_name": 'ribRotation'})
    spacing: Optional[DoubleBaseType] = Field(default=None, alias='spacing', json_schema_extra={"xml_kind": "element", "xml_name": 'spacing'})
    number_of_ribs: Optional[IntegerBaseType] = Field(default=None, alias='numberOfRibs', json_schema_extra={"xml_kind": "element", "xml_name": 'numberOfRibs'})
    rib_crossing_behaviour: PylonRibsPositioningTypeRibCrossingBehaviourInline = Field(..., alias='ribCrossingBehaviour', json_schema_extra={"xml_kind": "element", "xml_name": 'ribCrossingBehaviour'})

class PylonShackleType(ComplexBaseType):
    """CPACS 3.5.1 pylonShackleType. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    material: MaterialDefinitionType = Field(..., alias='material', json_schema_extra={"xml_kind": "element", "xml_name": 'material'})
    structural_profile_uid: Optional[StringUIDBaseType] = Field(default=None, alias='structuralProfileUID', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralProfileUID'})

class PylonShacklesType(ComplexBaseType):
    """CPACS 3.5.1 pylonShacklesType. """
    front_attachment_shackle: List[PylonShackleType] = Field(default_factory=list, alias='frontAttachmentShackle', json_schema_extra={"xml_kind": "element", "xml_name": 'frontAttachmentShackle'})
    rear_attachment_shackle: List[PylonShackleType] = Field(default_factory=list, alias='rearAttachmentShackle', json_schema_extra={"xml_kind": "element", "xml_name": 'rearAttachmentShackle'})

class PylonShellType(ComplexBaseType):
    """CPACS 3.5.1 pylonShellType. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    transformation: Optional[TransformationType] = Field(default=None, alias='transformation', json_schema_extra={"xml_kind": "element", "xml_name": 'transformation'})
    structural_profile_uid: Optional[StringUIDBaseType] = Field(default=None, alias='structuralProfileUID', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralProfileUID'})
    material: Optional[MaterialDefinitionType] = Field(default=None, alias='material', json_schema_extra={"xml_kind": "element", "xml_name": 'material'})

class PylonStructureType(ComplexBaseType):
    """CPACS 3.5.1 pylonStructureType. """
    pylon_box: Optional[PylonBoxType] = Field(default=None, alias='pylonBox', json_schema_extra={"xml_kind": "element", "xml_name": 'pylonBox'})
    front_pyramid: Optional[PylonShellType] = Field(default=None, alias='frontPyramid', json_schema_extra={"xml_kind": "element", "xml_name": 'frontPyramid'})
    struts: Optional[PylonStrutsType] = Field(default=None, alias='struts', json_schema_extra={"xml_kind": "element", "xml_name": 'struts'})
    pins: Optional[PylonPinsType] = Field(default=None, alias='pins', json_schema_extra={"xml_kind": "element", "xml_name": 'pins'})
    shackles: Optional[PylonShacklesType] = Field(default=None, alias='shackles', json_schema_extra={"xml_kind": "element", "xml_name": 'shackles'})
    wing_attachments: Optional[PylonAttachmentsType] = Field(default=None, alias='wingAttachments', json_schema_extra={"xml_kind": "element", "xml_name": 'wingAttachments'})
    fuselage_attachments: Optional[PylonAttachmentsType] = Field(default=None, alias='fuselageAttachments', json_schema_extra={"xml_kind": "element", "xml_name": 'fuselageAttachments'})

class PylonStrutsType(ComplexBaseType):
    """CPACS 3.5.1 pylonStrutsType. """
    drag_strut: Optional[StrutType] = Field(default=None, alias='dragStrut', json_schema_extra={"xml_kind": "element", "xml_name": 'dragStrut'})
    upper_links: Optional[UpperLinksType] = Field(default=None, alias='upperLinks', json_schema_extra={"xml_kind": "element", "xml_name": 'upperLinks'})
    tangent_links: Optional[TangentLinksType] = Field(default=None, alias='tangentLinks', json_schema_extra={"xml_kind": "element", "xml_name": 'tangentLinks'})

class RadiativeForcingType(ComplexBaseType):
    """CPACS 3.5.1 radiativeForcingType. """
    total: StringVectorBaseType = Field(..., alias='total', json_schema_extra={"xml_kind": "element", "xml_name": 'total'})
    c_o2: StringVectorBaseType = Field(..., alias='cO2', json_schema_extra={"xml_kind": "element", "xml_name": 'cO2'})
    h2_o: StringVectorBaseType = Field(..., alias='h2O', json_schema_extra={"xml_kind": "element", "xml_name": 'h2O'})
    o3: StringVectorBaseType = Field(..., alias='o3', json_schema_extra={"xml_kind": "element", "xml_name": 'o3'})
    c_h4: StringVectorBaseType = Field(..., alias='cH4', json_schema_extra={"xml_kind": "element", "xml_name": 'cH4'})
    cont: StringVectorBaseType = Field(..., alias='cont', json_schema_extra={"xml_kind": "element", "xml_name": 'cont'})
    pmo: StringVectorBaseType = Field(..., alias='pmo', json_schema_extra={"xml_kind": "element", "xml_name": 'pmo'})

class RectangleProfileType(ComplexBaseType):
    """CPACS 3.5.1 rectangleProfileType. """
    corner_radius: Optional[RectangleProfileTypeCornerRadiusInline] = Field(default=None, alias='cornerRadius', json_schema_extra={"xml_kind": "element", "xml_name": 'cornerRadius'})
    height_to_width_ratio: PosExcl0DoubleBaseType = Field(..., alias='heightToWidthRatio', json_schema_extra={"xml_kind": "element", "xml_name": 'heightToWidthRatio'})

class RecurringCostType(ComplexBaseType):
    """CPACS 3.5.1 recurringCostType. """
    production_quantity: IntegerBaseType = Field(..., alias='productionQuantity', json_schema_extra={"xml_kind": "element", "xml_name": 'productionQuantity'})
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    components: Optional[CostComponentsType] = Field(default=None, alias='components', json_schema_extra={"xml_kind": "element", "xml_name": 'components'})
    power_units: Optional[CostPowerUnitsType] = Field(default=None, alias='powerUnits', json_schema_extra={"xml_kind": "element", "xml_name": 'powerUnits'})
    systems: Optional[CostSystemsType] = Field(default=None, alias='systems', json_schema_extra={"xml_kind": "element", "xml_name": 'systems'})
    furnishings: Optional[CostFurnishingsType] = Field(default=None, alias='furnishings', json_schema_extra={"xml_kind": "element", "xml_name": 'furnishings'})
    operator_items: Optional[GenericCostType] = Field(default=None, alias='operatorItems', json_schema_extra={"xml_kind": "element", "xml_name": 'operatorItems'})
    final_assembly: Optional[GenericCostType] = Field(default=None, alias='finalAssembly', json_schema_extra={"xml_kind": "element", "xml_name": 'finalAssembly'})

class ReferenceType(ComplexBaseType):
    """CPACS 3.5.1 referenceType. """
    area: Optional[DoubleBaseType] = Field(default=None, alias='area', json_schema_extra={"xml_kind": "element", "xml_name": 'area'})
    length: Optional[DoubleBaseType] = Field(default=None, alias='length', json_schema_extra={"xml_kind": "element", "xml_name": 'length'})
    point: Optional[PointType] = Field(default=None, alias='point', json_schema_extra={"xml_kind": "element", "xml_name": 'point'})

class RelativeStrutPositionType(CPACSBaseModel):
    """CPACS 3.5.1 relativeStrutPositionType. """
    strut_uid: StringUIDBaseType = Field(..., alias='strutUID', json_schema_extra={"xml_kind": "element", "xml_name": 'strutUID'})
    relative_position: float = Field(..., alias='relativePosition', json_schema_extra={"xml_kind": "element", "xml_name": 'relativePosition'})

class ReleasedStoreType(ComplexBaseType):
    """CPACS 3.5.1 releasedStoreType. """
    u_id: StringUIDBaseType = Field(..., alias='uID', json_schema_extra={"xml_kind": "element", "xml_name": 'uID'})
    quantity: IntegerBaseType = Field(..., alias='quantity', json_schema_extra={"xml_kind": "element", "xml_name": 'quantity'})

class ReleasedStoresType(ComplexBaseType):
    """CPACS 3.5.1 releasedStoresType. """
    released_store: List[ReleasedStoreType] = Field(default_factory=list, alias='releasedStore', json_schema_extra={"xml_kind": "element", "xml_name": 'releasedStore'})

class RemainingContributionType(ComplexBaseType):
    """CPACS 3.5.1 remainingContributionType. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    type: Optional[RemainingContributionTypeTypeInline] = Field(default=None, alias='type', json_schema_extra={"xml_kind": "element", "xml_name": 'type'})
    coefficients: AeroCaseCoefficientsType = Field(..., alias='coefficients', json_schema_extra={"xml_kind": "element", "xml_name": 'coefficients'})

class RemainingContributionsType(ComplexBaseType):
    """CPACS 3.5.1 remainingContributionsType. """
    remaining_contribution: List[RemainingContributionType] = Field(default_factory=list, alias='remainingContribution', json_schema_extra={"xml_kind": "element", "xml_name": 'remainingContribution'})

class RequirementType(ComplexBaseType):
    """CPACS 3.5.1 requirementType. """
    required: DoubleBaseType = Field(..., alias='required', json_schema_extra={"xml_kind": "element", "xml_name": 'required'})
    actual: Optional[DoubleBaseType] = Field(default=None, alias='actual', json_schema_extra={"xml_kind": "element", "xml_name": 'actual'})

class RibIdentificationType(ComplexBaseType):
    """CPACS 3.5.1 ribIdentificationType. """
    rib_definition_uid: StringUIDBaseType = Field(..., alias='ribDefinitionUID', json_schema_extra={"xml_kind": "element", "xml_name": 'ribDefinitionUID'})
    rib_number: IntegerBaseType = Field(..., alias='ribNumber', json_schema_extra={"xml_kind": "element", "xml_name": 'ribNumber'})

class RibRotationType(ComplexBaseType):
    """CPACS 3.5.1 ribRotationType. """
    rib_rotation_reference: Optional[StringBaseType] = Field(default=None, alias='ribRotationReference', json_schema_extra={"xml_kind": "element", "xml_name": 'ribRotationReference'})
    z: DoubleBaseType = Field(..., alias='z', json_schema_extra={"xml_kind": "element", "xml_name": 'z'})

class RivetJointAreaAssemblyPositionType(ComplexBaseType):
    """CPACS 3.5.1 rivetJointAreaAssemblyPositionType. """
    rivet_joint_area_uid: StringUIDBaseType = Field(..., alias='rivetJointAreaUID', json_schema_extra={"xml_kind": "element", "xml_name": 'rivetJointAreaUID'})
    structural_member_uid: List[StringUIDBaseType] = Field(default_factory=list, alias='structuralMemberUID', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralMemberUID'})
    max_rivet_length: Optional[DoubleBaseType] = Field(default=None, alias='maxRivetLength', json_schema_extra={"xml_kind": "element", "xml_name": 'maxRivetLength'})

class RivetJointAreasAssemblyType(ComplexBaseType):
    """CPACS 3.5.1 rivetJointAreasAssemblyType. """
    rivet_joint_area: List[RivetJointAreaAssemblyPositionType] = Field(default_factory=list, alias='rivetJointArea', json_schema_extra={"xml_kind": "element", "xml_name": 'rivetJointArea'})

class RivetType(ComplexBaseType):
    """CPACS 3.5.1 rivetType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: Optional[StringBaseType] = Field(default=None, alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    tensile_strength: DoubleBaseType = Field(..., alias='tensileStrength', json_schema_extra={"xml_kind": "element", "xml_name": 'tensileStrength'})
    shear_strength: DoubleBaseType = Field(..., alias='shearStrength', json_schema_extra={"xml_kind": "element", "xml_name": 'shearStrength'})

class RivetsType(ComplexBaseType):
    """CPACS 3.5.1 rivetsType. """
    rivet: List[RivetType] = Field(default_factory=list, alias='rivet', json_schema_extra={"xml_kind": "element", "xml_name": 'rivet'})

class RotationCurveType(CPACSBaseModel):
    """CPACS 3.5.1 rotationCurveType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    reference_section_uid: StringUIDBaseType = Field(..., alias='referenceSectionUID', json_schema_extra={"xml_kind": "element", "xml_name": 'referenceSectionUID'})
    start_zeta: DoubleBaseType = Field(..., alias='startZeta', json_schema_extra={"xml_kind": "element", "xml_name": 'startZeta'})
    end_zeta: DoubleBaseType = Field(..., alias='endZeta', json_schema_extra={"xml_kind": "element", "xml_name": 'endZeta'})
    start_zeta_blending: DoubleBaseType = Field(..., alias='startZetaBlending', json_schema_extra={"xml_kind": "element", "xml_name": 'startZetaBlending'})
    end_zeta_blending: DoubleBaseType = Field(..., alias='endZetaBlending', json_schema_extra={"xml_kind": "element", "xml_name": 'endZetaBlending'})
    curve_profile_uid: StringUIDBaseType = Field(..., alias='curveProfileUID', json_schema_extra={"xml_kind": "element", "xml_name": 'curveProfileUID'})

class RotorAirfoilsType(ComplexBaseType):
    """CPACS 3.5.1 rotorAirfoilsType. """
    rotor_airfoil: List[ProfileGeometryType] = Field(default_factory=list, alias='rotorAirfoil', json_schema_extra={"xml_kind": "element", "xml_name": 'rotorAirfoil'})

class RotorBladeAttachmentType(ComplexBaseType):
    """CPACS 3.5.1 rotorBladeAttachmentType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: Optional[StringBaseType] = Field(default=None, alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    azimuth_angles: Optional[StringVectorBaseType] = Field(default=None, alias='azimuthAngles', json_schema_extra={"xml_kind": "element", "xml_name": 'azimuthAngles'})
    number_of_blades: Optional[IntegerBaseType] = Field(default=None, alias='numberOfBlades', json_schema_extra={"xml_kind": "element", "xml_name": 'numberOfBlades'})
    hinges: Optional[RotorHubHingesType] = Field(default=None, alias='hinges', json_schema_extra={"xml_kind": "element", "xml_name": 'hinges'})
    rotor_blade_uid: StringUIDBaseType = Field(..., alias='rotorBladeUID', json_schema_extra={"xml_kind": "element", "xml_name": 'rotorBladeUID'})

class RotorBladeAttachmentsType(ComplexBaseType):
    """CPACS 3.5.1 rotorBladeAttachmentsType. """
    rotor_blade_attachment: List[RotorBladeAttachmentType] = Field(default_factory=list, alias='rotorBladeAttachment', json_schema_extra={"xml_kind": "element", "xml_name": 'rotorBladeAttachment'})

class RotorBladesType(ComplexBaseType):
    """CPACS 3.5.1 rotorBladesType. """
    rotor_blade: List[WingType] = Field(default_factory=list, alias='rotorBlade', json_schema_extra={"xml_kind": "element", "xml_name": 'rotorBlade'})

class RotorHubHingeType(ComplexBaseType):
    """CPACS 3.5.1 rotorHubHingeType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: Optional[StringBaseType] = Field(default=None, alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    transformation: TransformationType = Field(..., alias='transformation', json_schema_extra={"xml_kind": "element", "xml_name": 'transformation'})
    type: Literal['flap', 'pitch', 'leadLag'] = Field(..., alias='type', json_schema_extra={"xml_kind": "element", "xml_name": 'type'})
    neutral_position: Optional[DoubleBaseType] = Field(default=None, alias='neutralPosition', json_schema_extra={"xml_kind": "element", "xml_name": 'neutralPosition'})
    static_stiffness: Optional[DoubleBaseType] = Field(default=None, alias='staticStiffness', json_schema_extra={"xml_kind": "element", "xml_name": 'staticStiffness'})
    dynamic_stiffness: Optional[DoubleBaseType] = Field(default=None, alias='dynamicStiffness', json_schema_extra={"xml_kind": "element", "xml_name": 'dynamicStiffness'})
    damping: Optional[DoubleBaseType] = Field(default=None, alias='damping', json_schema_extra={"xml_kind": "element", "xml_name": 'damping'})

class RotorHubHingesType(ComplexBaseType):
    """CPACS 3.5.1 rotorHubHingesType. """
    hinge: List[RotorHubHingeType] = Field(default_factory=list, alias='hinge', json_schema_extra={"xml_kind": "element", "xml_name": 'hinge'})

class RotorHubType(ComplexBaseType):
    """CPACS 3.5.1 rotorHubType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: Optional[StringBaseType] = Field(default=None, alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    type: Optional[Literal['semiRigid', 'rigid', 'articulated', 'hingeless']] = Field(default=None, alias='type', json_schema_extra={"xml_kind": "element", "xml_name": 'type'})
    rotor_blade_attachments: RotorBladeAttachmentsType = Field(..., alias='rotorBladeAttachments', json_schema_extra={"xml_kind": "element", "xml_name": 'rotorBladeAttachments'})

class RotorType(ComplexBaseType):
    """CPACS 3.5.1 rotorType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    symmetry: Optional[SymmetryXyXzYzType] = Field(default=None, alias='symmetry', json_schema_extra={"xml_kind": "attribute", "xml_name": 'symmetry'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    parent_uid: Optional[StringUIDBaseType] = Field(default=None, alias='parentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'parentUID'})
    type: Optional[Literal['mainRotor', 'tailRotor', 'fenestron', 'propeller']] = Field(default=None, alias='type', json_schema_extra={"xml_kind": "element", "xml_name": 'type'})
    nominal_rotations_per_minute: Optional[DoubleBaseType] = Field(default=None, alias='nominalRotationsPerMinute', json_schema_extra={"xml_kind": "element", "xml_name": 'nominalRotationsPerMinute'})
    transformation: TransformationType = Field(..., alias='transformation', json_schema_extra={"xml_kind": "element", "xml_name": 'transformation'})
    rotor_hub: RotorHubType = Field(..., alias='rotorHub', json_schema_extra={"xml_kind": "element", "xml_name": 'rotorHub'})

class RotorcraftAnalysesType(ComplexBaseType):
    """CPACS 3.5.1 rotorcraftAnalysesType. """
    aero_performance: Optional[AeroPerformanceRCType] = Field(default=None, alias='aeroPerformance', json_schema_extra={"xml_kind": "element", "xml_name": 'aeroPerformance'})
    pax_flow: Optional[str] = Field(default=None, alias='paxFlow', json_schema_extra={"xml_kind": "element", "xml_name": 'paxFlow'})
    aeroelastics: Optional[AeroelasticsType] = Field(default=None, alias='aeroelastics', json_schema_extra={"xml_kind": "element", "xml_name": 'aeroelastics'})
    mass_breakdown: Optional[RotorcraftMassBreakdownType] = Field(default=None, alias='massBreakdown', json_schema_extra={"xml_kind": "element", "xml_name": 'massBreakdown'})
    landing_gear_position_safety_margins: Optional[LandingGearPositionSafetyMarginsType] = Field(default=None, alias='landingGearPositionSafetyMargins', json_schema_extra={"xml_kind": "element", "xml_name": 'landingGearPositionSafetyMargins'})
    load_analysis: Optional[LoadAnalysisType] = Field(default=None, alias='loadAnalysis', json_schema_extra={"xml_kind": "element", "xml_name": 'loadAnalysis'})
    dynamic_aircraft_model: Optional[DynamicAircraftModelAnalysisType] = Field(default=None, alias='dynamicAircraftModel', json_schema_extra={"xml_kind": "element", "xml_name": 'dynamicAircraftModel'})
    weight_and_balance: Optional[WeightAndBalanceType] = Field(default=None, alias='weightAndBalance', json_schema_extra={"xml_kind": "element", "xml_name": 'weightAndBalance'})
    trajectories: Optional[TrajectoriesType] = Field(default=None, alias='trajectories', json_schema_extra={"xml_kind": "element", "xml_name": 'trajectories'})
    noise: Optional[NoiseAnalysisType] = Field(default=None, alias='noise', json_schema_extra={"xml_kind": "element", "xml_name": 'noise'})
    emission: Optional[str] = Field(default=None, alias='emission', json_schema_extra={"xml_kind": "element", "xml_name": 'emission'})

class RotorcraftGlobalType(ComplexBaseType):
    """CPACS 3.5.1 rotorcraftGlobalType. """
    pax_seats: Optional[IntegerBaseType] = Field(default=None, alias='paxSeats', json_schema_extra={"xml_kind": "element", "xml_name": 'paxSeats'})
    cargo_capacity: Optional[DoubleBaseType] = Field(default=None, alias='cargoCapacity', json_schema_extra={"xml_kind": "element", "xml_name": 'cargoCapacity'})
    mach_cruise: Optional[DoubleBaseType] = Field(default=None, alias='machCruise', json_schema_extra={"xml_kind": "element", "xml_name": 'machCruise'})
    configuration: Optional[StringBaseType] = Field(default=None, alias='configuration', json_schema_extra={"xml_kind": "element", "xml_name": 'configuration'})

class RotorcraftMassBreakdownType(ComplexBaseType):
    """CPACS 3.5.1 rotorcraftMassBreakdownType. """
    design_masses: DesignMassesType = Field(..., alias='designMasses', json_schema_extra={"xml_kind": "element", "xml_name": 'designMasses'})
    payload: MPayloadType = Field(..., alias='payload', json_schema_extra={"xml_kind": "element", "xml_name": 'payload'})
    fuel: MFuelType = Field(..., alias='fuel', json_schema_extra={"xml_kind": "element", "xml_name": 'fuel'})
    m_oem: RotorcraftMassOEMType = Field(..., alias='mOEM', json_schema_extra={"xml_kind": "element", "xml_name": 'mOEM'})

class RotorcraftMassEMType(ComplexBaseType):
    """CPACS 3.5.1 rotorcraftMassEMType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_structure: Optional[RotorcraftMassGroupLevel1Type] = Field(default=None, alias='mStructure', json_schema_extra={"xml_kind": "element", "xml_name": 'mStructure'})
    m_propulsion: Optional[RotorcraftMassGroupLevel1Type] = Field(default=None, alias='mPropulsion', json_schema_extra={"xml_kind": "element", "xml_name": 'mPropulsion'})
    m_systems_and_equipment: Optional[RotorcraftMassGroupLevel1Type] = Field(default=None, alias='mSystemsAndEquipment', json_schema_extra={"xml_kind": "element", "xml_name": 'mSystemsAndEquipment'})

class RotorcraftMassGroupLevel1Type(ComplexBaseType):
    """CPACS 3.5.1 rotorcraftMassGroupLevel1Type. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_group: List[RotorcraftMassGroupLevel2Type] = Field(default_factory=list, alias='mGroup', json_schema_extra={"xml_kind": "element", "xml_name": 'mGroup'})

class RotorcraftMassGroupLevel2Type(ComplexBaseType):
    """CPACS 3.5.1 rotorcraftMassGroupLevel2Type. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_element: List[GenericMassType] = Field(default_factory=list, alias='mElement', json_schema_extra={"xml_kind": "element", "xml_name": 'mElement'})

class RotorcraftMassOEMType(ComplexBaseType):
    """CPACS 3.5.1 rotorcraftMassOEMType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})
    m_operator_items: Optional[MOperatorItemsType] = Field(default=None, alias='mOperatorItems', json_schema_extra={"xml_kind": "element", "xml_name": 'mOperatorItems'})
    m_em: Optional[RotorcraftMassEMType] = Field(default=None, alias='mEM', json_schema_extra={"xml_kind": "element", "xml_name": 'mEM'})

class RotorcraftModelType(ComplexBaseType):
    """CPACS 3.5.1 rotorcraftModelType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    reference: Optional[ReferenceType] = Field(default=None, alias='reference', json_schema_extra={"xml_kind": "element", "xml_name": 'reference'})
    fuselages: Optional[FuselagesType] = Field(default=None, alias='fuselages', json_schema_extra={"xml_kind": "element", "xml_name": 'fuselages'})
    wings: Optional[WingsType] = Field(default=None, alias='wings', json_schema_extra={"xml_kind": "element", "xml_name": 'wings'})
    rotors: Optional[RotorsType] = Field(default=None, alias='rotors', json_schema_extra={"xml_kind": "element", "xml_name": 'rotors'})
    rotor_blades: Optional[RotorBladesType] = Field(default=None, alias='rotorBlades', json_schema_extra={"xml_kind": "element", "xml_name": 'rotorBlades'})
    engines: Optional[EnginePositionsType] = Field(default=None, alias='engines', json_schema_extra={"xml_kind": "element", "xml_name": 'engines'})
    drive_systems: Optional[DriveSystemsType] = Field(default=None, alias='driveSystems', json_schema_extra={"xml_kind": "element", "xml_name": 'driveSystems'})
    landing_gear: Optional[LandingGearType] = Field(default=None, alias='landingGear', json_schema_extra={"xml_kind": "element", "xml_name": 'landingGear'})
    systems: Optional[SystemsType] = Field(default=None, alias='systems', json_schema_extra={"xml_kind": "element", "xml_name": 'systems'})
    global_: Optional[RotorcraftGlobalType] = Field(default=None, alias='global', json_schema_extra={"xml_kind": "element", "xml_name": 'global'})
    analyses: Optional[RotorcraftAnalysesType] = Field(default=None, alias='analyses', json_schema_extra={"xml_kind": "element", "xml_name": 'analyses'})
    system_architectures: Optional[SystemArchitecturesType] = Field(default=None, alias='systemArchitectures', json_schema_extra={"xml_kind": "element", "xml_name": 'systemArchitectures'})

class RotorcraftType(ComplexBaseType):
    """CPACS 3.5.1 rotorcraftType. """
    model: List[RotorcraftModelType] = Field(default_factory=list, alias='model', json_schema_extra={"xml_kind": "element", "xml_name": 'model'})

class RotorsType(ComplexBaseType):
    """CPACS 3.5.1 rotorsType. """
    rotor: List[RotorType] = Field(default_factory=list, alias='rotor', json_schema_extra={"xml_kind": "element", "xml_name": 'rotor'})

class RunwayILSType(ComplexBaseType):
    """CPACS 3.5.1 runwayILSType. """
    antenna_position_loc: Optional[DoubleBaseType] = Field(default=None, alias='antennaPositionLOC', json_schema_extra={"xml_kind": "element", "xml_name": 'antennaPositionLOC'})
    antenna_position_gs: Optional[DoubleBaseType] = Field(default=None, alias='antennaPositionGS', json_schema_extra={"xml_kind": "element", "xml_name": 'antennaPositionGS'})
    glide_path_angle: Optional[DoubleBaseType] = Field(default=None, alias='glidePathAngle', json_schema_extra={"xml_kind": "element", "xml_name": 'glidePathAngle'})

class RunwayStartPositionType(ComplexBaseType):
    """CPACS 3.5.1 runwayStartPositionType. """
    x: Optional[DoubleBaseType] = Field(default=None, alias='x', json_schema_extra={"xml_kind": "element", "xml_name": 'x'})
    y: Optional[DoubleBaseType] = Field(default=None, alias='y', json_schema_extra={"xml_kind": "element", "xml_name": 'y'})
    z: Optional[DoubleBaseType] = Field(default=None, alias='z', json_schema_extra={"xml_kind": "element", "xml_name": 'z'})
    distance: Optional[DoubleBaseType] = Field(default=None, alias='distance', json_schema_extra={"xml_kind": "element", "xml_name": 'distance'})
    lateral_offset: Optional[DoubleBaseType] = Field(default=None, alias='lateralOffset', json_schema_extra={"xml_kind": "element", "xml_name": 'lateralOffset'})

class RunwayType(ComplexBaseType):
    """CPACS 3.5.1 runwayType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    threshold_north: DoubleBaseType = Field(..., alias='thresholdNorth', json_schema_extra={"xml_kind": "element", "xml_name": 'thresholdNorth'})
    threshold_east: DoubleBaseType = Field(..., alias='thresholdEast', json_schema_extra={"xml_kind": "element", "xml_name": 'thresholdEast'})
    threshold_elevation: DoubleBaseType = Field(..., alias='thresholdElevation', json_schema_extra={"xml_kind": "element", "xml_name": 'thresholdElevation'})
    heading: DoubleBaseType = Field(..., alias='heading', json_schema_extra={"xml_kind": "element", "xml_name": 'heading'})
    t_ora: DoubleBaseType = Field(..., alias='tORA', json_schema_extra={"xml_kind": "element", "xml_name": 'tORA'})
    l_da: DoubleBaseType = Field(..., alias='lDA', json_schema_extra={"xml_kind": "element", "xml_name": 'lDA'})
    conditions: DoubleBaseType = Field(..., alias='conditions', json_schema_extra={"xml_kind": "element", "xml_name": 'conditions'})
    i_ls: Optional[RunwayILSType] = Field(default=None, alias='iLS', json_schema_extra={"xml_kind": "element", "xml_name": 'iLS'})

class RunwaysType(ComplexBaseType):
    """CPACS 3.5.1 runwaysType. """
    runway: List[RunwayType] = Field(default_factory=list, alias='runway', json_schema_extra={"xml_kind": "element", "xml_name": 'runway'})

class SeatElementType(VehicleElementBaseType):
    """CPACS 3.5.1 seatElementType. """
    number_of_seats: Optional[PosExcl0IntBaseType] = Field(default=None, alias='numberOfSeats', json_schema_extra={"xml_kind": "element", "xml_name": 'numberOfSeats'})

class SeatElementsType(ComplexBaseType):
    """CPACS 3.5.1 seatElementsType. """
    seat_element: List[SeatElementType] = Field(default_factory=list, alias='seatElement', json_schema_extra={"xml_kind": "element", "xml_name": 'seatElement'})

class SeatModulesType(ComplexBaseType):
    """CPACS 3.5.1 seatModulesType. """
    seat_module: List[DeckComponentBaseType] = Field(default_factory=list, alias='seatModule', json_schema_extra={"xml_kind": "element", "xml_name": 'seatModule'})

class ShaftLinkedComponentsType(ComplexBaseType):
    """CPACS 3.5.1 shaftLinkedComponentsType. """
    engine_uid: List[StringUIDBaseType] = Field(default_factory=list, alias='engineUID', json_schema_extra={"xml_kind": "element", "xml_name": 'engineUID'})
    transmission_shaft_input_uid: List[StringUIDBaseType] = Field(default_factory=list, alias='transmissionShaftInputUID', json_schema_extra={"xml_kind": "element", "xml_name": 'transmissionShaftInputUID'})
    transmission_shaft_output_uid: List[StringUIDBaseType] = Field(default_factory=list, alias='transmissionShaftOutputUID', json_schema_extra={"xml_kind": "element", "xml_name": 'transmissionShaftOutputUID'})
    rotor_uid: List[StringUIDBaseType] = Field(default_factory=list, alias='rotorUID', json_schema_extra={"xml_kind": "element", "xml_name": 'rotorUID'})

class ShaftType(ComplexBaseType):
    """CPACS 3.5.1 shaftType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    linked_components: Optional[ShaftLinkedComponentsType] = Field(default=None, alias='linkedComponents', json_schema_extra={"xml_kind": "element", "xml_name": 'linkedComponents'})

class ShaftsType(ComplexBaseType):
    """CPACS 3.5.1 shaftsType. """
    shaft: List[ShaftType] = Field(default_factory=list, alias='shaft', json_schema_extra={"xml_kind": "element", "xml_name": 'shaft'})

class Sheet3DType(ComplexBaseType):
    """CPACS 3.5.1 sheet3DType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    sheet_points: SheetPointsType = Field(..., alias='sheetPoints', json_schema_extra={"xml_kind": "element", "xml_name": 'sheetPoints'})

class SheetBasedStructuralElementType(ComplexBaseType):
    """CPACS 3.5.1 sheetBasedStructuralElementType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    material_definition: MaterialDefinitionType = Field(..., alias='materialDefinition', json_schema_extra={"xml_kind": "element", "xml_name": 'materialDefinition'})

class SheetBasedStructuralElementsType(ComplexBaseType):
    """CPACS 3.5.1 sheetBasedStructuralElementsType. """
    sheet_based_structural_element: List[SheetBasedStructuralElementType] = Field(default_factory=list, alias='sheetBasedStructuralElement', json_schema_extra={"xml_kind": "element", "xml_name": 'sheetBasedStructuralElement'})

class SheetList3DType(ComplexBaseType):
    """CPACS 3.5.1 sheetList3DType. """
    sheet3_d: List[Sheet3DType] = Field(default_factory=list, alias='sheet3D', json_schema_extra={"xml_kind": "element", "xml_name": 'sheet3D'})

class SheetListType(ComplexBaseType):
    """CPACS 3.5.1 sheetListType. """
    sheet: List[SheetType] = Field(default_factory=list, alias='sheet', json_schema_extra={"xml_kind": "element", "xml_name": 'sheet'})

class SheetPointsType(ComplexBaseType):
    """CPACS 3.5.1 sheetPointsType. """
    sheet_point_uid: List[StringUIDBaseType] = Field(default_factory=list, alias='sheetPointUID', json_schema_extra={"xml_kind": "element", "xml_name": 'sheetPointUID'})

class SheetType(ComplexBaseType):
    """CPACS 3.5.1 sheetType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: Optional[StringBaseType] = Field(default=None, alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    from_point_uid: StringUIDBaseType = Field(..., alias='fromPointUID', json_schema_extra={"xml_kind": "element", "xml_name": 'fromPointUID'})
    continuity_at_p1: Optional[SheetTypeContinuityAtP1Inline] = Field(default=None, alias='continuityAtP1', json_schema_extra={"xml_kind": "element", "xml_name": 'continuityAtP1'})
    orientation_at_p1: Optional[PointXYType] = Field(default=None, alias='orientationAtP1', json_schema_extra={"xml_kind": "element", "xml_name": 'orientationAtP1'})
    to_point_uid: StringUIDBaseType = Field(..., alias='toPointUID', json_schema_extra={"xml_kind": "element", "xml_name": 'toPointUID'})
    continuity_at_p2: Optional[SheetTypeContinuityAtP2Inline] = Field(default=None, alias='continuityAtP2', json_schema_extra={"xml_kind": "element", "xml_name": 'continuityAtP2'})
    orientation_at_p2: Optional[PointXYType] = Field(default=None, alias='orientationAtP2', json_schema_extra={"xml_kind": "element", "xml_name": 'orientationAtP2'})

class SideStrutsType(CPACSBaseModel):
    """CPACS 3.5.1 sideStrutsType. Side strut(s) (Assumption: one end of the strut will connect to the main strut and the other end will be given as endPoint)"""
    side_strut: List[StrutAssemblyType] = Field(default_factory=list, alias='sideStrut', json_schema_extra={"xml_kind": "element", "xml_name": 'sideStrut'})

class SidewallPanelElementsType(ComplexBaseType):
    """CPACS 3.5.1 sidewallPanelElementsType. """
    sidewall_panel_element: List[VehicleElementBaseType] = Field(default_factory=list, alias='sidewallPanelElement', json_schema_extra={"xml_kind": "element", "xml_name": 'sidewallPanelElement'})

class SidewallPanelsType(ComplexBaseType):
    """CPACS 3.5.1 sidewallPanelsType. """
    sidewall_panel: List[DeckComponentBaseType] = Field(default_factory=list, alias='sidewallPanel', json_schema_extra={"xml_kind": "element", "xml_name": 'sidewallPanel'})

class SingleGenericMassType(ComplexBaseType):
    """CPACS 3.5.1 singleGenericMassType. """
    mass_description: GenericMassType = Field(..., alias='massDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'massDescription'})

class SkidGearsType(ComplexBaseType):
    """CPACS 3.5.1 skidGearsType. """
    skid_gear: List[LandingGearBaseType] = Field(default_factory=list, alias='skidGear', json_schema_extra={"xml_kind": "element", "xml_name": 'skidGear'})

class SkinSegmentType(ComplexBaseType):
    """CPACS 3.5.1 skinSegmentType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    sheet_element_uid: StringUIDBaseType = Field(..., alias='sheetElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'sheetElementUID'})
    start_frame_uid: StringUIDBaseType = Field(..., alias='startFrameUID', json_schema_extra={"xml_kind": "element", "xml_name": 'startFrameUID'})
    end_frame_uid: StringUIDBaseType = Field(..., alias='endFrameUID', json_schema_extra={"xml_kind": "element", "xml_name": 'endFrameUID'})
    start_stringer_uid: StringUIDBaseType = Field(..., alias='startStringerUID', json_schema_extra={"xml_kind": "element", "xml_name": 'startStringerUID'})
    end_stringer_uid: Optional[StringUIDBaseType] = Field(default=None, alias='endStringerUID', json_schema_extra={"xml_kind": "element", "xml_name": 'endStringerUID'})

class SkinSegmentsType(ComplexBaseType):
    """CPACS 3.5.1 skinSegmentsType. """
    skin_segment: List[SkinSegmentType] = Field(default_factory=list, alias='skinSegment', json_schema_extra={"xml_kind": "element", "xml_name": 'skinSegment'})

class SkinType(ComplexBaseType):
    """CPACS 3.5.1 skinType. """
    standard_sheet_element_uid: Optional[StringUIDBaseType] = Field(default=None, alias='standardSheetElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'standardSheetElementUID'})
    skin_segments: Optional[SkinSegmentsType] = Field(default=None, alias='skinSegments', json_schema_extra={"xml_kind": "element", "xml_name": 'skinSegments'})

class SourceTargetType(ComplexBaseType):
    """CPACS 3.5.1 sourceTargetType. """
    component_uid: Optional[StringUIDBaseType] = Field(default=None, alias='componentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'componentUID'})
    sub_component_uid: List[StringUIDBaseType] = Field(default_factory=list, alias='subComponentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'subComponentUID'})
    external_element: Optional[SourceTargetTypeExternalElementInline] = Field(default=None, alias='externalElement', json_schema_extra={"xml_kind": "element", "xml_name": 'externalElement'})
    ata_chapter: Optional[AtaChapterListType] = Field(default=None, alias='ataChapter', json_schema_extra={"xml_kind": "element", "xml_name": 'ataChapter'})
    system_architecture_uid: Optional[StringUIDBaseType] = Field(default=None, alias='systemArchitectureUID', json_schema_extra={"xml_kind": "element", "xml_name": 'systemArchitectureUID'})

class SparCellType(ComplexBaseType):
    """CPACS 3.5.1 sparCellType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    from_eta: EtaIsoLineType = Field(..., alias='fromEta', json_schema_extra={"xml_kind": "element", "xml_name": 'fromEta'})
    to_eta: EtaIsoLineType = Field(..., alias='toEta', json_schema_extra={"xml_kind": "element", "xml_name": 'toEta'})
    upper_cap: Optional[CapType] = Field(default=None, alias='upperCap', json_schema_extra={"xml_kind": "element", "xml_name": 'upperCap'})
    lower_cap: Optional[CapType] = Field(default=None, alias='lowerCap', json_schema_extra={"xml_kind": "element", "xml_name": 'lowerCap'})
    web1: WebType = Field(..., alias='web1', json_schema_extra={"xml_kind": "element", "xml_name": 'web1'})
    web2: Optional[WebType] = Field(default=None, alias='web2', json_schema_extra={"xml_kind": "element", "xml_name": 'web2'})
    rotation: DoubleBaseType = Field(..., alias='rotation', json_schema_extra={"xml_kind": "element", "xml_name": 'rotation'})

class SparCellsType(ComplexBaseType):
    """CPACS 3.5.1 sparCellsType. """
    spar_cell: List[SparCellType] = Field(default_factory=list, alias='sparCell', json_schema_extra={"xml_kind": "element", "xml_name": 'sparCell'})

class SparCrossSectionType(ComplexBaseType):
    """CPACS 3.5.1 sparCrossSectionType. """
    upper_cap: Optional[CapType] = Field(default=None, alias='upperCap', json_schema_extra={"xml_kind": "element", "xml_name": 'upperCap'})
    lower_cap: Optional[CapType] = Field(default=None, alias='lowerCap', json_schema_extra={"xml_kind": "element", "xml_name": 'lowerCap'})
    web1: WebType = Field(..., alias='web1', json_schema_extra={"xml_kind": "element", "xml_name": 'web1'})
    web2: Optional[WebType] = Field(default=None, alias='web2', json_schema_extra={"xml_kind": "element", "xml_name": 'web2'})
    spar_cells: Optional[SparCellsType] = Field(default=None, alias='sparCells', json_schema_extra={"xml_kind": "element", "xml_name": 'sparCells'})
    rotation: DoubleBaseType = Field(..., alias='rotation', json_schema_extra={"xml_kind": "element", "xml_name": 'rotation'})

class SparPositionType(ComplexBaseType):
    """CPACS 3.5.1 sparPositionType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    spar_position_rib: Optional[WingRibPointType] = Field(default=None, alias='sparPositionRib', json_schema_extra={"xml_kind": "element", "xml_name": 'sparPositionRib'})
    spar_position_eta_xsi: Optional[EtaXsiPointType] = Field(default=None, alias='sparPositionEtaXsi', json_schema_extra={"xml_kind": "element", "xml_name": 'sparPositionEtaXsi'})
    spar_position_curve: Optional[CurvePointType] = Field(default=None, alias='sparPositionCurve', json_schema_extra={"xml_kind": "element", "xml_name": 'sparPositionCurve'})

class SparPositionUIDsType(ComplexBaseType):
    """CPACS 3.5.1 sparPositionUIDsType. """
    spar_position_uid: List[StringUIDBaseType] = Field(default_factory=list, alias='sparPositionUID', json_schema_extra={"xml_kind": "element", "xml_name": 'sparPositionUID'})

class SparPositionsType(ComplexBaseType):
    """CPACS 3.5.1 sparPositionsType. """
    spar_position: List[SparPositionType] = Field(default_factory=list, alias='sparPosition', json_schema_extra={"xml_kind": "element", "xml_name": 'sparPosition'})

class SparSegmentType(ComplexBaseType):
    """CPACS 3.5.1 sparSegmentType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    spar_position_ui_ds: SparPositionUIDsType = Field(..., alias='sparPositionUIDs', json_schema_extra={"xml_kind": "element", "xml_name": 'sparPositionUIDs'})
    spar_cross_section: SparCrossSectionType = Field(..., alias='sparCrossSection', json_schema_extra={"xml_kind": "element", "xml_name": 'sparCrossSection'})

class SparSegmentsType(ComplexBaseType):
    """CPACS 3.5.1 sparSegmentsType. """
    spar_segment: List[SparSegmentType] = Field(default_factory=list, alias='sparSegment', json_schema_extra={"xml_kind": "element", "xml_name": 'sparSegment'})

class SpeciesType(ComplexBaseType):
    """CPACS 3.5.1 speciesType. """
    share: float = Field(..., alias='share', json_schema_extra={"xml_kind": "element", "xml_name": 'share'})
    type: SpeciesTypeType = Field(..., alias='type', json_schema_extra={"xml_kind": "element", "xml_name": 'type'})

class SpecificConfigurationSegmentType(ComplexBaseType):
    """CPACS 3.5.1 specificConfigurationSegmentType. """
    u_id: StringUIDBaseType = Field(..., alias='uID', json_schema_extra={"xml_kind": "element", "xml_name": 'uID'})
    index_i_ds: Optional[PosIntVectorBaseType] = Field(default=None, alias='indexIDs', json_schema_extra={"xml_kind": "element", "xml_name": 'indexIDs'})

class SpecificConfigurationSegmentsType(ComplexBaseType):
    """CPACS 3.5.1 specificConfigurationSegmentsType. """
    segment: List[SpecificConfigurationSegmentType] = Field(default_factory=list, alias='segment', json_schema_extra={"xml_kind": "element", "xml_name": 'segment'})

class SpecificConfigurationUIDType(ComplexBaseType):
    """CPACS 3.5.1 specificConfigurationUIDType. """
    configuration_uid: StringUIDBaseType = Field(..., alias='configurationUID', json_schema_extra={"xml_kind": "element", "xml_name": 'configurationUID'})
    segments: SpecificConfigurationSegmentsType = Field(..., alias='segments', json_schema_extra={"xml_kind": "element", "xml_name": 'segments'})
    point_performance_ui_ds: Optional[UIDSequenceType] = Field(default=None, alias='pointPerformanceUIDs', json_schema_extra={"xml_kind": "element", "xml_name": 'pointPerformanceUIDs'})

class SpecificConfigurationUIDsType(ComplexBaseType):
    """CPACS 3.5.1 specificConfigurationUIDsType. """
    specific_configurations_uid: List[SpecificConfigurationUIDType] = Field(default_factory=list, alias='specificConfigurationsUID', json_schema_extra={"xml_kind": "element", "xml_name": 'specificConfigurationsUID'})

class SpecificHeatMapType(ComplexBaseType):
    """CPACS 3.5.1 specificHeatMapType. """
    temperature: StringVectorBaseType = Field(..., alias='temperature', json_schema_extra={"xml_kind": "element", "xml_name": 'temperature'})
    specific_heat: StringVectorBaseType = Field(..., alias='specificHeat', json_schema_extra={"xml_kind": "element", "xml_name": 'specificHeat'})

class SpecificPerformanceMapType(ComplexBaseType):
    """CPACS 3.5.1 specificPerformanceMapType. """
    performance_map_uid: StringUIDBaseType = Field(..., alias='performanceMapUID', json_schema_extra={"xml_kind": "element", "xml_name": 'performanceMapUID'})
    segment_ui_ds: Optional[UIDSequenceType] = Field(default=None, alias='segmentUIDs', json_schema_extra={"xml_kind": "element", "xml_name": 'segmentUIDs'})
    point_performance_ui_ds: Optional[UIDSequenceType] = Field(default=None, alias='pointPerformanceUIDs', json_schema_extra={"xml_kind": "element", "xml_name": 'pointPerformanceUIDs'})

class SpecificPerformanceMapsType(ComplexBaseType):
    """CPACS 3.5.1 specificPerformanceMapsType. """
    specific_performance_map: List[SpecificPerformanceMapType] = Field(default_factory=list, alias='specificPerformanceMap', json_schema_extra={"xml_kind": "element", "xml_name": 'specificPerformanceMap'})

class SpoilerType(ComplexBaseType):
    """CPACS 3.5.1 spoilerType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    parent_uid: StringUIDBaseType = Field(..., alias='parentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'parentUID'})
    outer_shape: ControlSurfaceOuterShapeSpoilerType = Field(..., alias='outerShape', json_schema_extra={"xml_kind": "element", "xml_name": 'outerShape'})
    wing_cut_out: Optional[ControlSurfaceWingCutOutType] = Field(default=None, alias='wingCutOut', json_schema_extra={"xml_kind": "element", "xml_name": 'wingCutOut'})
    structure: Optional[WingComponentSegmentStructureType] = Field(default=None, alias='structure', json_schema_extra={"xml_kind": "element", "xml_name": 'structure'})
    path: ControlSurfacePathType = Field(..., alias='path', json_schema_extra={"xml_kind": "element", "xml_name": 'path'})
    tracks: Optional[ControlSurfaceTracksType] = Field(default=None, alias='tracks', json_schema_extra={"xml_kind": "element", "xml_name": 'tracks'})
    actuators: Optional[ControlSurfaceActuatorsType] = Field(default=None, alias='actuators', json_schema_extra={"xml_kind": "element", "xml_name": 'actuators'})

class SpoilersType(ComplexBaseType):
    """CPACS 3.5.1 spoilersType. """
    spoiler: List[SpoilerType] = Field(default_factory=list, alias='spoiler', json_schema_extra={"xml_kind": "element", "xml_name": 'spoiler'})

class StandardProfileType(ComplexBaseType):
    """CPACS 3.5.1 standardProfileType. """
    rectangle: Optional[RectangleProfileType] = Field(default=None, alias='rectangle', json_schema_extra={"xml_kind": "element", "xml_name": 'rectangle'})
    super_ellipse: Optional[SuperEllipseProfileType] = Field(default=None, alias='superEllipse', json_schema_extra={"xml_kind": "element", "xml_name": 'superEllipse'})

class StateParameterType(ComplexBaseType):
    """CPACS 3.5.1 stateParameterType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    parameter_uid: StringUIDBaseType = Field(..., alias='parameterUID', json_schema_extra={"xml_kind": "element", "xml_name": 'parameterUID'})
    values: StringVectorBaseType = Field(..., alias='values', json_schema_extra={"xml_kind": "element", "xml_name": 'values'})
    jacobian: StringArrayBaseType = Field(..., alias='jacobian', json_schema_extra={"xml_kind": "element", "xml_name": 'jacobian'})
    hessian: StringArrayBaseType = Field(..., alias='hessian', json_schema_extra={"xml_kind": "element", "xml_name": 'hessian'})

class StateParametersType(ComplexBaseType):
    """CPACS 3.5.1 stateParametersType. """
    state_parameter: List[StateParameterType] = Field(default_factory=list, alias='stateParameter', json_schema_extra={"xml_kind": "element", "xml_name": 'stateParameter'})

class StaticCaseType(ComplexBaseType):
    """CPACS 3.5.1 staticCaseType. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    specification: PowerBreakdownSpecificationType = Field(..., alias='specification', json_schema_extra={"xml_kind": "element", "xml_name": 'specification'})
    power_breakdown_data: BreakdownDataType = Field(..., alias='powerBreakdownData', json_schema_extra={"xml_kind": "element", "xml_name": 'powerBreakdownData'})

class StaticCasesType(ComplexBaseType):
    """CPACS 3.5.1 staticCasesType. """
    static_case: List[StaticCaseType] = Field(default_factory=list, alias='staticCase', json_schema_extra={"xml_kind": "element", "xml_name": 'staticCase'})

class StiffnessType(ComplexBaseType):
    """CPACS 3.5.1 stiffnessType. """
    ea: DoubleBaseType = Field(..., alias='EA', json_schema_extra={"xml_kind": "element", "xml_name": 'EA'})
    e_iyy: DoubleBaseType = Field(..., alias='EIyy', json_schema_extra={"xml_kind": "element", "xml_name": 'EIyy'})
    e_izz: DoubleBaseType = Field(..., alias='EIzz', json_schema_extra={"xml_kind": "element", "xml_name": 'EIzz'})
    g_it: DoubleBaseType = Field(..., alias='GIt', json_schema_extra={"xml_kind": "element", "xml_name": 'GIt'})
    g: DoubleBaseType = Field(..., alias='G', json_schema_extra={"xml_kind": "element", "xml_name": 'G'})
    it: DoubleBaseType = Field(..., alias='It', json_schema_extra={"xml_kind": "element", "xml_name": 'It'})

class StorageComponentType(ComplexBaseType):
    """CPACS 3.5.1 storageComponentType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    component_uid: StringUIDBaseType = Field(..., alias='componentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'componentUID'})
    fill_factor: float = Field(..., alias='fillFactor', json_schema_extra={"xml_kind": "element", "xml_name": 'fillFactor'})
    reference: Literal['optimalVolume', 'usableVolume', 'realVolume'] = Field(..., alias='reference', json_schema_extra={"xml_kind": "element", "xml_name": 'reference'})
    storage_conditions: Optional[FuelStorageConditionsType] = Field(default=None, alias='storageConditions', json_schema_extra={"xml_kind": "element", "xml_name": 'storageConditions'})

class StorageComponentsType(ComplexBaseType):
    """CPACS 3.5.1 storageComponentsType. """
    storage_component: List[StorageComponentType] = Field(default_factory=list, alias='storageComponent', json_schema_extra={"xml_kind": "element", "xml_name": 'storageComponent'})

class StoredEnergyCarriersType(ComplexBaseType):
    """CPACS 3.5.1 storedEnergyCarriersType. """
    stored_fuels: Optional[StoredFuelsType] = Field(default=None, alias='storedFuels', json_schema_extra={"xml_kind": "element", "xml_name": 'storedFuels'})

class StoredFuelType(ComplexBaseType):
    """CPACS 3.5.1 storedFuelType. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    fuel_uid: StringUIDBaseType = Field(..., alias='fuelUID', json_schema_extra={"xml_kind": "element", "xml_name": 'fuelUID'})
    storage_conditions: Optional[FuelStorageConditionsType] = Field(default=None, alias='storageConditions', json_schema_extra={"xml_kind": "element", "xml_name": 'storageConditions'})
    storage_components: Optional[StorageComponentsType] = Field(default=None, alias='storageComponents', json_schema_extra={"xml_kind": "element", "xml_name": 'storageComponents'})

class StoredFuelsType(ComplexBaseType):
    """CPACS 3.5.1 storedFuelsType. """
    stored_fuel: List[StoredFuelType] = Field(default_factory=list, alias='storedFuel', json_schema_extra={"xml_kind": "element", "xml_name": 'storedFuel'})

class StringerFramePositionType(ComplexBaseType):
    """CPACS 3.5.1 stringerFramePositionType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    structural_element_uid: StringUIDBaseType = Field(..., alias='structuralElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralElementUID'})
    position_x: Optional[DoubleBaseType] = Field(default=None, alias='positionX', json_schema_extra={"xml_kind": "element", "xml_name": 'positionX'})
    section_element_uid: Optional[StringUIDBaseType] = Field(default=None, alias='sectionElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'sectionElementUID'})
    reference_y: DoubleBaseType = Field(..., alias='referenceY', json_schema_extra={"xml_kind": "element", "xml_name": 'referenceY'})
    reference_z: DoubleBaseType = Field(..., alias='referenceZ', json_schema_extra={"xml_kind": "element", "xml_name": 'referenceZ'})
    reference_angle: DoubleBaseType = Field(..., alias='referenceAngle', json_schema_extra={"xml_kind": "element", "xml_name": 'referenceAngle'})
    alignment: Optional[AlignmentStringFrameType] = Field(default=None, alias='alignment', json_schema_extra={"xml_kind": "element", "xml_name": 'alignment'})
    continuity: Optional[StringerFramePositionTypeContinuityInline] = Field(default=None, alias='continuity', json_schema_extra={"xml_kind": "element", "xml_name": 'continuity'})
    interpolation: Optional[StringerFramePositionTypeInterpolationInline] = Field(default=None, alias='interpolation', json_schema_extra={"xml_kind": "element", "xml_name": 'interpolation'})

class StringerFramePositionUIDsType(ComplexBaseType):
    """CPACS 3.5.1 stringerFramePositionUIDsType. """
    stringer_frame_position_uid: List[StringUIDBaseType] = Field(default_factory=list, alias='stringerFramePositionUID', json_schema_extra={"xml_kind": "element", "xml_name": 'stringerFramePositionUID'})

class StringerType(ComplexBaseType):
    """CPACS 3.5.1 stringerType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    stringer_position: List[StringerFramePositionType] = Field(default_factory=list, alias='stringerPosition', json_schema_extra={"xml_kind": "element", "xml_name": 'stringerPosition'})

class StringersAssemblyType(ComplexBaseType):
    """CPACS 3.5.1 stringersAssemblyType. """
    stringer: List[StringerType] = Field(default_factory=list, alias='stringer', json_schema_extra={"xml_kind": "element", "xml_name": 'stringer'})

class StructuralElementsType(ComplexBaseType):
    """CPACS 3.5.1 structuralElementsType. """
    sheet_based_structural_elements: Optional[SheetBasedStructuralElementsType] = Field(default=None, alias='sheetBasedStructuralElements', json_schema_extra={"xml_kind": "element", "xml_name": 'sheetBasedStructuralElements'})
    profile_based_structural_elements: Optional[ProfileBasedStructuralElementsType] = Field(default=None, alias='profileBasedStructuralElements', json_schema_extra={"xml_kind": "element", "xml_name": 'profileBasedStructuralElements'})
    structural_wall_elements: Optional[StructuralWallElementsType] = Field(default=None, alias='structuralWallElements', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralWallElements'})
    pressure_bulkheads: Optional[PressureBulkheadsType] = Field(default=None, alias='pressureBulkheads', json_schema_extra={"xml_kind": "element", "xml_name": 'pressureBulkheads'})
    windows: Optional[WindowsType] = Field(default=None, alias='windows', json_schema_extra={"xml_kind": "element", "xml_name": 'windows'})
    doors: Optional[DoorsType] = Field(default=None, alias='doors', json_schema_extra={"xml_kind": "element", "xml_name": 'doors'})
    door_surround_structures: Optional[DoorSurroundStructuresAssemblyType] = Field(default=None, alias='doorSurroundStructures', json_schema_extra={"xml_kind": "element", "xml_name": 'doorSurroundStructures'})
    seat_modules: Optional[SeatModulesType] = Field(default=None, alias='seatModules', json_schema_extra={"xml_kind": "element", "xml_name": 'seatModules'})
    rivets: Optional[RivetsType] = Field(default=None, alias='rivets', json_schema_extra={"xml_kind": "element", "xml_name": 'rivets'})

class StructuralMountType(ComplexBaseType):
    """CPACS 3.5.1 structuralMountType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    blocked_dof: IntegerBaseType = Field(..., alias='blockedDOF', json_schema_extra={"xml_kind": "element", "xml_name": 'blockedDOF'})
    take_only_end_points: BooleanBaseType = Field(..., alias='takeOnlyEndPoints', json_schema_extra={"xml_kind": "element", "xml_name": 'takeOnlyEndPoints'})
    from_structure_uid: StringUIDBaseType = Field(..., alias='fromStructureUID', json_schema_extra={"xml_kind": "element", "xml_name": 'fromStructureUID'})
    from_structure_counter: Optional[IntegerBaseType] = Field(default=None, alias='fromStructureCounter', json_schema_extra={"xml_kind": "element", "xml_name": 'fromStructureCounter'})
    to_structure_uid: StringUIDBaseType = Field(..., alias='toStructureUID', json_schema_extra={"xml_kind": "element", "xml_name": 'toStructureUID'})
    to_structure_counter: Optional[IntegerBaseType] = Field(default=None, alias='toStructureCounter', json_schema_extra={"xml_kind": "element", "xml_name": 'toStructureCounter'})

class StructuralProfile3DType(ComplexBaseType):
    """CPACS 3.5.1 structuralProfile3DType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    point_list: PointListType = Field(..., alias='pointList', json_schema_extra={"xml_kind": "element", "xml_name": 'pointList'})
    sheet_list3_d: SheetList3DType = Field(..., alias='sheetList3D', json_schema_extra={"xml_kind": "element", "xml_name": 'sheetList3D'})

class StructuralProfileType(ComplexBaseType):
    """CPACS 3.5.1 structuralProfileType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    point_list: PointListXYType = Field(..., alias='pointList', json_schema_extra={"xml_kind": "element", "xml_name": 'pointList'})
    sheet_list: SheetListType = Field(..., alias='sheetList', json_schema_extra={"xml_kind": "element", "xml_name": 'sheetList'})

class StructuralProfilesType(ComplexBaseType):
    """CPACS 3.5.1 structuralProfilesType. """
    structural_profile2_d: List[StructuralProfileType] = Field(default_factory=list, alias='structuralProfile2D', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralProfile2D'})
    structural_profile3_d: List[StructuralProfile3DType] = Field(default_factory=list, alias='structuralProfile3D', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralProfile3D'})

class StructuralWallElementType(ComplexBaseType):
    """CPACS 3.5.1 structuralWallElementType. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    sheet_element_uid: StringBaseType = Field(..., alias='sheetElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'sheetElementUID'})
    longitudinal_reinforcements: Optional[WingStringerType] = Field(default=None, alias='longitudinalReinforcements', json_schema_extra={"xml_kind": "element", "xml_name": 'longitudinalReinforcements'})
    lateral_reinforcements: Optional[WingStringerType] = Field(default=None, alias='lateralReinforcements', json_schema_extra={"xml_kind": "element", "xml_name": 'lateralReinforcements'})
    inner_longitudinal_cap: Optional[CapType] = Field(default=None, alias='innerLongitudinalCap', json_schema_extra={"xml_kind": "element", "xml_name": 'innerLongitudinalCap'})
    outer_longitudinal_cap: Optional[CapType] = Field(default=None, alias='outerLongitudinalCap', json_schema_extra={"xml_kind": "element", "xml_name": 'outerLongitudinalCap'})
    lateral_caps: Optional[LateralCapType] = Field(default=None, alias='lateralCaps', json_schema_extra={"xml_kind": "element", "xml_name": 'lateralCaps'})

class StructuralWallElementsType(ComplexBaseType):
    """CPACS 3.5.1 structuralWallElementsType. """
    structural_wall_element: List[StructuralWallElementType] = Field(default_factory=list, alias='structuralWallElement', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralWallElement'})

class StrutAssemblyType(ComplexBaseType):
    """CPACS 3.5.1 strutAssemblyType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    strut_properties: StrutPropertiesType = Field(..., alias='strutProperties', json_schema_extra={"xml_kind": "element", "xml_name": 'strutProperties'})
    main_strut_relative_position: float = Field(..., alias='mainStrutRelativePosition', json_schema_extra={"xml_kind": "element", "xml_name": 'mainStrutRelativePosition'})
    end_point: Optional[PointAbsRelType] = Field(default=None, alias='endPoint', json_schema_extra={"xml_kind": "element", "xml_name": 'endPoint'})
    rel_end_point: Optional[EtaXsiRelHeightPointType] = Field(default=None, alias='relEndPoint', json_schema_extra={"xml_kind": "element", "xml_name": 'relEndPoint'})
    rel_strut_end_point: Optional[RelativeStrutPositionType] = Field(default=None, alias='relStrutEndPoint', json_schema_extra={"xml_kind": "element", "xml_name": 'relStrutEndPoint'})
    attachment: Optional[LandingGearStrutAttachmentType] = Field(default=None, alias='attachment', json_schema_extra={"xml_kind": "element", "xml_name": 'attachment'})
    actuator_uid: Optional[StringUIDBaseType] = Field(default=None, alias='actuatorUID', json_schema_extra={"xml_kind": "element", "xml_name": 'actuatorUID'})

class StrutPropertiesType(ComplexBaseType):
    """CPACS 3.5.1 strutPropertiesType. """
    radius: Optional[DoubleBaseType] = Field(default=None, alias='radius', json_schema_extra={"xml_kind": "element", "xml_name": 'radius'})
    material_uid: Optional[StringUIDBaseType] = Field(default=None, alias='materialUID', json_schema_extra={"xml_kind": "element", "xml_name": 'materialUID'})
    inner_radius: Optional[DoubleBaseType] = Field(default=None, alias='innerRadius', json_schema_extra={"xml_kind": "element", "xml_name": 'innerRadius'})
    structural_element_uid: Optional[StringUIDBaseType] = Field(default=None, alias='structuralElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralElementUID'})

class StrutType(StrutPropertiesType):
    """CPACS 3.5.1 strutType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    length: DoubleBaseType = Field(..., alias='length', json_schema_extra={"xml_kind": "element", "xml_name": 'length'})

class StudiesType(ComplexBaseType):
    """CPACS 3.5.1 studiesType. """
    parameters: ParametersType = Field(..., alias='parameters', json_schema_extra={"xml_kind": "element", "xml_name": 'parameters'})
    design_studies: DesignStudiesType = Field(..., alias='designStudies', json_schema_extra={"xml_kind": "element", "xml_name": 'designStudies'})

class SubFleetType(ComplexBaseType):
    """CPACS 3.5.1 subFleetType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    tailsigns: Optional[StringVectorBaseType] = Field(default=None, alias='tailsigns', json_schema_extra={"xml_kind": "element", "xml_name": 'tailsigns'})

class SubFleetsType(ComplexBaseType):
    """CPACS 3.5.1 subFleetsType. """
    sub_fleet: List[SubFleetType] = Field(default_factory=list, alias='subFleet', json_schema_extra={"xml_kind": "element", "xml_name": 'subFleet'})

class SubLoadType(ComplexBaseType):
    """CPACS 3.5.1 subLoadType. """
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    fx: Optional[DoubleVectorBaseType] = Field(default=None, alias='fx', json_schema_extra={"xml_kind": "element", "xml_name": 'fx'})
    fy: Optional[DoubleVectorBaseType] = Field(default=None, alias='fy', json_schema_extra={"xml_kind": "element", "xml_name": 'fy'})
    fz: Optional[DoubleVectorBaseType] = Field(default=None, alias='fz', json_schema_extra={"xml_kind": "element", "xml_name": 'fz'})
    mx: Optional[DoubleVectorBaseType] = Field(default=None, alias='mx', json_schema_extra={"xml_kind": "element", "xml_name": 'mx'})
    my: Optional[DoubleVectorBaseType] = Field(default=None, alias='my', json_schema_extra={"xml_kind": "element", "xml_name": 'my'})
    mz: Optional[DoubleVectorBaseType] = Field(default=None, alias='mz', json_schema_extra={"xml_kind": "element", "xml_name": 'mz'})

class SuperEllipseProfileType(ComplexBaseType):
    """CPACS 3.5.1 superEllipseProfileType. """
    m_upper: PosExcl0DoubleBaseType = Field(..., alias='mUpper', json_schema_extra={"xml_kind": "element", "xml_name": 'mUpper'})
    n_upper: PosExcl0DoubleBaseType = Field(..., alias='nUpper', json_schema_extra={"xml_kind": "element", "xml_name": 'nUpper'})
    m_lower: PosExcl0DoubleBaseType = Field(..., alias='mLower', json_schema_extra={"xml_kind": "element", "xml_name": 'mLower'})
    n_lower: PosExcl0DoubleBaseType = Field(..., alias='nLower', json_schema_extra={"xml_kind": "element", "xml_name": 'nLower'})
    lower_height_fraction: SuperEllipseProfileTypeLowerHeightFractionInline = Field(..., alias='lowerHeightFraction', json_schema_extra={"xml_kind": "element", "xml_name": 'lowerHeightFraction'})

class SupportBeamType(ComplexBaseType):
    """CPACS 3.5.1 supportBeamType. """
    position: LandingGearSupportBeamPositionType = Field(..., alias='position', json_schema_extra={"xml_kind": "element", "xml_name": 'position'})
    structure: SparCrossSectionType = Field(..., alias='structure', json_schema_extra={"xml_kind": "element", "xml_name": 'structure'})

class SysElemACACConvertersType(ComplexBaseType):
    """CPACS 3.5.1 sysElemACACConvertersType. """
    acac_converter: List[VehicleElementBaseType] = Field(default_factory=list, alias='acacConverter', json_schema_extra={"xml_kind": "element", "xml_name": 'acacConverter'})

class SysElemACDCConvertersType(ComplexBaseType):
    """CPACS 3.5.1 sysElemACDCConvertersType. """
    acdc_converter: List[VehicleElementBaseType] = Field(default_factory=list, alias='acdcConverter', json_schema_extra={"xml_kind": "element", "xml_name": 'acdcConverter'})

class SysElemACGeneratorsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemACGeneratorsType. """
    ac_generator: List[VehicleElementBaseType] = Field(default_factory=list, alias='acGenerator', json_schema_extra={"xml_kind": "element", "xml_name": 'acGenerator'})

class SysElemAccumulatorsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemAccumulatorsType. """
    accumulator: List[VehicleElementBaseType] = Field(default_factory=list, alias='accumulator', json_schema_extra={"xml_kind": "element", "xml_name": 'accumulator'})

class SysElemAirCycleMachinesType(ComplexBaseType):
    """CPACS 3.5.1 sysElemAirCycleMachinesType. """
    air_cycle_machine: List[VehicleElementBaseType] = Field(default_factory=list, alias='airCycleMachine', json_schema_extra={"xml_kind": "element", "xml_name": 'airCycleMachine'})

class SysElemAuxiliaryPowerGasTurbinesType(ComplexBaseType):
    """CPACS 3.5.1 sysElemAuxiliaryPowerGasTurbinesType. """
    auxiliary_power_gas_turbine: List[VehicleElementBaseType] = Field(default_factory=list, alias='auxiliaryPowerGasTurbine', json_schema_extra={"xml_kind": "element", "xml_name": 'auxiliaryPowerGasTurbine'})

class SysElemBatteriesType(ComplexBaseType):
    """CPACS 3.5.1 sysElemBatteriesType. """
    battery: List[VehicleElementBaseType] = Field(default_factory=list, alias='battery', json_schema_extra={"xml_kind": "element", "xml_name": 'battery'})

class SysElemBusBarsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemBusBarsType. """
    bus_bar: List[VehicleElementBaseType] = Field(default_factory=list, alias='busBar', json_schema_extra={"xml_kind": "element", "xml_name": 'busBar'})

class SysElemCablesType(ComplexBaseType):
    """CPACS 3.5.1 sysElemCablesType. """
    cable: List[VehicleElementBaseType] = Field(default_factory=list, alias='cable', json_schema_extra={"xml_kind": "element", "xml_name": 'cable'})

class SysElemCapacitorsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemCapacitorsType. """
    capacitor: List[VehicleElementBaseType] = Field(default_factory=list, alias='capacitor', json_schema_extra={"xml_kind": "element", "xml_name": 'capacitor'})

class SysElemCheckValvesType(ComplexBaseType):
    """CPACS 3.5.1 sysElemCheckValvesType. """
    check_valve: List[VehicleElementBaseType] = Field(default_factory=list, alias='checkValve', json_schema_extra={"xml_kind": "element", "xml_name": 'checkValve'})

class SysElemCircuitBreakersType(ComplexBaseType):
    """CPACS 3.5.1 sysElemCircuitBreakersType. """
    circuit_breaker: List[VehicleElementBaseType] = Field(default_factory=list, alias='circuitBreaker', json_schema_extra={"xml_kind": "element", "xml_name": 'circuitBreaker'})

class SysElemClutchesType(ComplexBaseType):
    """CPACS 3.5.1 sysElemClutchesType. """
    clutch: List[VehicleElementBaseType] = Field(default_factory=list, alias='clutch', json_schema_extra={"xml_kind": "element", "xml_name": 'clutch'})

class SysElemCompressorsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemCompressorsType. """
    compressor: List[VehicleElementBaseType] = Field(default_factory=list, alias='compressor', json_schema_extra={"xml_kind": "element", "xml_name": 'compressor'})

class SysElemCondensersType(ComplexBaseType):
    """CPACS 3.5.1 sysElemCondensersType. """
    condenser: List[VehicleElementBaseType] = Field(default_factory=list, alias='condenser', json_schema_extra={"xml_kind": "element", "xml_name": 'condenser'})

class SysElemContactorsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemContactorsType. """
    contactor: List[VehicleElementBaseType] = Field(default_factory=list, alias='contactor', json_schema_extra={"xml_kind": "element", "xml_name": 'contactor'})

class SysElemConvertersType(ComplexBaseType):
    """CPACS 3.5.1 sysElemConvertersType. """
    converter: List[VehicleElementBaseType] = Field(default_factory=list, alias='converter', json_schema_extra={"xml_kind": "element", "xml_name": 'converter'})

class SysElemCouplingsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemCouplingsType. """
    coupling: List[VehicleElementBaseType] = Field(default_factory=list, alias='coupling', json_schema_extra={"xml_kind": "element", "xml_name": 'coupling'})

class SysElemDCACConvertersType(ComplexBaseType):
    """CPACS 3.5.1 sysElemDCACConvertersType. """
    dcac_converter: List[VehicleElementBaseType] = Field(default_factory=list, alias='dcacConverter', json_schema_extra={"xml_kind": "element", "xml_name": 'dcacConverter'})

class SysElemDCDCConvertersType(ComplexBaseType):
    """CPACS 3.5.1 sysElemDCDCConvertersType. """
    dcdc_converter: List[VehicleElementBaseType] = Field(default_factory=list, alias='dcdcConverter', json_schema_extra={"xml_kind": "element", "xml_name": 'dcdcConverter'})

class SysElemDCGeneratorsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemDCGeneratorsType. """
    dc_generator: List[VehicleElementBaseType] = Field(default_factory=list, alias='dcGenerator', json_schema_extra={"xml_kind": "element", "xml_name": 'dcGenerator'})

class SysElemDampersType(ComplexBaseType):
    """CPACS 3.5.1 sysElemDampersType. """
    damper: List[VehicleElementBaseType] = Field(default_factory=list, alias='damper', json_schema_extra={"xml_kind": "element", "xml_name": 'damper'})

class SysElemDiffusersType(ComplexBaseType):
    """CPACS 3.5.1 sysElemDiffusersType. """
    diffuser: List[VehicleElementBaseType] = Field(default_factory=list, alias='diffuser', json_schema_extra={"xml_kind": "element", "xml_name": 'diffuser'})

class SysElemDisplaysType(ComplexBaseType):
    """CPACS 3.5.1 sysElemDisplaysType. """
    display: List[VehicleElementBaseType] = Field(default_factory=list, alias='display', json_schema_extra={"xml_kind": "element", "xml_name": 'display'})

class SysElemDriveShaftsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemDriveShaftsType. """
    drive_shaft: List[VehicleElementBaseType] = Field(default_factory=list, alias='driveShaft', json_schema_extra={"xml_kind": "element", "xml_name": 'driveShaft'})

class SysElemElectricActuatorsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemElectricActuatorsType. """
    electric_actuator: List[VehicleElementBaseType] = Field(default_factory=list, alias='electricActuator', json_schema_extra={"xml_kind": "element", "xml_name": 'electricActuator'})

class SysElemElectricDrivenCompressorsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemElectricDrivenCompressorsType. """
    electric_driven_compressor: List[VehicleElementBaseType] = Field(default_factory=list, alias='electricDrivenCompressor', json_schema_extra={"xml_kind": "element", "xml_name": 'electricDrivenCompressor'})

class SysElemElectricDrivenFansType(ComplexBaseType):
    """CPACS 3.5.1 sysElemElectricDrivenFansType. """
    electric_driven_fan: List[VehicleElementBaseType] = Field(default_factory=list, alias='electricDrivenFan', json_schema_extra={"xml_kind": "element", "xml_name": 'electricDrivenFan'})

class SysElemElectricDrivenPumpsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemElectricDrivenPumpsType. """
    electric_driven_pump: List[VehicleElementBaseType] = Field(default_factory=list, alias='electricDrivenPump', json_schema_extra={"xml_kind": "element", "xml_name": 'electricDrivenPump'})

class SysElemElectricHeatersType(ComplexBaseType):
    """CPACS 3.5.1 sysElemElectricHeatersType. """
    electric_heater: List[VehicleElementBaseType] = Field(default_factory=list, alias='electricHeater', json_schema_extra={"xml_kind": "element", "xml_name": 'electricHeater'})

class SysElemElectricMachinesType(ComplexBaseType):
    """CPACS 3.5.1 sysElemElectricMachinesType. """
    electric_machine: List[VehicleElementBaseType] = Field(default_factory=list, alias='electricMachine', json_schema_extra={"xml_kind": "element", "xml_name": 'electricMachine'})

class SysElemElectricMotorsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemElectricMotorsType. """
    electric_motor: List[VehicleElementBaseType] = Field(default_factory=list, alias='electricMotor', json_schema_extra={"xml_kind": "element", "xml_name": 'electricMotor'})

class SysElemElectricalConsumerElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemElectricalConsumerElementsType. """
    generic_consumer_elements: Optional[SysElemGenericConsumerElementsType] = Field(default=None, alias='genericConsumerElements', json_schema_extra={"xml_kind": "element", "xml_name": 'genericConsumerElements'})
    lights: Optional[SysElemLightsType] = Field(default=None, alias='lights', json_schema_extra={"xml_kind": "element", "xml_name": 'lights'})
    exterior_lights: Optional[SysElemExteriorLightsType] = Field(default=None, alias='exteriorLights', json_schema_extra={"xml_kind": "element", "xml_name": 'exteriorLights'})
    interior_lights: Optional[SysElemInteriorLightsType] = Field(default=None, alias='interiorLights', json_schema_extra={"xml_kind": "element", "xml_name": 'interiorLights'})
    displays: Optional[SysElemDisplaysType] = Field(default=None, alias='displays', json_schema_extra={"xml_kind": "element", "xml_name": 'displays'})

class SysElemElectricalControlElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemElectricalControlElementsType. """
    generic_control_elements: Optional[SysElemGenericControlElementsType] = Field(default=None, alias='genericControlElements', json_schema_extra={"xml_kind": "element", "xml_name": 'genericControlElements'})
    circuit_breakers: Optional[SysElemCircuitBreakersType] = Field(default=None, alias='circuitBreakers', json_schema_extra={"xml_kind": "element", "xml_name": 'circuitBreakers'})
    contactors: Optional[SysElemContactorsType] = Field(default=None, alias='contactors', json_schema_extra={"xml_kind": "element", "xml_name": 'contactors'})
    switches: Optional[SysElemSwitchesType] = Field(default=None, alias='switches', json_schema_extra={"xml_kind": "element", "xml_name": 'switches'})
    relays: Optional[SysElemRelaysType] = Field(default=None, alias='relays', json_schema_extra={"xml_kind": "element", "xml_name": 'relays'})
    fuses: Optional[SysElemFusesType] = Field(default=None, alias='fuses', json_schema_extra={"xml_kind": "element", "xml_name": 'fuses'})
    transformers: Optional[SysElemTransformersType] = Field(default=None, alias='transformers', json_schema_extra={"xml_kind": "element", "xml_name": 'transformers'})
    filters: Optional[SysElemFiltersType] = Field(default=None, alias='filters', json_schema_extra={"xml_kind": "element", "xml_name": 'filters'})

class SysElemElectricalConversionElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemElectricalConversionElementsType. """
    generic_conversion_elements: Optional[SysElemGenericConversionElementsType] = Field(default=None, alias='genericConversionElements', json_schema_extra={"xml_kind": "element", "xml_name": 'genericConversionElements'})
    generators: Optional[SysElemGeneratorsType] = Field(default=None, alias='generators', json_schema_extra={"xml_kind": "element", "xml_name": 'generators'})
    ac_generators: Optional[SysElemACGeneratorsType] = Field(default=None, alias='acGenerators', json_schema_extra={"xml_kind": "element", "xml_name": 'acGenerators'})
    dc_generators: Optional[SysElemDCGeneratorsType] = Field(default=None, alias='dcGenerators', json_schema_extra={"xml_kind": "element", "xml_name": 'dcGenerators'})
    fuel_cell_stacks: Optional[SysElemFuelCellStacksType] = Field(default=None, alias='fuelCellStacks', json_schema_extra={"xml_kind": "element", "xml_name": 'fuelCellStacks'})
    converters: Optional[SysElemConvertersType] = Field(default=None, alias='converters', json_schema_extra={"xml_kind": "element", "xml_name": 'converters'})
    acdc_converters: Optional[SysElemACDCConvertersType] = Field(default=None, alias='acdcConverters', json_schema_extra={"xml_kind": "element", "xml_name": 'acdcConverters'})
    dcac_converters: Optional[SysElemDCACConvertersType] = Field(default=None, alias='dcacConverters', json_schema_extra={"xml_kind": "element", "xml_name": 'dcacConverters'})
    dcdc_converters: Optional[SysElemDCDCConvertersType] = Field(default=None, alias='dcdcConverters', json_schema_extra={"xml_kind": "element", "xml_name": 'dcdcConverters'})
    acac_converters: Optional[SysElemACACConvertersType] = Field(default=None, alias='acacConverters', json_schema_extra={"xml_kind": "element", "xml_name": 'acacConverters'})

class SysElemElectricalDistributionElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemElectricalDistributionElementsType. """
    generic_distribution_elements: Optional[SysElemGenericDistributionElementsType] = Field(default=None, alias='genericDistributionElements', json_schema_extra={"xml_kind": "element", "xml_name": 'genericDistributionElements'})
    power_distribution_units: Optional[SysElemPowerDistributionUnitsType] = Field(default=None, alias='powerDistributionUnits', json_schema_extra={"xml_kind": "element", "xml_name": 'powerDistributionUnits'})
    cables: Optional[SysElemCablesType] = Field(default=None, alias='cables', json_schema_extra={"xml_kind": "element", "xml_name": 'cables'})
    ground_connectors: Optional[SysElemGroundConnectorsType] = Field(default=None, alias='groundConnectors', json_schema_extra={"xml_kind": "element", "xml_name": 'groundConnectors'})
    power_cables: Optional[SysElemPowerCablesType] = Field(default=None, alias='powerCables', json_schema_extra={"xml_kind": "element", "xml_name": 'powerCables'})
    signal_cables: Optional[SysElemSignalCablesType] = Field(default=None, alias='signalCables', json_schema_extra={"xml_kind": "element", "xml_name": 'signalCables'})
    bus_bars: Optional[SysElemBusBarsType] = Field(default=None, alias='busBars', json_schema_extra={"xml_kind": "element", "xml_name": 'busBars'})
    sockets: Optional[SysElemSocketsType] = Field(default=None, alias='sockets', json_schema_extra={"xml_kind": "element", "xml_name": 'sockets'})

class SysElemElectricalElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemElectricalElementsType. """
    generic_electrical_elements: Optional[SysElemGenericElectricalElementsType] = Field(default=None, alias='genericElectricalElements', json_schema_extra={"xml_kind": "element", "xml_name": 'genericElectricalElements'})
    storage_elements: Optional[SysElemElectricalStorageElementsType] = Field(default=None, alias='storageElements', json_schema_extra={"xml_kind": "element", "xml_name": 'storageElements'})
    conversion_elements: Optional[SysElemElectricalConversionElementsType] = Field(default=None, alias='conversionElements', json_schema_extra={"xml_kind": "element", "xml_name": 'conversionElements'})
    distribution_elements: Optional[SysElemElectricalDistributionElementsType] = Field(default=None, alias='distributionElements', json_schema_extra={"xml_kind": "element", "xml_name": 'distributionElements'})
    control_elements: Optional[SysElemElectricalControlElementsType] = Field(default=None, alias='controlElements', json_schema_extra={"xml_kind": "element", "xml_name": 'controlElements'})
    consumer_elements: Optional[SysElemElectricalConsumerElementsType] = Field(default=None, alias='consumerElements', json_schema_extra={"xml_kind": "element", "xml_name": 'consumerElements'})

class SysElemElectricalStorageElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemElectricalStorageElementsType. """
    generic_storage_elements: Optional[SysElemGenericStorageElementsType] = Field(default=None, alias='genericStorageElements', json_schema_extra={"xml_kind": "element", "xml_name": 'genericStorageElements'})
    batteries: Optional[SysElemBatteriesType] = Field(default=None, alias='batteries', json_schema_extra={"xml_kind": "element", "xml_name": 'batteries'})
    capacitors: Optional[SysElemCapacitorsType] = Field(default=None, alias='capacitors', json_schema_extra={"xml_kind": "element", "xml_name": 'capacitors'})
    inductors: Optional[SysElemInductorsType] = Field(default=None, alias='inductors', json_schema_extra={"xml_kind": "element", "xml_name": 'inductors'})
    super_capacitors: Optional[SysElemSuperCapacitorsType] = Field(default=None, alias='superCapacitors', json_schema_extra={"xml_kind": "element", "xml_name": 'superCapacitors'})

class SysElemEvaporatorsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemEvaporatorsType. """
    evaporator: List[VehicleElementBaseType] = Field(default_factory=list, alias='evaporator', json_schema_extra={"xml_kind": "element", "xml_name": 'evaporator'})

class SysElemExpansionTurbinesType(ComplexBaseType):
    """CPACS 3.5.1 sysElemExpansionTurbinesType. """
    expansion_turbine: List[VehicleElementBaseType] = Field(default_factory=list, alias='expansionTurbine', json_schema_extra={"xml_kind": "element", "xml_name": 'expansionTurbine'})

class SysElemExpansionValvesType(ComplexBaseType):
    """CPACS 3.5.1 sysElemExpansionValvesType. """
    expansion_valve: List[VehicleElementBaseType] = Field(default_factory=list, alias='expansionValve', json_schema_extra={"xml_kind": "element", "xml_name": 'expansionValve'})

class SysElemExteriorLightsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemExteriorLightsType. """
    exterior_light: List[VehicleElementBaseType] = Field(default_factory=list, alias='exteriorLight', json_schema_extra={"xml_kind": "element", "xml_name": 'exteriorLight'})

class SysElemFansType(ComplexBaseType):
    """CPACS 3.5.1 sysElemFansType. """
    fan: List[VehicleElementBaseType] = Field(default_factory=list, alias='fan', json_schema_extra={"xml_kind": "element", "xml_name": 'fan'})

class SysElemFiltersType(ComplexBaseType):
    """CPACS 3.5.1 sysElemFiltersType. """
    filter: List[VehicleElementBaseType] = Field(default_factory=list, alias='filter', json_schema_extra={"xml_kind": "element", "xml_name": 'filter'})

class SysElemFittingsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemFittingsType. """
    fitting: List[VehicleElementBaseType] = Field(default_factory=list, alias='fitting', json_schema_extra={"xml_kind": "element", "xml_name": 'fitting'})

class SysElemFuelCellStacksType(ComplexBaseType):
    """CPACS 3.5.1 sysElemFuelCellStacksType. """
    fuel_cell_stack: List[VehicleElementBaseType] = Field(default_factory=list, alias='fuelCellStack', json_schema_extra={"xml_kind": "element", "xml_name": 'fuelCellStack'})

class SysElemFusesType(ComplexBaseType):
    """CPACS 3.5.1 sysElemFusesType. """
    fuse: List[VehicleElementBaseType] = Field(default_factory=list, alias='fuse', json_schema_extra={"xml_kind": "element", "xml_name": 'fuse'})

class SysElemGearBoxesType(ComplexBaseType):
    """CPACS 3.5.1 sysElemGearBoxesType. """
    gear_box: List[VehicleElementBaseType] = Field(default_factory=list, alias='gearBox', json_schema_extra={"xml_kind": "element", "xml_name": 'gearBox'})

class SysElemGeneratorsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemGeneratorsType. """
    generator: List[VehicleElementBaseType] = Field(default_factory=list, alias='generator', json_schema_extra={"xml_kind": "element", "xml_name": 'generator'})

class SysElemGenericConsumerElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemGenericConsumerElementsType. """
    generic_consumer_element: List[VehicleElementBaseType] = Field(default_factory=list, alias='genericConsumerElement', json_schema_extra={"xml_kind": "element", "xml_name": 'genericConsumerElement'})

class SysElemGenericControlElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemGenericControlElementsType. """
    generic_control_element: List[VehicleElementBaseType] = Field(default_factory=list, alias='genericControlElement', json_schema_extra={"xml_kind": "element", "xml_name": 'genericControlElement'})

class SysElemGenericConversionElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemGenericConversionElementsType. """
    generic_conversion_element: List[VehicleElementBaseType] = Field(default_factory=list, alias='genericConversionElement', json_schema_extra={"xml_kind": "element", "xml_name": 'genericConversionElement'})

class SysElemGenericDistributionElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemGenericDistributionElementsType. """
    generic_distribution_element: List[VehicleElementBaseType] = Field(default_factory=list, alias='genericDistributionElement', json_schema_extra={"xml_kind": "element", "xml_name": 'genericDistributionElement'})

class SysElemGenericElectricalElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemGenericElectricalElementsType. """
    generic_electrical_element: List[VehicleElementBaseType] = Field(default_factory=list, alias='genericElectricalElement', json_schema_extra={"xml_kind": "element", "xml_name": 'genericElectricalElement'})

class SysElemGenericElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemGenericElementsType. """
    generic_element: List[VehicleElementBaseType] = Field(default_factory=list, alias='genericElement', json_schema_extra={"xml_kind": "element", "xml_name": 'genericElement'})

class SysElemGenericHydraulicElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemGenericHydraulicElementsType. """
    generic_hydraulic_element: List[VehicleElementBaseType] = Field(default_factory=list, alias='genericHydraulicElement', json_schema_extra={"xml_kind": "element", "xml_name": 'genericHydraulicElement'})

class SysElemGenericMechanicalElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemGenericMechanicalElementsType. """
    generic_mechanical_element: List[VehicleElementBaseType] = Field(default_factory=list, alias='genericMechanicalElement', json_schema_extra={"xml_kind": "element", "xml_name": 'genericMechanicalElement'})

class SysElemGenericPneumaticElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemGenericPneumaticElementsType. """
    generic_pneumatic_element: List[VehicleElementBaseType] = Field(default_factory=list, alias='genericPneumaticElement', json_schema_extra={"xml_kind": "element", "xml_name": 'genericPneumaticElement'})

class SysElemGenericStorageElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemGenericStorageElementsType. """
    generic_storage_element: List[VehicleElementBaseType] = Field(default_factory=list, alias='genericStorageElement', json_schema_extra={"xml_kind": "element", "xml_name": 'genericStorageElement'})

class SysElemGenericThermoFluidElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemGenericThermoFluidElementsType. """
    generic_thermo_fluid_element: List[VehicleElementBaseType] = Field(default_factory=list, alias='genericThermoFluidElement', json_schema_extra={"xml_kind": "element", "xml_name": 'genericThermoFluidElement'})

class SysElemGroundConnectorsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemGroundConnectorsType. """
    ground_connector: List[VehicleElementBaseType] = Field(default_factory=list, alias='groundConnector', json_schema_extra={"xml_kind": "element", "xml_name": 'groundConnector'})

class SysElemHeatExchangersType(ComplexBaseType):
    """CPACS 3.5.1 sysElemHeatExchangersType. """
    heat_exchanger: List[VehicleElementBaseType] = Field(default_factory=list, alias='heatExchanger', json_schema_extra={"xml_kind": "element", "xml_name": 'heatExchanger'})

class SysElemHumidifiersType(ComplexBaseType):
    """CPACS 3.5.1 sysElemHumidifiersType. """
    humidifier: List[VehicleElementBaseType] = Field(default_factory=list, alias='humidifier', json_schema_extra={"xml_kind": "element", "xml_name": 'humidifier'})

class SysElemHydraulicActuatorsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemHydraulicActuatorsType. """
    hydraulic_actuator: List[VehicleElementBaseType] = Field(default_factory=list, alias='hydraulicActuator', json_schema_extra={"xml_kind": "element", "xml_name": 'hydraulicActuator'})

class SysElemHydraulicControlElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemHydraulicControlElementsType. """
    generic_control_elements: Optional[SysElemGenericControlElementsType] = Field(default=None, alias='genericControlElements', json_schema_extra={"xml_kind": "element", "xml_name": 'genericControlElements'})
    valves: Optional[SysElemValvesType] = Field(default=None, alias='valves', json_schema_extra={"xml_kind": "element", "xml_name": 'valves'})
    check_valves: Optional[SysElemCheckValvesType] = Field(default=None, alias='checkValves', json_schema_extra={"xml_kind": "element", "xml_name": 'checkValves'})
    shut_off_valves: Optional[SysElemShutOffValvesType] = Field(default=None, alias='shutOffValves', json_schema_extra={"xml_kind": "element", "xml_name": 'shutOffValves'})
    isolation_valves: Optional[SysElemIsolationValvesType] = Field(default=None, alias='isolationValves', json_schema_extra={"xml_kind": "element", "xml_name": 'isolationValves'})
    pressure_relief_valves: Optional[SysElemPressureReliefValvesType] = Field(default=None, alias='pressureReliefValves', json_schema_extra={"xml_kind": "element", "xml_name": 'pressureReliefValves'})
    temperature_sensors: Optional[SysElemTemperatureSensorsType] = Field(default=None, alias='temperatureSensors', json_schema_extra={"xml_kind": "element", "xml_name": 'temperatureSensors'})
    pressure_sensors: Optional[SysElemPressureSensorsType] = Field(default=None, alias='pressureSensors', json_schema_extra={"xml_kind": "element", "xml_name": 'pressureSensors'})
    quantity_sensors: Optional[SysElemQuantitySensorsType] = Field(default=None, alias='quantitySensors', json_schema_extra={"xml_kind": "element", "xml_name": 'quantitySensors'})

class SysElemHydraulicConversionElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemHydraulicConversionElementsType. """
    generic_conversion_elements: Optional[SysElemGenericConversionElementsType] = Field(default=None, alias='genericConversionElements', json_schema_extra={"xml_kind": "element", "xml_name": 'genericConversionElements'})
    pneumatic_driven_pumps: Optional[SysElemPneumaticDrivenPumpsType] = Field(default=None, alias='pneumaticDrivenPumps', json_schema_extra={"xml_kind": "element", "xml_name": 'pneumaticDrivenPumps'})
    mechanical_driven_pumps: Optional[SysElemMechanicalDrivenPumpsType] = Field(default=None, alias='mechanicalDrivenPumps', json_schema_extra={"xml_kind": "element", "xml_name": 'mechanicalDrivenPumps'})
    electric_driven_pumps: Optional[SysElemElectricDrivenPumpsType] = Field(default=None, alias='electricDrivenPumps', json_schema_extra={"xml_kind": "element", "xml_name": 'electricDrivenPumps'})
    hydraulic_driven_pumps: Optional[SysElemHydraulicDrivenPumpsType] = Field(default=None, alias='hydraulicDrivenPumps', json_schema_extra={"xml_kind": "element", "xml_name": 'hydraulicDrivenPumps'})
    hydraulic_power_packages: Optional[SysElemHydraulicPowerPackagesType] = Field(default=None, alias='hydraulicPowerPackages', json_schema_extra={"xml_kind": "element", "xml_name": 'hydraulicPowerPackages'})
    power_transfer_units: Optional[SysElemPowerTransferUnitsType] = Field(default=None, alias='powerTransferUnits', json_schema_extra={"xml_kind": "element", "xml_name": 'powerTransferUnits'})

class SysElemHydraulicDistributionElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemHydraulicDistributionElementsType. """
    generic_distribution_elements: Optional[SysElemGenericDistributionElementsType] = Field(default=None, alias='genericDistributionElements', json_schema_extra={"xml_kind": "element", "xml_name": 'genericDistributionElements'})
    filters: Optional[SysElemFiltersType] = Field(default=None, alias='filters', json_schema_extra={"xml_kind": "element", "xml_name": 'filters'})
    pipes: Optional[SysElemPipesType] = Field(default=None, alias='pipes', json_schema_extra={"xml_kind": "element", "xml_name": 'pipes'})
    splitters: Optional[SysElemSplittersType] = Field(default=None, alias='splitters', json_schema_extra={"xml_kind": "element", "xml_name": 'splitters'})
    joiners: Optional[SysElemJoinersType] = Field(default=None, alias='joiners', json_schema_extra={"xml_kind": "element", "xml_name": 'joiners'})
    couplings: Optional[SysElemCouplingsType] = Field(default=None, alias='couplings', json_schema_extra={"xml_kind": "element", "xml_name": 'couplings'})
    fittings: Optional[SysElemFittingsType] = Field(default=None, alias='fittings', json_schema_extra={"xml_kind": "element", "xml_name": 'fittings'})

class SysElemHydraulicDrivenPumpsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemHydraulicDrivenPumpsType. """
    hydraulic_driven_pump: List[VehicleElementBaseType] = Field(default_factory=list, alias='hydraulicDrivenPump', json_schema_extra={"xml_kind": "element", "xml_name": 'hydraulicDrivenPump'})

class SysElemHydraulicElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemHydraulicElementsType. """
    generic_hydraulic_elements: Optional[SysElemGenericHydraulicElementsType] = Field(default=None, alias='genericHydraulicElements', json_schema_extra={"xml_kind": "element", "xml_name": 'genericHydraulicElements'})
    storage_elements: Optional[SysElemHydraulicStorageElementsType] = Field(default=None, alias='storageElements', json_schema_extra={"xml_kind": "element", "xml_name": 'storageElements'})
    conversion_elements: Optional[SysElemHydraulicConversionElementsType] = Field(default=None, alias='conversionElements', json_schema_extra={"xml_kind": "element", "xml_name": 'conversionElements'})
    distribution_elements: Optional[SysElemHydraulicDistributionElementsType] = Field(default=None, alias='distributionElements', json_schema_extra={"xml_kind": "element", "xml_name": 'distributionElements'})
    control_elements: Optional[SysElemHydraulicControlElementsType] = Field(default=None, alias='controlElements', json_schema_extra={"xml_kind": "element", "xml_name": 'controlElements'})

class SysElemHydraulicPowerPackagesType(ComplexBaseType):
    """CPACS 3.5.1 sysElemHydraulicPowerPackagesType. """
    hydraulic_power_package: List[VehicleElementBaseType] = Field(default_factory=list, alias='hydraulicPowerPackage', json_schema_extra={"xml_kind": "element", "xml_name": 'hydraulicPowerPackage'})

class SysElemHydraulicStorageElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemHydraulicStorageElementsType. """
    generic_storage_elements: Optional[SysElemGenericStorageElementsType] = Field(default=None, alias='genericStorageElements', json_schema_extra={"xml_kind": "element", "xml_name": 'genericStorageElements'})
    reservoirs: Optional[SysElemReservoirsType] = Field(default=None, alias='reservoirs', json_schema_extra={"xml_kind": "element", "xml_name": 'reservoirs'})
    accumulators: Optional[SysElemAccumulatorsType] = Field(default=None, alias='accumulators', json_schema_extra={"xml_kind": "element", "xml_name": 'accumulators'})

class SysElemInductorsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemInductorsType. """
    inductor: List[VehicleElementBaseType] = Field(default_factory=list, alias='inductor', json_schema_extra={"xml_kind": "element", "xml_name": 'inductor'})

class SysElemInteriorLightsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemInteriorLightsType. """
    interior_light: List[VehicleElementBaseType] = Field(default_factory=list, alias='interiorLight', json_schema_extra={"xml_kind": "element", "xml_name": 'interiorLight'})

class SysElemIsolationValvesType(ComplexBaseType):
    """CPACS 3.5.1 sysElemIsolationValvesType. """
    isolation_valve: List[VehicleElementBaseType] = Field(default_factory=list, alias='isolationValve', json_schema_extra={"xml_kind": "element", "xml_name": 'isolationValve'})

class SysElemJetPumpsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemJetPumpsType. """
    jet_pump: List[VehicleElementBaseType] = Field(default_factory=list, alias='jetPump', json_schema_extra={"xml_kind": "element", "xml_name": 'jetPump'})

class SysElemJoinersType(ComplexBaseType):
    """CPACS 3.5.1 sysElemJoinersType. """
    joiner: List[VehicleElementBaseType] = Field(default_factory=list, alias='joiner', json_schema_extra={"xml_kind": "element", "xml_name": 'joiner'})

class SysElemLightsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemLightsType. """
    light: List[VehicleElementBaseType] = Field(default_factory=list, alias='light', json_schema_extra={"xml_kind": "element", "xml_name": 'light'})

class SysElemMechanicalControlElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemMechanicalControlElementsType. """
    generic_control_elements: Optional[SysElemGenericControlElementsType] = Field(default=None, alias='genericControlElements', json_schema_extra={"xml_kind": "element", "xml_name": 'genericControlElements'})
    clutches: Optional[SysElemClutchesType] = Field(default=None, alias='clutches', json_schema_extra={"xml_kind": "element", "xml_name": 'clutches'})

class SysElemMechanicalConversionElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemMechanicalConversionElementsType. """
    generic_conversion_elements: Optional[SysElemGenericConversionElementsType] = Field(default=None, alias='genericConversionElements', json_schema_extra={"xml_kind": "element", "xml_name": 'genericConversionElements'})
    electric_motors: Optional[SysElemElectricMotorsType] = Field(default=None, alias='electricMotors', json_schema_extra={"xml_kind": "element", "xml_name": 'electricMotors'})
    electric_machines: Optional[SysElemElectricMachinesType] = Field(default=None, alias='electricMachines', json_schema_extra={"xml_kind": "element", "xml_name": 'electricMachines'})
    gear_boxes: Optional[SysElemGearBoxesType] = Field(default=None, alias='gearBoxes', json_schema_extra={"xml_kind": "element", "xml_name": 'gearBoxes'})
    hydraulic_actuators: Optional[SysElemHydraulicActuatorsType] = Field(default=None, alias='hydraulicActuators', json_schema_extra={"xml_kind": "element", "xml_name": 'hydraulicActuators'})
    electric_actuators: Optional[SysElemElectricActuatorsType] = Field(default=None, alias='electricActuators', json_schema_extra={"xml_kind": "element", "xml_name": 'electricActuators'})
    dampers: Optional[SysElemDampersType] = Field(default=None, alias='dampers', json_schema_extra={"xml_kind": "element", "xml_name": 'dampers'})
    turbines: Optional[SysElemTurbinesType] = Field(default=None, alias='turbines', json_schema_extra={"xml_kind": "element", "xml_name": 'turbines'})
    ram_air_turbines: Optional[SysElemRamAirTurbinesType] = Field(default=None, alias='ramAirTurbines', json_schema_extra={"xml_kind": "element", "xml_name": 'ramAirTurbines'})
    auxiliary_power_gas_turbines: Optional[SysElemAuxiliaryPowerGasTurbinesType] = Field(default=None, alias='auxiliaryPowerGasTurbines', json_schema_extra={"xml_kind": "element", "xml_name": 'auxiliaryPowerGasTurbines'})

class SysElemMechanicalDistributionElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemMechanicalDistributionElementsType. """
    generic_distribution_elements: Optional[SysElemGenericDistributionElementsType] = Field(default=None, alias='genericDistributionElements', json_schema_extra={"xml_kind": "element", "xml_name": 'genericDistributionElements'})
    drive_shafts: Optional[SysElemDriveShaftsType] = Field(default=None, alias='driveShafts', json_schema_extra={"xml_kind": "element", "xml_name": 'driveShafts'})
    cables: Optional[SysElemCablesType] = Field(default=None, alias='cables', json_schema_extra={"xml_kind": "element", "xml_name": 'cables'})

class SysElemMechanicalDrivenCompressorsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemMechanicalDrivenCompressorsType. """
    mechanical_driven_compressor: List[VehicleElementBaseType] = Field(default_factory=list, alias='mechanicalDrivenCompressor', json_schema_extra={"xml_kind": "element", "xml_name": 'mechanicalDrivenCompressor'})

class SysElemMechanicalDrivenFansType(ComplexBaseType):
    """CPACS 3.5.1 sysElemMechanicalDrivenFansType. """
    mechanical_driven_fan: List[VehicleElementBaseType] = Field(default_factory=list, alias='mechanicalDrivenFan', json_schema_extra={"xml_kind": "element", "xml_name": 'mechanicalDrivenFan'})

class SysElemMechanicalDrivenPumpsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemMechanicalDrivenPumpsType. """
    mechanical_driven_pump: List[VehicleElementBaseType] = Field(default_factory=list, alias='mechanicalDrivenPump', json_schema_extra={"xml_kind": "element", "xml_name": 'mechanicalDrivenPump'})

class SysElemMechanicalElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemMechanicalElementsType. """
    generic_mechanical_elements: Optional[SysElemGenericMechanicalElementsType] = Field(default=None, alias='genericMechanicalElements', json_schema_extra={"xml_kind": "element", "xml_name": 'genericMechanicalElements'})
    storage_elements: Optional[SysElemMechanicalStorageElementsType] = Field(default=None, alias='storageElements', json_schema_extra={"xml_kind": "element", "xml_name": 'storageElements'})
    conversion_elements: Optional[SysElemMechanicalConversionElementsType] = Field(default=None, alias='conversionElements', json_schema_extra={"xml_kind": "element", "xml_name": 'conversionElements'})
    distribution_elements: Optional[SysElemMechanicalDistributionElementsType] = Field(default=None, alias='distributionElements', json_schema_extra={"xml_kind": "element", "xml_name": 'distributionElements'})
    control_elements: Optional[SysElemMechanicalControlElementsType] = Field(default=None, alias='controlElements', json_schema_extra={"xml_kind": "element", "xml_name": 'controlElements'})

class SysElemMechanicalStorageElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemMechanicalStorageElementsType. """
    generic_storage_elements: Optional[SysElemGenericStorageElementsType] = Field(default=None, alias='genericStorageElements', json_schema_extra={"xml_kind": "element", "xml_name": 'genericStorageElements'})
    springs: Optional[SysElemSpringsType] = Field(default=None, alias='springs', json_schema_extra={"xml_kind": "element", "xml_name": 'springs'})

class SysElemMixingUnitsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemMixingUnitsType. """
    mixing_unit: List[VehicleElementBaseType] = Field(default_factory=list, alias='mixingUnit', json_schema_extra={"xml_kind": "element", "xml_name": 'mixingUnit'})

class SysElemNozzlesType(ComplexBaseType):
    """CPACS 3.5.1 sysElemNozzlesType. """
    nozzle: List[VehicleElementBaseType] = Field(default_factory=list, alias='nozzle', json_schema_extra={"xml_kind": "element", "xml_name": 'nozzle'})

class SysElemOzoneConvertersType(ComplexBaseType):
    """CPACS 3.5.1 sysElemOzoneConvertersType. """
    ozone_converter: List[VehicleElementBaseType] = Field(default_factory=list, alias='ozoneConverter', json_schema_extra={"xml_kind": "element", "xml_name": 'ozoneConverter'})

class SysElemPhaseSeparatorsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemPhaseSeparatorsType. """
    phase_separator: List[VehicleElementBaseType] = Field(default_factory=list, alias='phaseSeparator', json_schema_extra={"xml_kind": "element", "xml_name": 'phaseSeparator'})

class SysElemPiccoloTubesType(ComplexBaseType):
    """CPACS 3.5.1 sysElemPiccoloTubesType. """
    piccolo_tube: List[VehicleElementBaseType] = Field(default_factory=list, alias='piccoloTube', json_schema_extra={"xml_kind": "element", "xml_name": 'piccoloTube'})

class SysElemPipeBallJointsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemPipeBallJointsType. """
    pipe_ball_joint: List[VehicleElementBaseType] = Field(default_factory=list, alias='pipeBallJoint', json_schema_extra={"xml_kind": "element", "xml_name": 'pipeBallJoint'})

class SysElemPipeBellowsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemPipeBellowsType. """
    pipe_bellow: List[VehicleElementBaseType] = Field(default_factory=list, alias='pipeBellow', json_schema_extra={"xml_kind": "element", "xml_name": 'pipeBellow'})

class SysElemPipesType(ComplexBaseType):
    """CPACS 3.5.1 sysElemPipesType. """
    pipe: List[VehicleElementBaseType] = Field(default_factory=list, alias='pipe', json_schema_extra={"xml_kind": "element", "xml_name": 'pipe'})

class SysElemPneumaticAirConditioningKitsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemPneumaticAirConditioningKitsType. """
    pneumatic_air_conditioning_kit: List[VehicleElementBaseType] = Field(default_factory=list, alias='pneumaticAirConditioningKit', json_schema_extra={"xml_kind": "element", "xml_name": 'pneumaticAirConditioningKit'})

class SysElemPneumaticControlElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemPneumaticControlElementsType. """
    generic_control_elements: Optional[SysElemGenericControlElementsType] = Field(default=None, alias='genericControlElements', json_schema_extra={"xml_kind": "element", "xml_name": 'genericControlElements'})
    valves: Optional[SysElemValvesType] = Field(default=None, alias='valves', json_schema_extra={"xml_kind": "element", "xml_name": 'valves'})
    check_valves: Optional[SysElemCheckValvesType] = Field(default=None, alias='checkValves', json_schema_extra={"xml_kind": "element", "xml_name": 'checkValves'})
    shut_off_valves: Optional[SysElemShutOffValvesType] = Field(default=None, alias='shutOffValves', json_schema_extra={"xml_kind": "element", "xml_name": 'shutOffValves'})
    isolation_valves: Optional[SysElemIsolationValvesType] = Field(default=None, alias='isolationValves', json_schema_extra={"xml_kind": "element", "xml_name": 'isolationValves'})
    pressure_relief_valves: Optional[SysElemPressureReliefValvesType] = Field(default=None, alias='pressureReliefValves', json_schema_extra={"xml_kind": "element", "xml_name": 'pressureReliefValves'})

class SysElemPneumaticConversionElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemPneumaticConversionElementsType. """
    generic_conversion_elements: Optional[SysElemGenericConversionElementsType] = Field(default=None, alias='genericConversionElements', json_schema_extra={"xml_kind": "element", "xml_name": 'genericConversionElements'})
    compressors: Optional[SysElemCompressorsType] = Field(default=None, alias='compressors', json_schema_extra={"xml_kind": "element", "xml_name": 'compressors'})
    electric_driven_compressors: Optional[SysElemElectricDrivenCompressorsType] = Field(default=None, alias='electricDrivenCompressors', json_schema_extra={"xml_kind": "element", "xml_name": 'electricDrivenCompressors'})
    mechanical_driven_compressors: Optional[SysElemMechanicalDrivenCompressorsType] = Field(default=None, alias='mechanicalDrivenCompressors', json_schema_extra={"xml_kind": "element", "xml_name": 'mechanicalDrivenCompressors'})
    fans: Optional[SysElemFansType] = Field(default=None, alias='fans', json_schema_extra={"xml_kind": "element", "xml_name": 'fans'})
    electric_driven_fans: Optional[SysElemElectricDrivenFansType] = Field(default=None, alias='electricDrivenFans', json_schema_extra={"xml_kind": "element", "xml_name": 'electricDrivenFans'})
    mechanical_driven_fans: Optional[SysElemMechanicalDrivenFansType] = Field(default=None, alias='mechanicalDrivenFans', json_schema_extra={"xml_kind": "element", "xml_name": 'mechanicalDrivenFans'})
    air_cycle_machines: Optional[SysElemAirCycleMachinesType] = Field(default=None, alias='airCycleMachines', json_schema_extra={"xml_kind": "element", "xml_name": 'airCycleMachines'})
    expansion_turbines: Optional[SysElemExpansionTurbinesType] = Field(default=None, alias='expansionTurbines', json_schema_extra={"xml_kind": "element", "xml_name": 'expansionTurbines'})
    nozzles: Optional[SysElemNozzlesType] = Field(default=None, alias='nozzles', json_schema_extra={"xml_kind": "element", "xml_name": 'nozzles'})
    diffusers: Optional[SysElemDiffusersType] = Field(default=None, alias='diffusers', json_schema_extra={"xml_kind": "element", "xml_name": 'diffusers'})
    vacuum_pumps: Optional[SysElemVacuumPumpsType] = Field(default=None, alias='vacuumPumps', json_schema_extra={"xml_kind": "element", "xml_name": 'vacuumPumps'})
    pneumatic_air_conditioning_kits: Optional[SysElemPneumaticAirConditioningKitsType] = Field(default=None, alias='pneumaticAirConditioningKits', json_schema_extra={"xml_kind": "element", "xml_name": 'pneumaticAirConditioningKits'})

class SysElemPneumaticDistributionElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemPneumaticDistributionElementsType. """
    generic_distribution_elements: Optional[SysElemGenericDistributionElementsType] = Field(default=None, alias='genericDistributionElements', json_schema_extra={"xml_kind": "element", "xml_name": 'genericDistributionElements'})
    pipes: Optional[SysElemPipesType] = Field(default=None, alias='pipes', json_schema_extra={"xml_kind": "element", "xml_name": 'pipes'})
    splitters: Optional[SysElemSplittersType] = Field(default=None, alias='splitters', json_schema_extra={"xml_kind": "element", "xml_name": 'splitters'})
    joiners: Optional[SysElemJoinersType] = Field(default=None, alias='joiners', json_schema_extra={"xml_kind": "element", "xml_name": 'joiners'})
    filters: Optional[SysElemFiltersType] = Field(default=None, alias='filters', json_schema_extra={"xml_kind": "element", "xml_name": 'filters'})
    piccolo_tubes: Optional[SysElemPiccoloTubesType] = Field(default=None, alias='piccoloTubes', json_schema_extra={"xml_kind": "element", "xml_name": 'piccoloTubes'})
    ground_connectors: Optional[SysElemGroundConnectorsType] = Field(default=None, alias='groundConnectors', json_schema_extra={"xml_kind": "element", "xml_name": 'groundConnectors'})
    pipe_ball_joints: Optional[SysElemPipeBallJointsType] = Field(default=None, alias='pipeBallJoints', json_schema_extra={"xml_kind": "element", "xml_name": 'pipeBallJoints'})
    pipe_bellows: Optional[SysElemPipeBellowsType] = Field(default=None, alias='pipeBellows', json_schema_extra={"xml_kind": "element", "xml_name": 'pipeBellows'})
    fittings: Optional[SysElemFittingsType] = Field(default=None, alias='fittings', json_schema_extra={"xml_kind": "element", "xml_name": 'fittings'})
    couplings: Optional[SysElemCouplingsType] = Field(default=None, alias='couplings', json_schema_extra={"xml_kind": "element", "xml_name": 'couplings'})

class SysElemPneumaticDrivenPumpsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemPneumaticDrivenPumpsType. """
    pneumatic_driven_pump: List[VehicleElementBaseType] = Field(default_factory=list, alias='pneumaticDrivenPump', json_schema_extra={"xml_kind": "element", "xml_name": 'pneumaticDrivenPump'})

class SysElemPneumaticElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemPneumaticElementsType. """
    generic_pneumatic_elements: Optional[SysElemGenericPneumaticElementsType] = Field(default=None, alias='genericPneumaticElements', json_schema_extra={"xml_kind": "element", "xml_name": 'genericPneumaticElements'})
    storage_elements: Optional[SysElemPneumaticStorageElementsType] = Field(default=None, alias='storageElements', json_schema_extra={"xml_kind": "element", "xml_name": 'storageElements'})
    conversion_elements: Optional[SysElemPneumaticConversionElementsType] = Field(default=None, alias='conversionElements', json_schema_extra={"xml_kind": "element", "xml_name": 'conversionElements'})
    distribution_elements: Optional[SysElemPneumaticDistributionElementsType] = Field(default=None, alias='distributionElements', json_schema_extra={"xml_kind": "element", "xml_name": 'distributionElements'})
    control_elements: Optional[SysElemPneumaticControlElementsType] = Field(default=None, alias='controlElements', json_schema_extra={"xml_kind": "element", "xml_name": 'controlElements'})

class SysElemPneumaticStorageElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemPneumaticStorageElementsType. """
    generic_storage_elements: Optional[SysElemGenericStorageElementsType] = Field(default=None, alias='genericStorageElements', json_schema_extra={"xml_kind": "element", "xml_name": 'genericStorageElements'})
    mixing_units: Optional[SysElemMixingUnitsType] = Field(default=None, alias='mixingUnits', json_schema_extra={"xml_kind": "element", "xml_name": 'mixingUnits'})

class SysElemPowerCablesType(ComplexBaseType):
    """CPACS 3.5.1 sysElemPowerCablesType. """
    power_cable: List[VehicleElementBaseType] = Field(default_factory=list, alias='powerCable', json_schema_extra={"xml_kind": "element", "xml_name": 'powerCable'})

class SysElemPowerDistributionUnitsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemPowerDistributionUnitsType. """
    power_distribution_unit: List[VehicleElementBaseType] = Field(default_factory=list, alias='powerDistributionUnit', json_schema_extra={"xml_kind": "element", "xml_name": 'powerDistributionUnit'})

class SysElemPowerTransferUnitsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemPowerTransferUnitsType. """
    power_transfer_unit: List[VehicleElementBaseType] = Field(default_factory=list, alias='powerTransferUnit', json_schema_extra={"xml_kind": "element", "xml_name": 'powerTransferUnit'})

class SysElemPressureReliefValvesType(ComplexBaseType):
    """CPACS 3.5.1 sysElemPressureReliefValvesType. """
    pressure_relief_valve: List[VehicleElementBaseType] = Field(default_factory=list, alias='pressureReliefValve', json_schema_extra={"xml_kind": "element", "xml_name": 'pressureReliefValve'})

class SysElemPressureSensorsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemPressureSensorsType. """
    pressure_sensor: List[VehicleElementBaseType] = Field(default_factory=list, alias='pressureSensor', json_schema_extra={"xml_kind": "element", "xml_name": 'pressureSensor'})

class SysElemQuantitySensorsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemQuantitySensorsType. """
    quantity_sensor: List[VehicleElementBaseType] = Field(default_factory=list, alias='quantitySensor', json_schema_extra={"xml_kind": "element", "xml_name": 'quantitySensor'})

class SysElemRamAirTurbinesType(ComplexBaseType):
    """CPACS 3.5.1 sysElemRamAirTurbinesType. """
    ram_air_turbine: List[VehicleElementBaseType] = Field(default_factory=list, alias='ramAirTurbine', json_schema_extra={"xml_kind": "element", "xml_name": 'ramAirTurbine'})

class SysElemRelaysType(ComplexBaseType):
    """CPACS 3.5.1 sysElemRelaysType. """
    relay: List[VehicleElementBaseType] = Field(default_factory=list, alias='relay', json_schema_extra={"xml_kind": "element", "xml_name": 'relay'})

class SysElemReservoirsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemReservoirsType. """
    reservoir: List[VehicleElementBaseType] = Field(default_factory=list, alias='reservoir', json_schema_extra={"xml_kind": "element", "xml_name": 'reservoir'})

class SysElemShutOffValvesType(ComplexBaseType):
    """CPACS 3.5.1 sysElemShutOffValvesType. """
    shut_off_valve: List[VehicleElementBaseType] = Field(default_factory=list, alias='shutOffValve', json_schema_extra={"xml_kind": "element", "xml_name": 'shutOffValve'})

class SysElemSignalCablesType(ComplexBaseType):
    """CPACS 3.5.1 sysElemSignalCablesType. """
    signal_cable: List[VehicleElementBaseType] = Field(default_factory=list, alias='signalCable', json_schema_extra={"xml_kind": "element", "xml_name": 'signalCable'})

class SysElemSocketsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemSocketsType. """
    socket: List[VehicleElementBaseType] = Field(default_factory=list, alias='socket', json_schema_extra={"xml_kind": "element", "xml_name": 'socket'})

class SysElemSplittersType(ComplexBaseType):
    """CPACS 3.5.1 sysElemSplittersType. """
    splitter: List[VehicleElementBaseType] = Field(default_factory=list, alias='splitter', json_schema_extra={"xml_kind": "element", "xml_name": 'splitter'})

class SysElemSpringsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemSpringsType. """
    spring: List[VehicleElementBaseType] = Field(default_factory=list, alias='spring', json_schema_extra={"xml_kind": "element", "xml_name": 'spring'})

class SysElemSuperCapacitorsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemSuperCapacitorsType. """
    super_capacitor: List[VehicleElementBaseType] = Field(default_factory=list, alias='superCapacitor', json_schema_extra={"xml_kind": "element", "xml_name": 'superCapacitor'})

class SysElemSwitchesType(ComplexBaseType):
    """CPACS 3.5.1 sysElemSwitchesType. """
    switch: List[VehicleElementBaseType] = Field(default_factory=list, alias='switch', json_schema_extra={"xml_kind": "element", "xml_name": 'switch'})

class SysElemTemperatureSensorsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemTemperatureSensorsType. """
    temperature_sensor: List[VehicleElementBaseType] = Field(default_factory=list, alias='temperatureSensor', json_schema_extra={"xml_kind": "element", "xml_name": 'temperatureSensor'})

class SysElemThermoFluidControlElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemThermoFluidControlElementsType. """
    generic_control_elements: Optional[SysElemGenericControlElementsType] = Field(default=None, alias='genericControlElements', json_schema_extra={"xml_kind": "element", "xml_name": 'genericControlElements'})
    valves: Optional[SysElemValvesType] = Field(default=None, alias='valves', json_schema_extra={"xml_kind": "element", "xml_name": 'valves'})
    expansion_valves: Optional[SysElemExpansionValvesType] = Field(default=None, alias='expansionValves', json_schema_extra={"xml_kind": "element", "xml_name": 'expansionValves'})
    check_valves: Optional[SysElemCheckValvesType] = Field(default=None, alias='checkValves', json_schema_extra={"xml_kind": "element", "xml_name": 'checkValves'})
    shut_off_valves: Optional[SysElemShutOffValvesType] = Field(default=None, alias='shutOffValves', json_schema_extra={"xml_kind": "element", "xml_name": 'shutOffValves'})
    isolation_valves: Optional[SysElemIsolationValvesType] = Field(default=None, alias='isolationValves', json_schema_extra={"xml_kind": "element", "xml_name": 'isolationValves'})
    pressure_relief_valves: Optional[SysElemPressureReliefValvesType] = Field(default=None, alias='pressureReliefValves', json_schema_extra={"xml_kind": "element", "xml_name": 'pressureReliefValves'})

class SysElemThermoFluidConversionElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemThermoFluidConversionElementsType. """
    generic_conversion_elements: Optional[SysElemGenericConversionElementsType] = Field(default=None, alias='genericConversionElements', json_schema_extra={"xml_kind": "element", "xml_name": 'genericConversionElements'})
    heat_exchangers: Optional[SysElemHeatExchangersType] = Field(default=None, alias='heatExchangers', json_schema_extra={"xml_kind": "element", "xml_name": 'heatExchangers'})
    evaporators: Optional[SysElemEvaporatorsType] = Field(default=None, alias='evaporators', json_schema_extra={"xml_kind": "element", "xml_name": 'evaporators'})
    condensers: Optional[SysElemCondensersType] = Field(default=None, alias='condensers', json_schema_extra={"xml_kind": "element", "xml_name": 'condensers'})
    humidifiers: Optional[SysElemHumidifiersType] = Field(default=None, alias='humidifiers', json_schema_extra={"xml_kind": "element", "xml_name": 'humidifiers'})
    electric_heaters: Optional[SysElemElectricHeatersType] = Field(default=None, alias='electricHeaters', json_schema_extra={"xml_kind": "element", "xml_name": 'electricHeaters'})
    electric_driven_pumps: Optional[SysElemElectricDrivenPumpsType] = Field(default=None, alias='electricDrivenPumps', json_schema_extra={"xml_kind": "element", "xml_name": 'electricDrivenPumps'})
    mechanical_driven_pumps: Optional[SysElemMechanicalDrivenPumpsType] = Field(default=None, alias='mechanicalDrivenPumps', json_schema_extra={"xml_kind": "element", "xml_name": 'mechanicalDrivenPumps'})
    jet_pumps: Optional[SysElemJetPumpsType] = Field(default=None, alias='jetPumps', json_schema_extra={"xml_kind": "element", "xml_name": 'jetPumps'})
    electric_driven_compressors: Optional[SysElemElectricDrivenCompressorsType] = Field(default=None, alias='electricDrivenCompressors', json_schema_extra={"xml_kind": "element", "xml_name": 'electricDrivenCompressors'})
    mechanical_driven_compressors: Optional[SysElemMechanicalDrivenCompressorsType] = Field(default=None, alias='mechanicalDrivenCompressors', json_schema_extra={"xml_kind": "element", "xml_name": 'mechanicalDrivenCompressors'})
    expansion_turbines: Optional[SysElemExpansionTurbinesType] = Field(default=None, alias='expansionTurbines', json_schema_extra={"xml_kind": "element", "xml_name": 'expansionTurbines'})
    water_extractors: Optional[SysElemWaterExtractorsType] = Field(default=None, alias='waterExtractors', json_schema_extra={"xml_kind": "element", "xml_name": 'waterExtractors'})
    water_injectors: Optional[SysElemWaterInjectorsType] = Field(default=None, alias='waterInjectors', json_schema_extra={"xml_kind": "element", "xml_name": 'waterInjectors'})
    ozone_converters: Optional[SysElemOzoneConvertersType] = Field(default=None, alias='ozoneConverters', json_schema_extra={"xml_kind": "element", "xml_name": 'ozoneConverters'})
    phase_separators: Optional[SysElemPhaseSeparatorsType] = Field(default=None, alias='phaseSeparators', json_schema_extra={"xml_kind": "element", "xml_name": 'phaseSeparators'})

class SysElemThermoFluidDistributionElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemThermoFluidDistributionElementsType. """
    generic_distribution_elements: Optional[SysElemGenericDistributionElementsType] = Field(default=None, alias='genericDistributionElements', json_schema_extra={"xml_kind": "element", "xml_name": 'genericDistributionElements'})
    ground_connectors: Optional[SysElemGroundConnectorsType] = Field(default=None, alias='groundConnectors', json_schema_extra={"xml_kind": "element", "xml_name": 'groundConnectors'})
    fittings: Optional[SysElemFittingsType] = Field(default=None, alias='fittings', json_schema_extra={"xml_kind": "element", "xml_name": 'fittings'})
    filters: Optional[SysElemFiltersType] = Field(default=None, alias='filters', json_schema_extra={"xml_kind": "element", "xml_name": 'filters'})
    pipes: Optional[SysElemPipesType] = Field(default=None, alias='pipes', json_schema_extra={"xml_kind": "element", "xml_name": 'pipes'})
    splitters: Optional[SysElemSplittersType] = Field(default=None, alias='splitters', json_schema_extra={"xml_kind": "element", "xml_name": 'splitters'})
    joiners: Optional[SysElemJoinersType] = Field(default=None, alias='joiners', json_schema_extra={"xml_kind": "element", "xml_name": 'joiners'})
    couplings: Optional[SysElemCouplingsType] = Field(default=None, alias='couplings', json_schema_extra={"xml_kind": "element", "xml_name": 'couplings'})

class SysElemThermoFluidElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemThermoFluidElementsType. """
    generic_thermo_fluid_elements: Optional[SysElemGenericThermoFluidElementsType] = Field(default=None, alias='genericThermoFluidElements', json_schema_extra={"xml_kind": "element", "xml_name": 'genericThermoFluidElements'})
    storage_elements: Optional[SysElemThermoFluidStorageElementsType] = Field(default=None, alias='storageElements', json_schema_extra={"xml_kind": "element", "xml_name": 'storageElements'})
    conversion_elements: Optional[SysElemThermoFluidConversionElementsType] = Field(default=None, alias='conversionElements', json_schema_extra={"xml_kind": "element", "xml_name": 'conversionElements'})
    distribution_elements: Optional[SysElemThermoFluidDistributionElementsType] = Field(default=None, alias='distributionElements', json_schema_extra={"xml_kind": "element", "xml_name": 'distributionElements'})
    control_elements: Optional[SysElemThermoFluidControlElementsType] = Field(default=None, alias='controlElements', json_schema_extra={"xml_kind": "element", "xml_name": 'controlElements'})

class SysElemThermoFluidStorageElementsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemThermoFluidStorageElementsType. """
    generic_storage_elements: Optional[SysElemGenericStorageElementsType] = Field(default=None, alias='genericStorageElements', json_schema_extra={"xml_kind": "element", "xml_name": 'genericStorageElements'})
    accumulators: Optional[SysElemAccumulatorsType] = Field(default=None, alias='accumulators', json_schema_extra={"xml_kind": "element", "xml_name": 'accumulators'})
    reservoirs: Optional[SysElemReservoirsType] = Field(default=None, alias='reservoirs', json_schema_extra={"xml_kind": "element", "xml_name": 'reservoirs'})

class SysElemTransformersType(ComplexBaseType):
    """CPACS 3.5.1 sysElemTransformersType. """
    transformer: List[VehicleElementBaseType] = Field(default_factory=list, alias='transformer', json_schema_extra={"xml_kind": "element", "xml_name": 'transformer'})

class SysElemTurbinesType(ComplexBaseType):
    """CPACS 3.5.1 sysElemTurbinesType. """
    turbine: List[VehicleElementBaseType] = Field(default_factory=list, alias='turbine', json_schema_extra={"xml_kind": "element", "xml_name": 'turbine'})

class SysElemVacuumPumpsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemVacuumPumpsType. """
    vacuum_pump: List[VehicleElementBaseType] = Field(default_factory=list, alias='vacuumPump', json_schema_extra={"xml_kind": "element", "xml_name": 'vacuumPump'})

class SysElemValvesType(ComplexBaseType):
    """CPACS 3.5.1 sysElemValvesType. """
    valve: List[VehicleElementBaseType] = Field(default_factory=list, alias='valve', json_schema_extra={"xml_kind": "element", "xml_name": 'valve'})

class SysElemWaterExtractorsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemWaterExtractorsType. """
    water_extractor: List[VehicleElementBaseType] = Field(default_factory=list, alias='waterExtractor', json_schema_extra={"xml_kind": "element", "xml_name": 'waterExtractor'})

class SysElemWaterInjectorsType(ComplexBaseType):
    """CPACS 3.5.1 sysElemWaterInjectorsType. """
    water_injector: List[VehicleElementBaseType] = Field(default_factory=list, alias='waterInjector', json_schema_extra={"xml_kind": "element", "xml_name": 'waterInjector'})

class SystemArchitectureType(ComplexBaseType):
    """CPACS 3.5.1 systemArchitectureType. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    system_type: Optional[SystemTypeType] = Field(default=None, alias='systemType', json_schema_extra={"xml_kind": "element", "xml_name": 'systemType'})
    control_devices: Optional[SystemControlDevicesType] = Field(default=None, alias='controlDevices', json_schema_extra={"xml_kind": "element", "xml_name": 'controlDevices'})
    connections: Optional[SystemConnectionsType] = Field(default=None, alias='connections', json_schema_extra={"xml_kind": "element", "xml_name": 'connections'})

class SystemArchitecturesType(ComplexBaseType):
    """CPACS 3.5.1 systemArchitecturesType. """
    system_architecture: List[SystemArchitectureType] = Field(default_factory=list, alias='systemArchitecture', json_schema_extra={"xml_kind": "element", "xml_name": 'systemArchitecture'})

class SystemConnectionType(ComplexBaseType):
    """CPACS 3.5.1 systemConnectionType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    connection_type: Optional[SystemConnectionTypeConnectionTypeInline] = Field(default=None, alias='connectionType', json_schema_extra={"xml_kind": "element", "xml_name": 'connectionType'})
    control_devices: Optional[SystemControlDevicesType] = Field(default=None, alias='controlDevices', json_schema_extra={"xml_kind": "element", "xml_name": 'controlDevices'})
    source: SourceTargetType = Field(..., alias='source', json_schema_extra={"xml_kind": "element", "xml_name": 'source'})
    target: SourceTargetType = Field(..., alias='target', json_schema_extra={"xml_kind": "element", "xml_name": 'target'})

class SystemConnectionsType(ComplexBaseType):
    """CPACS 3.5.1 systemConnectionsType. """
    connection: List[SystemConnectionType] = Field(default_factory=list, alias='connection', json_schema_extra={"xml_kind": "element", "xml_name": 'connection'})

class SystemControlDevicesType(ComplexBaseType):
    """CPACS 3.5.1 systemControlDevicesType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    state: SystemStateType = Field(..., alias='state', json_schema_extra={"xml_kind": "element", "xml_name": 'state'})

class SystemElementsType(ComplexBaseType):
    """CPACS 3.5.1 systemElementsType. """
    generic_elements: Optional[SysElemGenericElementsType] = Field(default=None, alias='genericElements', json_schema_extra={"xml_kind": "element", "xml_name": 'genericElements'})
    electrical_elements: Optional[SysElemElectricalElementsType] = Field(default=None, alias='electricalElements', json_schema_extra={"xml_kind": "element", "xml_name": 'electricalElements'})
    mechanical_elements: Optional[SysElemMechanicalElementsType] = Field(default=None, alias='mechanicalElements', json_schema_extra={"xml_kind": "element", "xml_name": 'mechanicalElements'})
    pneumatic_elements: Optional[SysElemPneumaticElementsType] = Field(default=None, alias='pneumaticElements', json_schema_extra={"xml_kind": "element", "xml_name": 'pneumaticElements'})
    hydraulic_elements: Optional[SysElemHydraulicElementsType] = Field(default=None, alias='hydraulicElements', json_schema_extra={"xml_kind": "element", "xml_name": 'hydraulicElements'})
    thermo_fluid_elements: Optional[SysElemThermoFluidElementsType] = Field(default=None, alias='thermoFluidElements', json_schema_extra={"xml_kind": "element", "xml_name": 'thermoFluidElements'})

class SystemStateType(ComplexBaseType):
    """CPACS 3.5.1 systemStateType. """
    control_parameter_active: IntegerBaseType = Field(..., alias='controlParameterActive', json_schema_extra={"xml_kind": "element", "xml_name": 'controlParameterActive'})
    control_parameter_inactive: IntegerBaseType = Field(..., alias='controlParameterInactive', json_schema_extra={"xml_kind": "element", "xml_name": 'controlParameterInactive'})

class SystemsType(ComplexBaseType):
    """CPACS 3.5.1 systemsType. """
    generic_systems: Optional[GenericSystemsType] = Field(default=None, alias='genericSystems', json_schema_extra={"xml_kind": "element", "xml_name": 'genericSystems'})
    cockpit_controls: Optional[CockpitControlsType] = Field(default=None, alias='cockpitControls', json_schema_extra={"xml_kind": "element", "xml_name": 'cockpitControls'})
    command_cases: Optional[CommandCasesType] = Field(default=None, alias='commandCases', json_schema_extra={"xml_kind": "element", "xml_name": 'commandCases'})
    control_distributors: Optional[ControlDistributorsType] = Field(default=None, alias='controlDistributors', json_schema_extra={"xml_kind": "element", "xml_name": 'controlDistributors'})
    control_laws: Optional[ControlLawsType] = Field(default=None, alias='controlLaws', json_schema_extra={"xml_kind": "element", "xml_name": 'controlLaws'})

class TailplaneAttachmentAreaType(ComplexBaseType):
    """CPACS 3.5.1 tailplaneAttachmentAreaType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    tailplane_attachment_type: Optional[TailplaneAttachmentAreaTypeTailplaneAttachmentTypeInline] = Field(default=None, alias='tailplaneAttachmentType', json_schema_extra={"xml_kind": "element", "xml_name": 'tailplaneAttachmentType'})
    vtp_interface_definitions: VtpInterfaceDefType = Field(..., alias='vtpInterfaceDefinitions', json_schema_extra={"xml_kind": "element", "xml_name": 'vtpInterfaceDefinitions'})
    htp_interface_definitions: HtpInterfaceDefType = Field(..., alias='htpInterfaceDefinitions', json_schema_extra={"xml_kind": "element", "xml_name": 'htpInterfaceDefinitions'})

class TakeoffPerformanceParametersType(ComplexBaseType):
    """CPACS 3.5.1 takeoffPerformanceParametersType. """
    tod_v_liftoff: DoubleBaseType = Field(..., alias='todVLiftoff', json_schema_extra={"xml_kind": "element", "xml_name": 'todVLiftoff'})
    tod_v2: DoubleBaseType = Field(..., alias='todV2', json_schema_extra={"xml_kind": "element", "xml_name": 'todV2'})
    v_elev_optimal: DoubleBaseType = Field(..., alias='vElevOptimal', json_schema_extra={"xml_kind": "element", "xml_name": 'vElevOptimal'})
    v_rotation_optimal: DoubleBaseType = Field(..., alias='vRotationOptimal', json_schema_extra={"xml_kind": "element", "xml_name": 'vRotationOptimal'})
    v_liftoff: DoubleBaseType = Field(..., alias='vLiftoff', json_schema_extra={"xml_kind": "element", "xml_name": 'vLiftoff'})
    v2: DoubleBaseType = Field(..., alias='v2', json_schema_extra={"xml_kind": "element", "xml_name": 'v2'})
    v1: DoubleBaseType = Field(..., alias='v1', json_schema_extra={"xml_kind": "element", "xml_name": 'v1'})
    v_mcg: DoubleBaseType = Field(..., alias='vMCG', json_schema_extra={"xml_kind": "element", "xml_name": 'vMCG'})
    gamma_check: DoubleBaseType = Field(..., alias='gammaCheck', json_schema_extra={"xml_kind": "element", "xml_name": 'gammaCheck'})

class TangentLinksType(ComplexBaseType):
    """CPACS 3.5.1 tangentLinksType. """
    tangent_link: List[StrutType] = Field(default_factory=list, alias='tangentLink', json_schema_extra={"xml_kind": "element", "xml_name": 'tangentLink'})

class TiedInterfaceType(ComplexBaseType):
    """CPACS 3.5.1 tiedInterfaceType. """
    structural_member1_uid: List[StringUIDBaseType] = Field(default_factory=list, alias='structuralMember1UID', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralMember1UID'})
    structural_member2_uid: List[StringUIDBaseType] = Field(default_factory=list, alias='structuralMember2UID', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralMember2UID'})
    connection_search_radius: Optional[DoubleBaseType] = Field(default=None, alias='connectionSearchRadius', json_schema_extra={"xml_kind": "element", "xml_name": 'connectionSearchRadius'})

class TiedInterfacesType(ComplexBaseType):
    """CPACS 3.5.1 tiedInterfacesType. """
    tied_interface: List[TiedInterfaceType] = Field(default_factory=list, alias='TiedInterface', json_schema_extra={"xml_kind": "element", "xml_name": 'TiedInterface'})

class ToolType(ComplexBaseType):
    """CPACS 3.5.1 toolType. """
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    version: StringBaseType = Field(..., alias='version', json_schema_extra={"xml_kind": "element", "xml_name": 'version'})
    raw_xml: List[str] = Field(default_factory=list, json_schema_extra={"xml_kind": "any", "xml_name": "_any"})

class ToolspecificType(ComplexBaseType):
    """CPACS 3.5.1 toolspecificType. """
    tool: List[ToolType] = Field(default_factory=list, alias='tool', json_schema_extra={"xml_kind": "element", "xml_name": 'tool'})

class TopologyEntriesType(ComplexBaseType):
    """CPACS 3.5.1 topologyEntriesType. """
    topology_entry: List[TopologyEntryType] = Field(default_factory=list, alias='topologyEntry', json_schema_extra={"xml_kind": "element", "xml_name": 'topologyEntry'})

class TopologyEntryType(ComplexBaseType):
    """CPACS 3.5.1 topologyEntryType. """
    dam_point1_uid: StringUIDBaseType = Field(..., alias='damPoint1UID', json_schema_extra={"xml_kind": "element", "xml_name": 'damPoint1UID'})
    dam_point2_uid: StringUIDBaseType = Field(..., alias='damPoint2UID', json_schema_extra={"xml_kind": "element", "xml_name": 'damPoint2UID'})
    rotation: Optional[PointXYZType] = Field(default=None, alias='rotation', json_schema_extra={"xml_kind": "element", "xml_name": 'rotation'})
    stiffness: Optional[StiffnessType] = Field(default=None, alias='stiffness', json_schema_extra={"xml_kind": "element", "xml_name": 'stiffness'})

class ToriType(ComplexBaseType):
    """CPACS 3.5.1 toriType. """
    torus: List[TorusType] = Field(default_factory=list, alias='torus', json_schema_extra={"xml_kind": "element", "xml_name": 'torus'})

class TorisphericalDomeType(ComplexBaseType):
    """CPACS 3.5.1 torisphericalDomeType. """
    dish_radius: DoubleBaseType = Field(..., alias='dishRadius', json_schema_extra={"xml_kind": "element", "xml_name": 'dishRadius'})
    knuckle_radius: DoubleBaseType = Field(..., alias='knuckleRadius', json_schema_extra={"xml_kind": "element", "xml_name": 'knuckleRadius'})

class TorusType(ComplexBaseType):
    """CPACS 3.5.1 torusType. """
    major_radius: DoubleBaseType = Field(..., alias='majorRadius', json_schema_extra={"xml_kind": "element", "xml_name": 'majorRadius'})
    minor_radius: DoubleBaseType = Field(..., alias='minorRadius', json_schema_extra={"xml_kind": "element", "xml_name": 'minorRadius'})
    revolution_angle: Optional[DoubleBaseType] = Field(default=None, alias='revolutionAngle', json_schema_extra={"xml_kind": "element", "xml_name": 'revolutionAngle'})
    transformation: Optional[TransformationSE3Type] = Field(default=None, alias='transformation', json_schema_extra={"xml_kind": "element", "xml_name": 'transformation'})

class TotalOperatingCostType(ComplexBaseType):
    """CPACS 3.5.1 totalOperatingCostType. """
    cost_description: GenericCostType = Field(..., alias='costDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'costDescription'})
    direct_operating_cost: Optional[DirectOperatingCostType] = Field(default=None, alias='directOperatingCost', json_schema_extra={"xml_kind": "element", "xml_name": 'directOperatingCost'})
    indirect_operating_cost: Optional[IndirectOperatingCostType] = Field(default=None, alias='indirectOperatingCost', json_schema_extra={"xml_kind": "element", "xml_name": 'indirectOperatingCost'})

class TrackActuatorType(ComplexBaseType):
    """CPACS 3.5.1 trackActuatorType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    actuator_uid: StringUIDBaseType = Field(..., alias='actuatorUID', json_schema_extra={"xml_kind": "element", "xml_name": 'actuatorUID'})
    material: MaterialDefinitionType = Field(..., alias='material', json_schema_extra={"xml_kind": "element", "xml_name": 'material'})

class TrackJointCoordinatesType(ComplexBaseType):
    """CPACS 3.5.1 trackJointCoordinatesType. """
    name: TrackJointCoordinatesTypeNameInline = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    x: DoubleBaseType = Field(..., alias='x', json_schema_extra={"xml_kind": "element", "xml_name": 'x'})
    dy: Optional[DoubleBaseType] = Field(default=None, alias='dy', json_schema_extra={"xml_kind": "element", "xml_name": 'dy'})
    z: DoubleBaseType = Field(..., alias='z', json_schema_extra={"xml_kind": "element", "xml_name": 'z'})

class TrackJointPositionType(ComplexBaseType):
    """CPACS 3.5.1 trackJointPositionType. """
    control_parameters: StringVectorBaseType = Field(..., alias='controlParameters', json_schema_extra={"xml_kind": "element", "xml_name": 'controlParameters'})
    joint_coordinates: TrackJointCoordinatesType = Field(..., alias='jointCoordinates', json_schema_extra={"xml_kind": "element", "xml_name": 'jointCoordinates'})

class TrackJointPositionsType(ComplexBaseType):
    """CPACS 3.5.1 trackJointPositionsType. """
    joint_position: List[TrackJointPositionType] = Field(default_factory=list, alias='jointPosition', json_schema_extra={"xml_kind": "element", "xml_name": 'jointPosition'})

class TrackSecondaryStructureType(ComplexBaseType):
    """CPACS 3.5.1 trackSecondaryStructureType. """
    material_uid: StringUIDBaseType = Field(..., alias='materialUID', json_schema_extra={"xml_kind": "element", "xml_name": 'materialUID'})

class TrackStructureType(ComplexBaseType):
    """CPACS 3.5.1 trackStructureType. """
    struts: TrackStrutsType = Field(..., alias='struts', json_schema_extra={"xml_kind": "element", "xml_name": 'struts'})
    joint_positions: TrackJointPositionsType = Field(..., alias='jointPositions', json_schema_extra={"xml_kind": "element", "xml_name": 'jointPositions'})
    control_surface_attachment: Optional[TrackSecondaryStructureType] = Field(default=None, alias='controlSurfaceAttachment', json_schema_extra={"xml_kind": "element", "xml_name": 'controlSurfaceAttachment'})
    carriage: Optional[TrackSecondaryStructureType] = Field(default=None, alias='carriage', json_schema_extra={"xml_kind": "element", "xml_name": 'carriage'})
    side_panels: Optional[TrackSecondaryStructureType] = Field(default=None, alias='sidePanels', json_schema_extra={"xml_kind": "element", "xml_name": 'sidePanels'})
    upper_panel: Optional[TrackSecondaryStructureType] = Field(default=None, alias='upperPanel', json_schema_extra={"xml_kind": "element", "xml_name": 'upperPanel'})
    lower_panel: Optional[TrackSecondaryStructureType] = Field(default=None, alias='lowerPanel', json_schema_extra={"xml_kind": "element", "xml_name": 'lowerPanel'})
    roller_track: Optional[TrackSecondaryStructureType] = Field(default=None, alias='rollerTrack', json_schema_extra={"xml_kind": "element", "xml_name": 'rollerTrack'})
    ribs: Optional[TrackSecondaryStructureType] = Field(default=None, alias='ribs', json_schema_extra={"xml_kind": "element", "xml_name": 'ribs'})
    fairing: Optional[TrackSecondaryStructureType] = Field(default=None, alias='fairing', json_schema_extra={"xml_kind": "element", "xml_name": 'fairing'})

class TrackStrutType(ComplexBaseType):
    """CPACS 3.5.1 trackStrutType. """
    name: TrackStrutTypeNameInline = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    material_uid: StringUIDBaseType = Field(..., alias='materialUID', json_schema_extra={"xml_kind": "element", "xml_name": 'materialUID'})
    profile_uid: StringUIDBaseType = Field(..., alias='profileUID', json_schema_extra={"xml_kind": "element", "xml_name": 'profileUID'})

class TrackStrutsType(ComplexBaseType):
    """CPACS 3.5.1 trackStrutsType. """
    strut: List[TrackStrutType] = Field(default_factory=list, alias='strut', json_schema_extra={"xml_kind": "element", "xml_name": 'strut'})

class TrailingEdgeDeviceType(ComplexBaseType):
    """CPACS 3.5.1 trailingEdgeDeviceType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    parent_uid: StringUIDBaseType = Field(..., alias='parentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'parentUID'})
    outer_shape: ControlSurfaceOuterShapeTrailingEdgeType = Field(..., alias='outerShape', json_schema_extra={"xml_kind": "element", "xml_name": 'outerShape'})
    wing_cut_out: Optional[ControlSurfaceWingCutOutType] = Field(default=None, alias='wingCutOut', json_schema_extra={"xml_kind": "element", "xml_name": 'wingCutOut'})
    structure: Optional[WingComponentSegmentStructureType] = Field(default=None, alias='structure', json_schema_extra={"xml_kind": "element", "xml_name": 'structure'})
    path: ControlSurfacePathType = Field(..., alias='path', json_schema_extra={"xml_kind": "element", "xml_name": 'path'})
    tracks: Optional[ControlSurfaceTracksType] = Field(default=None, alias='tracks', json_schema_extra={"xml_kind": "element", "xml_name": 'tracks'})
    actuators: Optional[ControlSurfaceActuatorsType] = Field(default=None, alias='actuators', json_schema_extra={"xml_kind": "element", "xml_name": 'actuators'})
    cruise_rollers: Optional[CruiseRollersType] = Field(default=None, alias='cruiseRollers', json_schema_extra={"xml_kind": "element", "xml_name": 'cruiseRollers'})
    interconnection_struts: Optional[InterconnectionStrutsType] = Field(default=None, alias='interconnectionStruts', json_schema_extra={"xml_kind": "element", "xml_name": 'interconnectionStruts'})
    z_couplings: Optional[ZCouplingsType] = Field(default=None, alias='zCouplings', json_schema_extra={"xml_kind": "element", "xml_name": 'zCouplings'})

class TrailingEdgeDevicesType(ComplexBaseType):
    """CPACS 3.5.1 trailingEdgeDevicesType. """
    trailing_edge_device: List[TrailingEdgeDeviceType] = Field(default_factory=list, alias='trailingEdgeDevice', json_schema_extra={"xml_kind": "element", "xml_name": 'trailingEdgeDevice'})

class TrajectoriesType(ComplexBaseType):
    """CPACS 3.5.1 trajectoriesType. """
    trajectory: List[TrajectoryType] = Field(default_factory=list, alias='trajectory', json_schema_extra={"xml_kind": "element", "xml_name": 'trajectory'})

class TrajectoryGlobalType(ComplexBaseType):
    """CPACS 3.5.1 trajectoryGlobalType. """
    fuel_mass: DoubleBaseType = Field(..., alias='fuelMass', json_schema_extra={"xml_kind": "element", "xml_name": 'fuelMass'})
    time: DoubleBaseType = Field(..., alias='time', json_schema_extra={"xml_kind": "element", "xml_name": 'time'})
    distance: DoubleBaseType = Field(..., alias='distance', json_schema_extra={"xml_kind": "element", "xml_name": 'distance'})
    radiative_forcing: Optional[RadiativeForcingType] = Field(default=None, alias='radiativeForcing', json_schema_extra={"xml_kind": "element", "xml_name": 'radiativeForcing'})
    delta_temperature: Optional[DeltaTemperatureType] = Field(default=None, alias='deltaTemperature', json_schema_extra={"xml_kind": "element", "xml_name": 'deltaTemperature'})
    n_ox_mass: Optional[DoubleBaseType] = Field(default=None, alias='nOXMass', json_schema_extra={"xml_kind": "element", "xml_name": 'nOXMass'})
    n_ox_mass_humid: Optional[DoubleBaseType] = Field(default=None, alias='nOXMassHumid', json_schema_extra={"xml_kind": "element", "xml_name": 'nOXMassHumid'})
    c_o2_mass: Optional[DoubleBaseType] = Field(default=None, alias='cO2Mass', json_schema_extra={"xml_kind": "element", "xml_name": 'cO2Mass'})
    c_o_mass: Optional[DoubleBaseType] = Field(default=None, alias='cOMass', json_schema_extra={"xml_kind": "element", "xml_name": 'cOMass'})
    h2_o_mass: Optional[DoubleBaseType] = Field(default=None, alias='h2OMass', json_schema_extra={"xml_kind": "element", "xml_name": 'h2OMass'})
    s_o2_mass: Optional[DoubleBaseType] = Field(default=None, alias='sO2Mass', json_schema_extra={"xml_kind": "element", "xml_name": 'sO2Mass'})
    h_c_mass: Optional[DoubleBaseType] = Field(default=None, alias='hCMass', json_schema_extra={"xml_kind": "element", "xml_name": 'hCMass'})
    soot_mass: Optional[DoubleBaseType] = Field(default=None, alias='sootMass', json_schema_extra={"xml_kind": "element", "xml_name": 'sootMass'})

class TrajectoryType(ComplexBaseType):
    """CPACS 3.5.1 trajectoryType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    mission_uid: Optional[StringUIDBaseType] = Field(default=None, alias='missionUID', json_schema_extra={"xml_kind": "element", "xml_name": 'missionUID'})
    global_: Optional[TrajectoryGlobalType] = Field(default=None, alias='global', json_schema_extra={"xml_kind": "element", "xml_name": 'global'})
    flight_points: Optional[FlightPointType] = Field(default=None, alias='flightPoints', json_schema_extra={"xml_kind": "element", "xml_name": 'flightPoints'})

class Transformation2DType(ComplexBaseType):
    """CPACS 3.5.1 transformation2DType. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    scaling: Optional[PointXYType] = Field(default=None, alias='scaling', json_schema_extra={"xml_kind": "element", "xml_name": 'scaling'})
    rotation: Optional[PointZType] = Field(default=None, alias='rotation', json_schema_extra={"xml_kind": "element", "xml_name": 'rotation'})
    translation: Optional[PointXYType] = Field(default=None, alias='translation', json_schema_extra={"xml_kind": "element", "xml_name": 'translation'})

class TransformationSE3Type(ComplexBaseType):
    """CPACS 3.5.1 transformationSE3Type. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    rotation: Optional[PointType] = Field(default=None, alias='rotation', json_schema_extra={"xml_kind": "element", "xml_name": 'rotation'})
    translation: Optional[PointAbsRelType] = Field(default=None, alias='translation', json_schema_extra={"xml_kind": "element", "xml_name": 'translation'})

class TransformationType(ComplexBaseType):
    """CPACS 3.5.1 transformationType. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    scaling: Optional[PointType] = Field(default=None, alias='scaling', json_schema_extra={"xml_kind": "element", "xml_name": 'scaling'})
    rotation: Optional[PointType] = Field(default=None, alias='rotation', json_schema_extra={"xml_kind": "element", "xml_name": 'rotation'})
    translation: Optional[PointAbsRelType] = Field(default=None, alias='translation', json_schema_extra={"xml_kind": "element", "xml_name": 'translation'})

class TransientBreakdownDataType(ComplexBaseType):
    """CPACS 3.5.1 transientBreakdownDataType. """
    power_flow: List[PowerFlowTrajectoryType] = Field(default_factory=list, alias='powerFlow', json_schema_extra={"xml_kind": "element", "xml_name": 'powerFlow'})

class TransientCaseSpecificationType(ComplexBaseType):
    """CPACS 3.5.1 transientCaseSpecificationType. """
    trajectory_uid: StringUIDBaseType = Field(..., alias='trajectoryUID', json_schema_extra={"xml_kind": "element", "xml_name": 'trajectoryUID'})

class TransientCaseType(ComplexBaseType):
    """CPACS 3.5.1 transientCaseType. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    specification: TransientCaseSpecificationType = Field(..., alias='specification', json_schema_extra={"xml_kind": "element", "xml_name": 'specification'})
    power_breakdown_data: TransientBreakdownDataType = Field(..., alias='powerBreakdownData', json_schema_extra={"xml_kind": "element", "xml_name": 'powerBreakdownData'})

class TransientCasesType(ComplexBaseType):
    """CPACS 3.5.1 transientCasesType. """
    transient_case: List[TransientCaseType] = Field(default_factory=list, alias='transientCase', json_schema_extra={"xml_kind": "element", "xml_name": 'transientCase'})

class TransmissionGearRatioType(ComplexBaseType):
    """CPACS 3.5.1 transmissionGearRatioType. """
    reference_shaft_input_uid: Optional[StringUIDBaseType] = Field(default=None, alias='referenceShaftInputUID', json_schema_extra={"xml_kind": "element", "xml_name": 'referenceShaftInputUID'})
    ratio: DoubleBaseType = Field(..., alias='ratio', json_schema_extra={"xml_kind": "element", "xml_name": 'ratio'})

class TransmissionShaftInputType(ComplexBaseType):
    """CPACS 3.5.1 transmissionShaftInputType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    nominal_rotations_per_minute: DoubleBaseType = Field(..., alias='nominalRotationsPerMinute', json_schema_extra={"xml_kind": "element", "xml_name": 'nominalRotationsPerMinute'})

class TransmissionShaftInputsType(ComplexBaseType):
    """CPACS 3.5.1 transmissionShaftInputsType. """
    shaft_input: List[TransmissionShaftInputType] = Field(default_factory=list, alias='shaftInput', json_schema_extra={"xml_kind": "element", "xml_name": 'shaftInput'})

class TransmissionShaftOutputType(ComplexBaseType):
    """CPACS 3.5.1 transmissionShaftOutputType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    nominal_rotations_per_minute: Optional[DoubleBaseType] = Field(default=None, alias='nominalRotationsPerMinute', json_schema_extra={"xml_kind": "element", "xml_name": 'nominalRotationsPerMinute'})
    gear_ratio: Optional[TransmissionGearRatioType] = Field(default=None, alias='gearRatio', json_schema_extra={"xml_kind": "element", "xml_name": 'gearRatio'})

class TransmissionShaftOutputsType(ComplexBaseType):
    """CPACS 3.5.1 transmissionShaftOutputsType. """
    shaftoutput: List[TransmissionShaftOutputType] = Field(default_factory=list, alias='shaftoutput', json_schema_extra={"xml_kind": "element", "xml_name": 'shaftoutput'})

class TransmissionType(ComplexBaseType):
    """CPACS 3.5.1 transmissionType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    transformation: Optional[TransformationType] = Field(default=None, alias='transformation', json_schema_extra={"xml_kind": "element", "xml_name": 'transformation'})
    shaft_inputs: Optional[TransmissionShaftInputsType] = Field(default=None, alias='shaftInputs', json_schema_extra={"xml_kind": "element", "xml_name": 'shaftInputs'})
    shaft_outputs: Optional[TransmissionShaftOutputsType] = Field(default=None, alias='shaftOutputs', json_schema_extra={"xml_kind": "element", "xml_name": 'shaftOutputs'})

class TransmissionsType(ComplexBaseType):
    """CPACS 3.5.1 transmissionsType. """
    transmission: List[TransmissionType] = Field(default_factory=list, alias='transmission', json_schema_extra={"xml_kind": "element", "xml_name": 'transmission'})

class TrimCaseType(ComplexBaseType):
    """CPACS 3.5.1 trimCaseType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    trim_req_uid: StringUIDBaseType = Field(..., alias='trimReqUID', json_schema_extra={"xml_kind": "element", "xml_name": 'trimReqUID'})
    trim_result: Optional[FlightDynamicsTrimResultType] = Field(default=None, alias='trimResult', json_schema_extra={"xml_kind": "element", "xml_name": 'trimResult'})
    linear_model: Optional[FlightDynamicsLinearModelType] = Field(default=None, alias='linearModel', json_schema_extra={"xml_kind": "element", "xml_name": 'linearModel'})
    linear_model_description: Optional[StringBaseType] = Field(default=None, alias='linearModelDescription', json_schema_extra={"xml_kind": "element", "xml_name": 'linearModelDescription'})

class TrimRequirementType(CPACSBaseModel):
    """CPACS 3.5.1 trimRequirementType. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    flight_point_uid: StringUIDBaseType = Field(..., alias='flightPointUID', json_schema_extra={"xml_kind": "element", "xml_name": 'flightPointUID'})
    weight_and_balance_uid: Optional[StringUIDBaseType] = Field(default=None, alias='weightAndBalanceUID', json_schema_extra={"xml_kind": "element", "xml_name": 'weightAndBalanceUID'})
    configurations: Optional[PerformanceRequirementConfigurationsType] = Field(default=None, alias='configurations', json_schema_extra={"xml_kind": "element", "xml_name": 'configurations'})
    performance_maps: Optional[PerformanceMapSelectionType] = Field(default=None, alias='performanceMaps', json_schema_extra={"xml_kind": "element", "xml_name": 'performanceMaps'})

class TrimRequirementsType(ComplexBaseType):
    """CPACS 3.5.1 trimRequirementsType. """
    trim_requirement: List[TrimRequirementType] = Field(default_factory=list, alias='trimRequirement', json_schema_extra={"xml_kind": "element", "xml_name": 'trimRequirement'})

class TrimType(ComplexBaseType):
    """CPACS 3.5.1 trimType. """
    trim_case: List[TrimCaseType] = Field(default_factory=list, alias='trimCase', json_schema_extra={"xml_kind": "element", "xml_name": 'trimCase'})

class UIDGroupDefinitionType(ComplexBaseType):
    """CPACS 3.5.1 uIDGroupDefinitionType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: Optional[StringBaseType] = Field(default=None, alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    structural_member_uid: List[StringUIDBaseType] = Field(default_factory=list, alias='structuralMemberUID', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralMemberUID'})
    structural_element_uid: List[StringUIDBaseType] = Field(default_factory=list, alias='structuralElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralElementUID'})
    entity_uid: List[StringUIDBaseType] = Field(default_factory=list, alias='entityUID', json_schema_extra={"xml_kind": "element", "xml_name": 'entityUID'})

class UIDGroupDefinitionsType(ComplexBaseType):
    """CPACS 3.5.1 uIDGroupDefinitionsType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    uid_group_definition: List[UIDGroupDefinitionType] = Field(default_factory=list, alias='UIDGroupDefinition', json_schema_extra={"xml_kind": "element", "xml_name": 'UIDGroupDefinition'})

class UIDSequenceType(ComplexBaseType):
    """CPACS 3.5.1 uIDSequenceType. """
    u_id: List[StringUIDBaseType] = Field(default_factory=list, alias='uID', json_schema_extra={"xml_kind": "element", "xml_name": 'uID'})

class UpperLinksType(ComplexBaseType):
    """CPACS 3.5.1 upperLinksType. """
    upper_link: List[StrutType] = Field(default_factory=list, alias='upperLink', json_schema_extra={"xml_kind": "element", "xml_name": 'upperLink'})

class VariableSegmentType(ComplexBaseType):
    """CPACS 3.5.1 variableSegmentType. """
    segment_uid: StringUIDBaseType = Field(..., alias='segmentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'segmentUID'})
    variable_conditions: VariableSegmentTypeVariableConditionsInline = Field(..., alias='variableConditions', json_schema_extra={"xml_kind": "element", "xml_name": 'variableConditions'})

class VariableSegmentsType(ComplexBaseType):
    """CPACS 3.5.1 variableSegmentsType. """
    variable_segment: List[VariableSegmentType] = Field(default_factory=list, alias='variableSegment', json_schema_extra={"xml_kind": "element", "xml_name": 'variableSegment'})

class VehiclesType(ComplexBaseType):
    """CPACS 3.5.1 vehiclesType. """
    aircraft: Optional[AircraftType] = Field(default=None, alias='aircraft', json_schema_extra={"xml_kind": "element", "xml_name": 'aircraft'})
    rotorcraft: Optional[RotorcraftType] = Field(default=None, alias='rotorcraft', json_schema_extra={"xml_kind": "element", "xml_name": 'rotorcraft'})
    engines: Optional[EnginesType] = Field(default=None, alias='engines', json_schema_extra={"xml_kind": "element", "xml_name": 'engines'})
    performance_cases: Optional[GlobalPerformanceCasesType] = Field(default=None, alias='performanceCases', json_schema_extra={"xml_kind": "element", "xml_name": 'performanceCases'})
    flight_points: Optional[FlightPointsType] = Field(default=None, alias='flightPoints', json_schema_extra={"xml_kind": "element", "xml_name": 'flightPoints'})
    profiles: Optional[ProfilesType] = Field(default=None, alias='profiles', json_schema_extra={"xml_kind": "element", "xml_name": 'profiles'})
    structural_elements: Optional[StructuralElementsType] = Field(default=None, alias='structuralElements', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralElements'})
    deck_elements: Optional[DeckElementsType] = Field(default=None, alias='deckElements', json_schema_extra={"xml_kind": "element", "xml_name": 'deckElements'})
    system_elements: Optional[SystemElementsType] = Field(default=None, alias='systemElements', json_schema_extra={"xml_kind": "element", "xml_name": 'systemElements'})
    materials: Optional[MaterialsType] = Field(default=None, alias='materials', json_schema_extra={"xml_kind": "element", "xml_name": 'materials'})
    energy_carriers: Optional[EnergyCarriersType] = Field(default=None, alias='energyCarriers', json_schema_extra={"xml_kind": "element", "xml_name": 'energyCarriers'})

class VersionInfoType(ComplexBaseType):
    """CPACS 3.5.1 versionInfoType. """
    version: str = Field(..., alias='version', json_schema_extra={"xml_kind": "attribute", "xml_name": 'version'})
    cpacs_version: str = Field(..., alias='cpacsVersion', json_schema_extra={"xml_kind": "element", "xml_name": 'cpacsVersion'})
    description: StringBaseType = Field(..., alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    timestamp: DateTimeBaseType = Field(..., alias='timestamp', json_schema_extra={"xml_kind": "element", "xml_name": 'timestamp'})
    creator: StringBaseType = Field(..., alias='creator', json_schema_extra={"xml_kind": "element", "xml_name": 'creator'})
    change_log: Optional[ChangeLogType] = Field(default=None, alias='changeLog', json_schema_extra={"xml_kind": "element", "xml_name": 'changeLog'})

class VersionInfosType(ComplexBaseType):
    """CPACS 3.5.1 versionInfosType. """
    version_info: List[VersionInfoType] = Field(default_factory=list, alias='versionInfo', json_schema_extra={"xml_kind": "element", "xml_name": 'versionInfo'})

class VesselSkinLayersType(ComplexBaseType):
    """CPACS 3.5.1 vesselSkinLayersType. """
    skin_layer: List[SkinType] = Field(default_factory=list, alias='skinLayer', json_schema_extra={"xml_kind": "element", "xml_name": 'skinLayer'})

class VesselStructureType(ComplexBaseType):
    """CPACS 3.5.1 vesselStructureType. """
    stringers: Optional[StringersAssemblyType] = Field(default=None, alias='stringers', json_schema_extra={"xml_kind": "element", "xml_name": 'stringers'})
    frames: Optional[FramesAssemblyType] = Field(default=None, alias='frames', json_schema_extra={"xml_kind": "element", "xml_name": 'frames'})
    skin_layers: Optional[VesselSkinLayersType] = Field(default=None, alias='skinLayers', json_schema_extra={"xml_kind": "element", "xml_name": 'skinLayers'})
    walls: Optional[WallsType] = Field(default=None, alias='walls', json_schema_extra={"xml_kind": "element", "xml_name": 'walls'})

class VesselType(ComplexBaseType):
    """CPACS 3.5.1 vesselType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    transformation: TransformationType = Field(..., alias='transformation', json_schema_extra={"xml_kind": "element", "xml_name": 'transformation'})
    sections: Optional[FuselageSectionsType] = Field(default=None, alias='sections', json_schema_extra={"xml_kind": "element", "xml_name": 'sections'})
    segments: Optional[FuselageSegmentsType] = Field(default=None, alias='segments', json_schema_extra={"xml_kind": "element", "xml_name": 'segments'})
    cylinder_radius: Optional[DoubleBaseType] = Field(default=None, alias='cylinderRadius', json_schema_extra={"xml_kind": "element", "xml_name": 'cylinderRadius'})
    cylinder_length: Optional[DoubleBaseType] = Field(default=None, alias='cylinderLength', json_schema_extra={"xml_kind": "element", "xml_name": 'cylinderLength'})
    dome_type: Optional[DomeTypeType] = Field(default=None, alias='domeType', json_schema_extra={"xml_kind": "element", "xml_name": 'domeType'})
    structure: Optional[VesselStructureType] = Field(default=None, alias='structure', json_schema_extra={"xml_kind": "element", "xml_name": 'structure'})
    volume: Optional[FuelTankVolumeType] = Field(default=None, alias='volume', json_schema_extra={"xml_kind": "element", "xml_name": 'volume'})
    burst_pressure: Optional[DoubleBaseType] = Field(default=None, alias='burstPressure', json_schema_extra={"xml_kind": "element", "xml_name": 'burstPressure'})

class VesselsType(ComplexBaseType):
    """CPACS 3.5.1 vesselsType. """
    vessel: List[VesselType] = Field(default_factory=list, alias='vessel', json_schema_extra={"xml_kind": "element", "xml_name": 'vessel'})

class VtpFrameDefType(ComplexBaseType):
    """CPACS 3.5.1 vtpFrameDefType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    vtp_frame_uid: StringUIDBaseType = Field(..., alias='vtpFrameUID', json_schema_extra={"xml_kind": "element", "xml_name": 'vtpFrameUID'})
    vtp_frame_plus1: Optional[BooleanBaseType] = Field(default=None, alias='vtpFramePlus1', json_schema_extra={"xml_kind": "element", "xml_name": 'vtpFramePlus1'})
    vtp_frame_sheet_elem_uid: StringUIDBaseType = Field(..., alias='vtpFrameSheetElemUID', json_schema_extra={"xml_kind": "element", "xml_name": 'vtpFrameSheetElemUID'})
    vtp_frame_reinf_base_struct_elem_uid: StringUIDBaseType = Field(..., alias='vtpFrameReinfBaseStructElemUID', json_schema_extra={"xml_kind": "element", "xml_name": 'vtpFrameReinfBaseStructElemUID'})
    vtp_frame_reinf_horiz_struct_elem_uid: StringUIDBaseType = Field(..., alias='vtpFrameReinfHorizStructElemUID', json_schema_extra={"xml_kind": "element", "xml_name": 'vtpFrameReinfHorizStructElemUID'})
    vtp_frame_reinf_radial_struct_elem_uid: StringUIDBaseType = Field(..., alias='vtpFrameReinfRadialStructElemUID', json_schema_extra={"xml_kind": "element", "xml_name": 'vtpFrameReinfRadialStructElemUID'})

class VtpInterfaceDefType(ComplexBaseType):
    """CPACS 3.5.1 vtpInterfaceDefType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    vtp_frame_definitions: List[VtpFrameDefType] = Field(default_factory=list, alias='vtpFrameDefinitions', json_schema_extra={"xml_kind": "element", "xml_name": 'vtpFrameDefinitions'})
    vtp_area_tolerance_x: Optional[DoubleBaseType] = Field(default=None, alias='vtpAreaToleranceX', json_schema_extra={"xml_kind": "element", "xml_name": 'vtpAreaToleranceX'})
    vtp_area_tolerance_z: Optional[DoubleBaseType] = Field(default=None, alias='vtpAreaToleranceZ', json_schema_extra={"xml_kind": "element", "xml_name": 'vtpAreaToleranceZ'})
    vtp_reinf_rel_z: DoubleBaseType = Field(..., alias='vtpReinfRelZ', json_schema_extra={"xml_kind": "element", "xml_name": 'vtpReinfRelZ'})
    vtp_reinf_rel_width: DoubleBaseType = Field(..., alias='vtpReinfRelWidth', json_schema_extra={"xml_kind": "element", "xml_name": 'vtpReinfRelWidth'})
    vtp_intersection_arc: DoubleBaseType = Field(..., alias='vtpIntersectionArc', json_schema_extra={"xml_kind": "element", "xml_name": 'vtpIntersectionArc'})
    vtp_attachment_struct_elem_uid: StringUIDBaseType = Field(..., alias='vtpAttachmentStructElemUID', json_schema_extra={"xml_kind": "element", "xml_name": 'vtpAttachmentStructElemUID'})

class WallPositionType(CPACSBaseModel):
    """CPACS 3.5.1 wallPositionType. Definition of a wall position to place walls inside fuselage."""
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    bulkhead_uid: Optional[StringUIDBaseType] = Field(default=None, alias='bulkheadUID', json_schema_extra={"xml_kind": "element", "xml_name": 'bulkheadUID'})
    wall_segment_uid: Optional[StringUIDBaseType] = Field(default=None, alias='wallSegmentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'wallSegmentUID'})
    fuselage_section_uid: Optional[StringUIDBaseType] = Field(default=None, alias='fuselageSectionUID', json_schema_extra={"xml_kind": "element", "xml_name": 'fuselageSectionUID'})
    section_uid: Optional[StringUIDBaseType] = Field(default=None, alias='sectionUID', json_schema_extra={"xml_kind": "element", "xml_name": 'sectionUID'})
    x: Optional[DoubleBaseType] = Field(default=None, alias='x', json_schema_extra={"xml_kind": "element", "xml_name": 'x'})
    y: DoubleBaseType = Field(..., alias='y', json_schema_extra={"xml_kind": "element", "xml_name": 'y'})
    z: DoubleBaseType = Field(..., alias='z', json_schema_extra={"xml_kind": "element", "xml_name": 'z'})

class WallPositionUIDsType(CPACSBaseModel):
    """CPACS 3.5.1 wallPositionUIDsType. """
    wall_position_uid: List[StringUIDBaseType] = Field(default_factory=list, alias='wallPositionUID', json_schema_extra={"xml_kind": "element", "xml_name": 'wallPositionUID'})

class WallPositionsType(ComplexBaseType):
    """CPACS 3.5.1 wallPositionsType. Definition of wall positions to place walls inside fuselage."""
    wall_position: List[WallPositionType] = Field(default_factory=list, alias='wallPosition', json_schema_extra={"xml_kind": "element", "xml_name": 'wallPosition'})

class WallSegmentType(CPACSBaseModel):
    """CPACS 3.5.1 wallSegmentType. """
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    phi: WallSegmentTypePhiInline = Field(..., alias='phi', json_schema_extra={"xml_kind": "element", "xml_name": 'phi'})
    double_sided_extrusion: Optional[BooleanBaseType] = Field(default=None, alias='doubleSidedExtrusion', json_schema_extra={"xml_kind": "element", "xml_name": 'doubleSidedExtrusion'})
    flush_connection_start: Optional[BooleanBaseType] = Field(default=None, alias='flushConnectionStart', json_schema_extra={"xml_kind": "element", "xml_name": 'flushConnectionStart'})
    flush_connection_end: Optional[BooleanBaseType] = Field(default=None, alias='flushConnectionEnd', json_schema_extra={"xml_kind": "element", "xml_name": 'flushConnectionEnd'})
    bounding_element_ui_ds: Optional[BoundingElementUIDsType] = Field(default=None, alias='boundingElementUIDs', json_schema_extra={"xml_kind": "element", "xml_name": 'boundingElementUIDs'})
    structural_wall_element_uid: Optional[StringUIDBaseType] = Field(default=None, alias='structuralWallElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralWallElementUID'})
    wall_position_ui_ds: WallPositionUIDsType = Field(..., alias='wallPositionUIDs', json_schema_extra={"xml_kind": "element", "xml_name": 'wallPositionUIDs'})

class WallSegmentsType(ComplexBaseType):
    """CPACS 3.5.1 wallSegmentsType. """
    wall_segment: List[WallSegmentType] = Field(default_factory=list, alias='wallSegment', json_schema_extra={"xml_kind": "element", "xml_name": 'wallSegment'})

class WallsType(ComplexBaseType):
    """CPACS 3.5.1 wallsType. """
    wall_positions: WallPositionsType = Field(..., alias='wallPositions', json_schema_extra={"xml_kind": "element", "xml_name": 'wallPositions'})
    wall_segments: WallSegmentsType = Field(..., alias='wallSegments', json_schema_extra={"xml_kind": "element", "xml_name": 'wallSegments'})

class WebType(ComplexBaseType):
    """CPACS 3.5.1 webType. """
    material: MaterialDefinitionType = Field(..., alias='material', json_schema_extra={"xml_kind": "element", "xml_name": 'material'})
    rel_pos: DoubleBaseType = Field(..., alias='relPos', json_schema_extra={"xml_kind": "element", "xml_name": 'relPos'})

class WeightAndBalanceCaseType(ComplexBaseType):
    """CPACS 3.5.1 weightAndBalanceCaseType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: Optional[StringBaseType] = Field(default=None, alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    configurations: Optional[ConfigurationReferencesType] = Field(default=None, alias='configurations', json_schema_extra={"xml_kind": "element", "xml_name": 'configurations'})
    mass: StringVectorBaseType = Field(..., alias='mass', json_schema_extra={"xml_kind": "element", "xml_name": 'mass'})
    co_g: Optional[PointListType] = Field(default=None, alias='coG', json_schema_extra={"xml_kind": "element", "xml_name": 'coG'})
    mass_intertia: Optional[PointListType] = Field(default=None, alias='massIntertia', json_schema_extra={"xml_kind": "element", "xml_name": 'massIntertia'})

class WeightAndBalanceFuelInTankType(ComplexBaseType):
    """CPACS 3.5.1 weightAndBalanceFuelInTankType. """
    tank_uid: StringUIDBaseType = Field(..., alias='tankUID', json_schema_extra={"xml_kind": "element", "xml_name": 'tankUID'})
    fuel_uid: Optional[StringUIDBaseType] = Field(default=None, alias='fuelUID', json_schema_extra={"xml_kind": "element", "xml_name": 'fuelUID'})
    mass: StringVectorBaseType = Field(..., alias='mass', json_schema_extra={"xml_kind": "element", "xml_name": 'mass'})
    co_g: PointListXYZVectorType = Field(..., alias='coG', json_schema_extra={"xml_kind": "element", "xml_name": 'coG'})
    mass_inertia: MassInertiaVectorType = Field(..., alias='massInertia', json_schema_extra={"xml_kind": "element", "xml_name": 'massInertia'})
    tank_fill_level: Optional[StringVectorBaseType] = Field(default=None, alias='tankFillLevel', json_schema_extra={"xml_kind": "element", "xml_name": 'tankFillLevel'})

class WeightAndBalanceFuelInTanksType(ComplexBaseType):
    """CPACS 3.5.1 weightAndBalanceFuelInTanksType. """
    fuel_in_tank: List[WeightAndBalanceFuelInTankType] = Field(default_factory=list, alias='fuelInTank', json_schema_extra={"xml_kind": "element", "xml_name": 'fuelInTank'})

class WeightAndBalanceFuelType(ComplexBaseType):
    """CPACS 3.5.1 weightAndBalanceFuelType. """
    mass: StringVectorBaseType = Field(..., alias='mass', json_schema_extra={"xml_kind": "element", "xml_name": 'mass'})
    co_g: PointListXYZVectorType = Field(..., alias='coG', json_schema_extra={"xml_kind": "element", "xml_name": 'coG'})
    mass_inertia: MassInertiaVectorType = Field(..., alias='massInertia', json_schema_extra={"xml_kind": "element", "xml_name": 'massInertia'})
    fuel_in_tanks: Optional[WeightAndBalanceFuelInTanksType] = Field(default=None, alias='fuelInTanks', json_schema_extra={"xml_kind": "element", "xml_name": 'fuelInTanks'})

class WeightAndBalancePayloadType(ComplexBaseType):
    """CPACS 3.5.1 weightAndBalancePayloadType. """
    mass: StringVectorBaseType = Field(..., alias='mass', json_schema_extra={"xml_kind": "element", "xml_name": 'mass'})
    co_g: PointListXYZVectorType = Field(..., alias='coG', json_schema_extra={"xml_kind": "element", "xml_name": 'coG'})
    mass_inertia: MassInertiaVectorType = Field(..., alias='massInertia', json_schema_extra={"xml_kind": "element", "xml_name": 'massInertia'})
    m_paxx: Optional[WeightAndBalancemPaxxType] = Field(default=None, alias='mPaxx', json_schema_extra={"xml_kind": "element", "xml_name": 'mPaxx'})
    m_cargos: Optional[WeightAndBalancemCargosType] = Field(default=None, alias='mCargos', json_schema_extra={"xml_kind": "element", "xml_name": 'mCargos'})

class WeightAndBalanceType(ComplexBaseType):
    """CPACS 3.5.1 weightAndBalanceType. """
    operational_cases: Optional[OperationalCasesType] = Field(default=None, alias='operationalCases', json_schema_extra={"xml_kind": "element", "xml_name": 'operationalCases'})
    certification_cases: Optional[CertificationCasesType] = Field(default=None, alias='certificationCases', json_schema_extra={"xml_kind": "element", "xml_name": 'certificationCases'})

class WeightAndBalancemCargosType(ComplexBaseType):
    """CPACS 3.5.1 weightAndBalancemCargosType. """
    mass: StringVectorBaseType = Field(..., alias='mass', json_schema_extra={"xml_kind": "element", "xml_name": 'mass'})
    co_g: PointListXYZVectorType = Field(..., alias='coG', json_schema_extra={"xml_kind": "element", "xml_name": 'coG'})
    mass_inertia: MassInertiaVectorType = Field(..., alias='massInertia', json_schema_extra={"xml_kind": "element", "xml_name": 'massInertia'})
    m_cargo: List[StringUIDBaseType] = Field(default_factory=list, alias='mCargo', json_schema_extra={"xml_kind": "element", "xml_name": 'mCargo'})

class WeightAndBalancemPaxxType(ComplexBaseType):
    """CPACS 3.5.1 weightAndBalancemPaxxType. """
    mass: StringVectorBaseType = Field(..., alias='mass', json_schema_extra={"xml_kind": "element", "xml_name": 'mass'})
    co_g: PointListXYZVectorType = Field(..., alias='coG', json_schema_extra={"xml_kind": "element", "xml_name": 'coG'})
    mass_inertia: MassInertiaVectorType = Field(..., alias='massInertia', json_schema_extra={"xml_kind": "element", "xml_name": 'massInertia'})
    m_pax: List[StringUIDBaseType] = Field(default_factory=list, alias='mPax', json_schema_extra={"xml_kind": "element", "xml_name": 'mPax'})

class WheelType(ComplexBaseType):
    """CPACS 3.5.1 wheelType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    radius: DoubleBaseType = Field(..., alias='radius', json_schema_extra={"xml_kind": "element", "xml_name": 'radius'})
    width: DoubleBaseType = Field(..., alias='width', json_schema_extra={"xml_kind": "element", "xml_name": 'width'})
    braked: BooleanBaseType = Field(..., alias='braked', json_schema_extra={"xml_kind": "element", "xml_name": 'braked'})

class WindowAssemblyPositionType(ComplexBaseType):
    """CPACS 3.5.1 windowAssemblyPositionType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    window_element_uid: StringUIDBaseType = Field(..., alias='windowElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'windowElementUID'})
    position_x: DoubleBaseType = Field(..., alias='positionX', json_schema_extra={"xml_kind": "element", "xml_name": 'positionX'})
    position_z: DoubleBaseType = Field(..., alias='positionZ', json_schema_extra={"xml_kind": "element", "xml_name": 'positionZ'})
    angle_x: DoubleBaseType = Field(..., alias='angleX', json_schema_extra={"xml_kind": "element", "xml_name": 'angleX'})

class WindowsAssemblyType(ComplexBaseType):
    """CPACS 3.5.1 windowsAssemblyType. """
    window: List[WindowAssemblyPositionType] = Field(default_factory=list, alias='window', json_schema_extra={"xml_kind": "element", "xml_name": 'window'})

class WindowsType(ComplexBaseType):
    """CPACS 3.5.1 windowsType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    window: List[CutOutType] = Field(default_factory=list, alias='window', json_schema_extra={"xml_kind": "element", "xml_name": 'window'})

class WingAeroPerformanceType(ComplexBaseType):
    """CPACS 3.5.1 wingAeroPerformanceType. """
    wing_uid: StringUIDBaseType = Field(..., alias='wingUID', json_schema_extra={"xml_kind": "element", "xml_name": 'wingUID'})
    reference: Optional[ReferenceType] = Field(default=None, alias='reference', json_schema_extra={"xml_kind": "element", "xml_name": 'reference'})
    aero_performance_maps: AeroPerformanceMapsRCType = Field(..., alias='aeroPerformanceMaps', json_schema_extra={"xml_kind": "element", "xml_name": 'aeroPerformanceMaps'})

class WingAirfoilsType(ComplexBaseType):
    """CPACS 3.5.1 wingAirfoilsType. """
    wing_airfoil: List[ProfileGeometryType] = Field(default_factory=list, alias='wingAirfoil', json_schema_extra={"xml_kind": "element", "xml_name": 'wingAirfoil'})

class WingAttachmentPositioningType(ComplexBaseType):
    """CPACS 3.5.1 wingAttachmentPositioningType. """
    rel_height: DoubleBaseType = Field(..., alias='relHeight', json_schema_extra={"xml_kind": "element", "xml_name": 'relHeight'})
    eta: Optional[DoubleBaseType] = Field(default=None, alias='eta', json_schema_extra={"xml_kind": "element", "xml_name": 'eta'})
    xsi: Optional[DoubleBaseType] = Field(default=None, alias='xsi', json_schema_extra={"xml_kind": "element", "xml_name": 'xsi'})

class WingCellType(ComplexBaseType):
    """CPACS 3.5.1 wingCellType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    skin: WingSkinType = Field(..., alias='skin', json_schema_extra={"xml_kind": "element", "xml_name": 'skin'})
    stringer: Optional[WingStringerType] = Field(default=None, alias='stringer', json_schema_extra={"xml_kind": "element", "xml_name": 'stringer'})
    positioning_leading_edge: CellPositioningChordwiseType = Field(..., alias='positioningLeadingEdge', json_schema_extra={"xml_kind": "element", "xml_name": 'positioningLeadingEdge'})
    positioning_trailing_edge: CellPositioningChordwiseType = Field(..., alias='positioningTrailingEdge', json_schema_extra={"xml_kind": "element", "xml_name": 'positioningTrailingEdge'})
    positioning_inner_border: CellPositioningSpanwiseType = Field(..., alias='positioningInnerBorder', json_schema_extra={"xml_kind": "element", "xml_name": 'positioningInnerBorder'})
    positioning_outer_border: CellPositioningSpanwiseType = Field(..., alias='positioningOuterBorder', json_schema_extra={"xml_kind": "element", "xml_name": 'positioningOuterBorder'})

class WingCellsType(ComplexBaseType):
    """CPACS 3.5.1 wingCellsType. """
    cell: List[WingCellType] = Field(default_factory=list, alias='cell', json_schema_extra={"xml_kind": "element", "xml_name": 'cell'})

class WingComponentSegmentStructureType(ComplexBaseType):
    """CPACS 3.5.1 wingComponentSegmentStructureType. """
    upper_shell: WingShellType = Field(..., alias='upperShell', json_schema_extra={"xml_kind": "element", "xml_name": 'upperShell'})
    lower_shell: WingShellType = Field(..., alias='lowerShell', json_schema_extra={"xml_kind": "element", "xml_name": 'lowerShell'})
    intermediate_structure: Optional[WingIntermediateStructureCellsType] = Field(default=None, alias='intermediateStructure', json_schema_extra={"xml_kind": "element", "xml_name": 'intermediateStructure'})
    ribs_definitions: Optional[WingRibsDefinitionsType] = Field(default=None, alias='ribsDefinitions', json_schema_extra={"xml_kind": "element", "xml_name": 'ribsDefinitions'})
    spars: Optional[WingSparType] = Field(default=None, alias='spars', json_schema_extra={"xml_kind": "element", "xml_name": 'spars'})
    wing_cut_outs: Optional[WingCutOutsType] = Field(default=None, alias='wingCutOuts', json_schema_extra={"xml_kind": "element", "xml_name": 'wingCutOuts'})

class WingCutOutType(ComplexBaseType):
    """CPACS 3.5.1 wingCutOutType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    positioning_leading_edge: CellPositioningChordwiseType = Field(..., alias='positioningLeadingEdge', json_schema_extra={"xml_kind": "element", "xml_name": 'positioningLeadingEdge'})
    positioning_trailing_edge: CellPositioningChordwiseType = Field(..., alias='positioningTrailingEdge', json_schema_extra={"xml_kind": "element", "xml_name": 'positioningTrailingEdge'})
    positioning_inner_border: CellPositioningSpanwiseType = Field(..., alias='positioningInnerBorder', json_schema_extra={"xml_kind": "element", "xml_name": 'positioningInnerBorder'})
    positioning_outer_border: CellPositioningSpanwiseType = Field(..., alias='positioningOuterBorder', json_schema_extra={"xml_kind": "element", "xml_name": 'positioningOuterBorder'})
    cut_out_sides: WingCutOutTypeCutOutSidesInline = Field(..., alias='cutOutSides', json_schema_extra={"xml_kind": "element", "xml_name": 'cutOutSides'})

class WingCutOutsType(ComplexBaseType):
    """CPACS 3.5.1 wingCutOutsType. """
    cut_out: List[WingCutOutType] = Field(default_factory=list, alias='cutOut', json_schema_extra={"xml_kind": "element", "xml_name": 'cutOut'})

class WingElementType(ComplexBaseType):
    """CPACS 3.5.1 wingElementType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    airfoil_uid: StringUIDBaseType = Field(..., alias='airfoilUID', json_schema_extra={"xml_kind": "element", "xml_name": 'airfoilUID'})
    transformation: TransformationType = Field(..., alias='transformation', json_schema_extra={"xml_kind": "element", "xml_name": 'transformation'})

class WingElementsType(ComplexBaseType):
    """CPACS 3.5.1 wingElementsType. """
    element: List[WingElementType] = Field(default_factory=list, alias='element', json_schema_extra={"xml_kind": "element", "xml_name": 'element'})

class WingFuelTankBorderType(ComplexBaseType):
    """CPACS 3.5.1 wingFuelTankBorderType. """
    spar_uid: Optional[StringUIDBaseType] = Field(default=None, alias='sparUID', json_schema_extra={"xml_kind": "element", "xml_name": 'sparUID'})
    rib_definition_uid: Optional[StringUIDBaseType] = Field(default=None, alias='ribDefinitionUID', json_schema_extra={"xml_kind": "element", "xml_name": 'ribDefinitionUID'})
    rib_number: Optional[IntegerBaseType] = Field(default=None, alias='ribNumber', json_schema_extra={"xml_kind": "element", "xml_name": 'ribNumber'})

class WingFuelTankGeometryType(ComplexBaseType):
    """CPACS 3.5.1 wingFuelTankGeometryType. """
    border: List[WingFuelTankBorderType] = Field(default_factory=list, alias='border', json_schema_extra={"xml_kind": "element", "xml_name": 'border'})

class WingFuelTankType(ComplexBaseType):
    """CPACS 3.5.1 wingFuelTankType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: Optional[StringBaseType] = Field(default=None, alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    geometry: Optional[WingFuelTankGeometryType] = Field(default=None, alias='geometry', json_schema_extra={"xml_kind": "element", "xml_name": 'geometry'})
    volume: Optional[FuelTankVolumeType] = Field(default=None, alias='volume', json_schema_extra={"xml_kind": "element", "xml_name": 'volume'})

class WingFuelTanksType(ComplexBaseType):
    """CPACS 3.5.1 wingFuelTanksType. """
    wing_fuel_tank: List[WingFuelTankType] = Field(default_factory=list, alias='wingFuelTank', json_schema_extra={"xml_kind": "element", "xml_name": 'wingFuelTank'})

class WingFuselageAttachmentType(ComplexBaseType):
    """CPACS 3.5.1 wingFuselageAttachmentType. """
    rib1: RibIdentificationType = Field(..., alias='rib1', json_schema_extra={"xml_kind": "element", "xml_name": 'rib1'})
    rib2: Optional[RibIdentificationType] = Field(default=None, alias='rib2', json_schema_extra={"xml_kind": "element", "xml_name": 'rib2'})
    attachment_pins: Optional[AttachmentPinsType] = Field(default=None, alias='attachmentPins', json_schema_extra={"xml_kind": "element", "xml_name": 'attachmentPins'})
    actuators: Optional[ActuatorsFuselageWingType] = Field(default=None, alias='actuators', json_schema_extra={"xml_kind": "element", "xml_name": 'actuators'})

class WingFuselageAttachmentsType(ComplexBaseType):
    """CPACS 3.5.1 wingFuselageAttachmentsType. """
    wing_fuselage_attachment: List[WingFuselageAttachmentType] = Field(default_factory=list, alias='wingFuselageAttachment', json_schema_extra={"xml_kind": "element", "xml_name": 'wingFuselageAttachment'})

class WingInterfaceDefinitionsType(ComplexBaseType):
    """CPACS 3.5.1 wingInterfaceDefinitionsType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    cutout_reinf_struct_elem_uid: Optional[StringUIDBaseType] = Field(default=None, alias='cutoutReinfStructElemUID', json_schema_extra={"xml_kind": "element", "xml_name": 'cutoutReinfStructElemUID'})
    wing_interface_main_frames: WingInterfaceMainFramesType = Field(..., alias='wingInterfaceMainFrames', json_schema_extra={"xml_kind": "element", "xml_name": 'wingInterfaceMainFrames'})
    start_stringer_uid: Optional[StringUIDBaseType] = Field(default=None, alias='startStringerUID', json_schema_extra={"xml_kind": "element", "xml_name": 'startStringerUID'})
    end_stringer_uid: Optional[StringUIDBaseType] = Field(default=None, alias='endStringerUID', json_schema_extra={"xml_kind": "element", "xml_name": 'endStringerUID'})
    wing_interface_support_struts: Optional[WingInterfaceSupportStrutsAssemblyType] = Field(default=None, alias='wingInterfaceSupportStruts', json_schema_extra={"xml_kind": "element", "xml_name": 'wingInterfaceSupportStruts'})

class WingInterfaceMainFramesType(ComplexBaseType):
    """CPACS 3.5.1 wingInterfaceMainFramesType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    main_frame1_uid: StringUIDBaseType = Field(..., alias='mainFrame1UID', json_schema_extra={"xml_kind": "element", "xml_name": 'mainFrame1UID'})
    main_frame2_uid: StringUIDBaseType = Field(..., alias='mainFrame2UID', json_schema_extra={"xml_kind": "element", "xml_name": 'mainFrame2UID'})

class WingInterfaceSupportStrutType(ComplexBaseType):
    """CPACS 3.5.1 wingInterfaceSupportStrutType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    structural_element_uid: StringUIDBaseType = Field(..., alias='structuralElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'structuralElementUID'})
    wing_attachment_pin_uid: StringUIDBaseType = Field(..., alias='wingAttachmentPinUID', json_schema_extra={"xml_kind": "element", "xml_name": 'wingAttachmentPinUID'})
    fuselage_attachment_frame_uid: Optional[StringUIDBaseType] = Field(default=None, alias='fuselageAttachmentFrameUID', json_schema_extra={"xml_kind": "element", "xml_name": 'fuselageAttachmentFrameUID'})
    fuselage_attachment_stringer_uid: Optional[StringUIDBaseType] = Field(default=None, alias='fuselageAttachmentStringerUID', json_schema_extra={"xml_kind": "element", "xml_name": 'fuselageAttachmentStringerUID'})

class WingInterfaceSupportStrutsAssemblyType(ComplexBaseType):
    """CPACS 3.5.1 wingInterfaceSupportStrutsAssemblyType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    wing_interface_support_strut: List[WingInterfaceSupportStrutType] = Field(default_factory=list, alias='wingInterfaceSupportStrut', json_schema_extra={"xml_kind": "element", "xml_name": 'wingInterfaceSupportStrut'})

class WingIntermediateStructureCellType(ComplexBaseType):
    """CPACS 3.5.1 wingIntermediateStructureCellType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    positioning_leading_edge: CellPositioningChordwiseType = Field(..., alias='positioningLeadingEdge', json_schema_extra={"xml_kind": "element", "xml_name": 'positioningLeadingEdge'})
    positioning_trailing_edge: CellPositioningChordwiseType = Field(..., alias='positioningTrailingEdge', json_schema_extra={"xml_kind": "element", "xml_name": 'positioningTrailingEdge'})
    positioning_inner_border: CellPositioningSpanwiseType = Field(..., alias='positioningInnerBorder', json_schema_extra={"xml_kind": "element", "xml_name": 'positioningInnerBorder'})
    positioning_outer_border: CellPositioningSpanwiseType = Field(..., alias='positioningOuterBorder', json_schema_extra={"xml_kind": "element", "xml_name": 'positioningOuterBorder'})
    material: MaterialDefinitionType = Field(..., alias='material', json_schema_extra={"xml_kind": "element", "xml_name": 'material'})
    rot_x: DoubleBaseType = Field(..., alias='rotX', json_schema_extra={"xml_kind": "element", "xml_name": 'rotX'})
    rot_z: DoubleBaseType = Field(..., alias='rotZ', json_schema_extra={"xml_kind": "element", "xml_name": 'rotZ'})

class WingIntermediateStructureCellsType(ComplexBaseType):
    """CPACS 3.5.1 wingIntermediateStructureCellsType. """
    cell: List[WingIntermediateStructureCellType] = Field(default_factory=list, alias='cell', json_schema_extra={"xml_kind": "element", "xml_name": 'cell'})

class WingRibCellType(ComplexBaseType):
    """CPACS 3.5.1 wingRibCellType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    from_rib: StringBaseType = Field(..., alias='fromRib', json_schema_extra={"xml_kind": "element", "xml_name": 'fromRib'})
    to_rib: StringBaseType = Field(..., alias='toRib', json_schema_extra={"xml_kind": "element", "xml_name": 'toRib'})
    rib_rotation: PointXType = Field(..., alias='ribRotation', json_schema_extra={"xml_kind": "element", "xml_name": 'ribRotation'})
    material: MaterialDefinitionType = Field(..., alias='material', json_schema_extra={"xml_kind": "element", "xml_name": 'material'})
    upper_cap: CapType = Field(..., alias='upperCap', json_schema_extra={"xml_kind": "element", "xml_name": 'upperCap'})
    lower_cap: CapType = Field(..., alias='lowerCap', json_schema_extra={"xml_kind": "element", "xml_name": 'lowerCap'})

class WingRibCrossSectionType(ComplexBaseType):
    """CPACS 3.5.1 wingRibCrossSectionType. """
    material: MaterialDefinitionType = Field(..., alias='material', json_schema_extra={"xml_kind": "element", "xml_name": 'material'})
    rib_rotation: Optional[PointXType] = Field(default=None, alias='ribRotation', json_schema_extra={"xml_kind": "element", "xml_name": 'ribRotation'})
    rib_cell: Optional[WingRibCellType] = Field(default=None, alias='ribCell', json_schema_extra={"xml_kind": "element", "xml_name": 'ribCell'})
    upper_cap: Optional[CapType] = Field(default=None, alias='upperCap', json_schema_extra={"xml_kind": "element", "xml_name": 'upperCap'})
    lower_cap: Optional[CapType] = Field(default=None, alias='lowerCap', json_schema_extra={"xml_kind": "element", "xml_name": 'lowerCap'})
    rib_post: Optional[CapType] = Field(default=None, alias='ribPost', json_schema_extra={"xml_kind": "element", "xml_name": 'ribPost'})

class WingRibExplicitPositioningType(ComplexBaseType):
    """CPACS 3.5.1 wingRibExplicitPositioningType. """
    start_eta_xsi_point: Optional[EtaXsiPointType] = Field(default=None, alias='startEtaXsiPoint', json_schema_extra={"xml_kind": "element", "xml_name": 'startEtaXsiPoint'})
    start_curve_point: Optional[CurvePointType] = Field(default=None, alias='startCurvePoint', json_schema_extra={"xml_kind": "element", "xml_name": 'startCurvePoint'})
    start_spar_position_uid: Optional[StringUIDBaseType] = Field(default=None, alias='startSparPositionUID', json_schema_extra={"xml_kind": "element", "xml_name": 'startSparPositionUID'})
    end_eta_xsi_point: Optional[EtaXsiPointType] = Field(default=None, alias='endEtaXsiPoint', json_schema_extra={"xml_kind": "element", "xml_name": 'endEtaXsiPoint'})
    end_curve_point: Optional[CurvePointType] = Field(default=None, alias='endCurvePoint', json_schema_extra={"xml_kind": "element", "xml_name": 'endCurvePoint'})
    end_spar_position_uid: Optional[StringUIDBaseType] = Field(default=None, alias='endSparPositionUID', json_schema_extra={"xml_kind": "element", "xml_name": 'endSparPositionUID'})
    rib_start: StringBaseType = Field(..., alias='ribStart', json_schema_extra={"xml_kind": "element", "xml_name": 'ribStart'})
    rib_end: StringBaseType = Field(..., alias='ribEnd', json_schema_extra={"xml_kind": "element", "xml_name": 'ribEnd'})

class WingRibPointType(ComplexBaseType):
    """CPACS 3.5.1 wingRibPointType. """
    rib_definition_uid: StringUIDBaseType = Field(..., alias='ribDefinitionUID', json_schema_extra={"xml_kind": "element", "xml_name": 'ribDefinitionUID'})
    rib_number: Optional[IntegerBaseType] = Field(default=None, alias='ribNumber', json_schema_extra={"xml_kind": "element", "xml_name": 'ribNumber'})
    xsi: DoubleBaseType = Field(..., alias='xsi', json_schema_extra={"xml_kind": "element", "xml_name": 'xsi'})

class WingRibsDefinitionType(ComplexBaseType):
    """CPACS 3.5.1 wingRibsDefinitionType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    ribs_positioning: Optional[WingRibsPositioningType] = Field(default=None, alias='ribsPositioning', json_schema_extra={"xml_kind": "element", "xml_name": 'ribsPositioning'})
    rib_explicit_positioning: Optional[WingRibExplicitPositioningType] = Field(default=None, alias='ribExplicitPositioning', json_schema_extra={"xml_kind": "element", "xml_name": 'ribExplicitPositioning'})
    rib_cross_section: WingRibCrossSectionType = Field(..., alias='ribCrossSection', json_schema_extra={"xml_kind": "element", "xml_name": 'ribCrossSection'})

class WingRibsDefinitionsType(ComplexBaseType):
    """CPACS 3.5.1 wingRibsDefinitionsType. """
    ribs_definition: List[WingRibsDefinitionType] = Field(default_factory=list, alias='ribsDefinition', json_schema_extra={"xml_kind": "element", "xml_name": 'ribsDefinition'})

class WingRibsPositioningType(ComplexBaseType):
    """CPACS 3.5.1 wingRibsPositioningType. """
    start_eta_xsi_point: Optional[EtaXsiPointType] = Field(default=None, alias='startEtaXsiPoint', json_schema_extra={"xml_kind": "element", "xml_name": 'startEtaXsiPoint'})
    start_curve_point: Optional[CurvePointType] = Field(default=None, alias='startCurvePoint', json_schema_extra={"xml_kind": "element", "xml_name": 'startCurvePoint'})
    start_spar_position_uid: Optional[StringUIDBaseType] = Field(default=None, alias='startSparPositionUID', json_schema_extra={"xml_kind": "element", "xml_name": 'startSparPositionUID'})
    end_eta_xsi_point: Optional[EtaXsiPointType] = Field(default=None, alias='endEtaXsiPoint', json_schema_extra={"xml_kind": "element", "xml_name": 'endEtaXsiPoint'})
    end_curve_point: Optional[CurvePointType] = Field(default=None, alias='endCurvePoint', json_schema_extra={"xml_kind": "element", "xml_name": 'endCurvePoint'})
    end_spar_position_uid: Optional[StringUIDBaseType] = Field(default=None, alias='endSparPositionUID', json_schema_extra={"xml_kind": "element", "xml_name": 'endSparPositionUID'})
    rib_start: StringBaseType = Field(..., alias='ribStart', json_schema_extra={"xml_kind": "element", "xml_name": 'ribStart'})
    rib_end: StringBaseType = Field(..., alias='ribEnd', json_schema_extra={"xml_kind": "element", "xml_name": 'ribEnd'})
    spacing: Optional[DoubleBaseType] = Field(default=None, alias='spacing', json_schema_extra={"xml_kind": "element", "xml_name": 'spacing'})
    number_of_ribs: Optional[IntegerBaseType] = Field(default=None, alias='numberOfRibs', json_schema_extra={"xml_kind": "element", "xml_name": 'numberOfRibs'})
    rib_reference: StringBaseType = Field(..., alias='ribReference', json_schema_extra={"xml_kind": "element", "xml_name": 'ribReference'})
    rib_crossing_behaviour: WingRibsPositioningTypeRibCrossingBehaviourInline = Field(..., alias='ribCrossingBehaviour', json_schema_extra={"xml_kind": "element", "xml_name": 'ribCrossingBehaviour'})
    rib_rotation: RibRotationType = Field(..., alias='ribRotation', json_schema_extra={"xml_kind": "element", "xml_name": 'ribRotation'})

class WingSectionType(ComplexBaseType):
    """CPACS 3.5.1 wingSectionType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    transformation: TransformationType = Field(..., alias='transformation', json_schema_extra={"xml_kind": "element", "xml_name": 'transformation'})
    elements: WingElementsType = Field(..., alias='elements', json_schema_extra={"xml_kind": "element", "xml_name": 'elements'})

class WingSectionsType(ComplexBaseType):
    """CPACS 3.5.1 wingSectionsType. """
    section: List[WingSectionType] = Field(default_factory=list, alias='section', json_schema_extra={"xml_kind": "element", "xml_name": 'section'})

class WingSegmentType(ComplexBaseType):
    """CPACS 3.5.1 wingSegmentType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    from_element_uid: StringUIDBaseType = Field(..., alias='fromElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'fromElementUID'})
    to_element_uid: StringUIDBaseType = Field(..., alias='toElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'toElementUID'})
    guide_curves: Optional[GuideCurvesType] = Field(default=None, alias='guideCurves', json_schema_extra={"xml_kind": "element", "xml_name": 'guideCurves'})

class WingSegmentsType(ComplexBaseType):
    """CPACS 3.5.1 wingSegmentsType. """
    segment: List[WingSegmentType] = Field(default_factory=list, alias='segment', json_schema_extra={"xml_kind": "element", "xml_name": 'segment'})

class WingShellType(ComplexBaseType):
    """CPACS 3.5.1 wingShellType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    skin: WingSkinType = Field(..., alias='skin', json_schema_extra={"xml_kind": "element", "xml_name": 'skin'})
    stringer: Optional[WingStringerType] = Field(default=None, alias='stringer', json_schema_extra={"xml_kind": "element", "xml_name": 'stringer'})
    cells: Optional[WingCellsType] = Field(default=None, alias='cells', json_schema_extra={"xml_kind": "element", "xml_name": 'cells'})

class WingSkinType(ComplexBaseType):
    """CPACS 3.5.1 wingSkinType. """
    material: MaterialDefinitionType = Field(..., alias='material', json_schema_extra={"xml_kind": "element", "xml_name": 'material'})

class WingSparType(ComplexBaseType):
    """CPACS 3.5.1 wingSparType. """
    spar_positions: SparPositionsType = Field(..., alias='sparPositions', json_schema_extra={"xml_kind": "element", "xml_name": 'sparPositions'})
    spar_segments: SparSegmentsType = Field(..., alias='sparSegments', json_schema_extra={"xml_kind": "element", "xml_name": 'sparSegments'})

class WingStringerType(ComplexBaseType):
    """CPACS 3.5.1 wingStringerType. """
    stringer_structure_uid: StringUIDBaseType = Field(..., alias='stringerStructureUID', json_schema_extra={"xml_kind": "element", "xml_name": 'stringerStructureUID'})
    pitch: Optional[DoubleBaseType] = Field(default=None, alias='pitch', json_schema_extra={"xml_kind": "element", "xml_name": 'pitch'})
    ref_point: Optional[EtaXsiRelHeightPointType] = Field(default=None, alias='refPoint', json_schema_extra={"xml_kind": "element", "xml_name": 'refPoint'})
    angle: Optional[DoubleBaseType] = Field(default=None, alias='angle', json_schema_extra={"xml_kind": "element", "xml_name": 'angle'})
    angle_reference: Optional[StringBaseType] = Field(default=None, alias='angleReference', json_schema_extra={"xml_kind": "element", "xml_name": 'angleReference'})
    number_of_stringers: Optional[IntegerBaseType] = Field(default=None, alias='numberOfStringers', json_schema_extra={"xml_kind": "element", "xml_name": 'numberOfStringers'})
    inner_border_xsi_le: Optional[XsiIsoLineType] = Field(default=None, alias='innerBorderXsiLE', json_schema_extra={"xml_kind": "element", "xml_name": 'innerBorderXsiLE'})
    outer_border_xsi_le: Optional[XsiIsoLineType] = Field(default=None, alias='outerBorderXsiLE', json_schema_extra={"xml_kind": "element", "xml_name": 'outerBorderXsiLE'})
    inner_border_xsi_te: Optional[XsiIsoLineType] = Field(default=None, alias='innerBorderXsiTE', json_schema_extra={"xml_kind": "element", "xml_name": 'innerBorderXsiTE'})
    outer_border_xsi_te: Optional[XsiIsoLineType] = Field(default=None, alias='outerBorderXsiTE', json_schema_extra={"xml_kind": "element", "xml_name": 'outerBorderXsiTE'})

class WingStructuralMountsType(ComplexBaseType):
    """CPACS 3.5.1 wingStructuralMountsType. """
    wing_structural_mount: List[StructuralMountType] = Field(default_factory=list, alias='wingStructuralMount', json_schema_extra={"xml_kind": "element", "xml_name": 'wingStructuralMount'})

class WingType(ComplexBaseType):
    """CPACS 3.5.1 wingType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    symmetry: Optional[SymmetryXyXzYzType] = Field(default=None, alias='symmetry', json_schema_extra={"xml_kind": "attribute", "xml_name": 'symmetry'})
    loft_continuity: Optional[LoftContinuityType] = Field(default=None, alias='loftContinuity', json_schema_extra={"xml_kind": "attribute", "xml_name": 'loftContinuity'})
    name: StringBaseType = Field(..., alias='name', json_schema_extra={"xml_kind": "element", "xml_name": 'name'})
    description: Optional[StringBaseType] = Field(default=None, alias='description', json_schema_extra={"xml_kind": "element", "xml_name": 'description'})
    parent_uid: Optional[StringUIDBaseType] = Field(default=None, alias='parentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'parentUID'})
    transformation: TransformationType = Field(..., alias='transformation', json_schema_extra={"xml_kind": "element", "xml_name": 'transformation'})
    sections: WingSectionsType = Field(..., alias='sections', json_schema_extra={"xml_kind": "element", "xml_name": 'sections'})
    positionings: Optional[PositioningsType] = Field(default=None, alias='positionings', json_schema_extra={"xml_kind": "element", "xml_name": 'positionings'})
    segments: WingSegmentsType = Field(..., alias='segments', json_schema_extra={"xml_kind": "element", "xml_name": 'segments'})
    component_segments: Optional[ComponentSegmentsType] = Field(default=None, alias='componentSegments', json_schema_extra={"xml_kind": "element", "xml_name": 'componentSegments'})

class WingWingAttachmentElementsType(ComplexBaseType):
    """CPACS 3.5.1 wingWingAttachmentElementsType. """
    from_element_uid: StringUIDBaseType = Field(..., alias='fromElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'fromElementUID'})
    to_element_uid: StringUIDBaseType = Field(..., alias='toElementUID', json_schema_extra={"xml_kind": "element", "xml_name": 'toElementUID'})

class WingWingAttachmentSparsType(ComplexBaseType):
    """CPACS 3.5.1 wingWingAttachmentSparsType. """
    from_spar_uid: StringUIDBaseType = Field(..., alias='fromSparUID', json_schema_extra={"xml_kind": "element", "xml_name": 'fromSparUID'})
    to_spar_uid: StringUIDBaseType = Field(..., alias='toSparUID', json_schema_extra={"xml_kind": "element", "xml_name": 'toSparUID'})

class WingWingAttachmentType(ComplexBaseType):
    """CPACS 3.5.1 wingWingAttachmentType. """
    to_component_segment_uid: StringUIDBaseType = Field(..., alias='toComponentSegmentUID', json_schema_extra={"xml_kind": "element", "xml_name": 'toComponentSegmentUID'})
    elements: WingWingAttachmentElementsType = Field(..., alias='elements', json_schema_extra={"xml_kind": "element", "xml_name": 'elements'})
    spar_attachments: WingWingAttachmentsSparsType = Field(..., alias='sparAttachments', json_schema_extra={"xml_kind": "element", "xml_name": 'sparAttachments'})
    upper_shell_attachment: WingWingAttachmentTypeUpperShellAttachmentInline = Field(..., alias='upperShellAttachment', json_schema_extra={"xml_kind": "element", "xml_name": 'upperShellAttachment'})
    lower_shell_attachment: WingWingAttachmentTypeLowerShellAttachmentInline = Field(..., alias='lowerShellAttachment', json_schema_extra={"xml_kind": "element", "xml_name": 'lowerShellAttachment'})

class WingWingAttachmentsSparsType(ComplexBaseType):
    """CPACS 3.5.1 wingWingAttachmentsSparsType. """
    spar_attachment: List[WingWingAttachmentSparsType] = Field(default_factory=list, alias='sparAttachment', json_schema_extra={"xml_kind": "element", "xml_name": 'sparAttachment'})

class WingWingAttachmentsType(ComplexBaseType):
    """CPACS 3.5.1 wingWingAttachmentsType. """
    wing_wing_attachment: List[WingWingAttachmentType] = Field(default_factory=list, alias='wingWingAttachment', json_schema_extra={"xml_kind": "element", "xml_name": 'wingWingAttachment'})

class WingsAeroPerformanceType(ComplexBaseType):
    """CPACS 3.5.1 wingsAeroPerformanceType. """
    wing_aero_performance: List[WingAeroPerformanceType] = Field(default_factory=list, alias='wingAeroPerformance', json_schema_extra={"xml_kind": "element", "xml_name": 'wingAeroPerformance'})

class WingsType(ComplexBaseType):
    """CPACS 3.5.1 wingsType. """
    wing: List[WingType] = Field(default_factory=list, alias='wing', json_schema_extra={"xml_kind": "element", "xml_name": 'wing'})

class XsiIsoLineType(ComplexBaseType):
    """CPACS 3.5.1 xsiIsoLineType. """
    xsi: DoubleBaseType = Field(..., alias='xsi', json_schema_extra={"xml_kind": "element", "xml_name": 'xsi'})
    reference_uid: StringUIDBaseType = Field(..., alias='referenceUID', json_schema_extra={"xml_kind": "element", "xml_name": 'referenceUID'})

class ZCouplingType(ComplexBaseType):
    """CPACS 3.5.1 zCouplingType. """
    u_id: str = Field(..., alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})
    to_control_surface_uid: StringUIDBaseType = Field(..., alias='toControlSurfaceUID', json_schema_extra={"xml_kind": "element", "xml_name": 'toControlSurfaceUID'})
    material: MaterialDefinitionType = Field(..., alias='material', json_schema_extra={"xml_kind": "element", "xml_name": 'material'})
    from_attachment: InterConnectionStrutAttachmentType = Field(..., alias='fromAttachment', json_schema_extra={"xml_kind": "element", "xml_name": 'fromAttachment'})
    to_attachment: InterConnectionStrutAttachmentType = Field(..., alias='toAttachment', json_schema_extra={"xml_kind": "element", "xml_name": 'toAttachment'})

class ZCouplingsType(ComplexBaseType):
    """CPACS 3.5.1 zCouplingsType. """
    z_coupling: List[ZCouplingType] = Field(default_factory=list, alias='zCoupling', json_schema_extra={"xml_kind": "element", "xml_name": 'zCoupling'})

class AtmosphericModelOldTypeAtmosphericModelInline(StringBaseType):
    pass

class CompartmentTypeDesignVolumeInline(DoubleBaseType):
    pass

class ConstraintSettingsTypeContinuityInline(StringBaseType):
    pass

class ConstraintSettingsTypePrioritySettingInline(StringVectorBaseType):
    pass

class ControlSurfaceTrackTypeTypeTrackTypeInline(StringBaseType):
    pass

class ControlSurfaceTrackTypeTypeTrackSubTypeInline(StringBaseType):
    pass

class CrashLoadcaseTypeImpactSurfaceDefinitionInline(StringBaseType):
    pass

class DeckDoorTypeDoorTypeInline(StringBaseType):
    pass

class DecksDeckTypeDeckTypeInline(StringBaseType):
    pass

class DoorAssemblyPositionTypeDoorTypeInline(StringBaseType):
    pass

class DoorOpeningLegacyTypeSideInline(StringBaseType):
    pass

class EngineGlobalTypeEngineConceptInline(StringBaseType):
    pass

class EngineGlobalTypeRotDirectionInline(StringBaseType):
    pass

class FlightPathTypeWayPointTypeInline(StringVectorBaseType):
    pass

class FuelTypeTypeInline(StringBaseType):
    pass

class FuselageCutOutTypeCutoutTypeInline(StringBaseType):
    pass

class GeneralStructuralMemberPositionTypeContinuityInline(IntegerBaseType):
    pass

class GeneralStructuralMemberPositionTypeInterpolationInline(IntegerBaseType):
    pass

class GeographicPointConstraintTypeLongitudeInline(DoubleConstraintBaseType):
    """Longitude coordinate 0-360"""
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})

class GeographicPointConstraintTypeLatitudeInline(DoubleConstraintBaseType):
    """Latitude coordinate 0-360"""
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})

class GeographicPointConstraintTypeAltitudeInline(DoubleConstraintBaseType):
    """Altitude in meters"""
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})

class GuideCurveTypeContinuityInline(StringBaseType):
    pass

class LinerTypeTypeInline(StringBaseType):
    pass

class LoadCaseGustTypeGustShapeInline(StringBaseType):
    pass

class LongFloorBeamPositionTypeContinuityInline(IntegerBaseType):
    pass

class LongFloorBeamPositionTypeInterpolationInline(IntegerBaseType):
    pass

class MaterialDefinitionForProfileBasedTypeStandardProfileSheetIDInline(StringBaseType):
    pass

class MissionSegmentBlockTypeSegmentDirectionInline(StringBaseType):
    pass

class MissionSegmentBlockTypeFuelPlanningTypeInline(StringBaseType):
    pass

class MissionSegmentEndConditionTypeCalibratedAirSpeedInline(DoubleConstraintBaseType):
    """Calibrated airspeed at the end of the segment [m/s]"""
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})

class MissionSegmentEndConditionTypeMachNumberInline(DoubleConstraintBaseType):
    """Mach number at the end of the segment"""
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})

class MissionSegmentEndConditionTypeRunwayInline(MissionEndRunwayType):
    """Reference to the runway on which the segment ends"""
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})

class MissionSegmentEndConditionTypeMassFractionInline(DoubleConstraintBaseType):
    """massFraction ending the segment [-]"""
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})

class MissionSegmentEndConditionTypeFuelFractionInline(DoubleConstraintBaseType):
    """massFraction of remaining fuel ending the segment [-]"""
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})

class MissionSegmentEndConditionTypeFuelRemainingInline(DoubleConstraintBaseType):
    """Absolute mass of remaining fuel ending the segment [kg]"""
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})

class MissionSegmentEndConditionTypeFuelConsumedInline(DoubleConstraintBaseType):
    """Consumed fuel ending the segment [kg]"""
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})

class MissionSegmentEndConditionTypePowerFractionInline(DoubleConstraintBaseType):
    """Power fraction of remaining at the end of the segment"""
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})

class MissionSegmentEndConditionTypePowerRemainingInline(DoubleConstraintBaseType):
    """Absolute power left ending the segment [W]"""
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})

class MissionSegmentEndConditionTypePowerConsumedInline(DoubleConstraintBaseType):
    """Consumed power ending the segment [W]"""
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})

class MissionSegmentEndConditionTypeHeadingInline(DoubleConstraintBaseType):
    """Flight heading at the end of the segment in compassAngle with reference to true North [deg]"""
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})

class MissionSegmentEndConditionTypeTurnAngleInline(DoubleConstraintBaseType):
    """Total change of heading angle during segment (a full turn is 360 degrees) [deg]"""
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})

class MissionSegmentEndConditionTypeRangeInline(DoubleConstraintBaseType):
    """Flown distance ending the segment"""
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})

class MissionSegmentEndConditionTypeDurationInline(TimeConstraintBaseType):
    """Duration of the segment [hh:mm:ss]"""
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})

class MissionSegmentEndConditionTypeEndTimeUTCInline(TimeConstraintBaseType):
    """UTC time at end of segment [hh:mm:ss]"""
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})

class MissionSegmentEndConditionTypeSpecificExcessPowerInline(DoubleConstraintBaseType):
    """Specific excess power at the end of the segment"""
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})

class MissionSegmentEndConditionTypeRateOfClimbInline(DoubleConstraintBaseType):
    """Rate of climb ending the segment [m/s]"""
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})

class MissionSegmentEndConditionTypeFlightPathAngleInline(DoubleConstraintBaseType):
    """Achieved flightPathAngle ending the segment [deg]"""
    u_id: Optional[str] = Field(default=None, alias='uID', json_schema_extra={"xml_kind": "attribute", "xml_name": 'uID'})

class MissionSegmentTypeSegmentTypeInline(StringBaseType):
    pass

class PointPerformanceDefinitionTypeTypeOfPointPerformanceInline(StringBaseType):
    pass

class ProfileBasedStructuralElementTypeStandardProfileTypeInline(StringBaseType):
    pass

class PylonRibsPositioningTypeRibCrossingBehaviourInline(StringBaseType):
    """RibCrossingBehaviour can either be 'cross' or 'end'. If it is end then ribs will end it they intersect another rib. It it is cross ribs are placed uncut."""
    pass

class RectangleProfileTypeCornerRadiusInline(DoubleBaseType):
    pass

class RemainingContributionTypeTypeInline(StringBaseType):
    pass

class SheetTypeContinuityAtP1Inline(IntegerBaseType):
    pass

class SheetTypeContinuityAtP2Inline(IntegerBaseType):
    pass

class SourceTargetTypeExternalElementInline(StringBaseType):
    pass

class StringerFramePositionTypeContinuityInline(IntegerBaseType):
    pass

class StringerFramePositionTypeInterpolationInline(IntegerBaseType):
    pass

class SuperEllipseProfileTypeLowerHeightFractionInline(DoubleBaseType):
    """Fraction of height of the lower semi-ellipse relative to the total height"""
    pass

class SystemConnectionTypeConnectionTypeInline(StringBaseType):
    pass

class TailplaneAttachmentAreaTypeTailplaneAttachmentTypeInline(StringBaseType):
    pass

class TrackJointCoordinatesTypeNameInline(StringBaseType):
    """Joint name (P1|P2|..|P8)"""
    pass

class TrackStrutTypeNameInline(StringBaseType):
    pass

class VariableSegmentTypeVariableConditionsInline(StringVectorBaseType):
    pass

class WallSegmentTypePhiInline(DoubleBaseType):
    pass

class WingCutOutTypeCutOutSidesInline(StringBaseType):
    pass

class WingRibsPositioningTypeRibCrossingBehaviourInline(StringBaseType):
    """RibCrossingBehaviour can either be 'cross' or 'end'. If it is set to'end' the ribs of this rib set will end at the intersection with another rib. If it is set to 'cross' the ribs o"""
    pass

class WingWingAttachmentTypeUpperShellAttachmentInline(StringBaseType):
    pass

class WingWingAttachmentTypeLowerShellAttachmentInline(StringBaseType):
    pass

# Root CPACS 3.5.1 document alias
CPACSDocument = CpacsType

# Rebuild forward references across all generated CPACS models
def rebuild_cpacs_models() -> None:
    ns = globals()
    for _name in _ALL_GENERATED:
        _cls = ns.get(_name)
        if isinstance(_cls, type) and issubclass(_cls, CPACSBaseModel):
            _cls.model_rebuild(_types_namespace=ns)

_ALL_GENERATED = ['ActuatorAttachmentType', 'ActuatorControlSurfaceAttachmentType', 'ActuatorFuselageWingAttachmentType', 'ActuatorFuselageWingType', 'ActuatorParentAttachmentType', 'ActuatorsFuselageWingType', 'AeroCaseAeroDataType', 'AeroCaseCoefficientsType', 'AeroCaseSpecificationType', 'AeroCaseType', 'AeroCasesType', 'AeroDataComponentType', 'AeroDataComponentsType', 'AeroDataVehicleType', 'AeroLimitsIncrementMapType', 'AeroLimitsIncrementMapsType', 'AeroLimitsMapType', 'AeroMapOperationLimitType', 'AeroMapType', 'AeroPerformanceBoundaryConditionsType', 'AeroPerformanceIncrementMapType', 'AeroPerformanceIncrementMapsType', 'AeroPerformanceMapRCType', 'AeroPerformanceMapType', 'AeroPerformanceMapsRCType', 'AeroPerformanceRCType', 'AeroPerformanceType', 'AeroelasticDivergenceType', 'AeroelasticStaticMaxDisplacementType', 'AeroelasticsType', 'AircraftAnalysesGlobalType', 'AircraftAnalysesType', 'AircraftControlElementType', 'AircraftControlElementsType', 'AircraftGlobalType', 'AircraftModelType', 'AircraftType', 'AirfoilAeroPerformanceType', 'AirfoilsAeroPerformanceType', 'AirframeMaintenanceCostType', 'AirlineType', 'AirlinesType', 'AirportCompatibilityGlobalType', 'AirportType', 'AirportsType', 'AlignmentCrossBeamType', 'AlignmentFloorPanelType', 'AlignmentStringFrameType', 'AlignmentStructMemberType', 'AlternatingCurrentTrajectoryType', 'AlternatingCurrentType', 'AnisotropicShellPropertiesType', 'AnisotropicSolidPropertiesType', 'AtmosphericModelOldType', 'AtmosphericModelOldTypeAtmosphericModelInline', 'AttachmentPinType', 'AttachmentPinsType', 'AxleAssembliesType', 'AxleAssemblyType', 'AxleType', 'BeamCrossSectionType', 'BeamStiffnessType', 'BlockedDOFType', 'BogieType', 'BoundingElementUIDsType', 'BreakdownDataType', 'CabinAisleType', 'CabinAislesType', 'CabinGeometryContourType', 'CabinGeometryContoursType', 'CabinGeometryType', 'CabinSpaceType', 'CabinSpacesType', 'CapType', 'CargoContainerElementsType', 'CargoContainersType', 'CargoCrossBeamStrutsAssemblyType', 'CargoCrossBeamsAssemblyType', 'CargoDoorsAssemblyType', 'CeilingPanelElementsType', 'CeilingPanelsType', 'CellPositioningChordwiseType', 'CellPositioningSpanwiseType', 'CenterFuselageAreaType', 'CenterFuselageAreasAssemblyType', 'CenterFuselageHighWingConfigurationType', 'CenterFuselageKeelbeamType', 'CenterFuselageLateralPanelsType', 'CenterFuselageLongFloorBeamsConnectionType', 'CenterFuselageLowWingConfigurationType', 'CenterFuselageMainFramesType', 'CenterFuselagePressureFloorType', 'CenterFuselageSideboxType', 'CertificationCasesType', 'ChangeLogType', 'ChargesCostType', 'ChordwisePartType', 'ChordwisePartsType', 'ClassDividerElementsType', 'ClassDividersType', 'CockpitControlType', 'CockpitControlsType', 'CoefficientReferenceType', 'CoefficientsBreakdownComponentType', 'CoefficientsBreakdownComponentsType', 'CoefficientsBreakdownSegmentType', 'CoefficientsBreakdownStripType', 'CoefficientsBreakdownStripsType', 'CoefficientsBreakdownType', 'CoefficientsBreakdownWingSegmentsType', 'CoefficientsBreakdownWingType', 'CoefficientsBreakdownWingsType', 'CommandCaseCommandType', 'CommandCaseType', 'CommandCasesType', 'CompartmentGeometryType', 'CompartmentType', 'CompartmentTypeDesignVolumeInline', 'CompartmentsType', 'ComponentCostType', 'ComponentSegmentPathType', 'ComponentSegmentStepType', 'ComponentSegmentStepsType', 'ComponentSegmentType', 'ComponentSegmentsType', 'ComponentType', 'ComponentsType', 'CompositeLayerType', 'CompositeType', 'CompositesType', 'ConeType', 'ConesType', 'ConfigurationDefinitionType', 'ConfigurationDefinitionsType', 'ConfigurationReferenceType', 'ConfigurationReferencesType', 'ConfigurationType', 'ConnectivitiesType', 'ConnectivityType', 'ConstraintSettingsType', 'ConstraintSettingsTypeContinuityInline', 'ConstraintSettingsTypePrioritySettingInline', 'ConstraintsType', 'ContourReferenceType', 'ControlDistributorType', 'ControlDistributorsType', 'ControlElementType', 'ControlElementsType', 'ControlFunctionType', 'ControlFunctionsType', 'ControlLawModeType', 'ControlLawModesType', 'ControlLawsType', 'ControlSurfaceActuatorType', 'ControlSurfaceActuatorsType', 'ControlSurfaceAirfoilType', 'ControlSurfaceBorderLeadingEdgeType', 'ControlSurfaceBorderSpoilerType', 'ControlSurfaceBorderTrailingEdgeType', 'ControlSurfaceContoursType', 'ControlSurfaceDeflectionVectorType', 'ControlSurfaceDeflectionVectorsType', 'ControlSurfaceHingeMomentMapType', 'ControlSurfaceHingeMomentMapsType', 'ControlSurfaceHingePointType', 'ControlSurfaceOuterShapeLeadingEdgeType', 'ControlSurfaceOuterShapeSpoilerType', 'ControlSurfaceOuterShapeTrailingEdgeType', 'ControlSurfacePathType', 'ControlSurfacePerformanceMapOldType', 'ControlSurfacePerformanceMapsOldType', 'ControlSurfaceSkinCutOutBorderType', 'ControlSurfaceSkinCutOutType', 'ControlSurfaceStepType', 'ControlSurfaceStepsType', 'ControlSurfaceTrackTypeType', 'ControlSurfaceTrackTypeTypeTrackSubTypeInline', 'ControlSurfaceTrackTypeTypeTrackTypeInline', 'ControlSurfaceTracksType', 'ControlSurfaceWingCutOutType', 'ControlSurfacesType', 'ControllabilityReqsType', 'ControllabilityRequirementType', 'CostAirConditioningSystemsType', 'CostAutomaticFlightSystemsType', 'CostAuxilaryPowerUnitsType', 'CostBleedAirSystemsType', 'CostCommunicationSystemsType', 'CostComponentsType', 'CostDeIcingSystemsType', 'CostElectricalSystemsType', 'CostEnginePylonsType', 'CostEquippedEnginesType', 'CostFireProtectionSystemsType', 'CostFixedEmergencyOxygenSystemsType', 'CostFlightControlSystemsType', 'CostFuelSystemsType', 'CostFurnishingElementsType', 'CostFurnishingsType', 'CostFuselagesType', 'CostHydraulicSystemsType', 'CostInstrumentSystemsType', 'CostLandingGearType', 'CostLightingSystemsType', 'CostNacellesType', 'CostNavigationSystemsType', 'CostPowerUnitsType', 'CostSystemsType', 'CostWaterInstallationSystemsType', 'CostWingsType', 'CpacsType', 'CrashLoadCasesType', 'CrashLoadcaseType', 'CrashLoadcaseTypeImpactSurfaceDefinitionInline', 'CrewCostType', 'CrossBeamAssemblyPositionType', 'CrossBeamStrutAssemblyPositionType', 'CruiseRollerType', 'CruiseRollersType', 'Cst2DType', 'CuboidType', 'CuboidsType', 'CurveParamPointMapType', 'CurvePointListXYZType', 'CurvePointType', 'CurveProfilesType', 'CutLoadPointsType', 'CutOutControlPointType', 'CutOutControlPointsType', 'CutOutProfileType', 'CutOutProfilesType', 'CutOutType', 'CylinderType', 'CylindersType', 'DamTolBehaviourType', 'DamTolFormanType', 'DamTolWalkerType', 'DampingDerivativesRatesArrayType', 'DampingDerivativesRatesType', 'DampingDerivativesType', 'DeckComponentBaseType', 'DeckDoorType', 'DeckDoorTypeDoorTypeInline', 'DeckDoorsType', 'DeckElementsType', 'DeckStructuralMountType', 'DeckStructuralMountsType', 'DecksDeckType', 'DecksDeckTypeDeckTypeInline', 'DecksType', 'DeltaTemperatureType', 'DesignMassesType', 'DesignParameterType', 'DesignParametersType', 'DesignSpaceType', 'DesignStudiesType', 'DirectOperatingCostType', 'DivergenceCaseType', 'DivergenceCasesType', 'DomeTypeType', 'DoorAssemblyPositionType', 'DoorAssemblyPositionTypeDoorTypeInline', 'DoorCutOutType', 'DoorOpeningLegacyType', 'DoorOpeningLegacyTypeSideInline', 'DoorOpeningType', 'DoorSurroundStructurePositionType', 'DoorSurroundStructuresAssemblyType', 'DoorsType', 'DragContributionsType', 'DriveSystemType', 'DriveSystemsType', 'DuctAssemblyType', 'DuctStructureType', 'DuctType', 'DuctsType', 'DynamicAircraftModelAnalysisType', 'ElectricPowerTrajectoryType', 'ElectricPowerType', 'ElementGeometryType', 'ElementMassType', 'EllipsoidDomeType', 'EllipsoidType', 'EllipsoidsType', 'EmissivityMapType', 'EnergyCarriersType', 'EngineAnalysisType', 'EngineFanType', 'EngineGeometryType', 'EngineGlobalType', 'EngineGlobalTypeEngineConceptInline', 'EngineGlobalTypeRotDirectionInline', 'EngineMountType', 'EngineMountsType', 'EngineNacelleType', 'EnginePerformanceMapType', 'EnginePerformanceMapsType', 'EnginePositionType', 'EnginePositionsType', 'EnginePylonType', 'EnginePylonsType', 'EngineSpinnerType', 'EngineType', 'EnginesType', 'EnvironmentType', 'EtaIsoLineType', 'EtaXsiPointType', 'EtaXsiRelHeightPointType', 'ExternalGeometriesType', 'ExternalGeometryType', 'FatigueBehaviourType', 'FatigueStressBasedBrownMillerType', 'FleetType', 'FlightAnalysisType', 'FlightDynamicsAnalysisType', 'FlightDynamicsLinearModelType', 'FlightDynamicsTrimResultType', 'FlightEnvelopeSpeedType', 'FlightEnvelopeType', 'FlightEnvelopesType', 'FlightLoadCasesType', 'FlightLoadConditionsType', 'FlightLoadDataType', 'FlightPathType', 'FlightPathTypeWayPointTypeInline', 'FlightPerformanceCaseType', 'FlightPerformanceCasesType', 'FlightPerformanceLandingType', 'FlightPerformanceLevelType', 'FlightPerformanceRequirementType', 'FlightPerformanceRequirementsType', 'FlightPerformanceTakeoffType', 'FlightPerformanceTurnType', 'FlightPointType', 'FlightPointsType', 'FlightSystemsType', 'FlightType', 'FlightsType', 'FloorPanelType', 'FloorPanelsType', 'FlyingQualitiesCaseType', 'FlyingQualitiesCasesType', 'FqCharParametersType', 'FqEiglatType', 'FqLateralType', 'FqLongitudinalType', 'FqPhugoidType', 'FqRatingsType', 'FqRollPerfType', 'FqRoloscType', 'FqShortPeriodType', 'FqTreffType', 'FrameType', 'FramesAssemblyType', 'FreePathType', 'FuelFlowType', 'FuelFlowsType', 'FuelMassFractionType', 'FuelStorageConditionsType', 'FuelTankType', 'FuelTankVolumeType', 'FuelTanksType', 'FuelType', 'FuelTypeTypeInline', 'FuelsType', 'FuselageAeroPerformanceType', 'FuselageCutOutType', 'FuselageCutOutTypeCutoutTypeInline', 'FuselageCutOutsType', 'FuselageElementType', 'FuselageElementsType', 'FuselageFuelTankType', 'FuselageFuelTanksType', 'FuselageProfilesType', 'FuselageSectionType', 'FuselageSectionsType', 'FuselageSegmentType', 'FuselageSegmentsType', 'FuselageStructuralMountsType', 'FuselageStructureType', 'FuselageType', 'FuselagesAeroPerformanceType', 'FuselagesType', 'GalleyElementType', 'GalleyElementsType', 'GalleysType', 'GearDeflectionVectorType', 'GearDeflectionVectorsType', 'GeneralStructuralMemberPositionType', 'GeneralStructuralMemberPositionTypeContinuityInline', 'GeneralStructuralMemberPositionTypeInterpolationInline', 'GeneralStructuralMemberType', 'GeneralStructuralMembersAssemblyType', 'GenericCostType', 'GenericFloorElementsType', 'GenericFloorModulesType', 'GenericGeometricComponentType', 'GenericGeometryComponentsType', 'GenericMassType', 'GenericSystemType', 'GenericSystemsType', 'GeographicPointConstraintType', 'GeographicPointConstraintTypeAltitudeInline', 'GeographicPointConstraintTypeLatitudeInline', 'GeographicPointConstraintTypeLongitudeInline', 'GeographicPointType', 'GlobalAeroPerformanceType', 'GlobalBeamPropertiesType', 'GlobalFlightPointType', 'GlobalPerformanceCasesType', 'GroundLoadCasesType', 'GuideCurveProfileGeometryType', 'GuideCurveProfilesType', 'GuideCurveType', 'GuideCurveTypeContinuityInline', 'GuideCurvesType', 'HeaderType', 'HeatFlowTrajectoryType', 'HeatFlowType', 'HingeMomentsMapType', 'HtpFwdInterfaceDefType', 'HtpInterfaceDefType', 'HtpStructElemDefType', 'IndirectOperatingCostType', 'InterConnectionStrutAttachmentType', 'InterconnectionStrutType', 'InterconnectionStrutsType', 'IntercostalPositionType', 'IntercostalsAssemblyType', 'InterfaceDefinitionsType', 'IsotensoidDomeType', 'IsotropicPropertiesType', 'LandingGearBaseType', 'LandingGearBrakingStateType', 'LandingGearComponentAssemblyType', 'LandingGearControlFunctionsType', 'LandingGearControlType', 'LandingGearExtensionFunctionStepType', 'LandingGearExtensionFunctionType', 'LandingGearInterfaceDefinitionsType', 'LandingGearInterfaceKeelbeamType', 'LandingGearInterfaceLateralPanelsType', 'LandingGearInterfaceLongFloorBeamsConnectionType', 'LandingGearInterfaceMainFramesType', 'LandingGearInterfacePressureFloorType', 'LandingGearInterfaceSideboxType', 'LandingGearPositionSafetyMarginsType', 'LandingGearSteeringFunctionStepType', 'LandingGearSteeringFunctionType', 'LandingGearStrutAttachmentType', 'LandingGearSupportBeamPositionType', 'LandingGearType', 'LandingGearsType', 'LateralCapType', 'LavatoriesType', 'LavatoryElementsType', 'LeadingEdgeDeviceType', 'LeadingEdgeDevicesType', 'LeadingEdgeHollowType', 'LeadingEdgeShapeType', 'LinerType', 'LinerTypeTypeInline', 'LoadAnalysisType', 'LoadApplicationPointSetType', 'LoadApplicationPointSetsType', 'LoadApplicationPointsType', 'LoadBreakdownType', 'LoadCaseAccelerationsType', 'LoadCaseGustType', 'LoadCaseGustTypeGustShapeInline', 'LoadCaseLoadFactorsType', 'LoadCaseSpecificationType', 'LoadCaseSuperpositionType', 'LoadCaseType', 'LoadCasesType', 'LoadEnvelopeType', 'LoadEnvelopesType', 'LoadReferenceLineType', 'LoadReferencePointType', 'LoadSetType', 'LoadSetsType', 'LogEntryType', 'LongFloorBeamPositionType', 'LongFloorBeamPositionTypeContinuityInline', 'LongFloorBeamPositionTypeInterpolationInline', 'LongFloorBeamType', 'LongFloorBeamsAssemblyType', 'LuggageCompartmentElementsType', 'LuggageCompartmentsType', 'MAdditionalCenterTanksType', 'MAirConditioningType', 'MAutomaticFlightSystemType', 'MAuxillaryPowerUnitType', 'MAxleType', 'MBellyFairingsType', 'MBleedAirSystemType', 'MBogieType', 'MBulkCargoType', 'MBulkCargosType', 'MBulkheadsType', 'MCabinFloorsType', 'MCabinLightingsType', 'MCargoFloorsType', 'MCargoLiningsType', 'MCargoLoadingsType', 'MCargoType', 'MCarriagesType', 'MCarryOnType', 'MCarryOnsType', 'MCateringsType', 'MCellsType', 'MCockpitLightingsType', 'MCommunicationType', 'MComponentSegmentType', 'MComponentSegmentsType', 'MControlSurfaceSupportType', 'MControlSurfaceSupportsType', 'MCrewMembersType', 'MCrewSeatsType', 'MDeIcingType', 'MDocumentsToolsType', 'MDoorsType', 'MElectricalDistributionType', 'MElectricalGenerationType', 'MEmergencyEquipmentsType', 'MEmergencyOxygenSystemsType', 'MEmptyULDType', 'MEmptyULDsType', 'MEngineAPUOilsType', 'MEngineControlType', 'MEquippedEnginesType', 'MExtLightingsType', 'MFireProtectionType', 'MFixedGalleysType', 'MFixedLeadingEdgeType', 'MFixedLeadingEdgesType', 'MFixedTrailingEdgeType', 'MFixedTrailingEdgesType', 'MFlightControlsType', 'MFloorCoveringsType', 'MFramesType', 'MFreshWaterSystemsType', 'MFuelInTanksType', 'MFuelSystemType', 'MFuelType', 'MFurnishingType', 'MFuselageStructureType', 'MFuselagesStructureType', 'MGenericFuelTanksType', 'MHydraulicDistributionType', 'MHydraulicGenerationType', 'MIFESystemsType', 'MInstrumentPanelType', 'MInsulationsType', 'MIntegratedModularAvionicsType', 'MInterGasSystemType', 'MLandingGearSupportsType', 'MLandingGearType', 'MLandingGearsType', 'MLavatoriesType', 'MLiningsType', 'MManufacturerEmptyType', 'MMillitarySystemsType', 'MMoveableLeadingEdgeType', 'MMoveableLeadingEdgesType', 'MMoveableTrailingEdgeType', 'MMoveablesType', 'MNavigationType', 'MOperatorItemsType', 'MOverheadBinsType', 'MPartStowDoorsType', 'MPassengerType', 'MPassengersType', 'MPaxType', 'MPayloadType', 'MPintleStrutsType', 'MPowerUnitsType', 'MPylonAttachmentsType', 'MPylonsType', 'MRemovableCrewRestsType', 'MRibType', 'MRibsType', 'MSeatsType', 'MShellType', 'MShellsType', 'MSideStrutsType', 'MSkinPanelsType', 'MSkinsType', 'MSparCellsType', 'MSparSkinsType', 'MSparType', 'MSparsType', 'MSpecialStructuresType', 'MSpoilersType', 'MStringersType', 'MStructureType', 'MSystemsType', 'MToiletFluidsType', 'MTrailingEdgeDeviceType', 'MTrailingEdgeDevicesType', 'MULDContentType', 'MULDContentsType', 'MUnusableFuelsType', 'MVacuumWasteSystemsType', 'MWallsType', 'MWasteWaterSystemsType', 'MWaterReservoirsType', 'MWheelsType', 'MWindowsType', 'MWingBoxType', 'MWingStructureType', 'MWingsStructureType', 'MainActuatorType', 'MainGearsType', 'MainStrutInterfaceDefinitionsType', 'MainStrutWingFuselageAttachmentType', 'MaintenanceCostType', 'MassBreakdownType', 'MassCompositionType', 'MassFlowTrajectoryType', 'MassFlowType', 'MassInertiaType', 'MassInertiaVectorType', 'MaterialDefinitionForProfileBasedPointType', 'MaterialDefinitionForProfileBasedType', 'MaterialDefinitionForProfileBasedTypeStandardProfileSheetIDInline', 'MaterialDefinitionType', 'MaterialType', 'MaterialsType', 'MechanicalPowerTrajectoryType', 'MechanicalPowerType', 'MissionDefinitionsType', 'MissionEndRunwayType', 'MissionPerformanceMapDefinitionType', 'MissionSegmentBlockConstraintsType', 'MissionSegmentBlockType', 'MissionSegmentBlockTypeFuelPlanningTypeInline', 'MissionSegmentBlockTypeSegmentDirectionInline', 'MissionSegmentBlocksType', 'MissionSegmentEndConditionType', 'MissionSegmentEndConditionTypeCalibratedAirSpeedInline', 'MissionSegmentEndConditionTypeDurationInline', 'MissionSegmentEndConditionTypeEndTimeUTCInline', 'MissionSegmentEndConditionTypeFlightPathAngleInline', 'MissionSegmentEndConditionTypeFuelConsumedInline', 'MissionSegmentEndConditionTypeFuelFractionInline', 'MissionSegmentEndConditionTypeFuelRemainingInline', 'MissionSegmentEndConditionTypeHeadingInline', 'MissionSegmentEndConditionTypeMachNumberInline', 'MissionSegmentEndConditionTypeMassFractionInline', 'MissionSegmentEndConditionTypePowerConsumedInline', 'MissionSegmentEndConditionTypePowerFractionInline', 'MissionSegmentEndConditionTypePowerRemainingInline', 'MissionSegmentEndConditionTypeRangeInline', 'MissionSegmentEndConditionTypeRateOfClimbInline', 'MissionSegmentEndConditionTypeRunwayInline', 'MissionSegmentEndConditionTypeSpecificExcessPowerInline', 'MissionSegmentEndConditionTypeTurnAngleInline', 'MissionSegmentType', 'MissionSegmentTypeSegmentTypeInline', 'MissionSegmentsType', 'MissionStartConditionType', 'MissionStartRunwayType', 'MissionType', 'MissionsType', 'MonetaryValuesAnalysisType', 'MultiSegmentShapeType', 'MultiSegmentShapesType', 'NacelleCenterCowlType', 'NacelleCowlType', 'NacelleGuideCurveType', 'NacelleGuideCurvesType', 'NacelleProfilesType', 'NacelleSectionType', 'NacelleSectionsType', 'NoiseAnalysisType', 'NoseGearsType', 'OEMType', 'OperationLimitIncrementsType', 'OperationalCaseType', 'OperationalCasesType', 'OrthotropicShellPropertiesType', 'OrthotropicSolidPropertiesType', 'OuterCutOutProfileType', 'ParameterType', 'ParametersType', 'PaxCrossBeamStrutsAssemblyType', 'PaxCrossBeamsAssemblyType', 'PaxDoorsAssemblyType', 'PayloadGlobalType', 'PerformanceMapSelectionType', 'PerformanceRequirementConfigurationsType', 'PerformanceRequirementsType', 'PerformanceTargetsGlobalType', 'PhaseMassFlowTrajectoryType', 'PhaseMassFlowType', 'PintleStrutsType', 'PistonType', 'PlasticityCurvePointType', 'PlasticityCurvePointsType', 'PlasticityCurveType', 'PlasticityCurvesType', 'PointAbsRelType', 'PointConstraintType', 'PointListRelXYZVectorType', 'PointListType', 'PointListXYType', 'PointListXYVectorType', 'PointListXYZVectorType', 'PointPerformanceConstraintsType', 'PointPerformanceDefinitionType', 'PointPerformanceDefinitionTypeTypeOfPointPerformanceInline', 'PointPerformanceDefinitionsType', 'PointPerformanceRequirementsType', 'PointType', 'PointXType', 'PointXYType', 'PointXYZType', 'PointXZType', 'PointYType', 'PointYZType', 'PointZType', 'PositioningType', 'PositioningsType', 'PowerBreakdownSpecificationType', 'PowerBreakdownsType', 'PowerFlowBaseType', 'PowerFlowTrajectoryType', 'PowerFlowType', 'PressureBulkheadAssemblyPositionType', 'PressureBulkheadAssemblyType', 'PressureBulkheadType', 'PressureBulkheadsType', 'ProfileBasedStructuralElementType', 'ProfileBasedStructuralElementTypeStandardProfileTypeInline', 'ProfileBasedStructuralElementsType', 'ProfileGeometry2DType', 'ProfileGeometryType', 'ProfilesType', 'PylonAttachmentType', 'PylonAttachmentsType', 'PylonBoxType', 'PylonPinType', 'PylonPinsType', 'PylonRibsDefinitionType', 'PylonRibsDefinitionsType', 'PylonRibsPositioningType', 'PylonRibsPositioningTypeRibCrossingBehaviourInline', 'PylonShackleType', 'PylonShacklesType', 'PylonShellType', 'PylonStructureType', 'PylonStrutsType', 'RadiativeForcingType', 'RectangleProfileType', 'RectangleProfileTypeCornerRadiusInline', 'RecurringCostType', 'ReferenceType', 'RelativeStrutPositionType', 'ReleasedStoreType', 'ReleasedStoresType', 'RemainingContributionType', 'RemainingContributionTypeTypeInline', 'RemainingContributionsType', 'RequirementType', 'RibIdentificationType', 'RibRotationType', 'RivetJointAreaAssemblyPositionType', 'RivetJointAreasAssemblyType', 'RivetType', 'RivetsType', 'RotationCurveType', 'RotorAirfoilsType', 'RotorBladeAttachmentType', 'RotorBladeAttachmentsType', 'RotorBladesType', 'RotorHubHingeType', 'RotorHubHingesType', 'RotorHubType', 'RotorType', 'RotorcraftAnalysesType', 'RotorcraftGlobalType', 'RotorcraftMassBreakdownType', 'RotorcraftMassEMType', 'RotorcraftMassGroupLevel1Type', 'RotorcraftMassGroupLevel2Type', 'RotorcraftMassOEMType', 'RotorcraftModelType', 'RotorcraftType', 'RotorsType', 'RunwayILSType', 'RunwayStartPositionType', 'RunwayType', 'RunwaysType', 'SeatElementType', 'SeatElementsType', 'SeatModulesType', 'ShaftLinkedComponentsType', 'ShaftType', 'ShaftsType', 'Sheet3DType', 'SheetBasedStructuralElementType', 'SheetBasedStructuralElementsType', 'SheetList3DType', 'SheetListType', 'SheetPointsType', 'SheetType', 'SheetTypeContinuityAtP1Inline', 'SheetTypeContinuityAtP2Inline', 'SideStrutsType', 'SidewallPanelElementsType', 'SidewallPanelsType', 'SingleGenericMassType', 'SkidGearsType', 'SkinSegmentType', 'SkinSegmentsType', 'SkinType', 'SourceTargetType', 'SourceTargetTypeExternalElementInline', 'SparCellType', 'SparCellsType', 'SparCrossSectionType', 'SparPositionType', 'SparPositionUIDsType', 'SparPositionsType', 'SparSegmentType', 'SparSegmentsType', 'SpeciesType', 'SpecificConfigurationSegmentType', 'SpecificConfigurationSegmentsType', 'SpecificConfigurationUIDType', 'SpecificConfigurationUIDsType', 'SpecificHeatMapType', 'SpecificPerformanceMapType', 'SpecificPerformanceMapsType', 'SpoilerType', 'SpoilersType', 'StandardProfileType', 'StateParameterType', 'StateParametersType', 'StaticCaseType', 'StaticCasesType', 'StiffnessType', 'StorageComponentType', 'StorageComponentsType', 'StoredEnergyCarriersType', 'StoredFuelType', 'StoredFuelsType', 'StringerFramePositionType', 'StringerFramePositionTypeContinuityInline', 'StringerFramePositionTypeInterpolationInline', 'StringerFramePositionUIDsType', 'StringerType', 'StringersAssemblyType', 'StructuralElementsType', 'StructuralMountType', 'StructuralProfile3DType', 'StructuralProfileType', 'StructuralProfilesType', 'StructuralWallElementType', 'StructuralWallElementsType', 'StrutAssemblyType', 'StrutPropertiesType', 'StrutType', 'StudiesType', 'SubFleetType', 'SubFleetsType', 'SubLoadType', 'SuperEllipseProfileType', 'SuperEllipseProfileTypeLowerHeightFractionInline', 'SupportBeamType', 'SysElemACACConvertersType', 'SysElemACDCConvertersType', 'SysElemACGeneratorsType', 'SysElemAccumulatorsType', 'SysElemAirCycleMachinesType', 'SysElemAuxiliaryPowerGasTurbinesType', 'SysElemBatteriesType', 'SysElemBusBarsType', 'SysElemCablesType', 'SysElemCapacitorsType', 'SysElemCheckValvesType', 'SysElemCircuitBreakersType', 'SysElemClutchesType', 'SysElemCompressorsType', 'SysElemCondensersType', 'SysElemContactorsType', 'SysElemConvertersType', 'SysElemCouplingsType', 'SysElemDCACConvertersType', 'SysElemDCDCConvertersType', 'SysElemDCGeneratorsType', 'SysElemDampersType', 'SysElemDiffusersType', 'SysElemDisplaysType', 'SysElemDriveShaftsType', 'SysElemElectricActuatorsType', 'SysElemElectricDrivenCompressorsType', 'SysElemElectricDrivenFansType', 'SysElemElectricDrivenPumpsType', 'SysElemElectricHeatersType', 'SysElemElectricMachinesType', 'SysElemElectricMotorsType', 'SysElemElectricalConsumerElementsType', 'SysElemElectricalControlElementsType', 'SysElemElectricalConversionElementsType', 'SysElemElectricalDistributionElementsType', 'SysElemElectricalElementsType', 'SysElemElectricalStorageElementsType', 'SysElemEvaporatorsType', 'SysElemExpansionTurbinesType', 'SysElemExpansionValvesType', 'SysElemExteriorLightsType', 'SysElemFansType', 'SysElemFiltersType', 'SysElemFittingsType', 'SysElemFuelCellStacksType', 'SysElemFusesType', 'SysElemGearBoxesType', 'SysElemGeneratorsType', 'SysElemGenericConsumerElementsType', 'SysElemGenericControlElementsType', 'SysElemGenericConversionElementsType', 'SysElemGenericDistributionElementsType', 'SysElemGenericElectricalElementsType', 'SysElemGenericElementsType', 'SysElemGenericHydraulicElementsType', 'SysElemGenericMechanicalElementsType', 'SysElemGenericPneumaticElementsType', 'SysElemGenericStorageElementsType', 'SysElemGenericThermoFluidElementsType', 'SysElemGroundConnectorsType', 'SysElemHeatExchangersType', 'SysElemHumidifiersType', 'SysElemHydraulicActuatorsType', 'SysElemHydraulicControlElementsType', 'SysElemHydraulicConversionElementsType', 'SysElemHydraulicDistributionElementsType', 'SysElemHydraulicDrivenPumpsType', 'SysElemHydraulicElementsType', 'SysElemHydraulicPowerPackagesType', 'SysElemHydraulicStorageElementsType', 'SysElemInductorsType', 'SysElemInteriorLightsType', 'SysElemIsolationValvesType', 'SysElemJetPumpsType', 'SysElemJoinersType', 'SysElemLightsType', 'SysElemMechanicalControlElementsType', 'SysElemMechanicalConversionElementsType', 'SysElemMechanicalDistributionElementsType', 'SysElemMechanicalDrivenCompressorsType', 'SysElemMechanicalDrivenFansType', 'SysElemMechanicalDrivenPumpsType', 'SysElemMechanicalElementsType', 'SysElemMechanicalStorageElementsType', 'SysElemMixingUnitsType', 'SysElemNozzlesType', 'SysElemOzoneConvertersType', 'SysElemPhaseSeparatorsType', 'SysElemPiccoloTubesType', 'SysElemPipeBallJointsType', 'SysElemPipeBellowsType', 'SysElemPipesType', 'SysElemPneumaticAirConditioningKitsType', 'SysElemPneumaticControlElementsType', 'SysElemPneumaticConversionElementsType', 'SysElemPneumaticDistributionElementsType', 'SysElemPneumaticDrivenPumpsType', 'SysElemPneumaticElementsType', 'SysElemPneumaticStorageElementsType', 'SysElemPowerCablesType', 'SysElemPowerDistributionUnitsType', 'SysElemPowerTransferUnitsType', 'SysElemPressureReliefValvesType', 'SysElemPressureSensorsType', 'SysElemQuantitySensorsType', 'SysElemRamAirTurbinesType', 'SysElemRelaysType', 'SysElemReservoirsType', 'SysElemShutOffValvesType', 'SysElemSignalCablesType', 'SysElemSocketsType', 'SysElemSplittersType', 'SysElemSpringsType', 'SysElemSuperCapacitorsType', 'SysElemSwitchesType', 'SysElemTemperatureSensorsType', 'SysElemThermoFluidControlElementsType', 'SysElemThermoFluidConversionElementsType', 'SysElemThermoFluidDistributionElementsType', 'SysElemThermoFluidElementsType', 'SysElemThermoFluidStorageElementsType', 'SysElemTransformersType', 'SysElemTurbinesType', 'SysElemVacuumPumpsType', 'SysElemValvesType', 'SysElemWaterExtractorsType', 'SysElemWaterInjectorsType', 'SystemArchitectureType', 'SystemArchitecturesType', 'SystemConnectionType', 'SystemConnectionTypeConnectionTypeInline', 'SystemConnectionsType', 'SystemControlDevicesType', 'SystemElementsType', 'SystemStateType', 'SystemsType', 'TailplaneAttachmentAreaType', 'TailplaneAttachmentAreaTypeTailplaneAttachmentTypeInline', 'TakeoffPerformanceParametersType', 'TangentLinksType', 'TiedInterfaceType', 'TiedInterfacesType', 'ToolType', 'ToolspecificType', 'TopologyEntriesType', 'TopologyEntryType', 'ToriType', 'TorisphericalDomeType', 'TorusType', 'TotalOperatingCostType', 'TrackActuatorType', 'TrackJointCoordinatesType', 'TrackJointCoordinatesTypeNameInline', 'TrackJointPositionType', 'TrackJointPositionsType', 'TrackSecondaryStructureType', 'TrackStructureType', 'TrackStrutType', 'TrackStrutTypeNameInline', 'TrackStrutsType', 'TrailingEdgeDeviceType', 'TrailingEdgeDevicesType', 'TrajectoriesType', 'TrajectoryGlobalType', 'TrajectoryType', 'Transformation2DType', 'TransformationSE3Type', 'TransformationType', 'TransientBreakdownDataType', 'TransientCaseSpecificationType', 'TransientCaseType', 'TransientCasesType', 'TransmissionGearRatioType', 'TransmissionShaftInputType', 'TransmissionShaftInputsType', 'TransmissionShaftOutputType', 'TransmissionShaftOutputsType', 'TransmissionType', 'TransmissionsType', 'TrimCaseType', 'TrimRequirementType', 'TrimRequirementsType', 'TrimType', 'UIDGroupDefinitionType', 'UIDGroupDefinitionsType', 'UIDSequenceType', 'UpperLinksType', 'VariableSegmentType', 'VariableSegmentTypeVariableConditionsInline', 'VariableSegmentsType', 'VehicleElementBaseType', 'VehiclesType', 'VersionInfoType', 'VersionInfosType', 'VesselSkinLayersType', 'VesselStructureType', 'VesselType', 'VesselsType', 'VtpFrameDefType', 'VtpInterfaceDefType', 'WallPositionType', 'WallPositionUIDsType', 'WallPositionsType', 'WallSegmentType', 'WallSegmentTypePhiInline', 'WallSegmentsType', 'WallsType', 'WebType', 'WeightAndBalanceCaseType', 'WeightAndBalanceFuelInTankType', 'WeightAndBalanceFuelInTanksType', 'WeightAndBalanceFuelType', 'WeightAndBalancePayloadType', 'WeightAndBalanceType', 'WeightAndBalancemCargosType', 'WeightAndBalancemPaxxType', 'WheelType', 'WindowAssemblyPositionType', 'WindowsAssemblyType', 'WindowsType', 'WingAeroPerformanceType', 'WingAirfoilsType', 'WingAttachmentPositioningType', 'WingCellType', 'WingCellsType', 'WingComponentSegmentStructureType', 'WingCutOutType', 'WingCutOutTypeCutOutSidesInline', 'WingCutOutsType', 'WingElementType', 'WingElementsType', 'WingFuelTankBorderType', 'WingFuelTankGeometryType', 'WingFuelTankType', 'WingFuelTanksType', 'WingFuselageAttachmentType', 'WingFuselageAttachmentsType', 'WingInterfaceDefinitionsType', 'WingInterfaceMainFramesType', 'WingInterfaceSupportStrutType', 'WingInterfaceSupportStrutsAssemblyType', 'WingIntermediateStructureCellType', 'WingIntermediateStructureCellsType', 'WingRibCellType', 'WingRibCrossSectionType', 'WingRibExplicitPositioningType', 'WingRibPointType', 'WingRibsDefinitionType', 'WingRibsDefinitionsType', 'WingRibsPositioningType', 'WingRibsPositioningTypeRibCrossingBehaviourInline', 'WingSectionType', 'WingSectionsType', 'WingSegmentType', 'WingSegmentsType', 'WingShellType', 'WingSkinType', 'WingSparType', 'WingStringerType', 'WingStructuralMountsType', 'WingType', 'WingWingAttachmentElementsType', 'WingWingAttachmentSparsType', 'WingWingAttachmentType', 'WingWingAttachmentTypeLowerShellAttachmentInline', 'WingWingAttachmentTypeUpperShellAttachmentInline', 'WingWingAttachmentsSparsType', 'WingWingAttachmentsType', 'WingsAeroPerformanceType', 'WingsType', 'XsiIsoLineType', 'ZCouplingType', 'ZCouplingsType']
rebuild_cpacs_models()
