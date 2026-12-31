from fastapi import FastAPI
from datetime import datetime, timezone

app = FastAPI(
    title="Intelligent Server Monitoring System",
    description= "Backend-Service zur Überwachung von Servern und Diensten",
    version="0.1.0"
)


@app.get("/")
async def root():
    return {"message": "Intelligent Server Monitoring System!",
            "status": "running",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "version": app.version
            }

@app.get("/health")
async def health_check():
    return{
        "status": "healthy",
        "service": "backend",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }
