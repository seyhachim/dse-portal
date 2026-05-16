from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import analytics, assignments, courses, health, plugins, portfolios, users
from app.core.config import settings

app = FastAPI(title="DSE Portal API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
app.include_router(users.router, prefix="/users", tags=["users"])
app.include_router(courses.router, prefix="/courses", tags=["courses"])
app.include_router(assignments.router, prefix="/assignments", tags=["assignments"])
app.include_router(analytics.router, prefix="/analytics", tags=["analytics"])
app.include_router(portfolios.router, prefix="/portfolios", tags=["portfolios"])
app.include_router(plugins.router, prefix="/plugins", tags=["plugins"])
