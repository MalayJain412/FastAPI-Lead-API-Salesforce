from fastapi import APIRouter
from services.salesforce_service import SalesforceService
from models.lead import LeadCreate, LeadUpdate

router = APIRouter(prefix="/salesforce", tags=["Salesforce Leads"])

@router.get("/leads")
async def fetch_leads():
    return await SalesforceService.get_leads()

@router.get("/leads/summary")
async def summarize():
    return await SalesforceService.summarize_leads()

@router.post("/leads")
async def create(lead: LeadCreate):
    return await SalesforceService.create_lead(lead.dict(exclude_unset=True))

@router.patch("/leads/{lead_id}")
async def update(lead_id: str, lead: LeadUpdate):
    return await SalesforceService.update_lead(lead_id, lead.dict(exclude_unset=True))

@router.delete("/leads/{lead_id}")
async def delete(lead_id: str):
    return await SalesforceService.delete_lead(lead_id)