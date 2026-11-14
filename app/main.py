from fastapi import APIRouter, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.db.database import connect_to_database
from app.api.chat import router as chat_router
from app.api.health import router as health_router
from app.middleware.authToken import auth_middleware

app = FastAPI(title="TaskForge AI Agent")
api_router = APIRouter(prefix="/api/v1")

app.middleware("http")(auth_middleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type"],
)

@app.on_event("startup")
async def startup_event():
    await connect_to_database()

api_router.include_router(health_router)
api_router.include_router(chat_router)
app.include_router(api_router)
