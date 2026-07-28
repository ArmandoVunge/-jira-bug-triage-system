"""
User model representing a JIRA user.
"""

from pydantic import BaseModel, Field, EmailStr
from typing import Optional


class User(BaseModel):
    """JIRA User model."""
    id: str = Field(..., description="User ID")
    name: str = Field(..., description="User display name")
    email: EmailStr = Field(..., description="User email")
    avatar_url: Optional[str] = Field(None, description="Avatar URL")
    active: bool = Field(default=True, description="Is user active")
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": "user123",
                "name": "João Silva",
                "email": "joao.silva@company.com",
                "active": True
            }
        }
