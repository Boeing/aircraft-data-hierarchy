"""Step 1: Create and persist the canonical MIL-STD-881F AircraftSystem Propulsion ADH dataset."""

from __future__ import annotations

from pathlib import Path

from utils.generate_demo_adh import build_aircraft_system_propulsion

from aircraft_data_hierarchy.io import save_adh_json

DEMO_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = DEMO_DIR / "output_files"


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    aircraft = build_aircraft_system_propulsion()
    out_path = save_adh_json(aircraft, OUTPUT_DIR / "step1_adh.json")
    print(f"Saved canonical AircraftSystem ADH (WBS 3.1) -> {out_path} (rollup mass: {aircraft.rollup_mass():.1f} kg)")


if __name__ == "__main__":
    main()
