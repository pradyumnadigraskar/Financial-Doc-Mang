from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from models import RoleEnum

class UserCreate(BaseModel):
    username: str
    password: str
    role: RoleEnum = RoleEnum.client

class Token(BaseModel):
    access_token: str
    token_type: str

class DocumentResponse(BaseModel):
    document_id: int
    title: str
    company_name: str
    document_type: str
    uploaded_by: int
    created_at: datetime
    
    class Config:
        orm_mode = True

class SearchQuery(BaseModel):
    query: str
    top_k: Optional[int] = 5