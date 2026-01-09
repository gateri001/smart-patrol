import argparse
import pandas as pd
import networkx as nx

def build_simple_graph():
    # Minimal synthetic grid graph over cell IDs for MVP
    cells = ["A","B","C","D","E"]
    G = nx.Graph()
    for c in cells:
        G.add_node(c)
    edges = [("A","B"),("B","C"),("A","D"),("B","E"),("D","E"),("C","E")]
    for u,v in edges:
        G.add_edge(u,v, travel_min=5)
    return G

def plan_route(hotspots_csv, budget_min=60):
    G = build_simple_graph()
    hotspots = pd.read_csv(hotspots_csv)
    # Greedy orienteering: pick highest risk reachable within budget, avoid revisits
    visited = set()
    route = []
    t = 0
    current = hotspots["cell_id"].iloc[0] if len(hotspots) else "A"
    visited.add(current)
    route.append({"cell_id": current, "eta_min": t, "risk": float(hotspots.loc[hotspots["cell_id"]==current,"risk"].values[0]) if (hotspots["cell_id"]==current).any() else 0.0})
    while t < budget_min:
        # pick next highest risk neighbor not visited
        neighbors = list(G.neighbors(current))
        candidates = hotspots[hotspots["cell_id"].isin(neighbors)].sort_values("risk", ascending=False)
        next_cell = None
        for _, row in candidates.iterrows():
            if row["cell_id"] not in visited:
                next_cell = row["cell_id"]; break
        if next_cell is None:
            # fallback: any neighbor
            for n in neighbors:
                if n not in visited:
                    next_cell = n; break
        if next_cell is None:
            break
        t += G[current][next_cell]["travel_min"]
        current = next_cell
        visited.add(current)
        risk = float(hotspots.loc[hotspots["cell_id"]==current,"risk"].values[0]) if (hotspots["cell_id"]==current).any() else 0.0
        route.append({"cell_id": current, "eta_min": t, "risk": risk})
    return route

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--hotspots", default="apps/rl/artifacts/hotspots.csv")
    parser.add_argument("--budget_min", type=int, default=60)
    parser.add_argument("--output", default="apps/rl/artifacts/route.json")
    args = parser.parse_args()
    route = plan_route(args.hotspots, args.budget_min)
    pd.DataFrame(route).to_json(args.output, orient="records", indent=2)
    print(f"Saved route to {args.output}")
    print(pd.DataFrame(route))
