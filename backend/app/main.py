
from fastapi import FastAPI, HTTPException
from app.core.database import check_database

app = FastAPI(
    title="SupportFlow AI API",
    description="AI-powered customer support automation platform",
    version="0.1.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to SupportFlow AI"
    }


@app.get("/api/v1/health")
def health():
    return {
        "status": "healthy",
        "application": "SupportFlow AI"
    }


@app.get("/api/v1/health/database")
def database_health():
    try:
        check_database()
        return {"database": "connected"}
    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Database connection failed"
        )
