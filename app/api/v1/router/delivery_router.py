from fastapi import APIRouter

from app.v1.api.endpoints.delivery import router as delivery_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(delivery_router)
