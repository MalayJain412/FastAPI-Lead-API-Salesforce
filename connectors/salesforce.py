import httpx
from core.config import settings
from connectors.salesforce_auth import get_salesforce_token

async def get_headers():
    token = await get_salesforce_token()
    return {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}

async def get_leads():
    headers = await get_headers()
    query = "SELECT Id, FirstName, LastName, Company, Email, Status FROM Lead"
    async with httpx.AsyncClient() as client:
        res = await client.get(f"{settings.SF_API_BASE}/query", params={"q": query}, headers=headers)
        res.raise_for_status()
        return res.json().get("records", [])

async def create_lead(payload: dict):
    headers = await get_headers()
    async with httpx.AsyncClient() as client:
        res = await client.post(f"{settings.SF_API_BASE}/sobjects/Lead", json=payload, headers=headers)
        res.raise_for_status()
        return res.json()

async def update_lead(lead_id: str, payload: dict):
    headers = await get_headers()
    async with httpx.AsyncClient() as client:
        res = await client.patch(f"{settings.SF_API_BASE}/sobjects/Lead/{lead_id}", json=payload, headers=headers)
        # Salesforce returns 204 No Content for successful updates
        return {"id": lead_id, "status": "updated"} if res.status_code == 204 else res.json()

async def delete_lead(lead_id: str):
    headers = await get_headers()
    async with httpx.AsyncClient() as client:
        res = await client.delete(f"{settings.SF_API_BASE}/sobjects/Lead/{lead_id}", headers=headers)
        return {"id": lead_id, "status": "deleted"} if res.status_code == 204 else res.json()

async def get_summary():
    headers = await get_headers()
    # Summarize leads grouped by Status
    query = "SELECT Status, COUNT(Id) total FROM Lead GROUP BY Status"
    async with httpx.AsyncClient() as client:
        res = await client.get(f"{settings.SF_API_BASE}/query", params={"q": query}, headers=headers)
        return res.json().get("records", [])