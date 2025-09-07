from fastapi import FastAPI
from app.schemas.main import HealthResponse

app = FastAPI(
    title="Shopos Pro AI",
    description="AI Multi-agent ecommerce co-pilot",
    version="0.1.0",
    contact={
        "name": "Shopos Pro AI",
        "url": "https://shopos.pro",
    },
    license={
        "name": "MIT License",
        "url": "https://opensource.org/licenses/MIT",
    },
    docs_url="/docs",
    redoc_url="/redoc",
)

@app.get("/health", summary="Check the health of the server", response_model=HealthResponse)
async def root():
    return HealthResponse(status="ok")