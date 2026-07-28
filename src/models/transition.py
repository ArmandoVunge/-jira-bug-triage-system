"""
Transition model representing a status change in JIRA.
"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field
from uuid import UUID


class Transition(BaseModel):
    """JIRA Transition model."""
    id: UUID = Field(..., description="Transition ID (UUID)")
    task_id: str = Field(..., description="Task ID")
    from_status: str = Field(..., description="Previous status")
    to_status: str = Field(..., description="New status")
    timestamp: datetime = Field(..., description="Transition timestamp")
    user_id: str = Field(..., description="User who made the transition")
    user_name: str = Field(..., description="User name")
    duration_previous_status_seconds: int = Field(
        ..., description="Time spent in previous status (seconds)"
    )
    comment: Optional[str] = Field(None, description="Transition comment")
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": "550e8400-e29b-41d4-a716-446655440000",
                "task_id": "BT-1234",
                "from_status": "Open",
                "to_status": "In Progress",
                "timestamp": "2024-01-15T10:30:00Z",
                "user_id": "user456",
                "user_name": "Maria Santos",
                "duration_previous_status_seconds": 86400
            }
        }
