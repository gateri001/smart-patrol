from fastapi import APIRouter
import pandas as pd
from apps.cli.plan_route import plan_route

router = APIRouter()

@router.post("/routes")
def post_routes(budget_min: int = 60):
    route = plan_route("apps/rl/artifacts/hotspots.csv", budget_min=budget_min)
    return {"route": route, "budget_min": budget_min}
