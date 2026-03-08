from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.routes import (
    auth_router,
    jobs_router,
    chat_router,
    connections_router,
    reviews_router,
)

def create_app() -> FastAPI:
    """Create and configure FastAPI application"""
    
    app = FastAPI(
        title=settings.api_title,
        description=settings.api_description,
        version=settings.api_version,
        debug=settings.debug,
    )
    
    # Add CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Include routers
    app.include_router(auth_router)
    app.include_router(jobs_router)
    app.include_router(chat_router)
    app.include_router(connections_router)
    app.include_router(reviews_router)
    
    @app.get("/")
    async def root():
        return {
            "message": "Welcome to My Job API",
            "version": settings.api_version,
            "docs": "/docs"
        }
    
    @app.get("/health")
    async def health_check():
        return {"status": "healthy", "service": "my-job-api"}
    
    return app

app = create_app()
