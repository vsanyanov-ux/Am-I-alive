import os
import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI, Response, status
import asyncpg
import redis.asyncio as redis

# Configuration
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@db:5432/dbname")
REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379/0")

# Global variables for connection pools
class AppState:
    db_pool: asyncpg.Pool = None
    redis_client: redis.Redis = None

state = AppState()

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Base Startup: Setup connection pools
    print("Starting up: connecting to PostgreSQL and Redis...")
    try:
        state.db_pool = await asyncpg.create_pool(DATABASE_URL)
        state.redis_client = redis.from_url(REDIS_URL, decode_responses=True)
        yield
    finally:
        # Graceful Shutdown
        print("Shutting down: closing connection pools...")
        if state.db_pool:
            await state.db_pool.close()
        if state.redis_client:
            await state.redis_client.close()

app = FastAPI(title="Alive or Not?", lifespan=lifespan)

@app.get("/health")
async def health_check(response: Response):
    postgres_status = "unknown"
    redis_status = "unknown"
    overall_healthy = True

    # 1. PostgreSQL check
    try:
        if state.db_pool:
            await state.db_pool.execute("SELECT 1")
            postgres_status = "ok"
        else:
            postgres_status = "error"
            overall_healthy = False
    except Exception as e:
        print(f"Postgres health check failed: {e}")
        postgres_status = "error"
        overall_healthy = False

    # 2. Redis check
    try:
        if state.redis_client:
            await state.redis_client.ping()
            redis_status = "ok"
        else:
            redis_status = "error"
            overall_healthy = False
    except Exception as e:
        print(f"Redis health check failed: {e}")
        redis_status = "error"
        overall_healthy = False

    status_code = "healthy"
    if not overall_healthy:
        status_code = "unhealthy"
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    
    return {
        "status": status_code,
        "components": {
            "postgres": postgres_status,
            "redis": redis_status
        }
    }

@app.get("/")
async def root():
    return {"message": "Service is running. Use /health for system status."}
