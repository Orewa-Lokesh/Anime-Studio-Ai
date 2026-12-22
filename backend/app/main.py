from fastapi import FastAPI

from app.core.config import settings
from app.services.supabase_service import supabase

from app.api.routes.auth import router as auth_router
from app.api.routes.projects import router as projects_router
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes.ai import router as ai_router
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG
)

app.include_router(ai_router, prefix="/api")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(
    auth_router,
    prefix='/api'
)

app.include_router(projects_router, prefix="/api")


@app.get("/")
async def root():
    return {"message": "AI Creator Studio API is running"}


@app.get("/health")
async def health():
    try:
        supabase.auth.get_session()

        return {
            "status": "healthy",
            "supabase": "client_initialized"
        }

    except Exception as error:
        return {
            "status": "error",
            "detail": str(error)
        }