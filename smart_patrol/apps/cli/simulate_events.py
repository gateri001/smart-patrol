import argparse
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

def simulate(n=200, center_lat=-0.5997, center_lon=37.3015, spread=0.001):
    offenses = ["burglary", "assault", "robbery", "theft"]
    start = datetime.utcnow() - timedelta(hours=6)
    rows = []
    for i in range(n):
        ts = start + timedelta(minutes=int(np.random.exponential(scale=6)))
        lat = center_lat + np.random.uniform(-spread, spread)
        lon = center_lon + np.random.uniform(-spread, spread)
        off = np.random.choice(offenses, p=[0.35, 0.25, 0.2, 0.2])
        rows.append((ts.isoformat() + "Z", lat, lon, off))
    return pd.DataFrame(rows, columns=["timestamp","lat","lon","offense"])

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="data/synthetic_events.csv")
    parser.add_argument("--n", type=int, default=500)
    args = parser.parse_args()
    os.makedirs("data", exist_ok=True)
    df = simulate(n=args.n)
    df.to_csv(args.output, index=False)
    print(f"Saved {args.output} ({len(df)} rows)")
