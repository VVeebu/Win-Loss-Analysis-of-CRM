from pathlib import Path

ROOT = Path(__file__).resolve().parent

DATA_DIR = ROOT / "data"
NOTEBOOKS_DIR = ROOT / "notebooks"
OUTPUTS_DIR = ROOT / "output"

for d in [DATA_DIR, NOTEBOOKS_DIR, OUTPUTS_DIR]:
    d.mkdir(exist_ok=True)