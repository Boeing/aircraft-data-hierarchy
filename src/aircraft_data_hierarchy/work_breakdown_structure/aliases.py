"""Canonical and backward-compatible Dictionary of Aliases for ADH WBS paths (NASA CR Fig. 14)."""

from __future__ import annotations

from typing import Dict

DEFAULT_ALIASES: Dict[str, str] = {
    # Top-level & L1 shortcuts
    "AircraftSystem": "AircraftSystem",
    "AirVehicle": "AircraftSystem.AirVehicle",
    "Airframe": "AircraftSystem.AirVehicle.Airframe",
    "Avionics": "AircraftSystem.Avionics",
    "Propulsion": "AircraftSystem.Propulsion",
    "VehicleSubsystems": "AircraftSystem.AirVehicle.VehicleSubsystems",
    # Airframe product shortcuts
    "Fuselage": "AircraftSystem.AirVehicle.Airframe.Fuselage",
    "Wing": "AircraftSystem.AirVehicle.Airframe.Wing",
    "Empennage": "AircraftSystem.AirVehicle.Airframe.Empennage",
    "Nacelle": "AircraftSystem.AirVehicle.Airframe.Nacelle",
    "NacellesPylons": "AircraftSystem.AirVehicle.Airframe.Nacelle",
    "LandingGear": "AircraftSystem.AirVehicle.Airframe.LandingGear",
    "FlightControlSurfaces": "AircraftSystem.AirVehicle.Airframe.FlightControlSurfaces",
    "Rotors": "AircraftSystem.AirVehicle.Airframe.Rotors",
    "FuelSystem": "AircraftSystem.Propulsion.FuelSystem",
    "FuelTanks": "AircraftSystem.Propulsion.FuelSystem.FuelTanks",
    # Legacy prototype ADH backward-compatibility aliases (ISS-01, ISS-02)
    "AircraftSystem.AirVehicle.Propulsion": "AircraftSystem.Propulsion",
    "AircraftSystem.AirVehicle.Avionics": "AircraftSystem.Avionics",
    "AircraftSystem.AirVehicle.Airframe.Nacelle": "AircraftSystem.AirVehicle.Airframe.Nacelle",
    "AircraftSystem.AirVehicle.Airframe.NacellesPylons": "AircraftSystem.AirVehicle.Airframe.Nacelle",
    "AircraftSystem.AirVehicle.VehicleSubsystems.LandingGear": "AircraftSystem.AirVehicle.Airframe.LandingGear",
    "AircraftSystem.AirVehicle.VehicleSubsystems.FuelSubsystem": "AircraftSystem.Propulsion.FuelSystem",
    "AircraftSystem.SystemsEngineering": "AircraftSystem.SystemsEngineering",
    "AircraftSystem.ProgramManagement": "AircraftSystem.ProgramManagement",
    "AircraftSystem.SystemTestAndEvaluation": "AircraftSystem.TestEvaluation",
    "AircraftSystem.Training": "AircraftSystem.Training",
    "AircraftSystem.IndustrialFacilities": "AircraftSystem.Facilities",
    "AircraftSystem.ContractorLogisticsSupport": "AircraftSystem.Sustainment",
}


class AliasRegistry:
    """Resolves shorthand and legacy ADH paths to canonical typed dot-paths."""

    def __init__(self, custom_aliases: Dict[str, str] | None = None) -> None:
        self._aliases: Dict[str, str] = dict(DEFAULT_ALIASES)
        if custom_aliases:
            self._aliases.update(custom_aliases)

    def resolve(self, alias_or_path: str) -> str:
        return self._aliases.get(alias_or_path, alias_or_path)

    def register(self, alias: str, canonical_path: str) -> None:
        self._aliases[alias] = canonical_path

    def as_dict(self) -> Dict[str, str]:
        return dict(self._aliases)
