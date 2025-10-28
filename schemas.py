from pydantic import BaseModel, EmailStr
from typing import Optional, Dict, Any
from datetime import datetime

# User schemas
class UserBase(BaseModel):
    email: EmailStr
    full_name: str
    phone: Optional[str] = None

class UserCreate(UserBase):
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(UserBase):
    id: int
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

# Token schemas
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None

# Form submission schemas
class FormSubmissionBase(BaseModel):
    form_type: str
    name: str
    email: EmailStr
    phone: Optional[str] = None
    message: Optional[str] = None
    additional_data: Optional[Dict[str, Any]] = None

class FormSubmissionCreate(FormSubmissionBase):
    pass

class FormSubmissionResponse(FormSubmissionBase):
    id: int
    submitted_at: datetime
    user_id: Optional[int] = None
    
    class Config:
        from_attributes = True

