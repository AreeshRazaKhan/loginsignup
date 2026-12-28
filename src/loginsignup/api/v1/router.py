from fastapi import APIRouter

from .auth import router as auth_router
from .roles import router as roles_router
from .users import router as users_router

v1_router = APIRouter(prefix="/api/v1")
v1_router.include_router(auth_router)
v1_router.include_router(users_router)
v1_router.include_router(roles_router)
