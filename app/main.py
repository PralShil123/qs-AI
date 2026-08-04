from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine
from app.routers import dataset

# Create all database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="QuantumSphere AI",
    description="Enterprise AI Analytics Platform",
    version="1.0.0"
)

# Enable CORS (required for React frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change this to your frontend URL in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register Routers
app.include_router(dataset.router)


@app.get("/")
def home():
    return {
        "message": "QuantumSphere AI Backend Running",
        "status": "success"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "database": "connected",
        "version": "1.0.0"
    }