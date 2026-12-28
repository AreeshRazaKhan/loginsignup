from contextlib import asynccontextmanager

from fastapi import FastAPI

from .api.v1.router import v1_router
from .db.base import Base
from .db.seed import seed_roles
from .db.session import engine
from .models import Role, User  # noqa: F401 — registers tables with Base


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    seed_roles()
    yield


app = FastAPI(title="LoginSignup API", version="1.0.0", lifespan=lifespan)
app.include_router(v1_router)


@app.get("/health", tags=["health"])
def health():
    return {"status": "ok"}
