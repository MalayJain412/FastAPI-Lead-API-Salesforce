from pydantic import BaseModel, EmailStr
from typing import Optional

class LeadBase(BaseModel):
    FirstName: Optional[str] = None
    LastName: str
    Company: str
    Email: Optional[EmailStr] = None
    Status: Optional[str] = "Open - Not Contacted"

class LeadCreate(LeadBase):
    pass

class LeadUpdate(BaseModel):
    FirstName: Optional[str] = None
    LastName: Optional[str] = None
    Company: Optional[str] = None
    Email: Optional[EmailStr] = None
    Status: Optional[str] = None