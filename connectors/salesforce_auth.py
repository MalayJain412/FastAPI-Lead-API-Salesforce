import httpx
from core.config import settings

async def get_salesforce_token():
    """
    Uses the SF_REFRESH_TOKEN from your .env to get a fresh 
    access_token whenever the backend needs to talk to Salesforce.
    """
    async with httpx.AsyncClient() as client:
        res = await client.post(
            settings.SF_TOKEN_URL,
            data={
                "grant_type": "refresh_token",
                "client_id": settings.SF_CLIENT_ID,
                "client_secret": settings.SF_CLIENT_SECRET,
                "refresh_token": settings.SF_REFRESH_TOKEN,
            }
        )
        
        # If this fails, it's usually because the Refresh Token in .env is missing or expired
        res.raise_for_status()
        return res.json()["access_token"]