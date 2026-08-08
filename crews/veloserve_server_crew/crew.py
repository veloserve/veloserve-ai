from pathlib import Path
import sys


# Resolved from this file so the crew reads the checkout it was launched from.
CREW_DIR = Path(__file__).resolve().parent
BASE = CREW_DIR.parents[1]
sys.path.append(str(BASE / "crews"))

from _shared.runner import run_from_crew_dir


if __name__ == "__main__":
    out = run_from_crew_dir(CREW_DIR)
    print(f"\nReport written to: {out}")
