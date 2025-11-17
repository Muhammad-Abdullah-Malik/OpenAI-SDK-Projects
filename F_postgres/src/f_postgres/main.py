"""
FastAPI application entry point
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from f_postgres.utils.logging import setup_logging, get_logger

# Set up logging
setup_logging()
logger = get_logger(__name__)

def create_app() -> FastAPI:
    """
    Create and configure the FastAPI application

    Returns:
        FastAPI: The configured application instance
    """
    app = FastAPI(
        title="F_postgres OpenAI Integration",
        description="FastAPI service for OpenAI interaction with PostgreSQL storage",
        version="0.1.0"
    )

    # Configure CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # Update this with actual frontend origins in production
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.on_event("startup")
    async def startup_event():
        """
        Initialize services on application startup
        """
        logger.info("Starting F_postgres OpenAI Integration service")

    @app.on_event("shutdown")
    async def shutdown_event():
        """
        Cleanup resources on application shutdown
        """
        logger.info("Shutting down F_postgres OpenAI Integration service")

    @app.get("/health")
    async def health_check():
        """
        Basic health check endpoint
        """
        return JSONResponse(
            content={"status": "healthy", "service": "f_postgres"},
            status_code=200
        )

    # Router registration will be added here later
    
    return app

# Create the application instance
app = create_app()