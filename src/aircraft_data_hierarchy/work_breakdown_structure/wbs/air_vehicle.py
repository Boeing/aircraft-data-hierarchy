"""Auto-generated WBS models for 1.0 AIR VEHICLE. Do not edit manually; run scripts/generate_wbs_models.py."""

from __future__ import annotations

from typing import Optional
from pydantic import Field

from ..msosa_node import MSoSANode, NodeKind

class MainFrameMachining(MSoSANode):
    """WBS 1.1.1.1.1.1.1: Main Frame Machining (Level 7, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.1.1.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Main Frame Machining', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='process_work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G04_FUSELAGE', description="SAWE RP A-8 weight group.")


class FrameAssemblyJoining(MSoSANode):
    """WBS 1.1.1.1.1.1.2: Frame Assembly & Joining (Level 7, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.1.1.1.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Frame Assembly & Joining', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='process_work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G04_FUSELAGE', description="SAWE RP A-8 weight group.")


class PlyScheduleCutting(MSoSANode):
    """WBS 1.1.2.1.1.1.1: Ply Schedule Cutting (Level 7, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.2.1.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Ply Schedule Cutting', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='process_work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class AutoclaveCure(MSoSANode):
    """WBS 1.1.2.1.1.1.2: Autoclave Cure (Level 7, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.2.1.1.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Autoclave Cure', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='process_work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class BarrelMachining(MSoSANode):
    """WBS 1.1.5.1.1.1.1: Barrel Machining (Level 7, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.5.1.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Barrel Machining', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='process_work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class StrutSealing(MSoSANode):
    """WBS 1.1.5.1.1.1.2: Strut Sealing (Level 7, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.5.1.1.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Strut Sealing', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='process_work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class GCUPWBAssembly(MSoSANode):
    """WBS 1.3.2.1.2.1.1: GCU PWB Assembly (Level 7, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.3.2.1.2.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='GCU PWB Assembly', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='process_work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G13_ELECTRICAL', description="SAWE RP A-8 weight group.")


class GCUFirmwareModule(MSoSANode):
    """WBS 1.3.2.1.2.2.1: GCU Firmware Module (Level 7, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.3.2.1.2.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='GCU Firmware Module', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G13_ELECTRICAL', description="SAWE RP A-8 weight group.")


class PrimaryFrames(MSoSANode):
    """WBS 1.1.1.1.1.1: Primary Frames (Level 6, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.1.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Primary Frames', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G04_FUSELAGE', description="SAWE RP A-8 weight group.")
    main_frame_machining: Optional[MainFrameMachining] = Field(default=None, alias='MainFrameMachining', description="WBS 1.1.1.1.1.1.1: Main Frame Machining.")
    frame_assembly_joining: Optional[FrameAssemblyJoining] = Field(default=None, alias='FrameAssemblyJoining', description="WBS 1.1.1.1.1.1.2: Frame Assembly & Joining.")


class SkinPanels(MSoSANode):
    """WBS 1.1.1.1.1.2: Skin Panels (Level 6, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.1.1.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Skin Panels', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class CompositeLayup(MSoSANode):
    """WBS 1.1.2.1.1.1: Composite Layup (Level 6, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.2.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Composite Layup', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='process_work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    ply_schedule_cutting: Optional[PlyScheduleCutting] = Field(default=None, alias='PlyScheduleCutting', description="WBS 1.1.2.1.1.1.1: Ply Schedule Cutting.")
    autoclave_cure: Optional[AutoclaveCure] = Field(default=None, alias='AutoclaveCure', description="WBS 1.1.2.1.1.1.2: Autoclave Cure.")


class ResinInfusion(MSoSANode):
    """WBS 1.1.2.1.1.2: Resin Infusion (Level 6, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.2.1.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Resin Infusion', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='process_work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class OleoStrut(MSoSANode):
    """WBS 1.1.5.1.1.1: Oleo Strut (Level 6, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.5.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Oleo Strut', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G05_ALIGHTING_GEAR', description="SAWE RP A-8 weight group.")
    barrel_machining: Optional[BarrelMachining] = Field(default=None, alias='BarrelMachining', description="WBS 1.1.5.1.1.1.1: Barrel Machining.")
    strut_sealing: Optional[StrutSealing] = Field(default=None, alias='StrutSealing', description="WBS 1.1.5.1.1.1.2: Strut Sealing.")


class DragBrace(MSoSANode):
    """WBS 1.1.5.1.1.2: Drag Brace (Level 6, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.5.1.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Drag Brace', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G05_ALIGHTING_GEAR', description="SAWE RP A-8 weight group.")


class GCUHardware(MSoSANode):
    """WBS 1.3.2.1.2.1: GCU Hardware (Level 6, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.3.2.1.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='GCU Hardware', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G13_ELECTRICAL', description="SAWE RP A-8 weight group.")
    gcu_pwb_assembly: Optional[GCUPWBAssembly] = Field(default=None, alias='GCUPWBAssembly', description="WBS 1.3.2.1.2.1.1: GCU PWB Assembly.")


class GCUSoftware(MSoSANode):
    """WBS 1.3.2.1.2.2: GCU Software (Level 6, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.3.2.1.2.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='GCU Software', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G13_ELECTRICAL', description="SAWE RP A-8 weight group.")
    gcu_firmware_module: Optional[GCUFirmwareModule] = Field(default=None, alias='GCUFirmwareModule', description="WBS 1.3.2.1.2.2.1: GCU Firmware Module.")


class FwdFuselageStructure(MSoSANode):
    """WBS 1.1.1.1.1: Fwd Fuselage Structure (Level 5, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Fwd Fuselage Structure', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G04_FUSELAGE', description="SAWE RP A-8 weight group.")
    primary_frames: Optional[PrimaryFrames] = Field(default=None, alias='PrimaryFrames', description="WBS 1.1.1.1.1.1: Primary Frames.")
    skin_panels: Optional[SkinPanels] = Field(default=None, alias='SkinPanels', description="WBS 1.1.1.1.1.2: Skin Panels.")


class FwdPressureBulkhead(MSoSANode):
    """WBS 1.1.1.1.2: Fwd Pressure Bulkhead (Level 5, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.1.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Fwd Pressure Bulkhead', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G04_FUSELAGE', description="SAWE RP A-8 weight group.")


class UpperSkin(MSoSANode):
    """WBS 1.1.2.1.1: Upper Skin (Level 5, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.2.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Upper Skin', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    composite_layup: Optional[CompositeLayup] = Field(default=None, alias='CompositeLayup', description="WBS 1.1.2.1.1.1: Composite Layup.")
    resin_infusion: Optional[ResinInfusion] = Field(default=None, alias='ResinInfusion', description="WBS 1.1.2.1.1.2: Resin Infusion.")


class LowerSkin(MSoSANode):
    """WBS 1.1.2.1.2: Lower Skin (Level 5, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.2.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Lower Skin', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class Spars(MSoSANode):
    """WBS 1.1.2.1.3: Spars (Level 5, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.2.1.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Spars', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class MLGStrut(MSoSANode):
    """WBS 1.1.5.1.1: MLG Strut (Level 5, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.5.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='MLG Strut', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G05_ALIGHTING_GEAR', description="SAWE RP A-8 weight group.")
    oleo_strut: Optional[OleoStrut] = Field(default=None, alias='OleoStrut', description="WBS 1.1.5.1.1.1: Oleo Strut.")
    drag_brace: Optional[DragBrace] = Field(default=None, alias='DragBrace', description="WBS 1.1.5.1.1.2: Drag Brace.")


class MLGActuator(MSoSANode):
    """WBS 1.1.5.1.2: MLG Actuator (Level 5, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.5.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='MLG Actuator', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G05_ALIGHTING_GEAR', description="SAWE RP A-8 weight group.")


class ACGenerators(MSoSANode):
    """WBS 1.3.2.1.1: AC Generators (Level 5, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.3.2.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='AC Generators', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G13_ELECTRICAL', description="SAWE RP A-8 weight group.")


class GeneratorControlUnits(MSoSANode):
    """WBS 1.3.2.1.2: Generator Control Units (Level 5, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.3.2.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Generator Control Units', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G13_ELECTRICAL', description="SAWE RP A-8 weight group.")
    gcu_hardware: Optional[GCUHardware] = Field(default=None, alias='GCUHardware', description="WBS 1.3.2.1.2.1: GCU Hardware.")
    gcu_software: Optional[GCUSoftware] = Field(default=None, alias='GCUSoftware', description="WBS 1.3.2.1.2.2: GCU Software.")


class ForwardFuselage(MSoSANode):
    """WBS 1.1.1.1: Forward Fuselage (Level 4, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Forward Fuselage', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G04_FUSELAGE', description="SAWE RP A-8 weight group.")
    fwd_fuselage_structure: Optional[FwdFuselageStructure] = Field(default=None, alias='FwdFuselageStructure', description="WBS 1.1.1.1.1: Fwd Fuselage Structure.")
    fwd_pressure_bulkhead: Optional[FwdPressureBulkhead] = Field(default=None, alias='FwdPressureBulkhead', description="WBS 1.1.1.1.2: Fwd Pressure Bulkhead.")


class CenterFuselage(MSoSANode):
    """WBS 1.1.1.2: Center Fuselage (Level 4, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Center Fuselage', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G04_FUSELAGE', description="SAWE RP A-8 weight group.")


class AftFuselage(MSoSANode):
    """WBS 1.1.1.3: Aft Fuselage (Level 4, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.1.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Aft Fuselage', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G04_FUSELAGE', description="SAWE RP A-8 weight group.")


class WingBox(MSoSANode):
    """WBS 1.1.2.1: Wing Box (Level 4, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Wing Box', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G01_WING', description="SAWE RP A-8 weight group.")
    upper_skin: Optional[UpperSkin] = Field(default=None, alias='UpperSkin', description="WBS 1.1.2.1.1: Upper Skin.")
    lower_skin: Optional[LowerSkin] = Field(default=None, alias='LowerSkin', description="WBS 1.1.2.1.2: Lower Skin.")
    spars: Optional[Spars] = Field(default=None, alias='Spars', description="WBS 1.1.2.1.3: Spars.")


class LeadingEdge(MSoSANode):
    """WBS 1.1.2.2: Leading Edge (Level 4, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.2.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Leading Edge', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class TrailingEdge(MSoSANode):
    """WBS 1.1.2.3: Trailing Edge (Level 4, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.2.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Trailing Edge', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class Winglet(MSoSANode):
    """WBS 1.1.2.4: Winglet (Level 4, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.2.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Winglet', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G01_WING', description="SAWE RP A-8 weight group.")


class HorizontalStabilizer(MSoSANode):
    """WBS 1.1.3.1: Horizontal Stabilizer (Level 4, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.3.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Horizontal Stabilizer', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='sawe_substructure', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G03_EMPENNAGE', description="SAWE RP A-8 weight group.")


class VerticalStabilizer(MSoSANode):
    """WBS 1.1.3.2: Vertical Stabilizer (Level 4, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.3.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Vertical Stabilizer', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='sawe_substructure', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G03_EMPENNAGE', description="SAWE RP A-8 weight group.")


class Canard(MSoSANode):
    """WBS 1.1.3.3: Canard (Level 4, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.3.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Canard', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='sawe_substructure', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G03_EMPENNAGE', description="SAWE RP A-8 weight group.")


class BasicStructure(MSoSANode):
    """WBS 1.1.4.1: Basic Structure (Level 4, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.4.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Basic Structure', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='sawe_substructure', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G06_ENGINE_SECTION_NACELLE', description="SAWE RP A-8 weight group.")


class SecondaryStructure(MSoSANode):
    """WBS 1.1.4.2: Secondary Structure (Level 4, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.4.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Secondary Structure', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='sawe_substructure', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G06_ENGINE_SECTION_NACELLE', description="SAWE RP A-8 weight group.")


class MainLG(MSoSANode):
    """WBS 1.1.5.1: Main LG (Level 4, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.5.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Main LG', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G05_ALIGHTING_GEAR', description="SAWE RP A-8 weight group.")
    mlg_strut: Optional[MLGStrut] = Field(default=None, alias='MLGStrut', description="WBS 1.1.5.1.1: MLG Strut.")
    mlg_actuator: Optional[MLGActuator] = Field(default=None, alias='MLGActuator', description="WBS 1.1.5.1.2: MLG Actuator.")


class NoseLG(MSoSANode):
    """WBS 1.1.5.2: Nose LG (Level 4, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.5.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Nose LG', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G05_ALIGHTING_GEAR', description="SAWE RP A-8 weight group.")


class PrimaryGeneration(MSoSANode):
    """WBS 1.3.2.1: Primary Generation (Level 4, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.3.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Primary Generation', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    ac_generators: Optional[ACGenerators] = Field(default=None, alias='ACGenerators', description="WBS 1.3.2.1.1: AC Generators.")
    generator_control_units: Optional[GeneratorControlUnits] = Field(default=None, alias='GeneratorControlUnits', description="WBS 1.3.2.1.2: Generator Control Units.")


class SecondaryPower(MSoSANode):
    """WBS 1.3.2.2: Secondary Power (Level 4, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.3.2.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Secondary Power', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G13_ELECTRICAL', description="SAWE RP A-8 weight group.")


class PowerDistribution(MSoSANode):
    """WBS 1.3.2.3: Power Distribution (Level 4, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.3.2.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Power Distribution', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G13_ELECTRICAL', description="SAWE RP A-8 weight group.")


class Fuselage(MSoSANode):
    """WBS 1.1.1: Fuselage (Level 3, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Fuselage', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default='1.2.2.2', description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G04_FUSELAGE', description="SAWE RP A-8 weight group.")
    forward_fuselage: Optional[ForwardFuselage] = Field(default=None, alias='ForwardFuselage', description="WBS 1.1.1.1: Forward Fuselage.")
    center_fuselage: Optional[CenterFuselage] = Field(default=None, alias='CenterFuselage', description="WBS 1.1.1.2: Center Fuselage.")
    aft_fuselage: Optional[AftFuselage] = Field(default=None, alias='AftFuselage', description="WBS 1.1.1.3: Aft Fuselage.")


class FurnishingsAndEquipment(MSoSANode):
    """WBS 1.1.10: Furnishings and Equipment (Level 3, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.10', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Furnishings and Equipment', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='sawe_substructure', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G16_FURNISHINGS_EQUIPMENT', description="SAWE RP A-8 weight group.")


class LoadAndHandling(MSoSANode):
    """WBS 1.1.11: Load and Handling (Level 3, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.11', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Load and Handling', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='sawe_substructure', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G19_LOAD_AND_HANDLING', description="SAWE RP A-8 weight group.")


class Wing(MSoSANode):
    """WBS 1.1.2: Wing (Level 3, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Wing', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default='1.2.2.3', description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G01_WING', description="SAWE RP A-8 weight group.")
    wing_box: Optional[WingBox] = Field(default=None, alias='WingBox', description="WBS 1.1.2.1: Wing Box.")
    leading_edge: Optional[LeadingEdge] = Field(default=None, alias='LeadingEdge', description="WBS 1.1.2.2: Leading Edge.")
    trailing_edge: Optional[TrailingEdge] = Field(default=None, alias='TrailingEdge', description="WBS 1.1.2.3: Trailing Edge.")
    winglet: Optional[Winglet] = Field(default=None, alias='Winglet', description="WBS 1.1.2.4: Winglet.")


class Empennage(MSoSANode):
    """WBS 1.1.3: Empennage (Level 3, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Empennage', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default='1.2.2.4', description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G03_EMPENNAGE', description="SAWE RP A-8 weight group.")
    horizontal_stabilizer: Optional[HorizontalStabilizer] = Field(default=None, alias='HorizontalStabilizer', description="WBS 1.1.3.1: Horizontal Stabilizer.")
    vertical_stabilizer: Optional[VerticalStabilizer] = Field(default=None, alias='VerticalStabilizer', description="WBS 1.1.3.2: Vertical Stabilizer.")
    canard: Optional[Canard] = Field(default=None, alias='Canard', description="WBS 1.1.3.3: Canard.")


class NacellesPylons(MSoSANode):
    """WBS 1.1.4: Nacelles/Pylons (Level 3, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Nacelles/Pylons', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default='1.2.2.5', description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G06_ENGINE_SECTION_NACELLE', description="SAWE RP A-8 weight group.")
    basic_structure: Optional[BasicStructure] = Field(default=None, alias='BasicStructure', description="WBS 1.1.4.1: Basic Structure.")
    secondary_structure: Optional[SecondaryStructure] = Field(default=None, alias='SecondaryStructure', description="WBS 1.1.4.2: Secondary Structure.")


class LandingGear(MSoSANode):
    """WBS 1.1.5: Landing Gear (Level 3, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Landing Gear', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default='1.2.4.9', description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G05_ALIGHTING_GEAR', description="SAWE RP A-8 weight group.")
    main_lg: Optional[MainLG] = Field(default=None, alias='MainLG', description="WBS 1.1.5.1: Main LG.")
    nose_lg: Optional[NoseLG] = Field(default=None, alias='NoseLG', description="WBS 1.1.5.2: Nose LG.")


class FlightControlSurfaces(MSoSANode):
    """WBS 1.1.6: Flight Control Surfaces (Level 3, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.6', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Flight Control Surfaces', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G09_FLIGHT_CONTROLS', description="SAWE RP A-8 weight group.")


class DoorsAccessPanels(MSoSANode):
    """WBS 1.1.7: Doors/Access Panels (Level 3, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.7', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Doors/Access Panels', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G04_FUSELAGE', description="SAWE RP A-8 weight group.")


class Rotors(MSoSANode):
    """WBS 1.1.8: Rotors (Level 3, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.8', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Rotors', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='sawe_substructure', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G02_ROTOR', description="SAWE RP A-8 weight group.")


class AirInduction(MSoSANode):
    """WBS 1.1.9: Air Induction (Level 3, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1.9', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Air Induction', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='sawe_substructure', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G07_AIR_INDUCTION', description="SAWE RP A-8 weight group.")


class HydraulicSystem(MSoSANode):
    """WBS 1.3.1: Hydraulic System (Level 3, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.3.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Hydraulic System', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default='1.2.4.4', description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G12_HYDRAULIC_PNEUMATIC', description="SAWE RP A-8 weight group.")


class ElectricalPowerSystem(MSoSANode):
    """WBS 1.3.2: Electrical Power System (Level 3, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.3.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Electrical Power System', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default='1.2.4.5', description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G13_ELECTRICAL', description="SAWE RP A-8 weight group.")
    primary_generation: Optional[PrimaryGeneration] = Field(default=None, alias='PrimaryGeneration', description="WBS 1.3.2.1: Primary Generation.")
    secondary_power: Optional[SecondaryPower] = Field(default=None, alias='SecondaryPower', description="WBS 1.3.2.2: Secondary Power.")
    power_distribution: Optional[PowerDistribution] = Field(default=None, alias='PowerDistribution', description="WBS 1.3.2.3: Power Distribution.")


class ECS(MSoSANode):
    """WBS 1.3.3: ECS (Level 3, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.3.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='ECS', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default='1.2.4.7', description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G17_ENVIRONMENTAL_CONTROL', description="SAWE RP A-8 weight group.")


class FireProtection(MSoSANode):
    """WBS 1.3.4: Fire Protection (Level 3, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.3.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Fire Protection', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G20_SPECIAL_EQUIPMENT', description="SAWE RP A-8 weight group.")


class APU(MSoSANode):
    """WBS 1.3.5: APU (Level 3, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.3.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='APU', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default='1.2.4.3', description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G10_AUXILIARY_POWER', description="SAWE RP A-8 weight group.")


class Airframe(MSoSANode):
    """WBS 1.1: Airframe (Level 2, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Airframe', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default='1.2.2', description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G04_FUSELAGE', description="SAWE RP A-8 weight group.")
    fuselage: Optional[Fuselage] = Field(default=None, alias='Fuselage', description="WBS 1.1.1: Fuselage.")
    wing: Optional[Wing] = Field(default=None, alias='Wing', description="WBS 1.1.2: Wing.")
    empennage: Optional[Empennage] = Field(default=None, alias='Empennage', description="WBS 1.1.3: Empennage.")
    nacelles_pylons: Optional[NacellesPylons] = Field(default=None, alias="Nacelle", description="WBS 1.1.4: Nacelles/Pylons (aliased to Nacelle for backward compatibility).")
    landing_gear: Optional[LandingGear] = Field(default=None, alias='LandingGear', description="WBS 1.1.5: Landing Gear.")
    flight_control_surfaces: Optional[FlightControlSurfaces] = Field(default=None, alias='FlightControlSurfaces', description="WBS 1.1.6: Flight Control Surfaces.")
    doors_access_panels: Optional[DoorsAccessPanels] = Field(default=None, alias='DoorsAccessPanels', description="WBS 1.1.7: Doors/Access Panels.")
    rotors: Optional[Rotors] = Field(default=None, alias='Rotors', description="WBS 1.1.8: Rotors.")
    air_induction: Optional[AirInduction] = Field(default=None, alias='AirInduction', description="WBS 1.1.9: Air Induction.")
    furnishings_and_equipment: Optional[FurnishingsAndEquipment] = Field(default=None, alias='FurnishingsAndEquipment', description="WBS 1.1.10: Furnishings and Equipment.")
    load_and_handling: Optional[LoadAndHandling] = Field(default=None, alias='LoadAndHandling', description="WBS 1.1.11: Load and Handling.")


class PropulsionIntegration(MSoSANode):
    """WBS 1.2: Propulsion Integration (Level 2, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Propulsion Integration', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G08_PROPULSION', description="SAWE RP A-8 weight group.")
    propulsion_ref_wbs: Optional[str] = Field(default="3.0", description="Reference to authoritative 3.0 PROPULSION WBS branch.")


class VehicleSubsystems(MSoSANode):
    """WBS 1.3: Vehicle Subsystems (Level 2, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Vehicle Subsystems', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default='1.2.4', description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    hydraulic_system: Optional[HydraulicSystem] = Field(default=None, alias='HydraulicSystem', description="WBS 1.3.1: Hydraulic System.")
    electrical_power_system: Optional[ElectricalPowerSystem] = Field(default=None, alias='ElectricalPowerSystem', description="WBS 1.3.2: Electrical Power System.")
    ecs: Optional[ECS] = Field(default=None, alias='ECS', description="WBS 1.3.3: ECS.")
    fire_protection: Optional[FireProtection] = Field(default=None, alias='FireProtection', description="WBS 1.3.4: Fire Protection.")
    apu: Optional[APU] = Field(default=None, alias='APU', description="WBS 1.3.5: APU.")


class AvionicsIntegration(MSoSANode):
    """WBS 1.4: Avionics Integration (Level 2, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Avionics Integration', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")
    avionics_ref_wbs: Optional[str] = Field(default="2.0", description="Reference to authoritative 2.0 AVIONICS WBS branch.")


class AirVehicleSoftware(MSoSANode):
    """WBS 1.5: Air Vehicle Software (Level 2, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Air Vehicle Software', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class Survivability(MSoSANode):
    """WBS 1.6: Survivability (Level 2, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.6', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Survivability', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class AVSysEngIntegration(MSoSANode):
    """WBS 1.7: AV Sys Eng & Integration (Level 2, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.7', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='AV Sys Eng & Integration', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default='1.2.1', description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")


class AirVehicle(MSoSANode):
    """WBS 1.0: AIR VEHICLE (Level 1, AIR VEHICLE)."""

    wbs_no: str = Field(default='1.0', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='AIR VEHICLE', description="WBS element name.")
    wbs_level: int = Field(default=1, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default='1.2', description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default=None, description="SAWE RP A-8 weight group.")
    airframe: Optional[Airframe] = Field(default=None, alias='Airframe', description="WBS 1.1: Airframe.")
    propulsion_integration: Optional[PropulsionIntegration] = Field(default=None, alias='PropulsionIntegration', description="WBS 1.2: Propulsion Integration.")
    vehicle_subsystems: Optional[VehicleSubsystems] = Field(default=None, alias='VehicleSubsystems', description="WBS 1.3: Vehicle Subsystems.")
    avionics_integration: Optional[AvionicsIntegration] = Field(default=None, alias='AvionicsIntegration', description="WBS 1.4: Avionics Integration.")
    air_vehicle_software: Optional[AirVehicleSoftware] = Field(default=None, alias='AirVehicleSoftware', description="WBS 1.5: Air Vehicle Software.")
    survivability: Optional[Survivability] = Field(default=None, alias='Survivability', description="WBS 1.6: Survivability.")
    av_sys_eng_integration: Optional[AVSysEngIntegration] = Field(default=None, alias='AVSysEngIntegration', description="WBS 1.7: AV Sys Eng & Integration.")


__all__ = [
    "ACGenerators",
    "APU",
    "AVSysEngIntegration",
    "AftFuselage",
    "AirInduction",
    "AirVehicle",
    "AirVehicleSoftware",
    "Airframe",
    "AutoclaveCure",
    "AvionicsIntegration",
    "BarrelMachining",
    "BasicStructure",
    "Canard",
    "CenterFuselage",
    "CompositeLayup",
    "DoorsAccessPanels",
    "DragBrace",
    "ECS",
    "ElectricalPowerSystem",
    "Empennage",
    "FireProtection",
    "FlightControlSurfaces",
    "ForwardFuselage",
    "FrameAssemblyJoining",
    "FurnishingsAndEquipment",
    "Fuselage",
    "FwdFuselageStructure",
    "FwdPressureBulkhead",
    "GCUFirmwareModule",
    "GCUHardware",
    "GCUPWBAssembly",
    "GCUSoftware",
    "GeneratorControlUnits",
    "HorizontalStabilizer",
    "HydraulicSystem",
    "LandingGear",
    "LeadingEdge",
    "LoadAndHandling",
    "LowerSkin",
    "MLGActuator",
    "MLGStrut",
    "MainFrameMachining",
    "MainLG",
    "NacellesPylons",
    "NoseLG",
    "OleoStrut",
    "PlyScheduleCutting",
    "PowerDistribution",
    "PrimaryFrames",
    "PrimaryGeneration",
    "PropulsionIntegration",
    "ResinInfusion",
    "Rotors",
    "SecondaryPower",
    "SecondaryStructure",
    "SkinPanels",
    "Spars",
    "StrutSealing",
    "Survivability",
    "TrailingEdge",
    "UpperSkin",
    "VehicleSubsystems",
    "VerticalStabilizer",
    "Wing",
    "WingBox",
    "Winglet",
]
