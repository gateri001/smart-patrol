from fastapi import APIRouter
import pandas as pd

router = APIRouter()

@router.get("/hotspots")
def get_hotspots(k: int = 10):
    try:
        df = pd.read_csv("apps/rl/artifacts/hotspots.csv")
    except FileNotFoundError:
        return {"hotspots": []}
    df = df.sort_values("risk", ascending=False).head(k)
    return {"hotspots": df.to_dict(orient="records")}
