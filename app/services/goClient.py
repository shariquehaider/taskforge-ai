import httpx
from fastapi import HTTPException


class GoClient:

    def __init__(self, base_url: str, auth_token: str):
        self.base_url = base_url
        self.auth_token = auth_token

    async def post(self, endpoint: str, data: dict) -> dict:
        try:
            async with httpx.AsyncClient(timeout=10) as client:
                response = await client.post(f"{self.base_url}{endpoint}", 
                headers={"Authorization": f"Bearer {self.auth_token}"}, 
                json=data)
            
            if response.status_code != 200:
                raise HTTPException(status_code=response.status_code, detail=response.json()["detail"])
            return response.json()
        except httpx.RequestError as e:
            raise HTTPException(status_code=500, detail=f"Failed to send request: {e}")