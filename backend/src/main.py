from fastapi import FastAPI
from .api import contracts
from .middleware.logging_middleware import log_requests
from .middleware.error_handling_middleware import catch_exceptions_middleware
from .config import settings
from .db_init import init_db

# Initialize FastAPI app
app = FastAPI(
    title=settings.app_name,
    description="AI-powered legal contract analysis system",
    version="1.0.0",
    debug=settings.debug
)

# Add middleware
app.middleware("http")(log_requests)
app.middleware("http")(catch_exceptions_middleware)

# Include routers
app.include_router(contracts.router)

# Startup event - initialize database
@app.on_event("startup")
async def startup_event():
    """Initialize database tables on application startup"""
    init_db()
