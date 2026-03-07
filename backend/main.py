import time
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from .routers import restaurants, bookings, agent
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="GoodFoods Reservation System API",
    description="Backend API for the GoodFoods AI Agent",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    logger.info(f"{request.method} {request.url.path} - {response.status_code} - {process_time:.4f}s")
    return response

app.include_router(restaurants.router)
app.include_router(bookings.router)
app.include_router(agent.router)

@app.get("/api/health")
def health_check():
    return {"status": "healthy"}
