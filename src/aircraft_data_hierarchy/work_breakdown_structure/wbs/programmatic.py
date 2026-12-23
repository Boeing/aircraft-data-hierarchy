"""Auto-generated WBS models for 4.0–11.0 Programmatic Branches. Do not edit manually; run scripts/generate_wbs_models.py."""

from __future__ import annotations

from typing import Optional
from pydantic import Field

from ..msosa_node import MSoSANode, NodeKind

class SOFReviewMeeting(MSoSANode):
    """WBS 10.1.2.1.1.1.1: SOF Review Meeting (Level 7, TEST & EVAL)."""

    wbs_no: str = Field(default='10.1.2.1.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='SOF Review Meeting', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class AnalyticalFlutterPrediction(MSoSANode):
    """WBS 10.1.2.2.1.1.1: Analytical Flutter Prediction (Level 7, TEST & EVAL)."""

    wbs_no: str = Field(default='10.1.2.2.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Analytical Flutter Prediction', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class ActuatorLeakTest(MSoSANode):
    """WBS 10.4.5.1.1.1.1: Actuator Leak Test (Level 7, TEST & EVAL)."""

    wbs_no: str = Field(default='10.4.5.1.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Actuator Leak Test', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class SoftwareVersionVerification(MSoSANode):
    """WBS 10.4.5.2.1.1.1: Software Version Verification (Level 7, TEST & EVAL)."""

    wbs_no: str = Field(default='10.4.5.2.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Software Version Verification', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='process_work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class FatigueCriticalStructureList(MSoSANode):
    """WBS 11.1.2.1.1.1.1: Fatigue Critical Structure List (Level 7, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.1.2.1.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Fatigue Critical Structure List', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class TaskCardAuthoring(MSoSANode):
    """WBS 11.1.2.2.1.1.1: Task Card Authoring (Level 7, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.1.2.2.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Task Card Authoring', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class ESSCodeAssignment(MSoSANode):
    """WBS 11.2.1.1.1.1.1: ESS Code Assignment (Level 7, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.2.1.1.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='ESS Code Assignment', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class WeibullFailureAnalysis(MSoSANode):
    """WBS 11.2.1.1.2.1.1: Weibull Failure Analysis (Level 7, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.2.1.1.2.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Weibull Failure Analysis', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class DropTestAnalysis(MSoSANode):
    """WBS 11.8.3.1.1.1.1: Drop Test Analysis (Level 7, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.8.3.1.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Drop Test Analysis', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class FoamCompressionTest(MSoSANode):
    """WBS 11.8.3.1.2.1.1: Foam Compression Test (Level 7, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.8.3.1.2.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Foam Compression Test', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class LaserTrackerMeasurement(MSoSANode):
    """WBS 4.1.2.1.1.1.1: Laser Tracker Measurement (Level 7, PRODUCTION)."""

    wbs_no: str = Field(default='4.1.2.1.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Laser Tracker Measurement', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G15_ARMAMENT', description="SAWE RP A-8 weight group.")


class HiLokFastenerTorque(MSoSANode):
    """WBS 4.1.2.1.1.2.1: Hi-Lok Fastener Torque (Level 7, PRODUCTION)."""

    wbs_no: str = Field(default='4.1.2.1.1.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Hi-Lok Fastener Torque', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class WeldInspection(MSoSANode):
    """WBS 4.3.1.1.1.1.1: Weld Inspection (Level 7, PRODUCTION)."""

    wbs_no: str = Field(default='4.3.1.1.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Weld Inspection', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class PinCMMCheck(MSoSANode):
    """WBS 4.3.1.1.2.1.1: Pin CMM Check (Level 7, PRODUCTION)."""

    wbs_no: str = Field(default='4.3.1.1.2.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Pin CMM Check', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class ActuatorSealKit(MSoSANode):
    """WBS 5.1.1.1.1.1.1: Actuator Seal Kit (Level 7, TRAINING)."""

    wbs_no: str = Field(default='5.1.1.1.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Actuator Seal Kit', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class GPUCardInstallation(MSoSANode):
    """WBS 5.1.1.2.1.1.1: GPU Card Installation (Level 7, TRAINING)."""

    wbs_no: str = Field(default='5.1.1.2.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='GPU Card Installation', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class XMLSchemaTagging(MSoSANode):
    """WBS 5.5.2.1.1.1.1: XML Schema Tagging (Level 7, TRAINING)."""

    wbs_no: str = Field(default='5.5.2.1.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='XML Schema Tagging', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class Wbs3DModelRendering(MSoSANode):
    """WBS 5.5.2.1.1.2.1: 3D Model Rendering (Level 7, TRAINING)."""

    wbs_no: str = Field(default='5.5.2.1.1.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='3D Model Rendering', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class BoardTest(MSoSANode):
    """WBS 6.5.2.1.1.1.1: Board Test (Level 7, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.5.2.1.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Board Test', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class ScriptValidation(MSoSANode):
    """WBS 6.5.2.1.2.1.1: Script Validation (Level 7, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.5.2.1.2.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Script Validation', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class DMMCalibration(MSoSANode):
    """WBS 6.6.1.1.2.1.1: DMM Calibration (Level 7, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.6.1.1.2.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='DMM Calibration', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='process_work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class ScopeProbeCal(MSoSANode):
    """WBS 6.6.1.1.2.2.1: Scope Probe Cal (Level 7, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.6.1.1.2.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Scope Probe Cal', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class RSOConsole(MSoSANode):
    """WBS 7.3.2.1.1.1.1: RSO Console (Level 7, FACILITIES)."""

    wbs_no: str = Field(default='7.3.2.1.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='RSO Console', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class AntennaPointingSystem(MSoSANode):
    """WBS 7.3.2.2.1.1.1: Antenna Pointing System (Level 7, FACILITIES)."""

    wbs_no: str = Field(default='7.3.2.2.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Antenna Pointing System', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class VerificationStatusMatrixUpdate(MSoSANode):
    """WBS 8.4.4.1.2.1.1: Verification Status Matrix Update (Level 7, PROG MGMT)."""

    wbs_no: str = Field(default='8.4.4.1.2.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Verification Status Matrix Update', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='process_work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class ECPDisposition(MSoSANode):
    """WBS 8.4.4.1.2.2.1: ECP Disposition (Level 7, PROG MGMT)."""

    wbs_no: str = Field(default='8.4.4.1.2.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='ECP Disposition', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class WPAuthorizationDocs(MSoSANode):
    """WBS 8.7.2.1.1.1.1: WP Authorization Docs (Level 7, PROG MGMT)."""

    wbs_no: str = Field(default='8.7.2.1.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='WP Authorization Docs', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class PhasedBudgetEntry(MSoSANode):
    """WBS 8.7.2.2.1.1.1: Phased Budget Entry (Level 7, PROG MGMT)."""

    wbs_no: str = Field(default='8.7.2.2.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Phased Budget Entry', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class SubsystemReqLink(MSoSANode):
    """WBS 9.2.3.2.1.1.1: Subsystem Req Link (Level 7, SYS ENG)."""

    wbs_no: str = Field(default='9.2.3.2.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Subsystem Req Link', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class TestProcedureReference(MSoSANode):
    """WBS 9.2.3.2.1.2.1: Test Procedure Reference (Level 7, SYS ENG)."""

    wbs_no: str = Field(default='9.2.3.2.1.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Test Procedure Reference', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class FCCFmeaWorksheet(MSoSANode):
    """WBS 9.5.1.1.1.1.1: FCC FMEA Worksheet (Level 7, SYS ENG)."""

    wbs_no: str = Field(default='9.5.1.1.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='FCC FMEA Worksheet', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class FadecFmeaWorksheet(MSoSANode):
    """WBS 9.5.1.1.1.2.1: FADEC FMEA Worksheet (Level 7, SYS ENG)."""

    wbs_no: str = Field(default='9.5.1.1.1.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='FADEC FMEA Worksheet', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")


class PreFlightReadiness(MSoSANode):
    """WBS 10.1.2.1.1.1: Pre-Flight Readiness (Level 6, TEST & EVAL)."""

    wbs_no: str = Field(default='10.1.2.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Pre-Flight Readiness', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    sof_review_meeting: Optional[SOFReviewMeeting] = Field(default=None, alias='SOFReviewMeeting', description="WBS 10.1.2.1.1.1.1: SOF Review Meeting.")


class FlutterModelValidation(MSoSANode):
    """WBS 10.1.2.2.1.1: Flutter Model Validation (Level 6, TEST & EVAL)."""

    wbs_no: str = Field(default='10.1.2.2.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Flutter Model Validation', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    analytical_flutter_prediction: Optional[AnalyticalFlutterPrediction] = Field(default=None, alias='AnalyticalFlutterPrediction', description="WBS 10.1.2.2.1.1.1: Analytical Flutter Prediction.")


class ActuatorInstallation(MSoSANode):
    """WBS 10.4.5.1.1.1: Actuator Installation (Level 6, TEST & EVAL)."""

    wbs_no: str = Field(default='10.4.5.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Actuator Installation', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")
    actuator_leak_test: Optional[ActuatorLeakTest] = Field(default=None, alias='ActuatorLeakTest', description="WBS 10.4.5.1.1.1.1: Actuator Leak Test.")


class FltcSoftwareLoad(MSoSANode):
    """WBS 10.4.5.2.1.1: FLTC Software Load (Level 6, TEST & EVAL)."""

    wbs_no: str = Field(default='10.4.5.2.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='FLTC Software Load', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='process_work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    software_version_verification: Optional[SoftwareVersionVerification] = Field(default=None, alias='SoftwareVersionVerification', description="WBS 10.4.5.2.1.1.1: Software Version Verification.")


class SSIIdentification(MSoSANode):
    """WBS 11.1.2.1.1.1: SSI Identification (Level 6, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.1.2.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='SSI Identification', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    fatigue_critical_structure_list: Optional[FatigueCriticalStructureList] = Field(default=None, alias='FatigueCriticalStructureList', description="WBS 11.1.2.1.1.1.1: Fatigue Critical Structure List.")


class TaskIntervalDetermination(MSoSANode):
    """WBS 11.1.2.2.1.1: Task Interval Determination (Level 6, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.1.2.2.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Task Interval Determination', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    task_card_authoring: Optional[TaskCardAuthoring] = Field(default=None, alias='TaskCardAuthoring', description="WBS 11.1.2.2.1.1.1: Task Card Authoring.")


class MissionEssentialCodes(MSoSANode):
    """WBS 11.2.1.1.1.1: Mission Essential Codes (Level 6, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.2.1.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Mission Essential Codes', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    ess_code_assignment: Optional[ESSCodeAssignment] = Field(default=None, alias='ESSCodeAssignment', description="WBS 11.2.1.1.1.1.1: ESS Code Assignment.")


class StatisticalDemandModel(MSoSANode):
    """WBS 11.2.1.1.2.1: Statistical Demand Model (Level 6, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.2.1.1.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Statistical Demand Model', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    weibull_failure_analysis: Optional[WeibullFailureAnalysis] = Field(default=None, alias='WeibullFailureAnalysis', description="WBS 11.2.1.1.2.1.1: Weibull Failure Analysis.")


class ContainerStructureStructuralAnalysis(MSoSANode):
    """WBS 11.8.3.1.1.1: Structural Analysis (Level 6, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.8.3.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Structural Analysis', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    drop_test_analysis: Optional[DropTestAnalysis] = Field(default=None, alias='DropTestAnalysis', description="WBS 11.8.3.1.1.1.1: Drop Test Analysis.")


class FoamQualification(MSoSANode):
    """WBS 11.8.3.1.2.1: Foam Qualification (Level 6, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.8.3.1.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Foam Qualification', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    foam_compression_test: Optional[FoamCompressionTest] = Field(default=None, alias='FoamCompressionTest', description="WBS 11.8.3.1.2.1.1: Foam Compression Test.")


class AlignmentShimming(MSoSANode):
    """WBS 4.1.2.1.1.1: Alignment & Shimming (Level 6, PRODUCTION)."""

    wbs_no: str = Field(default='4.1.2.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Alignment & Shimming', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='process_work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    laser_tracker_measurement: Optional[LaserTrackerMeasurement] = Field(default=None, alias='LaserTrackerMeasurement', description="WBS 4.1.2.1.1.1.1: Laser Tracker Measurement.")


class FastenerInstallation(MSoSANode):
    """WBS 4.1.2.1.1.2: Fastener Installation (Level 6, PRODUCTION)."""

    wbs_no: str = Field(default='4.1.2.1.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Fastener Installation', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")
    hi_lok_fastener_torque: Optional[HiLokFastenerTorque] = Field(default=None, alias='HiLokFastenerTorque', description="WBS 4.1.2.1.1.2.1: Hi-Lok Fastener Torque.")


class SteelWeldment(MSoSANode):
    """WBS 4.3.1.1.1.1: Steel Weldment (Level 6, PRODUCTION)."""

    wbs_no: str = Field(default='4.3.1.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Steel Weldment', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    weld_inspection: Optional[WeldInspection] = Field(default=None, alias='WeldInspection', description="WBS 4.3.1.1.1.1.1: Weld Inspection.")


class PinQualification(MSoSANode):
    """WBS 4.3.1.1.2.1: Pin Qualification (Level 6, PRODUCTION)."""

    wbs_no: str = Field(default='4.3.1.1.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Pin Qualification', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    pin_cmm_check: Optional[PinCMMCheck] = Field(default=None, alias='PinCMMCheck', description="WBS 4.3.1.1.2.1.1: Pin CMM Check.")


class HydraulicActuatorAssy(MSoSANode):
    """WBS 5.1.1.1.1.1: Hydraulic Actuator Assy (Level 6, TRAINING)."""

    wbs_no: str = Field(default='5.1.1.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Hydraulic Actuator Assy', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G12_HYDRAULIC_PNEUMATIC', description="SAWE RP A-8 weight group.")
    actuator_seal_kit: Optional[ActuatorSealKit] = Field(default=None, alias='ActuatorSealKit', description="WBS 5.1.1.1.1.1.1: Actuator Seal Kit.")


class GPUCluster(MSoSANode):
    """WBS 5.1.1.2.1.1: GPU Cluster (Level 6, TRAINING)."""

    wbs_no: str = Field(default='5.1.1.2.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='GPU Cluster', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    gpu_card_installation: Optional[GPUCardInstallation] = Field(default=None, alias='GPUCardInstallation', description="WBS 5.1.1.2.1.1.1: GPU Card Installation.")


class DataAuthoring(MSoSANode):
    """WBS 5.5.2.1.1.1: Data Authoring (Level 6, TRAINING)."""

    wbs_no: str = Field(default='5.5.2.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Data Authoring', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    xml_schema_tagging: Optional[XMLSchemaTagging] = Field(default=None, alias='XMLSchemaTagging', description="WBS 5.5.2.1.1.1.1: XML Schema Tagging.")


class GraphicDevelopment(MSoSANode):
    """WBS 5.5.2.1.1.2: Graphic Development (Level 6, TRAINING)."""

    wbs_no: str = Field(default='5.5.2.1.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Graphic Development', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    wbs_3d_model_rendering: Optional[Wbs3DModelRendering] = Field(default=None, alias='Wbs3DModelRendering', description="WBS 5.5.2.1.1.2.1: 3D Model Rendering.")


class InterfaceBoards(MSoSANode):
    """WBS 6.5.2.1.1.1: Interface Boards (Level 6, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.5.2.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Interface Boards', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    board_test: Optional[BoardTest] = Field(default=None, alias='BoardTest', description="WBS 6.5.2.1.1.1.1: Board Test.")


class TestScripts(MSoSANode):
    """WBS 6.5.2.1.2.1: Test Scripts (Level 6, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.5.2.1.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Test Scripts', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    script_validation: Optional[ScriptValidation] = Field(default=None, alias='ScriptValidation', description="WBS 6.5.2.1.2.1.1: Script Validation.")


class DMM(MSoSANode):
    """WBS 6.6.1.1.2.1: DMM (Level 6, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.6.1.1.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='DMM', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    dmm_calibration: Optional[DMMCalibration] = Field(default=None, alias='DMMCalibration', description="WBS 6.6.1.1.2.1.1: DMM Calibration.")


class Oscilloscope(MSoSANode):
    """WBS 6.6.1.1.2.2: Oscilloscope (Level 6, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.6.1.1.2.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Oscilloscope', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    scope_probe_cal: Optional[ScopeProbeCal] = Field(default=None, alias='ScopeProbeCal', description="WBS 6.6.1.1.2.2.1: Scope Probe Cal.")


class RangeSafetySystems(MSoSANode):
    """WBS 7.3.2.1.1.1: Range Safety Systems (Level 6, FACILITIES)."""

    wbs_no: str = Field(default='7.3.2.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Range Safety Systems', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    rso_console: Optional[RSOConsole] = Field(default=None, alias='RSOConsole', description="WBS 7.3.2.1.1.1.1: RSO Console.")


class TrackingAntenna(MSoSANode):
    """WBS 7.3.2.2.1.1: Tracking Antenna (Level 6, FACILITIES)."""

    wbs_no: str = Field(default='7.3.2.2.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Tracking Antenna', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    antenna_pointing_system: Optional[AntennaPointingSystem] = Field(default=None, alias='AntennaPointingSystem', description="WBS 7.3.2.2.1.1.1: Antenna Pointing System.")


class RequirementsVerificationReview(MSoSANode):
    """WBS 8.4.4.1.2.1: Requirements Verification Review (Level 6, PROG MGMT)."""

    wbs_no: str = Field(default='8.4.4.1.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Requirements Verification Review', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='process_work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")
    verification_status_matrix_update: Optional[VerificationStatusMatrixUpdate] = Field(default=None, alias='VerificationStatusMatrixUpdate', description="WBS 8.4.4.1.2.1.1: Verification Status Matrix Update.")


class DiscrepancyResolution(MSoSANode):
    """WBS 8.4.4.1.2.2: Discrepancy Resolution (Level 6, PROG MGMT)."""

    wbs_no: str = Field(default='8.4.4.1.2.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Discrepancy Resolution', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    ecp_disposition: Optional[ECPDisposition] = Field(default=None, alias='ECPDisposition', description="WBS 8.4.4.1.2.2.1: ECP Disposition.")


class WorkPackageDefinition(MSoSANode):
    """WBS 8.7.2.1.1.1: Work Package Definition (Level 6, PROG MGMT)."""

    wbs_no: str = Field(default='8.7.2.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Work Package Definition', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    wp_authorization_docs: Optional[WPAuthorizationDocs] = Field(default=None, alias='WPAuthorizationDocs', description="WBS 8.7.2.1.1.1.1: WP Authorization Docs.")


class BudgetSpread(MSoSANode):
    """WBS 8.7.2.2.1.1: Budget Spread (Level 6, PROG MGMT)."""

    wbs_no: str = Field(default='8.7.2.2.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Budget Spread', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    phased_budget_entry: Optional[PhasedBudgetEntry] = Field(default=None, alias='PhasedBudgetEntry', description="WBS 8.7.2.2.1.1.1: Phased Budget Entry.")


class L2ReqAllocation(MSoSANode):
    """WBS 9.2.3.2.1.1: L2 Req Allocation (Level 6, SYS ENG)."""

    wbs_no: str = Field(default='9.2.3.2.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='L2 Req Allocation', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    subsystem_req_link: Optional[SubsystemReqLink] = Field(default=None, alias='SubsystemReqLink', description="WBS 9.2.3.2.1.1.1: Subsystem Req Link.")


class VerificationMethodAssignment(MSoSANode):
    """WBS 9.2.3.2.1.2: Verification Method Assignment (Level 6, SYS ENG)."""

    wbs_no: str = Field(default='9.2.3.2.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Verification Method Assignment', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='process_work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    test_procedure_reference: Optional[TestProcedureReference] = Field(default=None, alias='TestProcedureReference', description="WBS 9.2.3.2.1.2.1: Test Procedure Reference.")


class AvionicsFmea(MSoSANode):
    """WBS 9.5.1.1.1.1: Avionics FMEA (Level 6, SYS ENG)."""

    wbs_no: str = Field(default='9.5.1.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Avionics FMEA', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")
    fcc_fmea_worksheet: Optional[FCCFmeaWorksheet] = Field(default=None, alias='FCCFmeaWorksheet', description="WBS 9.5.1.1.1.1.1: FCC FMEA Worksheet.")


class PropulsionFmea(MSoSANode):
    """WBS 9.5.1.1.1.2: Propulsion FMEA (Level 6, SYS ENG)."""

    wbs_no: str = Field(default='9.5.1.1.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Propulsion FMEA', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")
    fadec_fmea_worksheet: Optional[FadecFmeaWorksheet] = Field(default=None, alias='FadecFmeaWorksheet', description="WBS 9.5.1.1.1.2.1: FADEC FMEA Worksheet.")


class FirstFlight(MSoSANode):
    """WBS 10.1.2.1.1: First Flight (Level 5, TEST & EVAL)."""

    wbs_no: str = Field(default='10.1.2.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='First Flight', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    pre_flight_readiness: Optional[PreFlightReadiness] = Field(default=None, alias='PreFlightReadiness', description="WBS 10.1.2.1.1.1: Pre-Flight Readiness.")


class FlutterTesting(MSoSANode):
    """WBS 10.1.2.2.1: Flutter Testing (Level 5, TEST & EVAL)."""

    wbs_no: str = Field(default='10.1.2.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Flutter Testing', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    flutter_model_validation: Optional[FlutterModelValidation] = Field(default=None, alias='FlutterModelValidation', description="WBS 10.1.2.2.1.1: Flutter Model Validation.")


class ActuatorIntegration(MSoSANode):
    """WBS 10.4.5.1.1: Actuator Integration (Level 5, TEST & EVAL)."""

    wbs_no: str = Field(default='10.4.5.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Actuator Integration', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    actuator_installation: Optional[ActuatorInstallation] = Field(default=None, alias='ActuatorInstallation', description="WBS 10.4.5.1.1.1: Actuator Installation.")


class FCSSoftwareIntegration(MSoSANode):
    """WBS 10.4.5.2.1: FCS Software Integration (Level 5, TEST & EVAL)."""

    wbs_no: str = Field(default='10.4.5.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='FCS Software Integration', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    fltc_software_load: Optional[FltcSoftwareLoad] = Field(default=None, alias='FltcSoftwareLoad', description="WBS 10.4.5.2.1.1: FLTC Software Load.")


class SignificantStructuralItems(MSoSANode):
    """WBS 11.1.2.1.1: Significant Structural Items (Level 5, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.1.2.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Significant Structural Items', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    ssi_identification: Optional[SSIIdentification] = Field(default=None, alias='SSIIdentification', description="WBS 11.1.2.1.1.1: SSI Identification.")


class SysPPTaskSelection(MSoSANode):
    """WBS 11.1.2.2.1: Sys & PP Task Selection (Level 5, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.1.2.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Sys & PP Task Selection', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    task_interval_determination: Optional[TaskIntervalDetermination] = Field(default=None, alias='TaskIntervalDetermination', description="WBS 11.1.2.2.1.1: Task Interval Determination.")


class EssentialityCoding(MSoSANode):
    """WBS 11.2.1.1.1: Essentiality Coding (Level 5, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.2.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Essentiality Coding', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    mission_essential_codes: Optional[MissionEssentialCodes] = Field(default=None, alias='MissionEssentialCodes', description="WBS 11.2.1.1.1.1: Mission Essential Codes.")


class DemandForecasting(MSoSANode):
    """WBS 11.2.1.1.2: Demand Forecasting (Level 5, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.2.1.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Demand Forecasting', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    statistical_demand_model: Optional[StatisticalDemandModel] = Field(default=None, alias='StatisticalDemandModel', description="WBS 11.2.1.1.2.1: Statistical Demand Model.")


class ContainerStructure(MSoSANode):
    """WBS 11.8.3.1.1: Container Structure (Level 5, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.8.3.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Container Structure', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    structural_analysis: Optional[ContainerStructureStructuralAnalysis] = Field(default=None, alias='StructuralAnalysis', description="WBS 11.8.3.1.1.1: Structural Analysis.")


class CushioningSystem(MSoSANode):
    """WBS 11.8.3.1.2: Cushioning System (Level 5, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.8.3.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Cushioning System', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    foam_qualification: Optional[FoamQualification] = Field(default=None, alias='FoamQualification', description="WBS 11.8.3.1.2.1: Foam Qualification.")


class FuselageJoin(MSoSANode):
    """WBS 4.1.2.1.1: Fuselage Join (Level 5, PRODUCTION)."""

    wbs_no: str = Field(default='4.1.2.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Fuselage Join', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G04_FUSELAGE', description="SAWE RP A-8 weight group.")
    alignment_shimming: Optional[AlignmentShimming] = Field(default=None, alias='AlignmentShimming', description="WBS 4.1.2.1.1.1: Alignment & Shimming.")
    fastener_installation: Optional[FastenerInstallation] = Field(default=None, alias='FastenerInstallation', description="WBS 4.1.2.1.1.2: Fastener Installation.")


class WingMate(MSoSANode):
    """WBS 4.1.2.1.2: Wing Mate (Level 5, PRODUCTION)."""

    wbs_no: str = Field(default='4.1.2.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Wing Mate', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G01_WING', description="SAWE RP A-8 weight group.")


class JigStructure(MSoSANode):
    """WBS 4.3.1.1.1: Jig Structure (Level 5, PRODUCTION)."""

    wbs_no: str = Field(default='4.3.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Jig Structure', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    steel_weldment: Optional[SteelWeldment] = Field(default=None, alias='SteelWeldment', description="WBS 4.3.1.1.1.1: Steel Weldment.")


class LocatingPins(MSoSANode):
    """WBS 4.3.1.1.2: Locating Pins (Level 5, PRODUCTION)."""

    wbs_no: str = Field(default='4.3.1.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Locating Pins', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")
    pin_qualification: Optional[PinQualification] = Field(default=None, alias='PinQualification', description="WBS 4.3.1.1.2.1: Pin Qualification.")


class Wbs6DOFActuators(MSoSANode):
    """WBS 5.1.1.1.1: 6-DOF Actuators (Level 5, TRAINING)."""

    wbs_no: str = Field(default='5.1.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='6-DOF Actuators', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    hydraulic_actuator_assy: Optional[HydraulicActuatorAssy] = Field(default=None, alias='HydraulicActuatorAssy', description="WBS 5.1.1.1.1.1: Hydraulic Actuator Assy.")


class ImageGenerator(MSoSANode):
    """WBS 5.1.1.2.1: Image Generator (Level 5, TRAINING)."""

    wbs_no: str = Field(default='5.1.1.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Image Generator', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G13_ELECTRICAL', description="SAWE RP A-8 weight group.")
    gpu_cluster: Optional[GPUCluster] = Field(default=None, alias='GPUCluster', description="WBS 5.1.1.2.1.1: GPU Cluster.")


class IetmContentDevelopment(MSoSANode):
    """WBS 5.5.2.1.1: IETM Content Development (Level 5, TRAINING)."""

    wbs_no: str = Field(default='5.5.2.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='IETM Content Development', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    data_authoring: Optional[DataAuthoring] = Field(default=None, alias='DataAuthoring', description="WBS 5.5.2.1.1.1: Data Authoring.")
    graphic_development: Optional[GraphicDevelopment] = Field(default=None, alias='GraphicDevelopment', description="WBS 5.5.2.1.1.2: Graphic Development.")


class IetmValidation(MSoSANode):
    """WBS 5.5.2.1.2: IETM Validation (Level 5, TRAINING)."""

    wbs_no: str = Field(default='5.5.2.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='IETM Validation', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class TestSetHardware(MSoSANode):
    """WBS 6.5.2.1.1: Test Set Hardware (Level 5, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.5.2.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Test Set Hardware', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    interface_boards: Optional[InterfaceBoards] = Field(default=None, alias='InterfaceBoards', description="WBS 6.5.2.1.1.1: Interface Boards.")


class TestSetSoftware(MSoSANode):
    """WBS 6.5.2.1.2: Test Set Software (Level 5, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.5.2.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Test Set Software', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    test_scripts: Optional[TestScripts] = Field(default=None, alias='TestScripts', description="WBS 6.5.2.1.2.1: Test Scripts.")


class TestRack(MSoSANode):
    """WBS 6.6.1.1.1: Test Rack (Level 5, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.6.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Test Rack', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class Instruments(MSoSANode):
    """WBS 6.6.1.1.2: Instruments (Level 5, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.6.1.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Instruments', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G11_INSTRUMENTS', description="SAWE RP A-8 weight group.")
    dmm: Optional[DMM] = Field(default=None, alias='DMM', description="WBS 6.6.1.1.2.1: DMM.")
    oscilloscope: Optional[Oscilloscope] = Field(default=None, alias='Oscilloscope', description="WBS 6.6.1.1.2.2: Oscilloscope.")


class CommandControlSystems(MSoSANode):
    """WBS 7.3.2.1.1: Command & Control Systems (Level 5, FACILITIES)."""

    wbs_no: str = Field(default='7.3.2.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Command & Control Systems', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    range_safety_systems: Optional[RangeSafetySystems] = Field(default=None, alias='RangeSafetySystems', description="WBS 7.3.2.1.1.1: Range Safety Systems.")


class AntennaSystems(MSoSANode):
    """WBS 7.3.2.2.1: Antenna Systems (Level 5, FACILITIES)."""

    wbs_no: str = Field(default='7.3.2.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Antenna Systems', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    tracking_antenna: Optional[TrackingAntenna] = Field(default=None, alias='TrackingAntenna', description="WBS 7.3.2.2.1.1: Tracking Antenna.")


class FCAPlanning(MSoSANode):
    """WBS 8.4.4.1.1: FCA Planning (Level 5, PROG MGMT)."""

    wbs_no: str = Field(default='8.4.4.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='FCA Planning', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class FCAExecution(MSoSANode):
    """WBS 8.4.4.1.2: FCA Execution (Level 5, PROG MGMT)."""

    wbs_no: str = Field(default='8.4.4.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='FCA Execution', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    requirements_verification_review: Optional[RequirementsVerificationReview] = Field(default=None, alias='RequirementsVerificationReview', description="WBS 8.4.4.1.2.1: Requirements Verification Review.")
    discrepancy_resolution: Optional[DiscrepancyResolution] = Field(default=None, alias='DiscrepancyResolution', description="WBS 8.4.4.1.2.2: Discrepancy Resolution.")


class ControlAccountPlanning(MSoSANode):
    """WBS 8.7.2.1.1: Control Account Planning (Level 5, PROG MGMT)."""

    wbs_no: str = Field(default='8.7.2.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Control Account Planning', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    work_package_definition: Optional[WorkPackageDefinition] = Field(default=None, alias='WorkPackageDefinition', description="WBS 8.7.2.1.1.1: Work Package Definition.")


class TimePhasedBudget(MSoSANode):
    """WBS 8.7.2.2.1: Time-Phased Budget (Level 5, PROG MGMT)."""

    wbs_no: str = Field(default='8.7.2.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Time-Phased Budget', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    budget_spread: Optional[BudgetSpread] = Field(default=None, alias='BudgetSpread', description="WBS 8.7.2.2.1.1: Budget Spread.")


class ToolConfig(MSoSANode):
    """WBS 9.2.3.1.1: Tool Config (Level 5, SYS ENG)."""

    wbs_no: str = Field(default='9.2.3.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Tool Config', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class L1ReqMapping(MSoSANode):
    """WBS 9.2.3.2.1: L1 Req Mapping (Level 5, SYS ENG)."""

    wbs_no: str = Field(default='9.2.3.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='L1 Req Mapping', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    l2_req_allocation: Optional[L2ReqAllocation] = Field(default=None, alias='L2ReqAllocation', description="WBS 9.2.3.2.1.1: L2 Req Allocation.")
    verification_method_assignment: Optional[VerificationMethodAssignment] = Field(default=None, alias='VerificationMethodAssignment', description="WBS 9.2.3.2.1.2: Verification Method Assignment.")


class SystemFmea(MSoSANode):
    """WBS 9.5.1.1.1: System FMEA (Level 5, SYS ENG)."""

    wbs_no: str = Field(default='9.5.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='System FMEA', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    avionics_fmea: Optional[AvionicsFmea] = Field(default=None, alias='AvionicsFmea', description="WBS 9.5.1.1.1.1: Avionics FMEA.")
    propulsion_fmea: Optional[PropulsionFmea] = Field(default=None, alias='PropulsionFmea', description="WBS 9.5.1.1.1.2: Propulsion FMEA.")


class SubsystemFmea(MSoSANode):
    """WBS 9.5.1.1.2: Subsystem FMEA (Level 5, SYS ENG)."""

    wbs_no: str = Field(default='9.5.1.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Subsystem FMEA', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class InitialFlightTest(MSoSANode):
    """WBS 10.1.2.1: Initial Flight Test (Level 4, TEST & EVAL)."""

    wbs_no: str = Field(default='10.1.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Initial Flight Test', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    first_flight: Optional[FirstFlight] = Field(default=None, alias='FirstFlight', description="WBS 10.1.2.1.1: First Flight.")


class EnvelopeExpansion(MSoSANode):
    """WBS 10.1.2.2: Envelope Expansion (Level 4, TEST & EVAL)."""

    wbs_no: str = Field(default='10.1.2.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Envelope Expansion', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    flutter_testing: Optional[FlutterTesting] = Field(default=None, alias='FlutterTesting', description="WBS 10.1.2.2.1: Flutter Testing.")


class HydraulicRig(MSoSANode):
    """WBS 10.4.5.1: Hydraulic Rig (Level 4, TEST & EVAL)."""

    wbs_no: str = Field(default='10.4.5.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Hydraulic Rig', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G12_HYDRAULIC_PNEUMATIC', description="SAWE RP A-8 weight group.")
    actuator_integration: Optional[ActuatorIntegration] = Field(default=None, alias='ActuatorIntegration', description="WBS 10.4.5.1.1: Actuator Integration.")


class FlightControlRig(MSoSANode):
    """WBS 10.4.5.2: Flight Control Rig (Level 4, TEST & EVAL)."""

    wbs_no: str = Field(default='10.4.5.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Flight Control Rig', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G09_FLIGHT_CONTROLS', description="SAWE RP A-8 weight group.")
    fcs_software_integration: Optional[FCSSoftwareIntegration] = Field(default=None, alias='FCSSoftwareIntegration', description="WBS 10.4.5.2.1: FCS Software Integration.")


class MSG3AnalysisStructuralAnalysis(MSoSANode):
    """WBS 11.1.2.1: Structural Analysis (Level 4, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.1.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Structural Analysis', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    significant_structural_items: Optional[SignificantStructuralItems] = Field(default=None, alias='SignificantStructuralItems', description="WBS 11.1.2.1.1: Significant Structural Items.")


class SystemsPowerplantAnalysis(MSoSANode):
    """WBS 11.1.2.2: Systems & Powerplant Analysis (Level 4, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.1.2.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Systems & Powerplant Analysis', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G13_ELECTRICAL', description="SAWE RP A-8 weight group.")
    sys_pp_task_selection: Optional[SysPPTaskSelection] = Field(default=None, alias='SysPPTaskSelection', description="WBS 11.1.2.2.1: Sys & PP Task Selection.")


class InitialSparesList(MSoSANode):
    """WBS 11.2.1.1: Initial Spares List (Level 4, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.2.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Initial Spares List', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    essentiality_coding: Optional[EssentialityCoding] = Field(default=None, alias='EssentialityCoding', description="WBS 11.2.1.1.1: Essentiality Coding.")
    demand_forecasting: Optional[DemandForecasting] = Field(default=None, alias='DemandForecasting', description="WBS 11.2.1.1.2: Demand Forecasting.")


class ReplenishmentSpares(MSoSANode):
    """WBS 11.2.1.2: Replenishment Spares (Level 4, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.2.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Replenishment Spares', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class ReusableContainer(MSoSANode):
    """WBS 11.8.3.1: Reusable Container (Level 4, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.8.3.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Reusable Container', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    container_structure: Optional[ContainerStructure] = Field(default=None, alias='ContainerStructure', description="WBS 11.8.3.1.1: Container Structure.")
    cushioning_system: Optional[CushioningSystem] = Field(default=None, alias='CushioningSystem', description="WBS 11.8.3.1.2: Cushioning System.")


class ExpendableContainer(MSoSANode):
    """WBS 11.8.3.2: Expendable Container (Level 4, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.8.3.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Expendable Container', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class MajorAirframeAssembly(MSoSANode):
    """WBS 4.1.2.1: Major Airframe Assembly (Level 4, PRODUCTION)."""

    wbs_no: str = Field(default='4.1.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Major Airframe Assembly', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G04_FUSELAGE', description="SAWE RP A-8 weight group.")
    fuselage_join: Optional[FuselageJoin] = Field(default=None, alias='FuselageJoin', description="WBS 4.1.2.1.1: Fuselage Join.")
    wing_mate: Optional[WingMate] = Field(default=None, alias='WingMate', description="WBS 4.1.2.1.2: Wing Mate.")


class SystemsInstallation(MSoSANode):
    """WBS 4.1.2.2: Systems Installation (Level 4, PRODUCTION)."""

    wbs_no: str = Field(default='4.1.2.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Systems Installation', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class FuselageAssemblyJig(MSoSANode):
    """WBS 4.3.1.1: Fuselage Assembly Jig (Level 4, PRODUCTION)."""

    wbs_no: str = Field(default='4.3.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Fuselage Assembly Jig', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G04_FUSELAGE', description="SAWE RP A-8 weight group.")
    jig_structure: Optional[JigStructure] = Field(default=None, alias='JigStructure', description="WBS 4.3.1.1.1: Jig Structure.")
    locating_pins: Optional[LocatingPins] = Field(default=None, alias='LocatingPins', description="WBS 4.3.1.1.2: Locating Pins.")


class WingAssemblyJig(MSoSANode):
    """WBS 4.3.1.2: Wing Assembly Jig (Level 4, PRODUCTION)."""

    wbs_no: str = Field(default='4.3.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Wing Assembly Jig', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G01_WING', description="SAWE RP A-8 weight group.")


class MotionPlatform(MSoSANode):
    """WBS 5.1.1.1: Motion Platform (Level 4, TRAINING)."""

    wbs_no: str = Field(default='5.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Motion Platform', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    wbs_6_dof_actuators: Optional[Wbs6DOFActuators] = Field(default=None, alias='Wbs6DOFActuators', description="WBS 5.1.1.1.1: 6-DOF Actuators.")


class VisualSystem(MSoSANode):
    """WBS 5.1.1.2: Visual System (Level 4, TRAINING)."""

    wbs_no: str = Field(default='5.1.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Visual System', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    image_generator: Optional[ImageGenerator] = Field(default=None, alias='ImageGenerator', description="WBS 5.1.1.2.1: Image Generator.")


class CockpitModule(MSoSANode):
    """WBS 5.1.1.3: Cockpit Module (Level 4, TRAINING)."""

    wbs_no: str = Field(default='5.1.1.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Cockpit Module', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G11_INSTRUMENTS', description="SAWE RP A-8 weight group.")


class AirframeIetm(MSoSANode):
    """WBS 5.5.2.1: Airframe IETM (Level 4, TRAINING)."""

    wbs_no: str = Field(default='5.5.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Airframe IETM', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G04_FUSELAGE', description="SAWE RP A-8 weight group.")
    ietm_content_development: Optional[IetmContentDevelopment] = Field(default=None, alias='IetmContentDevelopment', description="WBS 5.5.2.1.1: IETM Content Development.")
    ietm_validation: Optional[IetmValidation] = Field(default=None, alias='IetmValidation', description="WBS 5.5.2.1.2: IETM Validation.")


class AvionicsIetm(MSoSANode):
    """WBS 5.5.2.2: Avionics IETM (Level 4, TRAINING)."""

    wbs_no: str = Field(default='5.5.2.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Avionics IETM', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class AvionicsSystemTestSet(MSoSANode):
    """WBS 6.5.2.1: Avionics System Test Set (Level 4, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.5.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Avionics System Test Set', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")
    test_set_hardware: Optional[TestSetHardware] = Field(default=None, alias='TestSetHardware', description="WBS 6.5.2.1.1: Test Set Hardware.")
    test_set_software: Optional[TestSetSoftware] = Field(default=None, alias='TestSetSoftware', description="WBS 6.5.2.1.2: Test Set Software.")


class EWSystemTestSet(MSoSANode):
    """WBS 6.5.2.2: EW System Test Set (Level 4, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.5.2.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='EW System Test Set', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class ATEStation(MSoSANode):
    """WBS 6.6.1.1: ATE Station (Level 4, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.6.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='ATE Station', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    test_rack: Optional[TestRack] = Field(default=None, alias='TestRack', description="WBS 6.6.1.1.1: Test Rack.")
    instruments: Optional[Instruments] = Field(default=None, alias='Instruments', description="WBS 6.6.1.1.2: Instruments.")


class ATEController(MSoSANode):
    """WBS 6.6.1.2: ATE Controller (Level 4, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.6.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='ATE Controller', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class RangeControlFacility(MSoSANode):
    """WBS 7.3.2.1: Range Control Facility (Level 4, FACILITIES)."""

    wbs_no: str = Field(default='7.3.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Range Control Facility', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    command_control_systems: Optional[CommandControlSystems] = Field(default=None, alias='CommandControlSystems', description="WBS 7.3.2.1.1: Command & Control Systems.")


class TelemetryGroundStation(MSoSANode):
    """WBS 7.3.2.2: Telemetry Ground Station (Level 4, FACILITIES)."""

    wbs_no: str = Field(default='7.3.2.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Telemetry Ground Station', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    antenna_systems: Optional[AntennaSystems] = Field(default=None, alias='AntennaSystems', description="WBS 7.3.2.2.1: Antenna Systems.")


class FunctionalConfigAudit(MSoSANode):
    """WBS 8.4.4.1: Functional Config Audit (Level 4, PROG MGMT)."""

    wbs_no: str = Field(default='8.4.4.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Functional Config Audit', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    fca_planning: Optional[FCAPlanning] = Field(default=None, alias='FCAPlanning', description="WBS 8.4.4.1.1: FCA Planning.")
    fca_execution: Optional[FCAExecution] = Field(default=None, alias='FCAExecution', description="WBS 8.4.4.1.2: FCA Execution.")


class PhysicalConfigAudit(MSoSANode):
    """WBS 8.4.4.2: Physical Config Audit (Level 4, PROG MGMT)."""

    wbs_no: str = Field(default='8.4.4.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Physical Config Audit', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class CAPDevelopment(MSoSANode):
    """WBS 8.7.2.1: CAP Development (Level 4, PROG MGMT)."""

    wbs_no: str = Field(default='8.7.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='CAP Development', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    control_account_planning: Optional[ControlAccountPlanning] = Field(default=None, alias='ControlAccountPlanning', description="WBS 8.7.2.1.1: Control Account Planning.")


class BcwsEstablishment(MSoSANode):
    """WBS 8.7.2.2: BCWS Establishment (Level 4, PROG MGMT)."""

    wbs_no: str = Field(default='8.7.2.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='BCWS Establishment', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    time_phased_budget: Optional[TimePhasedBudget] = Field(default=None, alias='TimePhasedBudget', description="WBS 8.7.2.2.1: Time-Phased Budget.")


class RTMToolSetup(MSoSANode):
    """WBS 9.2.3.1: RTM Tool Setup (Level 4, SYS ENG)."""

    wbs_no: str = Field(default='9.2.3.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='RTM Tool Setup', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    tool_config: Optional[ToolConfig] = Field(default=None, alias='ToolConfig', description="WBS 9.2.3.1.1: Tool Config.")


class RTMPopulation(MSoSANode):
    """WBS 9.2.3.2: RTM Population (Level 4, SYS ENG)."""

    wbs_no: str = Field(default='9.2.3.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='RTM Population', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    l1_req_mapping: Optional[L1ReqMapping] = Field(default=None, alias='L1ReqMapping', description="WBS 9.2.3.2.1: L1 Req Mapping.")


class Fmea(MSoSANode):
    """WBS 9.5.1.1: FMEA (Level 4, SYS ENG)."""

    wbs_no: str = Field(default='9.5.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='FMEA', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    system_fmea: Optional[SystemFmea] = Field(default=None, alias='SystemFmea', description="WBS 9.5.1.1.1: System FMEA.")
    subsystem_fmea: Optional[SubsystemFmea] = Field(default=None, alias='SubsystemFmea', description="WBS 9.5.1.1.2: Subsystem FMEA.")


class Fmeca(MSoSANode):
    """WBS 9.5.1.2: FMECA (Level 4, SYS ENG)."""

    wbs_no: str = Field(default='9.5.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='FMECA', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class RbdFta(MSoSANode):
    """WBS 9.5.1.3: RBD/FTA (Level 4, SYS ENG)."""

    wbs_no: str = Field(default='9.5.1.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='RBD/FTA', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class GroundTesting(MSoSANode):
    """WBS 10.1.1: Ground Testing (Level 3, TEST & EVAL)."""

    wbs_no: str = Field(default='10.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Ground Testing', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class FlightTesting(MSoSANode):
    """WBS 10.1.2: Flight Testing (Level 3, TEST & EVAL)."""

    wbs_no: str = Field(default='10.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Flight Testing', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    initial_flight_test: Optional[InitialFlightTest] = Field(default=None, alias='InitialFlightTest', description="WBS 10.1.2.1: Initial Flight Test.")
    envelope_expansion: Optional[EnvelopeExpansion] = Field(default=None, alias='EnvelopeExpansion', description="WBS 10.1.2.2: Envelope Expansion.")


class EnvironmentalTesting(MSoSANode):
    """WBS 10.1.3: Environmental Testing (Level 3, TEST & EVAL)."""

    wbs_no: str = Field(default='10.1.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Environmental Testing', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G17_ENVIRONMENTAL_CONTROL', description="SAWE RP A-8 weight group.")


class StructuralTesting(MSoSANode):
    """WBS 10.1.4: Structural Testing (Level 3, TEST & EVAL)."""

    wbs_no: str = Field(default='10.1.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Structural Testing', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class PropulsionTesting(MSoSANode):
    """WBS 10.1.5: Propulsion Testing (Level 3, TEST & EVAL)."""

    wbs_no: str = Field(default='10.1.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Propulsion Testing', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")


class AvionicsIntegrationTesting(MSoSANode):
    """WBS 10.1.6: Avionics Integration Testing (Level 3, TEST & EVAL)."""

    wbs_no: str = Field(default='10.1.6', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Avionics Integration Testing', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class SoftwareTesting(MSoSANode):
    """WBS 10.1.7: Software Testing (Level 3, TEST & EVAL)."""

    wbs_no: str = Field(default='10.1.7', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Software Testing', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class CybersecurityTesting(MSoSANode):
    """WBS 10.1.8: Cybersecurity Testing (Level 3, TEST & EVAL)."""

    wbs_no: str = Field(default='10.1.8', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Cybersecurity Testing', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class FTVs(MSoSANode):
    """WBS 10.4.1: FTVs (Level 3, TEST & EVAL)."""

    wbs_no: str = Field(default='10.4.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='FTVs', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class GroundTestArticles(MSoSANode):
    """WBS 10.4.2: Ground Test Articles (Level 3, TEST & EVAL)."""

    wbs_no: str = Field(default='10.4.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Ground Test Articles', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class StaticTestArticle(MSoSANode):
    """WBS 10.4.3: Static Test Article (Level 3, TEST & EVAL)."""

    wbs_no: str = Field(default='10.4.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Static Test Article', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class FatigueTestArticle(MSoSANode):
    """WBS 10.4.4: Fatigue Test Article (Level 3, TEST & EVAL)."""

    wbs_no: str = Field(default='10.4.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Fatigue Test Article', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class IronBird(MSoSANode):
    """WBS 10.4.5: Iron Bird (Level 3, TEST & EVAL)."""

    wbs_no: str = Field(default='10.4.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Iron Bird', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    hydraulic_rig: Optional[HydraulicRig] = Field(default=None, alias='HydraulicRig', description="WBS 10.4.5.1: Hydraulic Rig.")
    flight_control_rig: Optional[FlightControlRig] = Field(default=None, alias='FlightControlRig', description="WBS 10.4.5.2: Flight Control Rig.")


class AIL(MSoSANode):
    """WBS 10.4.6: AIL (Level 3, TEST & EVAL)."""

    wbs_no: str = Field(default='10.4.6', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='AIL', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class AirborneInstrumentation(MSoSANode):
    """WBS 10.6.1: Airborne Instrumentation (Level 3, TEST & EVAL)."""

    wbs_no: str = Field(default='10.6.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Airborne Instrumentation', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G11_INSTRUMENTS', description="SAWE RP A-8 weight group.")


class GroundInstrumentation(MSoSANode):
    """WBS 10.6.2: Ground Instrumentation (Level 3, TEST & EVAL)."""

    wbs_no: str = Field(default='10.6.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Ground Instrumentation', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G11_INSTRUMENTS', description="SAWE RP A-8 weight group.")


class TelemetrySystems(MSoSANode):
    """WBS 10.6.3: Telemetry Systems (Level 3, TEST & EVAL)."""

    wbs_no: str = Field(default='10.6.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Telemetry Systems', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class InstrumentationCal(MSoSANode):
    """WBS 10.6.4: Instrumentation Cal (Level 3, TEST & EVAL)."""

    wbs_no: str = Field(default='10.6.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Instrumentation Cal', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G11_INSTRUMENTS', description="SAWE RP A-8 weight group.")


class DataAcquisition(MSoSANode):
    """WBS 10.7.1: Data Acquisition (Level 3, TEST & EVAL)."""

    wbs_no: str = Field(default='10.7.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Data Acquisition', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class DataReduction(MSoSANode):
    """WBS 10.7.2: Data Reduction (Level 3, TEST & EVAL)."""

    wbs_no: str = Field(default='10.7.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Data Reduction', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class TestReports(MSoSANode):
    """WBS 10.7.3: Test Reports (Level 3, TEST & EVAL)."""

    wbs_no: str = Field(default='10.7.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Test Reports', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class QualTestRecords(MSoSANode):
    """WBS 10.7.4: Qual Test Records (Level 3, TEST & EVAL)."""

    wbs_no: str = Field(default='10.7.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Qual Test Records', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class MaintenancePlan(MSoSANode):
    """WBS 11.1.1: Maintenance Plan (Level 3, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Maintenance Plan', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class MSG3Analysis(MSoSANode):
    """WBS 11.1.2: MSG-3 Analysis (Level 3, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='MSG-3 Analysis', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    structural_analysis: Optional[MSG3AnalysisStructuralAnalysis] = Field(default=None, alias='StructuralAnalysis', description="WBS 11.1.2.1: Structural Analysis.")
    systems_powerplant_analysis: Optional[SystemsPowerplantAnalysis] = Field(default=None, alias='SystemsPowerplantAnalysis', description="WBS 11.1.2.2: Systems & Powerplant Analysis.")


class ScheduledMaintTasks(MSoSANode):
    """WBS 11.1.3: Scheduled Maint Tasks (Level 3, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.1.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Scheduled Maint Tasks', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class UnscheduledMaint(MSoSANode):
    """WBS 11.1.4: Unscheduled Maint (Level 3, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.1.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Unscheduled Maint', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class MAC(MSoSANode):
    """WBS 11.1.5: MAC (Level 3, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.1.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='MAC', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class CLSContractMgmt(MSoSANode):
    """WBS 11.10.1: CLS Contract Mgmt (Level 3, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.10.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='CLS Contract Mgmt', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class CLSPerformanceMgmt(MSoSANode):
    """WBS 11.10.2: CLS Performance Mgmt (Level 3, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.10.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='CLS Performance Mgmt', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class CLSDataAnalytics(MSoSANode):
    """WBS 11.10.3: CLS Data Analytics (Level 3, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.10.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='CLS Data Analytics', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class PBLMetrics(MSoSANode):
    """WBS 11.10.4: PBL Metrics (Level 3, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.10.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='PBL Metrics', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class SparesProvisioning(MSoSANode):
    """WBS 11.2.1: Spares Provisioning (Level 3, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Spares Provisioning', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    initial_spares_list: Optional[InitialSparesList] = Field(default=None, alias='InitialSparesList', description="WBS 11.2.1.1: Initial Spares List.")
    replenishment_spares: Optional[ReplenishmentSpares] = Field(default=None, alias='ReplenishmentSpares', description="WBS 11.2.1.2: Replenishment Spares.")


class InventoryManagement(MSoSANode):
    """WBS 11.2.2: Inventory Management (Level 3, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.2.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Inventory Management', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class Consumables(MSoSANode):
    """WBS 11.2.3: Consumables (Level 3, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.2.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Consumables', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class RepairCycleMgmt(MSoSANode):
    """WBS 11.2.4: Repair Cycle Mgmt (Level 3, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.2.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Repair Cycle Mgmt', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class ObsolescenceMgmt(MSoSANode):
    """WBS 11.2.5: Obsolescence Mgmt (Level 3, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.2.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Obsolescence Mgmt', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class TechOrders(MSoSANode):
    """WBS 11.4.1: Tech Orders (Level 3, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.4.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Tech Orders', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class Ietm(MSoSANode):
    """WBS 11.4.2: IETM (Level 3, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.4.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='IETM', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class EngineeringDrawings(MSoSANode):
    """WBS 11.4.3: Engineering Drawings (Level 3, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.4.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Engineering Drawings', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G01_WING', description="SAWE RP A-8 weight group.")


class IPB(MSoSANode):
    """WBS 11.4.4: IPB (Level 3, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.4.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='IPB', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class WiringDiagrams(MSoSANode):
    """WBS 11.4.5: Wiring Diagrams (Level 3, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.4.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Wiring Diagrams', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class PackagingSpecs(MSoSANode):
    """WBS 11.8.1: Packaging Specs (Level 3, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.8.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Packaging Specs', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G17_ENVIRONMENTAL_CONTROL', description="SAWE RP A-8 weight group.")


class HazmatHandling(MSoSANode):
    """WBS 11.8.2: Hazmat Handling (Level 3, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.8.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Hazmat Handling', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class ContainerDesign(MSoSANode):
    """WBS 11.8.3: Container Design (Level 3, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.8.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Container Design', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    reusable_container: Optional[ReusableContainer] = Field(default=None, alias='ReusableContainer', description="WBS 11.8.3.1: Reusable Container.")
    expendable_container: Optional[ExpendableContainer] = Field(default=None, alias='ExpendableContainer', description="WBS 11.8.3.2: Expendable Container.")


class StorageConditions(MSoSANode):
    """WBS 11.8.4: Storage Conditions (Level 3, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.8.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Storage Conditions', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class TransportPlanning(MSoSANode):
    """WBS 11.8.5: Transport Planning (Level 3, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.8.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Transport Planning', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class Fabrication(MSoSANode):
    """WBS 4.1.1: Fabrication (Level 3, PRODUCTION)."""

    wbs_no: str = Field(default='4.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Fabrication', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class Assembly(MSoSANode):
    """WBS 4.1.2: Assembly (Level 3, PRODUCTION)."""

    wbs_no: str = Field(default='4.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Assembly', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    major_airframe_assembly: Optional[MajorAirframeAssembly] = Field(default=None, alias='MajorAirframeAssembly', description="WBS 4.1.2.1: Major Airframe Assembly.")
    systems_installation: Optional[SystemsInstallation] = Field(default=None, alias='SystemsInstallation', description="WBS 4.1.2.2: Systems Installation.")


class Integration(MSoSANode):
    """WBS 4.1.3: Integration (Level 3, PRODUCTION)."""

    wbs_no: str = Field(default='4.1.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Integration', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class PaintFinish(MSoSANode):
    """WBS 4.1.4: Paint & Finish (Level 3, PRODUCTION)."""

    wbs_no: str = Field(default='4.1.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Paint & Finish', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class ProductionAcceptanceTest(MSoSANode):
    """WBS 4.1.5: Production Acceptance Test (Level 3, PRODUCTION)."""

    wbs_no: str = Field(default='4.1.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Production Acceptance Test', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class InspectionPlans(MSoSANode):
    """WBS 4.2.1: Inspection Plans (Level 3, PRODUCTION)."""

    wbs_no: str = Field(default='4.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Inspection Plans', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class FirstArticleInspection(MSoSANode):
    """WBS 4.2.2: First Article Inspection (Level 3, PRODUCTION)."""

    wbs_no: str = Field(default='4.2.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='First Article Inspection', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class NCRManagement(MSoSANode):
    """WBS 4.2.3: NCR Management (Level 3, PRODUCTION)."""

    wbs_no: str = Field(default='4.2.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='NCR Management', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class SPC(MSoSANode):
    """WBS 4.2.4: SPC (Level 3, PRODUCTION)."""

    wbs_no: str = Field(default='4.2.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='SPC', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class ConfigVerification(MSoSANode):
    """WBS 4.2.5: Config Verification (Level 3, PRODUCTION)."""

    wbs_no: str = Field(default='4.2.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Config Verification', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class AssemblyJigs(MSoSANode):
    """WBS 4.3.1: Assembly Jigs (Level 3, PRODUCTION)."""

    wbs_no: str = Field(default='4.3.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Assembly Jigs', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    fuselage_assembly_jig: Optional[FuselageAssemblyJig] = Field(default=None, alias='FuselageAssemblyJig', description="WBS 4.3.1.1: Fuselage Assembly Jig.")
    wing_assembly_jig: Optional[WingAssemblyJig] = Field(default=None, alias='WingAssemblyJig', description="WBS 4.3.1.2: Wing Assembly Jig.")


class SpecialTooling(MSoSANode):
    """WBS 4.3.2: Special Tooling (Level 3, PRODUCTION)."""

    wbs_no: str = Field(default='4.3.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Special Tooling', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class NCTooling(MSoSANode):
    """WBS 4.3.3: NC Tooling (Level 3, PRODUCTION)."""

    wbs_no: str = Field(default='4.3.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='NC Tooling', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class ToolingQualification(MSoSANode):
    """WBS 4.3.4: Tooling Qualification (Level 3, PRODUCTION)."""

    wbs_no: str = Field(default='4.3.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Tooling Qualification', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class ToolingMaintenance(MSoSANode):
    """WBS 4.3.5: Tooling Maintenance (Level 3, PRODUCTION)."""

    wbs_no: str = Field(default='4.3.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Tooling Maintenance', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class FullFlightSimulator(MSoSANode):
    """WBS 5.1.1: Full Flight Simulator (Level 3, TRAINING)."""

    wbs_no: str = Field(default='5.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Full Flight Simulator', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")
    motion_platform: Optional[MotionPlatform] = Field(default=None, alias='MotionPlatform', description="WBS 5.1.1.1: Motion Platform.")
    visual_system: Optional[VisualSystem] = Field(default=None, alias='VisualSystem', description="WBS 5.1.1.2: Visual System.")
    cockpit_module: Optional[CockpitModule] = Field(default=None, alias='CockpitModule', description="WBS 5.1.1.3: Cockpit Module.")


class PartTaskTrainers(MSoSANode):
    """WBS 5.1.2: Part-Task Trainers (Level 3, TRAINING)."""

    wbs_no: str = Field(default='5.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Part-Task Trainers', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class MaintenanceTrainers(MSoSANode):
    """WBS 5.1.3: Maintenance Trainers (Level 3, TRAINING)."""

    wbs_no: str = Field(default='5.1.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Maintenance Trainers', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class AvionicsTrainers(MSoSANode):
    """WBS 5.1.4: Avionics Trainers (Level 3, TRAINING)."""

    wbs_no: str = Field(default='5.1.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Avionics Trainers', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class WeaponsTrainers(MSoSANode):
    """WBS 5.1.5: Weapons Trainers (Level 3, TRAINING)."""

    wbs_no: str = Field(default='5.1.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Weapons Trainers', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G15_ARMAMENT', description="SAWE RP A-8 weight group.")


class CRMTrainers(MSoSANode):
    """WBS 5.1.6: CRM Trainers (Level 3, TRAINING)."""

    wbs_no: str = Field(default='5.1.6', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='CRM Trainers', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class CBT(MSoSANode):
    """WBS 5.5.1: CBT (Level 3, TRAINING)."""

    wbs_no: str = Field(default='5.5.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='CBT', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class CoursewareIetm(MSoSANode):
    """WBS 5.5.2: IETM (Level 3, TRAINING)."""

    wbs_no: str = Field(default='5.5.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='IETM', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    airframe_ietm: Optional[AirframeIetm] = Field(default=None, alias='AirframeIetm', description="WBS 5.5.2.1: Airframe IETM.")
    avionics_ietm: Optional[AvionicsIetm] = Field(default=None, alias='AvionicsIetm', description="WBS 5.5.2.2: Avionics IETM.")


class SimulationScenarios(MSoSANode):
    """WBS 5.5.3: Simulation Scenarios (Level 3, TRAINING)."""

    wbs_no: str = Field(default='5.5.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Simulation Scenarios', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class AssessmentModules(MSoSANode):
    """WBS 5.5.4: Assessment Modules (Level 3, TRAINING)."""

    wbs_no: str = Field(default='5.5.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Assessment Modules', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class GroundPowerUnits(MSoSANode):
    """WBS 6.1.1: Ground Power Units (Level 3, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Ground Power Units', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G13_ELECTRICAL', description="SAWE RP A-8 weight group.")


class TowBars(MSoSANode):
    """WBS 6.1.2: Tow Bars (Level 3, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Tow Bars', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class MaintenanceStands(MSoSANode):
    """WBS 6.1.3: Maintenance Stands (Level 3, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.1.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Maintenance Stands', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class ServicingEquipment(MSoSANode):
    """WBS 6.1.4: Servicing Equipment (Level 3, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.1.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Servicing Equipment', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class WheelTireEquipment(MSoSANode):
    """WBS 6.1.5: Wheel & Tire Equipment (Level 3, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.1.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Wheel & Tire Equipment', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class AircraftUniqueAccessEquip(MSoSANode):
    """WBS 6.5.1: Aircraft-Unique Access Equip (Level 3, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.5.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Aircraft-Unique Access Equip', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class MissionSystemTestSets(MSoSANode):
    """WBS 6.5.2: Mission System Test Sets (Level 3, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.5.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Mission System Test Sets', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    avionics_system_test_set: Optional[AvionicsSystemTestSet] = Field(default=None, alias='AvionicsSystemTestSet', description="WBS 6.5.2.1: Avionics System Test Set.")
    ew_system_test_set: Optional[EWSystemTestSet] = Field(default=None, alias='EWSystemTestSet', description="WBS 6.5.2.2: EW System Test Set.")


class PeculiarInterfaceAdapters(MSoSANode):
    """WBS 6.5.3: Peculiar Interface Adapters (Level 3, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.5.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Peculiar Interface Adapters', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class EjectionSeatHandlingEquip(MSoSANode):
    """WBS 6.5.4: Ejection Seat Handling Equip (Level 3, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.5.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Ejection Seat Handling Equip', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G16_FURNISHINGS_EQUIPMENT', description="SAWE RP A-8 weight group.")


class AutomaticTestEquipment(MSoSANode):
    """WBS 6.6.1: Automatic Test Equipment (Level 3, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.6.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Automatic Test Equipment', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    ate_station: Optional[ATEStation] = Field(default=None, alias='ATEStation', description="WBS 6.6.1.1: ATE Station.")
    ate_controller: Optional[ATEController] = Field(default=None, alias='ATEController', description="WBS 6.6.1.2: ATE Controller.")


class PortableMaintenanceAids(MSoSANode):
    """WBS 6.6.2: Portable Maintenance Aids (Level 3, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.6.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Portable Maintenance Aids', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class DiagnosticSoftware(MSoSANode):
    """WBS 6.6.3: Diagnostic Software (Level 3, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.6.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Diagnostic Software', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class FlightTestRamp(MSoSANode):
    """WBS 7.3.1: Flight Test Ramp (Level 3, FACILITIES)."""

    wbs_no: str = Field(default='7.3.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Flight Test Ramp', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class InstrumentedRange(MSoSANode):
    """WBS 7.3.2: Instrumented Range (Level 3, FACILITIES)."""

    wbs_no: str = Field(default='7.3.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Instrumented Range', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G11_INSTRUMENTS', description="SAWE RP A-8 weight group.")
    range_control_facility: Optional[RangeControlFacility] = Field(default=None, alias='RangeControlFacility', description="WBS 7.3.2.1: Range Control Facility.")
    telemetry_ground_station: Optional[TelemetryGroundStation] = Field(default=None, alias='TelemetryGroundStation', description="WBS 7.3.2.2: Telemetry Ground Station.")


class GroundTestComplex(MSoSANode):
    """WBS 7.3.3: Ground Test Complex (Level 3, FACILITIES)."""

    wbs_no: str = Field(default='7.3.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Ground Test Complex', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class AnechoicChamber(MSoSANode):
    """WBS 7.3.4: Anechoic Chamber (Level 3, FACILITIES)."""

    wbs_no: str = Field(default='7.3.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Anechoic Chamber', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class RCSRange(MSoSANode):
    """WBS 7.3.5: RCS Range (Level 3, FACILITIES)."""

    wbs_no: str = Field(default='7.3.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='RCS Range', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class CompositeFabrication(MSoSANode):
    """WBS 7.4.1: Composite Fabrication (Level 3, FACILITIES)."""

    wbs_no: str = Field(default='7.4.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Composite Fabrication', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class MachineShop(MSoSANode):
    """WBS 7.4.2: Machine Shop (Level 3, FACILITIES)."""

    wbs_no: str = Field(default='7.4.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Machine Shop', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class PaintFinishFacility(MSoSANode):
    """WBS 7.4.3: Paint & Finish Facility (Level 3, FACILITIES)."""

    wbs_no: str = Field(default='7.4.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Paint & Finish Facility', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class CleanRoom(MSoSANode):
    """WBS 7.4.4: Clean Room (Level 3, FACILITIES)."""

    wbs_no: str = Field(default='7.4.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Clean Room', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class AutomatedAssemblyLine(MSoSANode):
    """WBS 7.4.5: Automated Assembly Line (Level 3, FACILITIES)."""

    wbs_no: str = Field(default='7.4.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Automated Assembly Line', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class ElectricalPowerInfra(MSoSANode):
    """WBS 7.6.1: Electrical Power Infra (Level 3, FACILITIES)."""

    wbs_no: str = Field(default='7.6.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Electrical Power Infra', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G13_ELECTRICAL', description="SAWE RP A-8 weight group.")


class CompressedAirGas(MSoSANode):
    """WBS 7.6.2: Compressed Air & Gas (Level 3, FACILITIES)."""

    wbs_no: str = Field(default='7.6.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Compressed Air & Gas', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class EnvironmentalHazmatSystems(MSoSANode):
    """WBS 7.6.3: Environmental & Hazmat Systems (Level 3, FACILITIES)."""

    wbs_no: str = Field(default='7.6.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Environmental & Hazmat Systems', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G17_ENVIRONMENTAL_CONTROL', description="SAWE RP A-8 weight group.")


class ITNetworkInfra(MSoSANode):
    """WBS 7.6.4: IT & Network Infra (Level 3, FACILITIES)."""

    wbs_no: str = Field(default='7.6.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='IT & Network Infra', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class PMOffice(MSoSANode):
    """WBS 8.1.1: PM Office (Level 3, PROG MGMT)."""

    wbs_no: str = Field(default='8.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='PM Office', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G18_ANTI_ICING', description="SAWE RP A-8 weight group.")


class DeputyPM(MSoSANode):
    """WBS 8.1.2: Deputy PM (Level 3, PROG MGMT)."""

    wbs_no: str = Field(default='8.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Deputy PM', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class ProgramControl(MSoSANode):
    """WBS 8.1.3: Program Control (Level 3, PROG MGMT)."""

    wbs_no: str = Field(default='8.1.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Program Control', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class IPTCoordination(MSoSANode):
    """WBS 8.1.4: IPT Coordination (Level 3, PROG MGMT)."""

    wbs_no: str = Field(default='8.1.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='IPT Coordination', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class ProgramReviews(MSoSANode):
    """WBS 8.1.5: Program Reviews (Level 3, PROG MGMT)."""

    wbs_no: str = Field(default='8.1.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Program Reviews', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class ConfigIdentification(MSoSANode):
    """WBS 8.4.1: Config Identification (Level 3, PROG MGMT)."""

    wbs_no: str = Field(default='8.4.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Config Identification', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class CCB(MSoSANode):
    """WBS 8.4.2: CCB (Level 3, PROG MGMT)."""

    wbs_no: str = Field(default='8.4.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='CCB', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class ConfigStatusAccounting(MSoSANode):
    """WBS 8.4.3: Config Status Accounting (Level 3, PROG MGMT)."""

    wbs_no: str = Field(default='8.4.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Config Status Accounting', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class FCAPCAAudits(MSoSANode):
    """WBS 8.4.4: FCA/PCA Audits (Level 3, PROG MGMT)."""

    wbs_no: str = Field(default='8.4.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='FCA/PCA Audits', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    functional_config_audit: Optional[FunctionalConfigAudit] = Field(default=None, alias='FunctionalConfigAudit', description="WBS 8.4.4.1: Functional Config Audit.")
    physical_config_audit: Optional[PhysicalConfigAudit] = Field(default=None, alias='PhysicalConfigAudit', description="WBS 8.4.4.2: Physical Config Audit.")


class BudgetManagement(MSoSANode):
    """WBS 8.7.1: Budget Management (Level 3, PROG MGMT)."""

    wbs_no: str = Field(default='8.7.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Budget Management', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class EVM(MSoSANode):
    """WBS 8.7.2: EVM (Level 3, PROG MGMT)."""

    wbs_no: str = Field(default='8.7.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='EVM', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    cap_development: Optional[CAPDevelopment] = Field(default=None, alias='CAPDevelopment', description="WBS 8.7.2.1: CAP Development.")
    bcws_establishment: Optional[BcwsEstablishment] = Field(default=None, alias='BcwsEstablishment', description="WBS 8.7.2.2: BCWS Establishment.")


class CostEstimating(MSoSANode):
    """WBS 8.7.3: Cost Estimating (Level 3, PROG MGMT)."""

    wbs_no: str = Field(default='8.7.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Cost Estimating', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class VarianceAnalysis(MSoSANode):
    """WBS 8.7.4: Variance Analysis (Level 3, PROG MGMT)."""

    wbs_no: str = Field(default='8.7.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Variance Analysis', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class IMSDevelopment(MSoSANode):
    """WBS 8.8.1: IMS Development (Level 3, PROG MGMT)."""

    wbs_no: str = Field(default='8.8.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='IMS Development', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class ScheduleBaseline(MSoSANode):
    """WBS 8.8.2: Schedule Baseline (Level 3, PROG MGMT)."""

    wbs_no: str = Field(default='8.8.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Schedule Baseline', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class CPMAnalysis(MSoSANode):
    """WBS 8.8.3: CPM Analysis (Level 3, PROG MGMT)."""

    wbs_no: str = Field(default='8.8.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='CPM Analysis', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class ScheduleRiskAnalysis(MSoSANode):
    """WBS 8.8.4: Schedule Risk Analysis (Level 3, PROG MGMT)."""

    wbs_no: str = Field(default='8.8.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Schedule Risk Analysis', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class MissionReqAnalysis(MSoSANode):
    """WBS 9.2.1: Mission Req Analysis (Level 3, SYS ENG)."""

    wbs_no: str = Field(default='9.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Mission Req Analysis', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class SRS(MSoSANode):
    """WBS 9.2.2: SRS (Level 3, SYS ENG)."""

    wbs_no: str = Field(default='9.2.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='SRS', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class RTM(MSoSANode):
    """WBS 9.2.3: RTM (Level 3, SYS ENG)."""

    wbs_no: str = Field(default='9.2.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='RTM', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    rtm_tool_setup: Optional[RTMToolSetup] = Field(default=None, alias='RTMToolSetup', description="WBS 9.2.3.1: RTM Tool Setup.")
    rtm_population: Optional[RTMPopulation] = Field(default=None, alias='RTMPopulation', description="WBS 9.2.3.2: RTM Population.")


class RVM(MSoSANode):
    """WBS 9.2.4: RVM (Level 3, SYS ENG)."""

    wbs_no: str = Field(default='9.2.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='RVM', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class DerivedRequirements(MSoSANode):
    """WBS 9.2.5: Derived Requirements (Level 3, SYS ENG)."""

    wbs_no: str = Field(default='9.2.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Derived Requirements', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class ReliabilityEng(MSoSANode):
    """WBS 9.5.1: Reliability Eng (Level 3, SYS ENG)."""

    wbs_no: str = Field(default='9.5.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Reliability Eng', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    fmea: Optional[Fmea] = Field(default=None, alias='Fmea', description="WBS 9.5.1.1: FMEA.")
    fmeca: Optional[Fmeca] = Field(default=None, alias='Fmeca', description="WBS 9.5.1.2: FMECA.")
    rbd_fta: Optional[RbdFta] = Field(default=None, alias='RbdFta', description="WBS 9.5.1.3: RBD/FTA.")


class MaintainabilityEng(MSoSANode):
    """WBS 9.5.2: Maintainability Eng (Level 3, SYS ENG)."""

    wbs_no: str = Field(default='9.5.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Maintainability Eng', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class SafetyEngMILSTD882(MSoSANode):
    """WBS 9.5.3: Safety Eng (MIL-STD-882) (Level 3, SYS ENG)."""

    wbs_no: str = Field(default='9.5.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Safety Eng (MIL-STD-882)', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class HumanFactors(MSoSANode):
    """WBS 9.5.4: Human Factors (Level 3, SYS ENG)."""

    wbs_no: str = Field(default='9.5.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Human Factors', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class EmcEmi(MSoSANode):
    """WBS 9.5.5: EMC/EMI (Level 3, SYS ENG)."""

    wbs_no: str = Field(default='9.5.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='EMC/EMI', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class MassProperties(MSoSANode):
    """WBS 9.5.6: Mass Properties (Level 3, SYS ENG)."""

    wbs_no: str = Field(default='9.5.6', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Mass Properties', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class StructuralAnalysis(MSoSANode):
    """WBS 9.5.7: Structural Analysis (Level 3, SYS ENG)."""

    wbs_no: str = Field(default='9.5.7', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Structural Analysis', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class CorrosionPrevention(MSoSANode):
    """WBS 9.5.8: Corrosion Prevention (Level 3, SYS ENG)."""

    wbs_no: str = Field(default='9.5.8', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Corrosion Prevention', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class DigitalTwin(MSoSANode):
    """WBS 9.7.1: Digital Twin (Level 3, SYS ENG)."""

    wbs_no: str = Field(default='9.7.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Digital Twin', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class PhysicsBasedModels(MSoSANode):
    """WBS 9.7.2: Physics-Based Models (Level 3, SYS ENG)."""

    wbs_no: str = Field(default='9.7.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Physics-Based Models', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class SimulationIntegration(MSoSANode):
    """WBS 9.7.3: Simulation Integration (Level 3, SYS ENG)."""

    wbs_no: str = Field(default='9.7.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Simulation Integration', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class VirtualPrototyping(MSoSANode):
    """WBS 9.7.4: Virtual Prototyping (Level 3, SYS ENG)."""

    wbs_no: str = Field(default='9.7.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Virtual Prototyping', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class DtE(MSoSANode):
    """WBS 10.1: DT&E (Level 2, TEST & EVAL)."""

    wbs_no: str = Field(default='10.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='DT&E', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    ground_testing: Optional[GroundTesting] = Field(default=None, alias='GroundTesting', description="WBS 10.1.1: Ground Testing.")
    flight_testing: Optional[FlightTesting] = Field(default=None, alias='FlightTesting', description="WBS 10.1.2: Flight Testing.")
    environmental_testing: Optional[EnvironmentalTesting] = Field(default=None, alias='EnvironmentalTesting', description="WBS 10.1.3: Environmental Testing.")
    structural_testing: Optional[StructuralTesting] = Field(default=None, alias='StructuralTesting', description="WBS 10.1.4: Structural Testing.")
    propulsion_testing: Optional[PropulsionTesting] = Field(default=None, alias='PropulsionTesting', description="WBS 10.1.5: Propulsion Testing.")
    avionics_integration_testing: Optional[AvionicsIntegrationTesting] = Field(default=None, alias='AvionicsIntegrationTesting', description="WBS 10.1.6: Avionics Integration Testing.")
    software_testing: Optional[SoftwareTesting] = Field(default=None, alias='SoftwareTesting', description="WBS 10.1.7: Software Testing.")
    cybersecurity_testing: Optional[CybersecurityTesting] = Field(default=None, alias='CybersecurityTesting', description="WBS 10.1.8: Cybersecurity Testing.")


class OtE(MSoSANode):
    """WBS 10.2: OT&E (Level 2, TEST & EVAL)."""

    wbs_no: str = Field(default='10.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='OT&E', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class TestPlanning(MSoSANode):
    """WBS 10.3: Test Planning (Level 2, TEST & EVAL)."""

    wbs_no: str = Field(default='10.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Test Planning', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class TestAssets(MSoSANode):
    """WBS 10.4: Test Assets (Level 2, TEST & EVAL)."""

    wbs_no: str = Field(default='10.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Test Assets', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    ftvs: Optional[FTVs] = Field(default=None, alias='FTVs', description="WBS 10.4.1: FTVs.")
    ground_test_articles: Optional[GroundTestArticles] = Field(default=None, alias='GroundTestArticles', description="WBS 10.4.2: Ground Test Articles.")
    static_test_article: Optional[StaticTestArticle] = Field(default=None, alias='StaticTestArticle', description="WBS 10.4.3: Static Test Article.")
    fatigue_test_article: Optional[FatigueTestArticle] = Field(default=None, alias='FatigueTestArticle', description="WBS 10.4.4: Fatigue Test Article.")
    iron_bird: Optional[IronBird] = Field(default=None, alias='IronBird', description="WBS 10.4.5: Iron Bird.")
    ail: Optional[AIL] = Field(default=None, alias='AIL', description="WBS 10.4.6: AIL.")


class TestOperations(MSoSANode):
    """WBS 10.5: Test Operations (Level 2, TEST & EVAL)."""

    wbs_no: str = Field(default='10.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Test Operations', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class TestInstrumentation(MSoSANode):
    """WBS 10.6: Test Instrumentation (Level 2, TEST & EVAL)."""

    wbs_no: str = Field(default='10.6', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Test Instrumentation', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G11_INSTRUMENTS', description="SAWE RP A-8 weight group.")
    airborne_instrumentation: Optional[AirborneInstrumentation] = Field(default=None, alias='AirborneInstrumentation', description="WBS 10.6.1: Airborne Instrumentation.")
    ground_instrumentation: Optional[GroundInstrumentation] = Field(default=None, alias='GroundInstrumentation', description="WBS 10.6.2: Ground Instrumentation.")
    telemetry_systems: Optional[TelemetrySystems] = Field(default=None, alias='TelemetrySystems', description="WBS 10.6.3: Telemetry Systems.")
    instrumentation_cal: Optional[InstrumentationCal] = Field(default=None, alias='InstrumentationCal', description="WBS 10.6.4: Instrumentation Cal.")


class TestDataManagement(MSoSANode):
    """WBS 10.7: Test Data Management (Level 2, TEST & EVAL)."""

    wbs_no: str = Field(default='10.7', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Test Data Management', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    data_acquisition: Optional[DataAcquisition] = Field(default=None, alias='DataAcquisition', description="WBS 10.7.1: Data Acquisition.")
    data_reduction: Optional[DataReduction] = Field(default=None, alias='DataReduction', description="WBS 10.7.2: Data Reduction.")
    test_reports: Optional[TestReports] = Field(default=None, alias='TestReports', description="WBS 10.7.3: Test Reports.")
    qual_test_records: Optional[QualTestRecords] = Field(default=None, alias='QualTestRecords', description="WBS 10.7.4: Qual Test Records.")


class TestFacilities(MSoSANode):
    """WBS 10.8: Test Facilities (Level 2, TEST & EVAL)."""

    wbs_no: str = Field(default='10.8', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Test Facilities', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class MaintenancePlanning(MSoSANode):
    """WBS 11.1: Maintenance Planning (Level 2, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Maintenance Planning', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    maintenance_plan: Optional[MaintenancePlan] = Field(default=None, alias='MaintenancePlan', description="WBS 11.1.1: Maintenance Plan.")
    msg_3_analysis: Optional[MSG3Analysis] = Field(default=None, alias='MSG3Analysis', description="WBS 11.1.2: MSG-3 Analysis.")
    scheduled_maint_tasks: Optional[ScheduledMaintTasks] = Field(default=None, alias='ScheduledMaintTasks', description="WBS 11.1.3: Scheduled Maint Tasks.")
    unscheduled_maint: Optional[UnscheduledMaint] = Field(default=None, alias='UnscheduledMaint', description="WBS 11.1.4: Unscheduled Maint.")
    mac: Optional[MAC] = Field(default=None, alias='MAC', description="WBS 11.1.5: MAC.")


class CLS(MSoSANode):
    """WBS 11.10: CLS (Level 2, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.10', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='CLS', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    cls_contract_mgmt: Optional[CLSContractMgmt] = Field(default=None, alias='CLSContractMgmt', description="WBS 11.10.1: CLS Contract Mgmt.")
    cls_performance_mgmt: Optional[CLSPerformanceMgmt] = Field(default=None, alias='CLSPerformanceMgmt', description="WBS 11.10.2: CLS Performance Mgmt.")
    cls_data_analytics: Optional[CLSDataAnalytics] = Field(default=None, alias='CLSDataAnalytics', description="WBS 11.10.3: CLS Data Analytics.")
    pbl_metrics: Optional[PBLMetrics] = Field(default=None, alias='PBLMetrics', description="WBS 11.10.4: PBL Metrics.")


class SupplySupport(MSoSANode):
    """WBS 11.2: Supply Support (Level 2, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Supply Support', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    spares_provisioning: Optional[SparesProvisioning] = Field(default=None, alias='SparesProvisioning', description="WBS 11.2.1: Spares Provisioning.")
    inventory_management: Optional[InventoryManagement] = Field(default=None, alias='InventoryManagement', description="WBS 11.2.2: Inventory Management.")
    consumables: Optional[Consumables] = Field(default=None, alias='Consumables', description="WBS 11.2.3: Consumables.")
    repair_cycle_mgmt: Optional[RepairCycleMgmt] = Field(default=None, alias='RepairCycleMgmt', description="WBS 11.2.4: Repair Cycle Mgmt.")
    obsolescence_mgmt: Optional[ObsolescenceMgmt] = Field(default=None, alias='ObsolescenceMgmt', description="WBS 11.2.5: Obsolescence Mgmt.")


class SupportEquipmentSust(MSoSANode):
    """WBS 11.3: Support Equipment (Sust) (Level 2, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Support Equipment (Sust)', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class TechnicalData(MSoSANode):
    """WBS 11.4: Technical Data (Level 2, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Technical Data', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    tech_orders: Optional[TechOrders] = Field(default=None, alias='TechOrders', description="WBS 11.4.1: Tech Orders.")
    ietm: Optional[Ietm] = Field(default=None, alias='Ietm', description="WBS 11.4.2: IETM.")
    engineering_drawings: Optional[EngineeringDrawings] = Field(default=None, alias='EngineeringDrawings', description="WBS 11.4.3: Engineering Drawings.")
    ipb: Optional[IPB] = Field(default=None, alias='IPB', description="WBS 11.4.4: IPB.")
    wiring_diagrams: Optional[WiringDiagrams] = Field(default=None, alias='WiringDiagrams', description="WBS 11.4.5: Wiring Diagrams.")


class TrainingSust(MSoSANode):
    """WBS 11.5: Training (Sust) (Level 2, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Training (Sust)', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class ManpowerPersonnel(MSoSANode):
    """WBS 11.6: Manpower & Personnel (Level 2, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.6', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Manpower & Personnel', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G13_ELECTRICAL', description="SAWE RP A-8 weight group.")


class FacilitiesSust(MSoSANode):
    """WBS 11.7: Facilities (Sust) (Level 2, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.7', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Facilities (Sust)', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class PhsT(MSoSANode):
    """WBS 11.8: PHS&T (Level 2, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.8', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='PHS&T', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    packaging_specs: Optional[PackagingSpecs] = Field(default=None, alias='PackagingSpecs', description="WBS 11.8.1: Packaging Specs.")
    hazmat_handling: Optional[HazmatHandling] = Field(default=None, alias='HazmatHandling', description="WBS 11.8.2: Hazmat Handling.")
    container_design: Optional[ContainerDesign] = Field(default=None, alias='ContainerDesign', description="WBS 11.8.3: Container Design.")
    storage_conditions: Optional[StorageConditions] = Field(default=None, alias='StorageConditions', description="WBS 11.8.4: Storage Conditions.")
    transport_planning: Optional[TransportPlanning] = Field(default=None, alias='TransportPlanning', description="WBS 11.8.5: Transport Planning.")


class Cmms(MSoSANode):
    """WBS 11.9: CMMS (Level 2, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.9', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='CMMS', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class ManufacturingOperations(MSoSANode):
    """WBS 4.1: Manufacturing Operations (Level 2, PRODUCTION)."""

    wbs_no: str = Field(default='4.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Manufacturing Operations', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    fabrication: Optional[Fabrication] = Field(default=None, alias='Fabrication', description="WBS 4.1.1: Fabrication.")
    assembly: Optional[Assembly] = Field(default=None, alias='Assembly', description="WBS 4.1.2: Assembly.")
    integration: Optional[Integration] = Field(default=None, alias='Integration', description="WBS 4.1.3: Integration.")
    paint_finish: Optional[PaintFinish] = Field(default=None, alias='PaintFinish', description="WBS 4.1.4: Paint & Finish.")
    production_acceptance_test: Optional[ProductionAcceptanceTest] = Field(default=None, alias='ProductionAcceptanceTest', description="WBS 4.1.5: Production Acceptance Test.")


class QualityAssurance(MSoSANode):
    """WBS 4.2: Quality Assurance (Level 2, PRODUCTION)."""

    wbs_no: str = Field(default='4.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Quality Assurance', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    inspection_plans: Optional[InspectionPlans] = Field(default=None, alias='InspectionPlans', description="WBS 4.2.1: Inspection Plans.")
    first_article_inspection: Optional[FirstArticleInspection] = Field(default=None, alias='FirstArticleInspection', description="WBS 4.2.2: First Article Inspection.")
    ncr_management: Optional[NCRManagement] = Field(default=None, alias='NCRManagement', description="WBS 4.2.3: NCR Management.")
    spc: Optional[SPC] = Field(default=None, alias='SPC', description="WBS 4.2.4: SPC.")
    config_verification: Optional[ConfigVerification] = Field(default=None, alias='ConfigVerification', description="WBS 4.2.5: Config Verification.")


class ProductionTooling(MSoSANode):
    """WBS 4.3: Production Tooling (Level 2, PRODUCTION)."""

    wbs_no: str = Field(default='4.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Production Tooling', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    assembly_jigs: Optional[AssemblyJigs] = Field(default=None, alias='AssemblyJigs', description="WBS 4.3.1: Assembly Jigs.")
    special_tooling: Optional[SpecialTooling] = Field(default=None, alias='SpecialTooling', description="WBS 4.3.2: Special Tooling.")
    nc_tooling: Optional[NCTooling] = Field(default=None, alias='NCTooling', description="WBS 4.3.3: NC Tooling.")
    tooling_qualification: Optional[ToolingQualification] = Field(default=None, alias='ToolingQualification', description="WBS 4.3.4: Tooling Qualification.")
    tooling_maintenance: Optional[ToolingMaintenance] = Field(default=None, alias='ToolingMaintenance', description="WBS 4.3.5: Tooling Maintenance.")


class ManufacturingFacilitiesPrep(MSoSANode):
    """WBS 4.4: Manufacturing Facilities Prep (Level 2, PRODUCTION)."""

    wbs_no: str = Field(default='4.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Manufacturing Facilities Prep', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class InitialSpares(MSoSANode):
    """WBS 4.5: Initial Spares (Level 2, PRODUCTION)."""

    wbs_no: str = Field(default='4.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Initial Spares', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class ProductionEngineering(MSoSANode):
    """WBS 4.6: Production Engineering (Level 2, PRODUCTION)."""

    wbs_no: str = Field(default='4.6', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Production Engineering', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")


class SupplyChainManagement(MSoSANode):
    """WBS 4.7: Supply Chain Management (Level 2, PRODUCTION)."""

    wbs_no: str = Field(default='4.7', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Supply Chain Management', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class TrainingEquipment(MSoSANode):
    """WBS 5.1: Training Equipment (Level 2, TRAINING)."""

    wbs_no: str = Field(default='5.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Training Equipment', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    full_flight_simulator: Optional[FullFlightSimulator] = Field(default=None, alias='FullFlightSimulator', description="WBS 5.1.1: Full Flight Simulator.")
    part_task_trainers: Optional[PartTaskTrainers] = Field(default=None, alias='PartTaskTrainers', description="WBS 5.1.2: Part-Task Trainers.")
    maintenance_trainers: Optional[MaintenanceTrainers] = Field(default=None, alias='MaintenanceTrainers', description="WBS 5.1.3: Maintenance Trainers.")
    avionics_trainers: Optional[AvionicsTrainers] = Field(default=None, alias='AvionicsTrainers', description="WBS 5.1.4: Avionics Trainers.")
    weapons_trainers: Optional[WeaponsTrainers] = Field(default=None, alias='WeaponsTrainers', description="WBS 5.1.5: Weapons Trainers.")
    crm_trainers: Optional[CRMTrainers] = Field(default=None, alias='CRMTrainers', description="WBS 5.1.6: CRM Trainers.")


class TrainingServices(MSoSANode):
    """WBS 5.2: Training Services (Level 2, TRAINING)."""

    wbs_no: str = Field(default='5.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Training Services', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G18_ANTI_ICING', description="SAWE RP A-8 weight group.")


class TrainingFacilities(MSoSANode):
    """WBS 5.3: Training Facilities (Level 2, TRAINING)."""

    wbs_no: str = Field(default='5.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Training Facilities', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class TrainingDataProducts(MSoSANode):
    """WBS 5.4: Training Data Products (Level 2, TRAINING)."""

    wbs_no: str = Field(default='5.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Training Data Products', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class Courseware(MSoSANode):
    """WBS 5.5: Courseware (Level 2, TRAINING)."""

    wbs_no: str = Field(default='5.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Courseware', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")
    cbt: Optional[CBT] = Field(default=None, alias='CBT', description="WBS 5.5.1: CBT.")
    ietm: Optional[CoursewareIetm] = Field(default=None, alias='Ietm', description="WBS 5.5.2: IETM.")
    simulation_scenarios: Optional[SimulationScenarios] = Field(default=None, alias='SimulationScenarios', description="WBS 5.5.3: Simulation Scenarios.")
    assessment_modules: Optional[AssessmentModules] = Field(default=None, alias='AssessmentModules', description="WBS 5.5.4: Assessment Modules.")


class TrainingSystemsIntegration(MSoSANode):
    """WBS 5.6: Training Systems Integration (Level 2, TRAINING)."""

    wbs_no: str = Field(default='5.6', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Training Systems Integration', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class OrgLevelSE(MSoSANode):
    """WBS 6.1: Org-Level SE (Level 2, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Org-Level SE', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    ground_power_units: Optional[GroundPowerUnits] = Field(default=None, alias='GroundPowerUnits', description="WBS 6.1.1: Ground Power Units.")
    tow_bars: Optional[TowBars] = Field(default=None, alias='TowBars', description="WBS 6.1.2: Tow Bars.")
    maintenance_stands: Optional[MaintenanceStands] = Field(default=None, alias='MaintenanceStands', description="WBS 6.1.3: Maintenance Stands.")
    servicing_equipment: Optional[ServicingEquipment] = Field(default=None, alias='ServicingEquipment', description="WBS 6.1.4: Servicing Equipment.")
    wheel_tire_equipment: Optional[WheelTireEquipment] = Field(default=None, alias='WheelTireEquipment', description="WBS 6.1.5: Wheel & Tire Equipment.")


class IntermediateLevelSE(MSoSANode):
    """WBS 6.2: Intermediate-Level SE (Level 2, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Intermediate-Level SE', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class DepotLevelSE(MSoSANode):
    """WBS 6.3: Depot-Level SE (Level 2, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Depot-Level SE', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class CommonSE(MSoSANode):
    """WBS 6.4: Common SE (Level 2, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Common SE', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class PeculiarSE(MSoSANode):
    """WBS 6.5: Peculiar SE (Level 2, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Peculiar SE', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    aircraft_unique_access_equip: Optional[AircraftUniqueAccessEquip] = Field(default=None, alias='AircraftUniqueAccessEquip', description="WBS 6.5.1: Aircraft-Unique Access Equip.")
    mission_system_test_sets: Optional[MissionSystemTestSets] = Field(default=None, alias='MissionSystemTestSets', description="WBS 6.5.2: Mission System Test Sets.")
    peculiar_interface_adapters: Optional[PeculiarInterfaceAdapters] = Field(default=None, alias='PeculiarInterfaceAdapters', description="WBS 6.5.3: Peculiar Interface Adapters.")
    ejection_seat_handling_equip: Optional[EjectionSeatHandlingEquip] = Field(default=None, alias='EjectionSeatHandlingEquip', description="WBS 6.5.4: Ejection Seat Handling Equip.")


class Tmde(MSoSANode):
    """WBS 6.6: TMDE (Level 2, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.6', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='TMDE', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    automatic_test_equipment: Optional[AutomaticTestEquipment] = Field(default=None, alias='AutomaticTestEquipment', description="WBS 6.6.1: Automatic Test Equipment.")
    portable_maintenance_aids: Optional[PortableMaintenanceAids] = Field(default=None, alias='PortableMaintenanceAids', description="WBS 6.6.2: Portable Maintenance Aids.")
    diagnostic_software: Optional[DiagnosticSoftware] = Field(default=None, alias='DiagnosticSoftware', description="WBS 6.6.3: Diagnostic Software.")


class SEIntegration(MSoSANode):
    """WBS 6.7: SE Integration (Level 2, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.7', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='SE Integration', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class ContractorFacilities(MSoSANode):
    """WBS 7.1: Contractor Facilities (Level 2, FACILITIES)."""

    wbs_no: str = Field(default='7.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Contractor Facilities', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class GovernmentFacilities(MSoSANode):
    """WBS 7.2: Government Facilities (Level 2, FACILITIES)."""

    wbs_no: str = Field(default='7.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Government Facilities', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class FlightTestFacilities(MSoSANode):
    """WBS 7.3: Flight Test Facilities (Level 2, FACILITIES)."""

    wbs_no: str = Field(default='7.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Flight Test Facilities', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    flight_test_ramp: Optional[FlightTestRamp] = Field(default=None, alias='FlightTestRamp', description="WBS 7.3.1: Flight Test Ramp.")
    instrumented_range: Optional[InstrumentedRange] = Field(default=None, alias='InstrumentedRange', description="WBS 7.3.2: Instrumented Range.")
    ground_test_complex: Optional[GroundTestComplex] = Field(default=None, alias='GroundTestComplex', description="WBS 7.3.3: Ground Test Complex.")
    anechoic_chamber: Optional[AnechoicChamber] = Field(default=None, alias='AnechoicChamber', description="WBS 7.3.4: Anechoic Chamber.")
    rcs_range: Optional[RCSRange] = Field(default=None, alias='RCSRange', description="WBS 7.3.5: RCS Range.")


class ManufacturingFacilities(MSoSANode):
    """WBS 7.4: Manufacturing Facilities (Level 2, FACILITIES)."""

    wbs_no: str = Field(default='7.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Manufacturing Facilities', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    composite_fabrication: Optional[CompositeFabrication] = Field(default=None, alias='CompositeFabrication', description="WBS 7.4.1: Composite Fabrication.")
    machine_shop: Optional[MachineShop] = Field(default=None, alias='MachineShop', description="WBS 7.4.2: Machine Shop.")
    paint_finish_facility: Optional[PaintFinishFacility] = Field(default=None, alias='PaintFinishFacility', description="WBS 7.4.3: Paint & Finish Facility.")
    clean_room: Optional[CleanRoom] = Field(default=None, alias='CleanRoom', description="WBS 7.4.4: Clean Room.")
    automated_assembly_line: Optional[AutomatedAssemblyLine] = Field(default=None, alias='AutomatedAssemblyLine', description="WBS 7.4.5: Automated Assembly Line.")


class MaintenanceOverhaulFacilities(MSoSANode):
    """WBS 7.5: Maintenance & Overhaul Facilities (Level 2, FACILITIES)."""

    wbs_no: str = Field(default='7.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Maintenance & Overhaul Facilities', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class FacilitiesInfrastructure(MSoSANode):
    """WBS 7.6: Facilities Infrastructure (Level 2, FACILITIES)."""

    wbs_no: str = Field(default='7.6', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Facilities Infrastructure', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    electrical_power_infra: Optional[ElectricalPowerInfra] = Field(default=None, alias='ElectricalPowerInfra', description="WBS 7.6.1: Electrical Power Infra.")
    compressed_air_gas: Optional[CompressedAirGas] = Field(default=None, alias='CompressedAirGas', description="WBS 7.6.2: Compressed Air & Gas.")
    environmental_hazmat_systems: Optional[EnvironmentalHazmatSystems] = Field(default=None, alias='EnvironmentalHazmatSystems', description="WBS 7.6.3: Environmental & Hazmat Systems.")
    it_network_infra: Optional[ITNetworkInfra] = Field(default=None, alias='ITNetworkInfra', description="WBS 7.6.4: IT & Network Infra.")


class FacilitiesManagement(MSoSANode):
    """WBS 7.7: Facilities Management (Level 2, FACILITIES)."""

    wbs_no: str = Field(default='7.7', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Facilities Management', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class ProgramOffice(MSoSANode):
    """WBS 8.1: Program Office (Level 2, PROG MGMT)."""

    wbs_no: str = Field(default='8.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Program Office', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G18_ANTI_ICING', description="SAWE RP A-8 weight group.")
    pm_office: Optional[PMOffice] = Field(default=None, alias='PMOffice', description="WBS 8.1.1: PM Office.")
    deputy_pm: Optional[DeputyPM] = Field(default=None, alias='DeputyPM', description="WBS 8.1.2: Deputy PM.")
    program_control: Optional[ProgramControl] = Field(default=None, alias='ProgramControl', description="WBS 8.1.3: Program Control.")
    ipt_coordination: Optional[IPTCoordination] = Field(default=None, alias='IPTCoordination', description="WBS 8.1.4: IPT Coordination.")
    program_reviews: Optional[ProgramReviews] = Field(default=None, alias='ProgramReviews', description="WBS 8.1.5: Program Reviews.")


class ContractsManagement(MSoSANode):
    """WBS 8.2: Contracts Management (Level 2, PROG MGMT)."""

    wbs_no: str = Field(default='8.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Contracts Management', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class SubcontractManagement(MSoSANode):
    """WBS 8.3: Subcontract Management (Level 2, PROG MGMT)."""

    wbs_no: str = Field(default='8.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Subcontract Management', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class ConfigurationManagement(MSoSANode):
    """WBS 8.4: Configuration Management (Level 2, PROG MGMT)."""

    wbs_no: str = Field(default='8.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Configuration Management', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    config_identification: Optional[ConfigIdentification] = Field(default=None, alias='ConfigIdentification', description="WBS 8.4.1: Config Identification.")
    ccb: Optional[CCB] = Field(default=None, alias='CCB', description="WBS 8.4.2: CCB.")
    config_status_accounting: Optional[ConfigStatusAccounting] = Field(default=None, alias='ConfigStatusAccounting', description="WBS 8.4.3: Config Status Accounting.")
    fca_pca_audits: Optional[FCAPCAAudits] = Field(default=None, alias='FCAPCAAudits', description="WBS 8.4.4: FCA/PCA Audits.")


class DataManagement(MSoSANode):
    """WBS 8.5: Data Management (Level 2, PROG MGMT)."""

    wbs_no: str = Field(default='8.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Data Management', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class RiskManagement(MSoSANode):
    """WBS 8.6: Risk Management (Level 2, PROG MGMT)."""

    wbs_no: str = Field(default='8.6', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Risk Management', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class FinancialManagement(MSoSANode):
    """WBS 8.7: Financial Management (Level 2, PROG MGMT)."""

    wbs_no: str = Field(default='8.7', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Financial Management', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    budget_management: Optional[BudgetManagement] = Field(default=None, alias='BudgetManagement', description="WBS 8.7.1: Budget Management.")
    evm: Optional[EVM] = Field(default=None, alias='EVM', description="WBS 8.7.2: EVM.")
    cost_estimating: Optional[CostEstimating] = Field(default=None, alias='CostEstimating', description="WBS 8.7.3: Cost Estimating.")
    variance_analysis: Optional[VarianceAnalysis] = Field(default=None, alias='VarianceAnalysis', description="WBS 8.7.4: Variance Analysis.")


class ScheduleManagement(MSoSANode):
    """WBS 8.8: Schedule Management (Level 2, PROG MGMT)."""

    wbs_no: str = Field(default='8.8', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Schedule Management', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    ims_development: Optional[IMSDevelopment] = Field(default=None, alias='IMSDevelopment', description="WBS 8.8.1: IMS Development.")
    schedule_baseline: Optional[ScheduleBaseline] = Field(default=None, alias='ScheduleBaseline', description="WBS 8.8.2: Schedule Baseline.")
    cpm_analysis: Optional[CPMAnalysis] = Field(default=None, alias='CPMAnalysis', description="WBS 8.8.3: CPM Analysis.")
    schedule_risk_analysis: Optional[ScheduleRiskAnalysis] = Field(default=None, alias='ScheduleRiskAnalysis', description="WBS 8.8.4: Schedule Risk Analysis.")


class SecurityManagement(MSoSANode):
    """WBS 8.9: Security Management (Level 2, PROG MGMT)."""

    wbs_no: str = Field(default='8.9', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Security Management', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class SEManagement(MSoSANode):
    """WBS 9.1: SE Management (Level 2, SYS ENG)."""

    wbs_no: str = Field(default='9.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='SE Management', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class RequirementsEngineering(MSoSANode):
    """WBS 9.2: Requirements Engineering (Level 2, SYS ENG)."""

    wbs_no: str = Field(default='9.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Requirements Engineering', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")
    mission_req_analysis: Optional[MissionReqAnalysis] = Field(default=None, alias='MissionReqAnalysis', description="WBS 9.2.1: Mission Req Analysis.")
    srs: Optional[SRS] = Field(default=None, alias='SRS', description="WBS 9.2.2: SRS.")
    rtm: Optional[RTM] = Field(default=None, alias='RTM', description="WBS 9.2.3: RTM.")
    rvm: Optional[RVM] = Field(default=None, alias='RVM', description="WBS 9.2.4: RVM.")
    derived_requirements: Optional[DerivedRequirements] = Field(default=None, alias='DerivedRequirements', description="WBS 9.2.5: Derived Requirements.")


class ArchitectureDesign(MSoSANode):
    """WBS 9.3: Architecture & Design (Level 2, SYS ENG)."""

    wbs_no: str = Field(default='9.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Architecture & Design', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class InterfaceManagement(MSoSANode):
    """WBS 9.4: Interface Management (Level 2, SYS ENG)."""

    wbs_no: str = Field(default='9.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Interface Management', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class SpecialtyEngineering(MSoSANode):
    """WBS 9.5: Specialty Engineering (Level 2, SYS ENG)."""

    wbs_no: str = Field(default='9.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Specialty Engineering', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")
    reliability_eng: Optional[ReliabilityEng] = Field(default=None, alias='ReliabilityEng', description="WBS 9.5.1: Reliability Eng.")
    maintainability_eng: Optional[MaintainabilityEng] = Field(default=None, alias='MaintainabilityEng', description="WBS 9.5.2: Maintainability Eng.")
    safety_eng_mil_std_882: Optional[SafetyEngMILSTD882] = Field(default=None, alias='SafetyEngMILSTD882', description="WBS 9.5.3: Safety Eng (MIL-STD-882).")
    human_factors: Optional[HumanFactors] = Field(default=None, alias='HumanFactors', description="WBS 9.5.4: Human Factors.")
    emc_emi: Optional[EmcEmi] = Field(default=None, alias='EmcEmi', description="WBS 9.5.5: EMC/EMI.")
    mass_properties: Optional[MassProperties] = Field(default=None, alias='MassProperties', description="WBS 9.5.6: Mass Properties.")
    structural_analysis: Optional[StructuralAnalysis] = Field(default=None, alias='StructuralAnalysis', description="WBS 9.5.7: Structural Analysis.")
    corrosion_prevention: Optional[CorrosionPrevention] = Field(default=None, alias='CorrosionPrevention', description="WBS 9.5.8: Corrosion Prevention.")


class ILSEngineering(MSoSANode):
    """WBS 9.6: ILS Engineering (Level 2, SYS ENG)."""

    wbs_no: str = Field(default='9.6', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='ILS Engineering', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")


class ModelingSimulation(MSoSANode):
    """WBS 9.7: Modeling & Simulation (Level 2, SYS ENG)."""

    wbs_no: str = Field(default='9.7', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Modeling & Simulation', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")
    digital_twin: Optional[DigitalTwin] = Field(default=None, alias='DigitalTwin', description="WBS 9.7.1: Digital Twin.")
    physics_based_models: Optional[PhysicsBasedModels] = Field(default=None, alias='PhysicsBasedModels', description="WBS 9.7.2: Physics-Based Models.")
    simulation_integration: Optional[SimulationIntegration] = Field(default=None, alias='SimulationIntegration', description="WBS 9.7.3: Simulation Integration.")
    virtual_prototyping: Optional[VirtualPrototyping] = Field(default=None, alias='VirtualPrototyping', description="WBS 9.7.4: Virtual Prototyping.")


class SETechnicalReviews(MSoSANode):
    """WBS 9.8: SE Technical Reviews (Level 2, SYS ENG)."""

    wbs_no: str = Field(default='9.8', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='SE Technical Reviews', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class TestEvaluation(MSoSANode):
    """WBS 10.0: TEST & EVALUATION (Level 1, TEST & EVAL)."""

    wbs_no: str = Field(default='10.0', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='TEST & EVALUATION', description="WBS element name.")
    wbs_level: int = Field(default=1, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default='1.8', description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    dt_e: Optional[DtE] = Field(default=None, alias='DtE', description="WBS 10.1: DT&E.")
    ot_e: Optional[OtE] = Field(default=None, alias='OtE', description="WBS 10.2: OT&E.")
    test_planning: Optional[TestPlanning] = Field(default=None, alias='TestPlanning', description="WBS 10.3: Test Planning.")
    test_assets: Optional[TestAssets] = Field(default=None, alias='TestAssets', description="WBS 10.4: Test Assets.")
    test_operations: Optional[TestOperations] = Field(default=None, alias='TestOperations', description="WBS 10.5: Test Operations.")
    test_instrumentation: Optional[TestInstrumentation] = Field(default=None, alias='TestInstrumentation', description="WBS 10.6: Test Instrumentation.")
    test_data_management: Optional[TestDataManagement] = Field(default=None, alias='TestDataManagement', description="WBS 10.7: Test Data Management.")
    test_facilities: Optional[TestFacilities] = Field(default=None, alias='TestFacilities', description="WBS 10.8: Test Facilities.")


class Sustainment(MSoSANode):
    """WBS 11.0: SUSTAINMENT (Level 1, SUSTAINMENT)."""

    wbs_no: str = Field(default='11.0', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='SUSTAINMENT', description="WBS element name.")
    wbs_level: int = Field(default=1, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default='1.14', description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    maintenance_planning: Optional[MaintenancePlanning] = Field(default=None, alias='MaintenancePlanning', description="WBS 11.1: Maintenance Planning.")
    supply_support: Optional[SupplySupport] = Field(default=None, alias='SupplySupport', description="WBS 11.2: Supply Support.")
    support_equipment_sust: Optional[SupportEquipmentSust] = Field(default=None, alias='SupportEquipmentSust', description="WBS 11.3: Support Equipment (Sust).")
    technical_data: Optional[TechnicalData] = Field(default=None, alias='TechnicalData', description="WBS 11.4: Technical Data.")
    training_sust: Optional[TrainingSust] = Field(default=None, alias='TrainingSust', description="WBS 11.5: Training (Sust).")
    manpower_personnel: Optional[ManpowerPersonnel] = Field(default=None, alias='ManpowerPersonnel', description="WBS 11.6: Manpower & Personnel.")
    facilities_sust: Optional[FacilitiesSust] = Field(default=None, alias='FacilitiesSust', description="WBS 11.7: Facilities (Sust).")
    phs_t: Optional[PhsT] = Field(default=None, alias='PhsT', description="WBS 11.8: PHS&T.")
    cmms: Optional[Cmms] = Field(default=None, alias='Cmms', description="WBS 11.9: CMMS.")
    cls: Optional[CLS] = Field(default=None, alias='CLS', description="WBS 11.10: CLS.")


class ProductionSystem(MSoSANode):
    """WBS 4.0: PRODUCTION SYSTEM (Level 1, PRODUCTION)."""

    wbs_no: str = Field(default='4.0', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='PRODUCTION SYSTEM', description="WBS element name.")
    wbs_level: int = Field(default=1, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    manufacturing_operations: Optional[ManufacturingOperations] = Field(default=None, alias='ManufacturingOperations', description="WBS 4.1: Manufacturing Operations.")
    quality_assurance: Optional[QualityAssurance] = Field(default=None, alias='QualityAssurance', description="WBS 4.2: Quality Assurance.")
    production_tooling: Optional[ProductionTooling] = Field(default=None, alias='ProductionTooling', description="WBS 4.3: Production Tooling.")
    manufacturing_facilities_prep: Optional[ManufacturingFacilitiesPrep] = Field(default=None, alias='ManufacturingFacilitiesPrep', description="WBS 4.4: Manufacturing Facilities Prep.")
    initial_spares: Optional[InitialSpares] = Field(default=None, alias='InitialSpares', description="WBS 4.5: Initial Spares.")
    production_engineering: Optional[ProductionEngineering] = Field(default=None, alias='ProductionEngineering', description="WBS 4.6: Production Engineering.")
    supply_chain_management: Optional[SupplyChainManagement] = Field(default=None, alias='SupplyChainManagement', description="WBS 4.7: Supply Chain Management.")


class Training(MSoSANode):
    """WBS 5.0: TRAINING (Level 1, TRAINING)."""

    wbs_no: str = Field(default='5.0', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='TRAINING', description="WBS element name.")
    wbs_level: int = Field(default=1, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default='1.9', description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    training_equipment: Optional[TrainingEquipment] = Field(default=None, alias='TrainingEquipment', description="WBS 5.1: Training Equipment.")
    training_services: Optional[TrainingServices] = Field(default=None, alias='TrainingServices', description="WBS 5.2: Training Services.")
    training_facilities: Optional[TrainingFacilities] = Field(default=None, alias='TrainingFacilities', description="WBS 5.3: Training Facilities.")
    training_data_products: Optional[TrainingDataProducts] = Field(default=None, alias='TrainingDataProducts', description="WBS 5.4: Training Data Products.")
    courseware: Optional[Courseware] = Field(default=None, alias='Courseware', description="WBS 5.5: Courseware.")
    training_systems_integration: Optional[TrainingSystemsIntegration] = Field(default=None, alias='TrainingSystemsIntegration', description="WBS 5.6: Training Systems Integration.")


class SupportEquipment(MSoSANode):
    """WBS 6.0: SUPPORT EQUIPMENT (Level 1, SUPPORT EQUIP)."""

    wbs_no: str = Field(default='6.0', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='SUPPORT EQUIPMENT', description="WBS element name.")
    wbs_level: int = Field(default=1, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default='1.11', description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    org_level_se: Optional[OrgLevelSE] = Field(default=None, alias='OrgLevelSE', description="WBS 6.1: Org-Level SE.")
    intermediate_level_se: Optional[IntermediateLevelSE] = Field(default=None, alias='IntermediateLevelSE', description="WBS 6.2: Intermediate-Level SE.")
    depot_level_se: Optional[DepotLevelSE] = Field(default=None, alias='DepotLevelSE', description="WBS 6.3: Depot-Level SE.")
    common_se: Optional[CommonSE] = Field(default=None, alias='CommonSE', description="WBS 6.4: Common SE.")
    peculiar_se: Optional[PeculiarSE] = Field(default=None, alias='PeculiarSE', description="WBS 6.5: Peculiar SE.")
    tmde: Optional[Tmde] = Field(default=None, alias='Tmde', description="WBS 6.6: TMDE.")
    se_integration: Optional[SEIntegration] = Field(default=None, alias='SEIntegration', description="WBS 6.7: SE Integration.")


class Facilities(MSoSANode):
    """WBS 7.0: FACILITIES (Level 1, FACILITIES)."""

    wbs_no: str = Field(default='7.0', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='FACILITIES', description="WBS element name.")
    wbs_level: int = Field(default=1, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default='1.15', description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    contractor_facilities: Optional[ContractorFacilities] = Field(default=None, alias='ContractorFacilities', description="WBS 7.1: Contractor Facilities.")
    government_facilities: Optional[GovernmentFacilities] = Field(default=None, alias='GovernmentFacilities', description="WBS 7.2: Government Facilities.")
    flight_test_facilities: Optional[FlightTestFacilities] = Field(default=None, alias='FlightTestFacilities', description="WBS 7.3: Flight Test Facilities.")
    manufacturing_facilities: Optional[ManufacturingFacilities] = Field(default=None, alias='ManufacturingFacilities', description="WBS 7.4: Manufacturing Facilities.")
    maintenance_overhaul_facilities: Optional[MaintenanceOverhaulFacilities] = Field(default=None, alias='MaintenanceOverhaulFacilities', description="WBS 7.5: Maintenance & Overhaul Facilities.")
    facilities_infrastructure: Optional[FacilitiesInfrastructure] = Field(default=None, alias='FacilitiesInfrastructure', description="WBS 7.6: Facilities Infrastructure.")
    facilities_management: Optional[FacilitiesManagement] = Field(default=None, alias='FacilitiesManagement', description="WBS 7.7: Facilities Management.")


class ProgramManagement(MSoSANode):
    """WBS 8.0: PROGRAM MANAGEMENT (Level 1, PROG MGMT)."""

    wbs_no: str = Field(default='8.0', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='PROGRAM MANAGEMENT', description="WBS element name.")
    wbs_level: int = Field(default=1, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default='1.7', description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    program_office: Optional[ProgramOffice] = Field(default=None, alias='ProgramOffice', description="WBS 8.1: Program Office.")
    contracts_management: Optional[ContractsManagement] = Field(default=None, alias='ContractsManagement', description="WBS 8.2: Contracts Management.")
    subcontract_management: Optional[SubcontractManagement] = Field(default=None, alias='SubcontractManagement', description="WBS 8.3: Subcontract Management.")
    configuration_management: Optional[ConfigurationManagement] = Field(default=None, alias='ConfigurationManagement', description="WBS 8.4: Configuration Management.")
    data_management: Optional[DataManagement] = Field(default=None, alias='DataManagement', description="WBS 8.5: Data Management.")
    risk_management: Optional[RiskManagement] = Field(default=None, alias='RiskManagement', description="WBS 8.6: Risk Management.")
    financial_management: Optional[FinancialManagement] = Field(default=None, alias='FinancialManagement', description="WBS 8.7: Financial Management.")
    schedule_management: Optional[ScheduleManagement] = Field(default=None, alias='ScheduleManagement', description="WBS 8.8: Schedule Management.")
    security_management: Optional[SecurityManagement] = Field(default=None, alias='SecurityManagement', description="WBS 8.9: Security Management.")


class SystemsEngineering(MSoSANode):
    """WBS 9.0: SYSTEMS ENGINEERING (Level 1, SYS ENG)."""

    wbs_no: str = Field(default='9.0', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='SYSTEMS ENGINEERING', description="WBS element name.")
    wbs_level: int = Field(default=1, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default='1.6', description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")
    se_management: Optional[SEManagement] = Field(default=None, alias='SEManagement', description="WBS 9.1: SE Management.")
    requirements_engineering: Optional[RequirementsEngineering] = Field(default=None, alias='RequirementsEngineering', description="WBS 9.2: Requirements Engineering.")
    architecture_design: Optional[ArchitectureDesign] = Field(default=None, alias='ArchitectureDesign', description="WBS 9.3: Architecture & Design.")
    interface_management: Optional[InterfaceManagement] = Field(default=None, alias='InterfaceManagement', description="WBS 9.4: Interface Management.")
    specialty_engineering: Optional[SpecialtyEngineering] = Field(default=None, alias='SpecialtyEngineering', description="WBS 9.5: Specialty Engineering.")
    ils_engineering: Optional[ILSEngineering] = Field(default=None, alias='ILSEngineering', description="WBS 9.6: ILS Engineering.")
    modeling_simulation: Optional[ModelingSimulation] = Field(default=None, alias='ModelingSimulation', description="WBS 9.7: Modeling & Simulation.")
    se_technical_reviews: Optional[SETechnicalReviews] = Field(default=None, alias='SETechnicalReviews', description="WBS 9.8: SE Technical Reviews.")


__all__ = [
    "AIL",
    "ATEController",
    "ATEStation",
    "ActuatorInstallation",
    "ActuatorIntegration",
    "ActuatorLeakTest",
    "ActuatorSealKit",
    "AirborneInstrumentation",
    "AircraftUniqueAccessEquip",
    "AirframeIetm",
    "AlignmentShimming",
    "AnalyticalFlutterPrediction",
    "AnechoicChamber",
    "AntennaPointingSystem",
    "AntennaSystems",
    "ArchitectureDesign",
    "Assembly",
    "AssemblyJigs",
    "AssessmentModules",
    "AutomatedAssemblyLine",
    "AutomaticTestEquipment",
    "AvionicsFmea",
    "AvionicsIetm",
    "AvionicsIntegrationTesting",
    "AvionicsSystemTestSet",
    "AvionicsTrainers",
    "BcwsEstablishment",
    "BoardTest",
    "BudgetManagement",
    "BudgetSpread",
    "CAPDevelopment",
    "CBT",
    "CCB",
    "CLS",
    "CLSContractMgmt",
    "CLSDataAnalytics",
    "CLSPerformanceMgmt",
    "CPMAnalysis",
    "CRMTrainers",
    "CleanRoom",
    "Cmms",
    "CockpitModule",
    "CommandControlSystems",
    "CommonSE",
    "CompositeFabrication",
    "CompressedAirGas",
    "ConfigIdentification",
    "ConfigStatusAccounting",
    "ConfigVerification",
    "ConfigurationManagement",
    "Consumables",
    "ContainerDesign",
    "ContainerStructure",
    "ContainerStructureStructuralAnalysis",
    "ContractorFacilities",
    "ContractsManagement",
    "ControlAccountPlanning",
    "CorrosionPrevention",
    "CostEstimating",
    "Courseware",
    "CoursewareIetm",
    "CushioningSystem",
    "CybersecurityTesting",
    "DMM",
    "DMMCalibration",
    "DataAcquisition",
    "DataAuthoring",
    "DataManagement",
    "DataReduction",
    "DemandForecasting",
    "DepotLevelSE",
    "DeputyPM",
    "DerivedRequirements",
    "DiagnosticSoftware",
    "DigitalTwin",
    "DiscrepancyResolution",
    "DropTestAnalysis",
    "DtE",
    "ECPDisposition",
    "ESSCodeAssignment",
    "EVM",
    "EWSystemTestSet",
    "EjectionSeatHandlingEquip",
    "ElectricalPowerInfra",
    "EmcEmi",
    "EngineeringDrawings",
    "EnvelopeExpansion",
    "EnvironmentalHazmatSystems",
    "EnvironmentalTesting",
    "EssentialityCoding",
    "ExpendableContainer",
    "FCAExecution",
    "FCAPCAAudits",
    "FCAPlanning",
    "FCCFmeaWorksheet",
    "FCSSoftwareIntegration",
    "FTVs",
    "Fabrication",
    "Facilities",
    "FacilitiesInfrastructure",
    "FacilitiesManagement",
    "FacilitiesSust",
    "FadecFmeaWorksheet",
    "FastenerInstallation",
    "FatigueCriticalStructureList",
    "FatigueTestArticle",
    "FinancialManagement",
    "FirstArticleInspection",
    "FirstFlight",
    "FlightControlRig",
    "FlightTestFacilities",
    "FlightTestRamp",
    "FlightTesting",
    "FltcSoftwareLoad",
    "FlutterModelValidation",
    "FlutterTesting",
    "Fmea",
    "Fmeca",
    "FoamCompressionTest",
    "FoamQualification",
    "FullFlightSimulator",
    "FunctionalConfigAudit",
    "FuselageAssemblyJig",
    "FuselageJoin",
    "GPUCardInstallation",
    "GPUCluster",
    "GovernmentFacilities",
    "GraphicDevelopment",
    "GroundInstrumentation",
    "GroundPowerUnits",
    "GroundTestArticles",
    "GroundTestComplex",
    "GroundTesting",
    "HazmatHandling",
    "HiLokFastenerTorque",
    "HumanFactors",
    "HydraulicActuatorAssy",
    "HydraulicRig",
    "ILSEngineering",
    "IMSDevelopment",
    "IPB",
    "IPTCoordination",
    "ITNetworkInfra",
    "Ietm",
    "IetmContentDevelopment",
    "IetmValidation",
    "ImageGenerator",
    "InitialFlightTest",
    "InitialSpares",
    "InitialSparesList",
    "InspectionPlans",
    "InstrumentationCal",
    "InstrumentedRange",
    "Instruments",
    "Integration",
    "InterfaceBoards",
    "InterfaceManagement",
    "IntermediateLevelSE",
    "InventoryManagement",
    "IronBird",
    "JigStructure",
    "L1ReqMapping",
    "L2ReqAllocation",
    "LaserTrackerMeasurement",
    "LocatingPins",
    "MAC",
    "MSG3Analysis",
    "MSG3AnalysisStructuralAnalysis",
    "MachineShop",
    "MaintainabilityEng",
    "MaintenanceOverhaulFacilities",
    "MaintenancePlan",
    "MaintenancePlanning",
    "MaintenanceStands",
    "MaintenanceTrainers",
    "MajorAirframeAssembly",
    "ManpowerPersonnel",
    "ManufacturingFacilities",
    "ManufacturingFacilitiesPrep",
    "ManufacturingOperations",
    "MassProperties",
    "MissionEssentialCodes",
    "MissionReqAnalysis",
    "MissionSystemTestSets",
    "ModelingSimulation",
    "MotionPlatform",
    "NCRManagement",
    "NCTooling",
    "ObsolescenceMgmt",
    "OrgLevelSE",
    "Oscilloscope",
    "OtE",
    "PBLMetrics",
    "PMOffice",
    "PackagingSpecs",
    "PaintFinish",
    "PaintFinishFacility",
    "PartTaskTrainers",
    "PeculiarInterfaceAdapters",
    "PeculiarSE",
    "PhasedBudgetEntry",
    "PhsT",
    "PhysicalConfigAudit",
    "PhysicsBasedModels",
    "PinCMMCheck",
    "PinQualification",
    "PortableMaintenanceAids",
    "PreFlightReadiness",
    "ProductionAcceptanceTest",
    "ProductionEngineering",
    "ProductionSystem",
    "ProductionTooling",
    "ProgramControl",
    "ProgramManagement",
    "ProgramOffice",
    "ProgramReviews",
    "PropulsionFmea",
    "PropulsionTesting",
    "QualTestRecords",
    "QualityAssurance",
    "RCSRange",
    "RSOConsole",
    "RTM",
    "RTMPopulation",
    "RTMToolSetup",
    "RVM",
    "RangeControlFacility",
    "RangeSafetySystems",
    "RbdFta",
    "ReliabilityEng",
    "RepairCycleMgmt",
    "ReplenishmentSpares",
    "RequirementsEngineering",
    "RequirementsVerificationReview",
    "ReusableContainer",
    "RiskManagement",
    "SEIntegration",
    "SEManagement",
    "SETechnicalReviews",
    "SOFReviewMeeting",
    "SPC",
    "SRS",
    "SSIIdentification",
    "SafetyEngMILSTD882",
    "ScheduleBaseline",
    "ScheduleManagement",
    "ScheduleRiskAnalysis",
    "ScheduledMaintTasks",
    "ScopeProbeCal",
    "ScriptValidation",
    "SecurityManagement",
    "ServicingEquipment",
    "SignificantStructuralItems",
    "SimulationIntegration",
    "SimulationScenarios",
    "SoftwareTesting",
    "SoftwareVersionVerification",
    "SparesProvisioning",
    "SpecialTooling",
    "SpecialtyEngineering",
    "StaticTestArticle",
    "StatisticalDemandModel",
    "SteelWeldment",
    "StorageConditions",
    "StructuralAnalysis",
    "StructuralTesting",
    "SubcontractManagement",
    "SubsystemFmea",
    "SubsystemReqLink",
    "SupplyChainManagement",
    "SupplySupport",
    "SupportEquipment",
    "SupportEquipmentSust",
    "Sustainment",
    "SysPPTaskSelection",
    "SystemFmea",
    "SystemsEngineering",
    "SystemsInstallation",
    "SystemsPowerplantAnalysis",
    "TaskCardAuthoring",
    "TaskIntervalDetermination",
    "TechOrders",
    "TechnicalData",
    "TelemetryGroundStation",
    "TelemetrySystems",
    "TestAssets",
    "TestDataManagement",
    "TestEvaluation",
    "TestFacilities",
    "TestInstrumentation",
    "TestOperations",
    "TestPlanning",
    "TestProcedureReference",
    "TestRack",
    "TestReports",
    "TestScripts",
    "TestSetHardware",
    "TestSetSoftware",
    "TimePhasedBudget",
    "Tmde",
    "ToolConfig",
    "ToolingMaintenance",
    "ToolingQualification",
    "TowBars",
    "TrackingAntenna",
    "Training",
    "TrainingDataProducts",
    "TrainingEquipment",
    "TrainingFacilities",
    "TrainingServices",
    "TrainingSust",
    "TrainingSystemsIntegration",
    "TransportPlanning",
    "UnscheduledMaint",
    "VarianceAnalysis",
    "VerificationMethodAssignment",
    "VerificationStatusMatrixUpdate",
    "VirtualPrototyping",
    "VisualSystem",
    "WPAuthorizationDocs",
    "Wbs3DModelRendering",
    "Wbs6DOFActuators",
    "WeaponsTrainers",
    "WeibullFailureAnalysis",
    "WeldInspection",
    "WheelTireEquipment",
    "WingAssemblyJig",
    "WingMate",
    "WiringDiagrams",
    "WorkPackageDefinition",
    "XMLSchemaTagging",
]
