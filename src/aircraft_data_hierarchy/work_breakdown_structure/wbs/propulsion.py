"""Auto-generated WBS models for 3.0 PROPULSION. Do not edit manually; run scripts/generate_wbs_models.py."""

from __future__ import annotations

from typing import Optional
from pydantic import Field

from ..msosa_node import MSoSANode, NodeKind

class BladeRootMachining(MSoSANode):
    """WBS 3.1.1.1.1.1.1: Blade Root Machining (Level 7, PROPULSION)."""

    wbs_no: str = Field(default='3.1.1.1.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Blade Root Machining', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='process_work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")


class BladeTipGrinding(MSoSANode):
    """WBS 3.1.1.1.1.1.2: Blade Tip Grinding (Level 7, PROPULSION)."""

    wbs_no: str = Field(default='3.1.1.1.1.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Blade Tip Grinding', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='process_work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")


class SealantTestCoupon(MSoSANode):
    """WBS 3.3.1.1.2.1.1: Sealant Test Coupon (Level 7, PROPULSION)."""

    wbs_no: str = Field(default='3.3.1.1.2.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Sealant Test Coupon', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='process_work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")


class CureCycleVerification(MSoSANode):
    """WBS 3.3.1.1.2.2.1: Cure Cycle Verification (Level 7, PROPULSION)."""

    wbs_no: str = Field(default='3.3.1.1.2.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Cure Cycle Verification', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='process_work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")


class LoadCellCalibration(MSoSANode):
    """WBS 3.6.2.1.1.1.1: Load Cell Calibration (Level 7, PROPULSION)."""

    wbs_no: str = Field(default='3.6.2.1.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Load Cell Calibration', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='process_work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")


class FuelFlowMeterCal(MSoSANode):
    """WBS 3.6.2.1.1.2.1: Fuel Flow Meter Cal (Level 7, PROPULSION)."""

    wbs_no: str = Field(default='3.6.2.1.1.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Fuel Flow Meter Cal', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")


class TiFanBlade(MSoSANode):
    """WBS 3.1.1.1.1.1: Ti Fan Blade (Level 6, PROPULSION)."""

    wbs_no: str = Field(default='3.1.1.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Ti Fan Blade', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")
    blade_root_machining: Optional[BladeRootMachining] = Field(default=None, alias='BladeRootMachining', description="WBS 3.1.1.1.1.1.1: Blade Root Machining.")
    blade_tip_grinding: Optional[BladeTipGrinding] = Field(default=None, alias='BladeTipGrinding', description="WBS 3.1.1.1.1.1.2: Blade Tip Grinding.")


class DiscForging(MSoSANode):
    """WBS 3.1.1.1.2.1: Disc Forging (Level 6, PROPULSION)."""

    wbs_no: str = Field(default='3.1.1.1.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Disc Forging', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")


class SealantMaterialQualification(MSoSANode):
    """WBS 3.3.1.1.2.1: Sealant Material Qualification (Level 6, PROPULSION)."""

    wbs_no: str = Field(default='3.3.1.1.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Sealant Material Qualification', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")
    sealant_test_coupon: Optional[SealantTestCoupon] = Field(default=None, alias='SealantTestCoupon', description="WBS 3.3.1.1.2.1.1: Sealant Test Coupon.")


class ApplicationProcessControl(MSoSANode):
    """WBS 3.3.1.1.2.2: Application Process Control (Level 6, PROPULSION)."""

    wbs_no: str = Field(default='3.3.1.1.2.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Application Process Control', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='process_work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")
    cure_cycle_verification: Optional[CureCycleVerification] = Field(default=None, alias='CureCycleVerification', description="WBS 3.3.1.1.2.2.1: Cure Cycle Verification.")


class ThrustMeasurement(MSoSANode):
    """WBS 3.6.2.1.1.1: Thrust Measurement (Level 6, PROPULSION)."""

    wbs_no: str = Field(default='3.6.2.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Thrust Measurement', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")
    load_cell_calibration: Optional[LoadCellCalibration] = Field(default=None, alias='LoadCellCalibration', description="WBS 3.6.2.1.1.1.1: Load Cell Calibration.")


class SFCMeasurement(MSoSANode):
    """WBS 3.6.2.1.1.2: SFC Measurement (Level 6, PROPULSION)."""

    wbs_no: str = Field(default='3.6.2.1.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='SFC Measurement', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")
    fuel_flow_meter_cal: Optional[FuelFlowMeterCal] = Field(default=None, alias='FuelFlowMeterCal', description="WBS 3.6.2.1.1.2.1: Fuel Flow Meter Cal.")


class FanBlades(MSoSANode):
    """WBS 3.1.1.1.1: Fan Blades (Level 5, PROPULSION)."""

    wbs_no: str = Field(default='3.1.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Fan Blades', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")
    ti_fan_blade: Optional[TiFanBlade] = Field(default=None, alias='TiFanBlade', description="WBS 3.1.1.1.1.1: Ti Fan Blade.")


class FanDisc(MSoSANode):
    """WBS 3.1.1.1.2: Fan Disc (Level 5, PROPULSION)."""

    wbs_no: str = Field(default='3.1.1.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Fan Disc', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")
    disc_forging: Optional[DiscForging] = Field(default=None, alias='DiscForging', description="WBS 3.1.1.1.2.1: Disc Forging.")


class TankStructure(MSoSANode):
    """WBS 3.3.1.1.1: Tank Structure (Level 5, PROPULSION)."""

    wbs_no: str = Field(default='3.3.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Tank Structure', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")


class TankSealantApplication(MSoSANode):
    """WBS 3.3.1.1.2: Tank Sealant Application (Level 5, PROPULSION)."""

    wbs_no: str = Field(default='3.3.1.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Tank Sealant Application', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")
    sealant_material_qualification: Optional[SealantMaterialQualification] = Field(default=None, alias='SealantMaterialQualification', description="WBS 3.3.1.1.2.1: Sealant Material Qualification.")
    application_process_control: Optional[ApplicationProcessControl] = Field(default=None, alias='ApplicationProcessControl', description="WBS 3.3.1.1.2.2: Application Process Control.")


class PerformanceTest(MSoSANode):
    """WBS 3.6.2.1.1: Performance Test (Level 5, PROPULSION)."""

    wbs_no: str = Field(default='3.6.2.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Performance Test', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")
    thrust_measurement: Optional[ThrustMeasurement] = Field(default=None, alias='ThrustMeasurement', description="WBS 3.6.2.1.1.1: Thrust Measurement.")
    sfc_measurement: Optional[SFCMeasurement] = Field(default=None, alias='SFCMeasurement', description="WBS 3.6.2.1.1.2: SFC Measurement.")


class EnduranceTest(MSoSANode):
    """WBS 3.6.2.1.2: Endurance Test (Level 5, PROPULSION)."""

    wbs_no: str = Field(default='3.6.2.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Endurance Test', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")


class FanModule(MSoSANode):
    """WBS 3.1.1.1: Fan Module (Level 4, PROPULSION)."""

    wbs_no: str = Field(default='3.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Fan Module', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")
    fan_blades: Optional[FanBlades] = Field(default=None, alias='FanBlades', description="WBS 3.1.1.1.1: Fan Blades.")
    fan_disc: Optional[FanDisc] = Field(default=None, alias='FanDisc', description="WBS 3.1.1.1.2: Fan Disc.")


class HPC(MSoSANode):
    """WBS 3.1.1.2: HPC (Level 4, PROPULSION)."""

    wbs_no: str = Field(default='3.1.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='HPC', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")


class IntegralWingTanks(MSoSANode):
    """WBS 3.3.1.1: Integral Wing Tanks (Level 4, PROPULSION)."""

    wbs_no: str = Field(default='3.3.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Integral Wing Tanks', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G01_WING', description="SAWE RP A-8 weight group.")
    tank_structure: Optional[TankStructure] = Field(default=None, alias='TankStructure', description="WBS 3.3.1.1.1: Tank Structure.")
    tank_sealant_application: Optional[TankSealantApplication] = Field(default=None, alias='TankSealantApplication', description="WBS 3.3.1.1.2: Tank Sealant Application.")


class FuselageTank(MSoSANode):
    """WBS 3.3.1.2: Fuselage Tank (Level 4, PROPULSION)."""

    wbs_no: str = Field(default='3.3.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Fuselage Tank', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G04_FUSELAGE', description="SAWE RP A-8 weight group.")


class SeaLevelTest(MSoSANode):
    """WBS 3.6.2.1: Sea-Level Test (Level 4, PROPULSION)."""

    wbs_no: str = Field(default='3.6.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Sea-Level Test', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")
    performance_test: Optional[PerformanceTest] = Field(default=None, alias='PerformanceTest', description="WBS 3.6.2.1.1: Performance Test.")
    endurance_test: Optional[EnduranceTest] = Field(default=None, alias='EnduranceTest', description="WBS 3.6.2.1.2: Endurance Test.")


class AltitudeTestCell(MSoSANode):
    """WBS 3.6.2.2: Altitude Test Cell (Level 4, PROPULSION)."""

    wbs_no: str = Field(default='3.6.2.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Altitude Test Cell', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")


class FanCompressor(MSoSANode):
    """WBS 3.1.1: Fan/Compressor (Level 3, PROPULSION)."""

    wbs_no: str = Field(default='3.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Fan/Compressor', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")
    fan_module: Optional[FanModule] = Field(default=None, alias='FanModule', description="WBS 3.1.1.1: Fan Module.")
    hpc: Optional[HPC] = Field(default=None, alias='HPC', description="WBS 3.1.1.2: HPC.")


class Combustor(MSoSANode):
    """WBS 3.1.2: Combustor (Level 3, PROPULSION)."""

    wbs_no: str = Field(default='3.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Combustor', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")


class Turbine(MSoSANode):
    """WBS 3.1.3: Turbine (Level 3, PROPULSION)."""

    wbs_no: str = Field(default='3.1.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Turbine', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")


class Afterburner(MSoSANode):
    """WBS 3.1.4: Afterburner (Level 3, PROPULSION)."""

    wbs_no: str = Field(default='3.1.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Afterburner', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")


class Gearbox(MSoSANode):
    """WBS 3.1.5: Gearbox (Level 3, PROPULSION)."""

    wbs_no: str = Field(default='3.1.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Gearbox', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")


class Fadec(MSoSANode):
    """WBS 3.1.6: FADEC (Level 3, PROPULSION)."""

    wbs_no: str = Field(default='3.1.6', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='FADEC', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")


class EngineFrameCase(MSoSANode):
    """WBS 3.1.7: Engine Frame & Case (Level 3, PROPULSION)."""

    wbs_no: str = Field(default='3.1.7', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Engine Frame & Case', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G04_FUSELAGE', description="SAWE RP A-8 weight group.")


class FuelTanks(MSoSANode):
    """WBS 3.3.1: Fuel Tanks (Level 3, PROPULSION)."""

    wbs_no: str = Field(default='3.3.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Fuel Tanks', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")
    integral_wing_tanks: Optional[IntegralWingTanks] = Field(default=None, alias='IntegralWingTanks', description="WBS 3.3.1.1: Integral Wing Tanks.")
    fuselage_tank: Optional[FuselageTank] = Field(default=None, alias='FuselageTank', description="WBS 3.3.1.2: Fuselage Tank.")


class FuelPumps(MSoSANode):
    """WBS 3.3.2: Fuel Pumps (Level 3, PROPULSION)."""

    wbs_no: str = Field(default='3.3.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Fuel Pumps', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")


class FuelFeedDistribution(MSoSANode):
    """WBS 3.3.3: Fuel Feed & Distribution (Level 3, PROPULSION)."""

    wbs_no: str = Field(default='3.3.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Fuel Feed & Distribution', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")


class FQI(MSoSANode):
    """WBS 3.3.4: FQI (Level 3, PROPULSION)."""

    wbs_no: str = Field(default='3.3.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='FQI', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")


class FuelDump(MSoSANode):
    """WBS 3.3.5: Fuel Dump (Level 3, PROPULSION)."""

    wbs_no: str = Field(default='3.3.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Fuel Dump', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")


class AerialRefueling(MSoSANode):
    """WBS 3.3.6: Aerial Refueling (Level 3, PROPULSION)."""

    wbs_no: str = Field(default='3.3.6', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Aerial Refueling', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")


class PropSysEng(MSoSANode):
    """WBS 3.6.1: Prop Sys Eng (Level 3, PROPULSION)."""

    wbs_no: str = Field(default='3.6.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Prop Sys Eng', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")


class EngineGroundTest(MSoSANode):
    """WBS 3.6.2: Engine Ground Test (Level 3, PROPULSION)."""

    wbs_no: str = Field(default='3.6.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Engine Ground Test', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")
    sea_level_test: Optional[SeaLevelTest] = Field(default=None, alias='SeaLevelTest', description="WBS 3.6.2.1: Sea-Level Test.")
    altitude_test_cell: Optional[AltitudeTestCell] = Field(default=None, alias='AltitudeTestCell', description="WBS 3.6.2.2: Altitude Test Cell.")


class PropFlightTest(MSoSANode):
    """WBS 3.6.3: Prop Flight Test (Level 3, PROPULSION)."""

    wbs_no: str = Field(default='3.6.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Prop Flight Test', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")


class Engine(MSoSANode):
    """WBS 3.1: Engine (Level 2, PROPULSION)."""

    wbs_no: str = Field(default='3.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Engine', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")
    fan_compressor: Optional[FanCompressor] = Field(default=None, alias='FanCompressor', description="WBS 3.1.1: Fan/Compressor.")
    combustor: Optional[Combustor] = Field(default=None, alias='Combustor', description="WBS 3.1.2: Combustor.")
    turbine: Optional[Turbine] = Field(default=None, alias='Turbine', description="WBS 3.1.3: Turbine.")
    afterburner: Optional[Afterburner] = Field(default=None, alias='Afterburner', description="WBS 3.1.4: Afterburner.")
    gearbox: Optional[Gearbox] = Field(default=None, alias='Gearbox', description="WBS 3.1.5: Gearbox.")
    fadec: Optional[Fadec] = Field(default=None, alias='Fadec', description="WBS 3.1.6: FADEC.")
    engine_frame_case: Optional[EngineFrameCase] = Field(default=None, alias='EngineFrameCase', description="WBS 3.1.7: Engine Frame & Case.")


class EngineAccessories(MSoSANode):
    """WBS 3.2: Engine Accessories (Level 2, PROPULSION)."""

    wbs_no: str = Field(default='3.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Engine Accessories', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")


class FuelSystem(MSoSANode):
    """WBS 3.3: Fuel System (Level 2, PROPULSION)."""

    wbs_no: str = Field(default='3.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Fuel System', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default='1.2.4.8', description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")
    fuel_tanks: Optional[FuelTanks] = Field(default=None, alias='FuelTanks', description="WBS 3.3.1: Fuel Tanks.")
    fuel_pumps: Optional[FuelPumps] = Field(default=None, alias='FuelPumps', description="WBS 3.3.2: Fuel Pumps.")
    fuel_feed_distribution: Optional[FuelFeedDistribution] = Field(default=None, alias='FuelFeedDistribution', description="WBS 3.3.3: Fuel Feed & Distribution.")
    fqi: Optional[FQI] = Field(default=None, alias='FQI', description="WBS 3.3.4: FQI.")
    fuel_dump: Optional[FuelDump] = Field(default=None, alias='FuelDump', description="WBS 3.3.5: Fuel Dump.")
    aerial_refueling: Optional[AerialRefueling] = Field(default=None, alias='AerialRefueling', description="WBS 3.3.6: Aerial Refueling.")


class PropulsionSoftware(MSoSANode):
    """WBS 3.4: Propulsion Software (Level 2, PROPULSION)."""

    wbs_no: str = Field(default='3.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Propulsion Software', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")


class ExhaustSystem(MSoSANode):
    """WBS 3.5: Exhaust System (Level 2, PROPULSION)."""

    wbs_no: str = Field(default='3.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Exhaust System', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")


class PropIntegrationTest(MSoSANode):
    """WBS 3.6: Prop Integration & Test (Level 2, PROPULSION)."""

    wbs_no: str = Field(default='3.6', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Prop Integration & Test', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")
    prop_sys_eng: Optional[PropSysEng] = Field(default=None, alias='PropSysEng', description="WBS 3.6.1: Prop Sys Eng.")
    engine_ground_test: Optional[EngineGroundTest] = Field(default=None, alias='EngineGroundTest', description="WBS 3.6.2: Engine Ground Test.")
    prop_flight_test: Optional[PropFlightTest] = Field(default=None, alias='PropFlightTest', description="WBS 3.6.3: Prop Flight Test.")


class Propulsion(MSoSANode):
    """WBS 3.0: PROPULSION (Level 1, PROPULSION)."""

    wbs_no: str = Field(default='3.0', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='PROPULSION', description="WBS element name.")
    wbs_level: int = Field(default=1, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default='1.2.3', description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")
    engine: Optional[Engine] = Field(default=None, alias='Engine', description="WBS 3.1: Engine.")
    engine_accessories: Optional[EngineAccessories] = Field(default=None, alias='EngineAccessories', description="WBS 3.2: Engine Accessories.")
    fuel_system: Optional[FuelSystem] = Field(default=None, alias='FuelSystem', description="WBS 3.3: Fuel System.")
    propulsion_software: Optional[PropulsionSoftware] = Field(default=None, alias='PropulsionSoftware', description="WBS 3.4: Propulsion Software.")
    exhaust_system: Optional[ExhaustSystem] = Field(default=None, alias='ExhaustSystem', description="WBS 3.5: Exhaust System.")
    prop_integration_test: Optional[PropIntegrationTest] = Field(default=None, alias='PropIntegrationTest', description="WBS 3.6: Prop Integration & Test.")


__all__ = [
    "AerialRefueling",
    "Afterburner",
    "AltitudeTestCell",
    "ApplicationProcessControl",
    "BladeRootMachining",
    "BladeTipGrinding",
    "Combustor",
    "CureCycleVerification",
    "DiscForging",
    "EnduranceTest",
    "Engine",
    "EngineAccessories",
    "EngineFrameCase",
    "EngineGroundTest",
    "ExhaustSystem",
    "FQI",
    "Fadec",
    "FanBlades",
    "FanCompressor",
    "FanDisc",
    "FanModule",
    "FuelDump",
    "FuelFeedDistribution",
    "FuelFlowMeterCal",
    "FuelPumps",
    "FuelSystem",
    "FuelTanks",
    "FuselageTank",
    "Gearbox",
    "HPC",
    "IntegralWingTanks",
    "LoadCellCalibration",
    "PerformanceTest",
    "PropFlightTest",
    "PropIntegrationTest",
    "PropSysEng",
    "Propulsion",
    "PropulsionSoftware",
    "SFCMeasurement",
    "SeaLevelTest",
    "SealantMaterialQualification",
    "SealantTestCoupon",
    "TankSealantApplication",
    "TankStructure",
    "ThrustMeasurement",
    "TiFanBlade",
    "Turbine",
]
