import os
import pandas as pd
from subprocess import run, CalledProcessError

def test_compute_hotspots_runs():
    os.makedirs("apps/rl/artifacts", exist_ok=True)
    # assume data exists
    result = run(["python","apps/cli/compute_hotspots.py","--events","data/synthetic_events.csv","--grid","data/grid.geojson","--output","apps/rl/artifacts/hotspots.csv"], check=True)
    assert os.path.exists("apps/rl/artifacts/hotspots.csv")

def test_hotspots_structure():
    df = pd.read_csv("apps/rl/artifacts/hotspots.csv")
    assert "cell_id" in df.columns and "risk" in df.columns
