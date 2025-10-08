from pydantic import BaseModel, Field, EmailStr
from typing import Optional

class SignupRequest(BaseModel):
    # Changed to EmailStr for RFC 5322 validation
    email: EmailStr
    password: str = Field(..., min_length=6)
    full_name: Optional[str] = None

class UserOut(BaseModel):
    id: str
    email: str
    full_name: Optional[str] = None
    created_at: datetime
