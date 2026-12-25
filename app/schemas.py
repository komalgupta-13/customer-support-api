from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field
class TicketCreate(BaseModel):
    customer_name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    problem: str = Field(..., min_length=5, max_length=500)
    category: str = Field(..., min_length=2, max_length=50)
class TicketUpdate(BaseModel):
    problem: Optional[str] = Field(None, min_length=5, max_length=500)
    category: Optional[str] = Field(None, min_length=2, max_length=50)
    status: Optional[str] = Field(None, min_length=2, max_length=30)
class TicketResponse(BaseModel):
    id: int
    customer_name: str
    email: str
    problem: str
    category: str
    status: str
    created_at: datetime
    class Config:
        from_attributes = True