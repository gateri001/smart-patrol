import argparse
import pandas as pd
import json
from shapely.geometry import Point, Polygon

def load_grid(grid_path):
    with open(grid_path, "r") as f:
        geo = json.load(f)
    cells = {}
    for feat in geo["features"]:
        cid = feat["properties"]["cell_id"]
        poly = Polygon(feat["geometry"]["coordinates"][0])
        cells[cid] = poly
    return cells

def assign_cells(events_df, cells):
    assigned = []
    for _, row in events_df.iterrows():
        pt = Point(row["lon"], row["lat"])
        cell_id = None
        for cid, poly in cells.items():
            if poly.contains(pt):
                cell_id = cid
                break
        assigned.append(cell_id)
    events_df["cell_id"] = assigned
    return events_df.dropna(subset=["cell_id"])

def compute_risk(joined, window_minutes=120):
    joined["timestamp"] = pd.to_datetime(joined["timestamp"])
    latest = joined["timestamp"].max()
    joined["recency_min"] = (latest - joined["timestamp"]).dt.total_seconds() / 60.0
    joined["weight"] = (1.0 / (1.0 + joined["recency_min"]/window_minutes))
    risk = joined.groupby("cell_id")["weight"].sum().reset_index()
    maxw = risk["weight"].max() if len(risk) else 1.0
    risk["risk"] = (risk["weight"] / maxw).clip(0,1)
    return risk[["cell_id","risk"]].sort_values("risk", ascending=False)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--events", default="data/synthetic_events.csv")
    parser.add_argument("--grid", default="data/grid.geojson")
    parser.add_argument("--output", default="apps/rl/artifacts/hotspots.csv")
    parser.add_argument("--topk", type=int, default=10)
    args = parser.parse_args()

    cells = load_grid(args.grid)
    events = pd.read_csv(args.events)

    joined = assign_cells(events, cells)
    risk = compute_risk(joined)
    risk["rank"] = range(1, len(risk)+1)
    out = risk.head(args.topk)
    out.to_csv(args.output, index=False)
    print(f"Saved hotspots to {args.output}")
    print(out)
