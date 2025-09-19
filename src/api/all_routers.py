from fastapi import APIRouter

from src.users.routers import auth_routers, users_routers

api_router = APIRouter(prefix="/api")

api_router.include_router(auth_routers.public_router)
api_router.include_router(users_routers.user_router)