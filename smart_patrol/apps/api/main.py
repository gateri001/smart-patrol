from fastapi import FastAPI
from . import router_hotspots, router_route  # use relative imports

app = FastAPI(title="Smart Patrol Planner API")

@app.get("/health")
def health():
    return {"status": "ok"}

app.include_router(router_hotspots.router, prefix="")
app.include_router(router_route.router, prefix="")
