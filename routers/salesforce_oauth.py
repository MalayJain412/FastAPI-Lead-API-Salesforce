import hashlib, base64, os, urllib.parse
from fastapi import APIRouter, HTTPException
from core.config import settings
import httpx

router = APIRouter(prefix="/salesforce/oauth", tags=["Salesforce OAuth"])

# Simple in-memory store for the PKCE verifier (In production, use a secure session/cache)
pkce_temp_store = {}

def generate_pkce():
    # Create a random verifier
    verifier = base64.urlsafe_b64encode(os.urandom(32)).decode('utf-8').rstrip('=')
    # Hash it with SHA-256
    sha256_hash = hashlib.sha256(verifier.encode('utf-8')).digest()
    # Base64URL encode the hash to get the challenge
    challenge = base64.urlsafe_b64encode(sha256_hash).decode('utf-8').rstrip('=')
    return verifier, challenge

@router.get("/url")
async def get_auth_url():
    verifier, challenge = generate_pkce()
    # Save verifier for the callback step
    pkce_temp_store["verifier"] = verifier
    
    params = {
        "response_type": "code",
        "client_id": settings.SF_CLIENT_ID,
        "redirect_uri": settings.SF_REDIRECT_URI,
        "code_challenge": challenge,
        "code_challenge_method": "S256",
        "scope": "api refresh_token offline_access"
    }
    url = f"{settings.SF_AUTH_URL}?{urllib.parse.urlencode(params)}"
    return {"authorize_url": url}

@router.get("/callback")
async def oauth_callback(code: str):
    # Retrieve the verifier we generated in the /url step
    verifier = pkce_temp_store.get("verifier")
    if not verifier:
        raise HTTPException(status_code=400, detail="PKCE verifier not found. Please restart the /url flow.")

    data = {
        "grant_type": "authorization_code",
        "code": code,
        "client_id": settings.SF_CLIENT_ID,
        "client_secret": settings.SF_CLIENT_SECRET,
        "redirect_uri": settings.SF_REDIRECT_URI,
        "code_verifier": verifier  # PKCE requirement
    }

    async with httpx.AsyncClient() as client:
        res = await client.post(settings.SF_TOKEN_URL, data=data)
        if res.status_code != 200:
            raise HTTPException(status_code=400, detail=res.json())
        
        token_data = res.json()
        return {
            "message": "Success! Copy the refresh_token below into your .env file.",
            "SF_REFRESH_TOKEN": token_data.get("refresh_token")
        }