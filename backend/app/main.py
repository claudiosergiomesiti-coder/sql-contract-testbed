from fastapi import FastAPI
 
from app.routers import (
    audit,
    compliance,
    dashboard,
    health,
    risk
)
 
app = FastAPI(
    title="SQL Contract Testbed API",
    version="8.0.0"
)
 
app.include_router(health.router)
app.include_router(risk.router)
app.include_router(compliance.router)
app.include_router(audit.router)
app.include_router(dashboard.router)
 
 
@app.get("/")
def root():
    return {
        "status": "ok",
        "application": "sql-contract-testbed"
    }