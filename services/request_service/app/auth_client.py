import httpx
AUTH_URL = "http://auth_service:8001"

async def verify_token_or_raise(token: str):
    async with httpx.AsyncClient(timeout=5.0) as client:
        r = await client.get(f"{AUTH_URL}/verify", headers={"Authorization": f"Bearer {token}"})
        if r.status_code != 200:
            raise PermissionError("Unauthorized")
