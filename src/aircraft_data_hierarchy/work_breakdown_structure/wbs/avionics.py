"""Auto-generated WBS models for 2.0 AVIONICS. Do not edit manually; run scripts/generate_wbs_models.py."""

from __future__ import annotations

from typing import Optional
from pydantic import Field

from ..msosa_node import MSoSANode, NodeKind

class AccelCalibration(MSoSANode):
    """WBS 2.2.1.1.1.1.1: Accel Calibration (Level 7, AVIONICS)."""

    wbs_no: str = Field(default='2.2.1.1.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Accel Calibration', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='process_work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class RLGCavityAlignment(MSoSANode):
    """WBS 2.2.1.1.2.1.1: RLG Cavity Alignment (Level 7, AVIONICS)."""

    wbs_no: str = Field(default='2.2.1.1.2.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='RLG Cavity Alignment', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='process_work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class MmicDieAttach(MSoSANode):
    """WBS 2.4.1.2.1.1.1: MMIC Die Attach (Level 7, AVIONICS)."""

    wbs_no: str = Field(default='2.4.1.2.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='MMIC Die Attach', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='process_work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class FpgaFirmwareLoad(MSoSANode):
    """WBS 2.4.1.3.1.1.1: FPGA Firmware Load (Level 7, AVIONICS)."""

    wbs_no: str = Field(default='2.4.1.3.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='FPGA Firmware Load', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='process_work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class TWTHelixWinding(MSoSANode):
    """WBS 2.7.4.1.1.1.1: TWT Helix Winding (Level 7, AVIONICS)."""

    wbs_no: str = Field(default='2.7.4.1.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='TWT Helix Winding', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='process_work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class DDSClockCircuit(MSoSANode):
    """WBS 2.7.4.1.2.1.1: DDS Clock Circuit (Level 7, AVIONICS)."""

    wbs_no: str = Field(default='2.7.4.1.2.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='DDS Clock Circuit', description="WBS element name.")
    wbs_level: int = Field(default=7, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class MemsAccelAssembly(MSoSANode):
    """WBS 2.2.1.1.1.1: MEMS Accel Assembly (Level 6, AVIONICS)."""

    wbs_no: str = Field(default='2.2.1.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='MEMS Accel Assembly', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='process_work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")
    accel_calibration: Optional[AccelCalibration] = Field(default=None, alias='AccelCalibration', description="WBS 2.2.1.1.1.1.1: Accel Calibration.")


class RLGAssembly(MSoSANode):
    """WBS 2.2.1.1.2.1: RLG Assembly (Level 6, AVIONICS)."""

    wbs_no: str = Field(default='2.2.1.1.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='RLG Assembly', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='process_work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")
    rlg_cavity_alignment: Optional[RLGCavityAlignment] = Field(default=None, alias='RLGCavityAlignment', description="WBS 2.2.1.1.2.1.1: RLG Cavity Alignment.")


class GaAsMmic(MSoSANode):
    """WBS 2.4.1.2.1.1: GaAs MMIC (Level 6, AVIONICS)."""

    wbs_no: str = Field(default='2.4.1.2.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='GaAs MMIC', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")
    mmic_die_attach: Optional[MmicDieAttach] = Field(default=None, alias='MmicDieAttach', description="WBS 2.4.1.2.1.1.1: MMIC Die Attach.")


class FpgaModule(MSoSANode):
    """WBS 2.4.1.3.1.1: FPGA Module (Level 6, AVIONICS)."""

    wbs_no: str = Field(default='2.4.1.3.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='FPGA Module', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")
    fpga_firmware_load: Optional[FpgaFirmwareLoad] = Field(default=None, alias='FpgaFirmwareLoad', description="WBS 2.4.1.3.1.1.1: FPGA Firmware Load.")


class TWTAssembly(MSoSANode):
    """WBS 2.7.4.1.1.1: TWT Assembly (Level 6, AVIONICS)."""

    wbs_no: str = Field(default='2.7.4.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='TWT Assembly', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='process_work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")
    twt_helix_winding: Optional[TWTHelixWinding] = Field(default=None, alias='TWTHelixWinding', description="WBS 2.7.4.1.1.1.1: TWT Helix Winding.")


class DDSModule(MSoSANode):
    """WBS 2.7.4.1.2.1: DDS Module (Level 6, AVIONICS)."""

    wbs_no: str = Field(default='2.7.4.1.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='DDS Module', description="WBS element name.")
    wbs_level: int = Field(default=6, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")
    dds_clock_circuit: Optional[DDSClockCircuit] = Field(default=None, alias='DDSClockCircuit', description="WBS 2.7.4.1.2.1.1: DDS Clock Circuit.")


class Accelerometers(MSoSANode):
    """WBS 2.2.1.1.1: Accelerometers (Level 5, AVIONICS)."""

    wbs_no: str = Field(default='2.2.1.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Accelerometers', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")
    mems_accel_assembly: Optional[MemsAccelAssembly] = Field(default=None, alias='MemsAccelAssembly', description="WBS 2.2.1.1.1.1: MEMS Accel Assembly.")


class Gyroscopes(MSoSANode):
    """WBS 2.2.1.1.2: Gyroscopes (Level 5, AVIONICS)."""

    wbs_no: str = Field(default='2.2.1.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Gyroscopes', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")
    rlg_assembly: Optional[RLGAssembly] = Field(default=None, alias='RLGAssembly', description="WBS 2.2.1.1.2.1: RLG Assembly.")


class TRModuleAssembly(MSoSANode):
    """WBS 2.4.1.2.1: T/R Module Assembly (Level 5, AVIONICS)."""

    wbs_no: str = Field(default='2.4.1.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='T/R Module Assembly', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")
    gaas_mmic: Optional[GaAsMmic] = Field(default=None, alias='GaAsMmic', description="WBS 2.4.1.2.1.1: GaAs MMIC.")


class DSPBoard(MSoSANode):
    """WBS 2.4.1.3.1: DSP Board (Level 5, AVIONICS)."""

    wbs_no: str = Field(default='2.4.1.3.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='DSP Board', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")
    fpga_module: Optional[FpgaModule] = Field(default=None, alias='FpgaModule', description="WBS 2.4.1.3.1.1: FPGA Module.")


class HighPowerAmplifier(MSoSANode):
    """WBS 2.7.4.1.1: High-Power Amplifier (Level 5, AVIONICS)."""

    wbs_no: str = Field(default='2.7.4.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='High-Power Amplifier', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G13_ELECTRICAL', description="SAWE RP A-8 weight group.")
    twt_assembly: Optional[TWTAssembly] = Field(default=None, alias='TWTAssembly', description="WBS 2.7.4.1.1.1: TWT Assembly.")


class WaveformGenerator(MSoSANode):
    """WBS 2.7.4.1.2: Waveform Generator (Level 5, AVIONICS)."""

    wbs_no: str = Field(default='2.7.4.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Waveform Generator', description="WBS element name.")
    wbs_level: int = Field(default=5, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G13_ELECTRICAL', description="SAWE RP A-8 weight group.")
    dds_module: Optional[DDSModule] = Field(default=None, alias='DDSModule', description="WBS 2.7.4.1.2.1: DDS Module.")


class IMU(MSoSANode):
    """WBS 2.2.1.1: IMU (Level 4, AVIONICS)."""

    wbs_no: str = Field(default='2.2.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='IMU', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")
    accelerometers: Optional[Accelerometers] = Field(default=None, alias='Accelerometers', description="WBS 2.2.1.1.1: Accelerometers.")
    gyroscopes: Optional[Gyroscopes] = Field(default=None, alias='Gyroscopes', description="WBS 2.2.1.1.2: Gyroscopes.")


class NavProcessor(MSoSANode):
    """WBS 2.2.1.2: Nav Processor (Level 4, AVIONICS)."""

    wbs_no: str = Field(default='2.2.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Nav Processor', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class AntennaArray(MSoSANode):
    """WBS 2.4.1.1: Antenna Array (Level 4, AVIONICS)."""

    wbs_no: str = Field(default='2.4.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Antenna Array', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class TRModules(MSoSANode):
    """WBS 2.4.1.2: T/R Modules (Level 4, AVIONICS)."""

    wbs_no: str = Field(default='2.4.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='T/R Modules', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")
    t_r_module_assembly: Optional[TRModuleAssembly] = Field(default=None, alias='TRModuleAssembly', description="WBS 2.4.1.2.1: T/R Module Assembly.")


class SignalProcessor(MSoSANode):
    """WBS 2.4.1.3: Signal Processor (Level 4, AVIONICS)."""

    wbs_no: str = Field(default='2.4.1.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Signal Processor', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")
    dsp_board: Optional[DSPBoard] = Field(default=None, alias='DSPBoard', description="WBS 2.4.1.3.1: DSP Board.")


class JammingTransmitter(MSoSANode):
    """WBS 2.7.4.1: Jamming Transmitter (Level 4, AVIONICS)."""

    wbs_no: str = Field(default='2.7.4.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Jamming Transmitter', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")
    high_power_amplifier: Optional[HighPowerAmplifier] = Field(default=None, alias='HighPowerAmplifier', description="WBS 2.7.4.1.1: High-Power Amplifier.")
    waveform_generator: Optional[WaveformGenerator] = Field(default=None, alias='WaveformGenerator', description="WBS 2.7.4.1.2: Waveform Generator.")


class EWController(MSoSANode):
    """WBS 2.7.4.2: EW Controller (Level 4, AVIONICS)."""

    wbs_no: str = Field(default='2.7.4.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='EW Controller', description="WBS element name.")
    wbs_level: int = Field(default=4, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='work_package', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class VHFUHFRadio(MSoSANode):
    """WBS 2.1.1: VHF/UHF Radio (Level 3, AVIONICS)."""

    wbs_no: str = Field(default='2.1.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='VHF/UHF Radio', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class HFRadio(MSoSANode):
    """WBS 2.1.2: HF Radio (Level 3, AVIONICS)."""

    wbs_no: str = Field(default='2.1.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='HF Radio', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class Satcom(MSoSANode):
    """WBS 2.1.3: SATCOM (Level 3, AVIONICS)."""

    wbs_no: str = Field(default='2.1.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='SATCOM', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class Intercom(MSoSANode):
    """WBS 2.1.4: Intercom (Level 3, AVIONICS)."""

    wbs_no: str = Field(default='2.1.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Intercom', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class DataLink(MSoSANode):
    """WBS 2.1.5: Data Link (Level 3, AVIONICS)."""

    wbs_no: str = Field(default='2.1.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Data Link', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class Comsec(MSoSANode):
    """WBS 2.1.6: COMSEC (Level 3, AVIONICS)."""

    wbs_no: str = Field(default='2.1.6', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='COMSEC', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class INS(MSoSANode):
    """WBS 2.2.1: INS (Level 3, AVIONICS)."""

    wbs_no: str = Field(default='2.2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='INS', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")
    imu: Optional[IMU] = Field(default=None, alias='IMU', description="WBS 2.2.1.1: IMU.")
    nav_processor: Optional[NavProcessor] = Field(default=None, alias='NavProcessor', description="WBS 2.2.1.2: Nav Processor.")


class GPS(MSoSANode):
    """WBS 2.2.2: GPS (Level 3, AVIONICS)."""

    wbs_no: str = Field(default='2.2.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='GPS', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class TerrainNav(MSoSANode):
    """WBS 2.2.3: Terrain Nav (Level 3, AVIONICS)."""

    wbs_no: str = Field(default='2.2.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Terrain Nav', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class Tacan(MSoSANode):
    """WBS 2.2.4: TACAN (Level 3, AVIONICS)."""

    wbs_no: str = Field(default='2.2.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='TACAN', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class RadarAltimeter(MSoSANode):
    """WBS 2.2.5: Radar Altimeter (Level 3, AVIONICS)."""

    wbs_no: str = Field(default='2.2.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Radar Altimeter', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class AirDataSystem(MSoSANode):
    """WBS 2.2.6: Air Data System (Level 3, AVIONICS)."""

    wbs_no: str = Field(default='2.2.6', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Air Data System', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class FCR(MSoSANode):
    """WBS 2.4.1: FCR (Level 3, AVIONICS)."""

    wbs_no: str = Field(default='2.4.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='FCR', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")
    antenna_array: Optional[AntennaArray] = Field(default=None, alias='AntennaArray', description="WBS 2.4.1.1: Antenna Array.")
    t_r_modules: Optional[TRModules] = Field(default=None, alias='TRModules', description="WBS 2.4.1.2: T/R Modules.")
    signal_processor: Optional[SignalProcessor] = Field(default=None, alias='SignalProcessor', description="WBS 2.4.1.3: Signal Processor.")


class EOIRTargeting(MSoSANode):
    """WBS 2.4.2: EO/IR Targeting (Level 3, AVIONICS)."""

    wbs_no: str = Field(default='2.4.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='EO/IR Targeting', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class LaserDesignator(MSoSANode):
    """WBS 2.4.3: Laser Designator (Level 3, AVIONICS)."""

    wbs_no: str = Field(default='2.4.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Laser Designator', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class SMS(MSoSANode):
    """WBS 2.4.4: SMS (Level 3, AVIONICS)."""

    wbs_no: str = Field(default='2.4.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='SMS', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class WeaponInterfaceUnit(MSoSANode):
    """WBS 2.4.5: Weapon Interface Unit (Level 3, AVIONICS)."""

    wbs_no: str = Field(default='2.4.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Weapon Interface Unit', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class HUD(MSoSANode):
    """WBS 2.6.1: HUD (Level 3, AVIONICS)."""

    wbs_no: str = Field(default='2.6.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='HUD', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G11_INSTRUMENTS', description="SAWE RP A-8 weight group.")


class MFDs(MSoSANode):
    """WBS 2.6.2: MFDs (Level 3, AVIONICS)."""

    wbs_no: str = Field(default='2.6.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='MFDs', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G11_INSTRUMENTS', description="SAWE RP A-8 weight group.")


class HMD(MSoSANode):
    """WBS 2.6.3: HMD (Level 3, AVIONICS)."""

    wbs_no: str = Field(default='2.6.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='HMD', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G11_INSTRUMENTS', description="SAWE RP A-8 weight group.")


class ControlsDisplays(MSoSANode):
    """WBS 2.6.4: Controls & Displays (Level 3, AVIONICS)."""

    wbs_no: str = Field(default='2.6.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Controls & Displays', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class VoiceWarning(MSoSANode):
    """WBS 2.6.5: Voice Warning (Level 3, AVIONICS)."""

    wbs_no: str = Field(default='2.6.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Voice Warning', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class CrewAlerting(MSoSANode):
    """WBS 2.6.6: Crew Alerting (Level 3, AVIONICS)."""

    wbs_no: str = Field(default='2.6.6', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Crew Alerting', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G11_INSTRUMENTS', description="SAWE RP A-8 weight group.")


class RWR(MSoSANode):
    """WBS 2.7.1: RWR (Level 3, AVIONICS)."""

    wbs_no: str = Field(default='2.7.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='RWR', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class MWS(MSoSANode):
    """WBS 2.7.2: MWS (Level 3, AVIONICS)."""

    wbs_no: str = Field(default='2.7.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='MWS', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class LWS(MSoSANode):
    """WBS 2.7.3: LWS (Level 3, AVIONICS)."""

    wbs_no: str = Field(default='2.7.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='LWS', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class ECM(MSoSANode):
    """WBS 2.7.4: ECM (Level 3, AVIONICS)."""

    wbs_no: str = Field(default='2.7.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='ECM', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")
    jamming_transmitter: Optional[JammingTransmitter] = Field(default=None, alias='JammingTransmitter', description="WBS 2.7.4.1: Jamming Transmitter.")
    ew_controller: Optional[EWController] = Field(default=None, alias='EWController', description="WBS 2.7.4.2: EW Controller.")


class TowedDecoy(MSoSANode):
    """WBS 2.7.5: Towed Decoy (Level 3, AVIONICS)."""

    wbs_no: str = Field(default='2.7.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Towed Decoy', description="WBS element name.")
    wbs_level: int = Field(default=3, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='control_account', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class Communications(MSoSANode):
    """WBS 2.1: Communications (Level 2, AVIONICS)."""

    wbs_no: str = Field(default='2.1', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Communications', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")
    vhf_uhf_radio: Optional[VHFUHFRadio] = Field(default=None, alias='VHFUHFRadio', description="WBS 2.1.1: VHF/UHF Radio.")
    hf_radio: Optional[HFRadio] = Field(default=None, alias='HFRadio', description="WBS 2.1.2: HF Radio.")
    satcom: Optional[Satcom] = Field(default=None, alias='Satcom', description="WBS 2.1.3: SATCOM.")
    intercom: Optional[Intercom] = Field(default=None, alias='Intercom', description="WBS 2.1.4: Intercom.")
    data_link: Optional[DataLink] = Field(default=None, alias='DataLink', description="WBS 2.1.5: Data Link.")
    comsec: Optional[Comsec] = Field(default=None, alias='Comsec', description="WBS 2.1.6: COMSEC.")


class Navigation(MSoSANode):
    """WBS 2.2: Navigation (Level 2, AVIONICS)."""

    wbs_no: str = Field(default='2.2', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Navigation', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")
    ins: Optional[INS] = Field(default=None, alias='INS', description="WBS 2.2.1: INS.")
    gps: Optional[GPS] = Field(default=None, alias='GPS', description="WBS 2.2.2: GPS.")
    terrain_nav: Optional[TerrainNav] = Field(default=None, alias='TerrainNav', description="WBS 2.2.3: Terrain Nav.")
    tacan: Optional[Tacan] = Field(default=None, alias='Tacan', description="WBS 2.2.4: TACAN.")
    radar_altimeter: Optional[RadarAltimeter] = Field(default=None, alias='RadarAltimeter', description="WBS 2.2.5: Radar Altimeter.")
    air_data_system: Optional[AirDataSystem] = Field(default=None, alias='AirDataSystem', description="WBS 2.2.6: Air Data System.")


class IdentificationIFFADSB(MSoSANode):
    """WBS 2.3: Identification (IFF/ADS-B) (Level 2, AVIONICS)."""

    wbs_no: str = Field(default='2.3', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Identification (IFF/ADS-B)', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class FireControl(MSoSANode):
    """WBS 2.4: Fire Control (Level 2, AVIONICS)."""

    wbs_no: str = Field(default='2.4', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Fire Control', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")
    fcr: Optional[FCR] = Field(default=None, alias='FCR', description="WBS 2.4.1: FCR.")
    eo_ir_targeting: Optional[EOIRTargeting] = Field(default=None, alias='EOIRTargeting', description="WBS 2.4.2: EO/IR Targeting.")
    laser_designator: Optional[LaserDesignator] = Field(default=None, alias='LaserDesignator', description="WBS 2.4.3: Laser Designator.")
    sms: Optional[SMS] = Field(default=None, alias='SMS', description="WBS 2.4.4: SMS.")
    weapon_interface_unit: Optional[WeaponInterfaceUnit] = Field(default=None, alias='WeaponInterfaceUnit', description="WBS 2.4.5: Weapon Interface Unit.")


class FlightControlAvionics(MSoSANode):
    """WBS 2.5: Flight Control Avionics (Level 2, AVIONICS)."""

    wbs_no: str = Field(default='2.5', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Flight Control Avionics', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G09_FLIGHT_CONTROLS', description="SAWE RP A-8 weight group.")


class CockpitCrewStation(MSoSANode):
    """WBS 2.6: Cockpit/Crew Station (Level 2, AVIONICS)."""

    wbs_no: str = Field(default='2.6', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Cockpit/Crew Station', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G11_INSTRUMENTS', description="SAWE RP A-8 weight group.")
    hud: Optional[HUD] = Field(default=None, alias='HUD', description="WBS 2.6.1: HUD.")
    mfds: Optional[MFDs] = Field(default=None, alias='MFDs', description="WBS 2.6.2: MFDs.")
    hmd: Optional[HMD] = Field(default=None, alias='HMD', description="WBS 2.6.3: HMD.")
    controls_displays: Optional[ControlsDisplays] = Field(default=None, alias='ControlsDisplays', description="WBS 2.6.4: Controls & Displays.")
    voice_warning: Optional[VoiceWarning] = Field(default=None, alias='VoiceWarning', description="WBS 2.6.5: Voice Warning.")
    crew_alerting: Optional[CrewAlerting] = Field(default=None, alias='CrewAlerting', description="WBS 2.6.6: Crew Alerting.")


class ElectronicWarfare(MSoSANode):
    """WBS 2.7: Electronic Warfare (Level 2, AVIONICS)."""

    wbs_no: str = Field(default='2.7', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Electronic Warfare', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")
    rwr: Optional[RWR] = Field(default=None, alias='RWR', description="WBS 2.7.1: RWR.")
    mws: Optional[MWS] = Field(default=None, alias='MWS', description="WBS 2.7.2: MWS.")
    lws: Optional[LWS] = Field(default=None, alias='LWS', description="WBS 2.7.3: LWS.")
    ecm: Optional[ECM] = Field(default=None, alias='ECM', description="WBS 2.7.4: ECM.")
    towed_decoy: Optional[TowedDecoy] = Field(default=None, alias='TowedDecoy', description="WBS 2.7.5: Towed Decoy.")


class MissionComputers(MSoSANode):
    """WBS 2.8: Mission Computers (Level 2, AVIONICS)."""

    wbs_no: str = Field(default='2.8', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Mission Computers', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class AvionicsAvionicsIntegration(MSoSANode):
    """WBS 2.9: Avionics Integration (Level 2, AVIONICS)."""

    wbs_no: str = Field(default='2.9', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='Avionics Integration', description="WBS element name.")
    wbs_level: int = Field(default=2, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default=None, description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")


class Avionics(MSoSANode):
    """WBS 2.0: AVIONICS (Level 1, AVIONICS)."""

    wbs_no: str = Field(default='2.0', description="MIL-STD-881F WBS code.")
    wbs_name: str = Field(default='AVIONICS', description="WBS element name.")
    wbs_level: int = Field(default=1, description="WBS hierarchy level.")
    legacy_wbs_no: Optional[str] = Field(default='1.2.5', description="Legacy ADH prototype WBS code.")
    node_kind: NodeKind = Field(default='summary_element', description="WBS node classification.")
    sawe_group: Optional[str] = Field(default='SAWE_G14_AVIONICS', description="SAWE RP A-8 weight group.")
    communications: Optional[Communications] = Field(default=None, alias='Communications', description="WBS 2.1: Communications.")
    navigation: Optional[Navigation] = Field(default=None, alias='Navigation', description="WBS 2.2: Navigation.")
    identification_iff_ads_b: Optional[IdentificationIFFADSB] = Field(default=None, alias='IdentificationIFFADSB', description="WBS 2.3: Identification (IFF/ADS-B).")
    fire_control: Optional[FireControl] = Field(default=None, alias='FireControl', description="WBS 2.4: Fire Control.")
    flight_control_avionics: Optional[FlightControlAvionics] = Field(default=None, alias='FlightControlAvionics', description="WBS 2.5: Flight Control Avionics.")
    cockpit_crew_station: Optional[CockpitCrewStation] = Field(default=None, alias='CockpitCrewStation', description="WBS 2.6: Cockpit/Crew Station.")
    electronic_warfare: Optional[ElectronicWarfare] = Field(default=None, alias='ElectronicWarfare', description="WBS 2.7: Electronic Warfare.")
    mission_computers: Optional[MissionComputers] = Field(default=None, alias='MissionComputers', description="WBS 2.8: Mission Computers.")
    avionics_integration: Optional[AvionicsAvionicsIntegration] = Field(default=None, alias='AvionicsIntegration', description="WBS 2.9: Avionics Integration.")


__all__ = [
    "AccelCalibration",
    "Accelerometers",
    "AirDataSystem",
    "AntennaArray",
    "Avionics",
    "AvionicsAvionicsIntegration",
    "CockpitCrewStation",
    "Communications",
    "Comsec",
    "ControlsDisplays",
    "CrewAlerting",
    "DDSClockCircuit",
    "DDSModule",
    "DSPBoard",
    "DataLink",
    "ECM",
    "EOIRTargeting",
    "EWController",
    "ElectronicWarfare",
    "FCR",
    "FireControl",
    "FlightControlAvionics",
    "FpgaFirmwareLoad",
    "FpgaModule",
    "GPS",
    "GaAsMmic",
    "Gyroscopes",
    "HFRadio",
    "HMD",
    "HUD",
    "HighPowerAmplifier",
    "IMU",
    "INS",
    "IdentificationIFFADSB",
    "Intercom",
    "JammingTransmitter",
    "LWS",
    "LaserDesignator",
    "MFDs",
    "MWS",
    "MemsAccelAssembly",
    "MissionComputers",
    "MmicDieAttach",
    "NavProcessor",
    "Navigation",
    "RLGAssembly",
    "RLGCavityAlignment",
    "RWR",
    "RadarAltimeter",
    "SMS",
    "Satcom",
    "SignalProcessor",
    "TRModuleAssembly",
    "TRModules",
    "TWTAssembly",
    "TWTHelixWinding",
    "Tacan",
    "TerrainNav",
    "TowedDecoy",
    "VHFUHFRadio",
    "VoiceWarning",
    "WaveformGenerator",
    "WeaponInterfaceUnit",
]
