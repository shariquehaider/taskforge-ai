import httpx
from fastapi import HTTPException, Request
import os

BackendURL = os.getenv("BACKEND_URL")


async def get_user(auth_token: str) -> dict | None:
    try:
        print(f"Getting user from {BackendURL}user/me")
        async with httpx.AsyncClient(timeout=10) as client:
            response = await client.get(f"{BackendURL}user/me", headers={"Authorization": f"Bearer {auth_token}"})
            if response.status_code != 200:
                raise HTTPException(status_code=response.status_code, detail=response.json()["detail"])
            return response.json()
    except httpx.RequestError as e:
        raise HTTPException(status_code=500, detail=f"Failed to get user: {e}")