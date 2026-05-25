from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

RAW_PATH = ROOT / "data" / "raw" / "pokemon_complete.csv"
OUT_PATH = ROOT / "data" / "processed" / "pokemon_clean_features.csv"
FIGURES_PATH = ROOT / "reports" / "figures"
