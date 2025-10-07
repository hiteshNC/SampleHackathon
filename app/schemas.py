from typing import Optional
from datetime import datetime
from pydantic import BaseModel, Field

class SignupRequest(BaseModel):
    # Intentionally 'str' instead of EmailStr for the demo.
    email: str = Field(..., min_length=3)
    password: str = Field(..., min_length=6)
    full_name: Optional[str] = None

class UserOut(BaseModel):
    id: str
    email: str
    full_name: Optional[str] = None
    created_at: datetime
