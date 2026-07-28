"""
FastAPI application factory.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from src.config.settings import get_settings
from src.utils.logger import setup_logging


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan context manager."""
    # Startup
    logger.info("Application starting up...")
    yield
    # Shutdown
    logger.info("Application shutting down...")


def create_app() -> FastAPI:
    """Create and configure FastAPI application.
    
    Returns:
        FastAPI application instance
    """
    settings = get_settings()
    
    # Setup logging
    setup_logging(level=settings.log_level, format=settings.log_format)
    
    # Create app
    app = FastAPI(
        title="JIRA Bug Triage System",
        description="Comprehensive JIRA workflow monitoring and analysis tool",
        version="0.1.0",
        lifespan=lifespan
    )
    
    # Add CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors.get("allowed_origins", ["*"]),
        allow_credentials=settings.cors.get("allow_credentials", True),
        allow_methods=settings.cors.get("allow_methods", ["*"]),
        allow_headers=settings.cors.get("allow_headers", ["*"]),
    )
    
    # Include routers (to be implemented)
    # app.include_router(metrics.router)
    # app.include_router(webhooks.router)
    # app.include_router(health.router)
    
    @app.get("/health")
    async def health_check():
        """Health check endpoint."""
        return {
            "status": "healthy",
            "version": "0.1.0"
        }
    
    return app
