"""
Main API router that combines all route modules.
"""
from fastapi import APIRouter

router = APIRouter()

# Import and include other route modules here
from .agent import router as agent_router

router.include_router(agent_router)