
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import research, reports

app = FastAPI(
    title="MarketMind AI",
    description="AI-powered financial research platform for Indian equities.",
    version="1.0.0",
)

# Allow the React development server to access FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register APIs
app.include_router(research.router)
app.include_router(reports.router)


@app.get("/")
def root():
    return {
        "application": "MarketMind AI",
        "status": "running",
        "message": "AI Financial Research Platform",
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "application": "MarketMind AI",
    }
