import os
from app.services.goClient import GoClient
from app.tools.schemas import CreateProjectInput
from fastapi import HTTPException


async def create_project(auth_token: str, project: CreateProjectInput) -> dict:
    try:
        client = GoClient(os.getenv("BACKEND_URL"), auth_token)
        return await client.post("/projects/create", project.model_dump())
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to create project: {e}")

