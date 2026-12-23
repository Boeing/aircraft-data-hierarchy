"""Modular MIL-STD-881F L7 + SAWE RP A-8 WBS branch packages."""

from .air_vehicle import AirVehicle, Airframe, Fuselage, Wing, Empennage, NacellesPylons, LandingGear, VehicleSubsystems
from .avionics import Avionics
from .propulsion import Propulsion as PropulsionSystem, Engine, FuelSystem

__all__ = [
    "AirVehicle",
    "Airframe",
    "Avionics",
    "Empennage",
    "Engine",
    "FuelSystem",
    "Fuselage",
    "LandingGear",
    "NacellesPylons",
    "PropulsionSystem",
    "VehicleSubsystems",
    "Wing",
]
