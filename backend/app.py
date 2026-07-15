from fastapi import FastAPI

from config import settings
from routers.chat import router as chat_router


# Create FastAPI application

app = FastAPI(
    title=settings.APP_NAME,
    description="Production Ready Agentic AI Backend using FastAPI & LangGraph",
    version=settings.APP_VERSION,
)

# Root Endpoint (Heath check)
@app.get("/",tags=["Health"])
async def health_check():
    return{
        "app_name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "debug":settings.DEBUG,
        "status":"Running"
    }
# Register Router 
app.include_router(chat_router)