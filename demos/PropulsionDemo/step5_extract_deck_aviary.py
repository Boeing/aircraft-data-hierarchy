"""Step 5: Extract the engine deck JSON for Aviary from the ADH JSON output."""

from __future__ import annotations

from pathlib import Path

from utils.ADH_JSON_tools import ADH_to_Engine_Deck

DEMO_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = DEMO_DIR / "output_files"


def main() -> None:
    out = ADH_to_Engine_Deck(
        OUTPUT_DIR / "step5_adh.json",
        OUTPUT_DIR / "engine_deck_for_Aviary.json",
    )
    print(f"Extracted Aviary engine deck -> {out}")


if __name__ == "__main__":
    main()
