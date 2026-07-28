"""
Task model representing a JIRA issue.
"""

from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field
from enum import Enum


class TaskType(str, Enum):
    """JIRA issue types."""
    BUG = "Bug"
    FEATURE = "Feature"
    TASK = "Task"
    STORY = "Story"
    EPIC = "Epic"


class Priority(str, Enum):
    """Issue priority levels."""
    CRITICAL = "Critical"
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"


class Task(BaseModel):
    """JIRA Task model."""
    id: str = Field(..., description="Task ID (e.g., BT-1234)")
    project_id: str = Field(..., description="Project ID")
    summary: str = Field(..., description="Task summary/title")
    type: TaskType = Field(default=TaskType.TASK, description="Task type")
    priority: Priority = Field(default=Priority.MEDIUM, description="Priority level")
    status: str = Field(default="Open", description="Current status")
    creator_id: str = Field(..., description="Creator user ID")
    creator_name: str = Field(..., description="Creator name")
    assignee_id: Optional[str] = Field(None, description="Assigned user ID")
    assignee_name: Optional[str] = Field(None, description="Assigned user name")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")
    resolved_at: Optional[datetime] = Field(None, description="Resolution timestamp")
    labels: List[str] = Field(default_factory=list, description="Issue labels")
    components: List[str] = Field(default_factory=list, description="Affected components")
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": "BT-1234",
                "project_id": "10001",
                "summary": "Login button broken on mobile",
                "type": "Bug",
                "priority": "High",
                "status": "In Progress",
                "creator_id": "user123",
                "creator_name": "João Silva",
                "assignee_id": "user456",
                "assignee_name": "Maria Santos"
            }
        }
