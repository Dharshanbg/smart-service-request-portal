import httpx

NOTIF_URL = "http://notification_service:8003"

async def notify_status_change(email: str, request_id: int, new_status: str):
    payload = {
        "email": email,
        "request_id": request_id,
        "message": f"Your request #{request_id} status updated to: {new_status}"
    }
    async with httpx.AsyncClient(timeout=5.0) as client:
        # Don't break request flow if notification fails
        try:
            await client.post(f"{NOTIF_URL}/notify", json=payload)
        except Exception:
            pass
