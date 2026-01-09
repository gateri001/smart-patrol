import os
import json
from subprocess import run

def test_plan_route_runs():
    os.makedirs("apps/rl/artifacts", exist_ok=True)
    # ensure hotspots present
    run(["python","apps/cli/compute_hotspots.py"], check=True)
    run(["python","apps/cli/plan_route.py","--budget_min","45","--output","apps/rl/artifacts/route.json"], check=True)
    assert os.path.exists("apps/rl/artifacts/route.json")
    data = json.loads(open("apps/rl/artifacts/route.json").read())
    assert isinstance(data, list)
    assert len(data) > 0
