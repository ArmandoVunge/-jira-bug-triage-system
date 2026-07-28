"""
Metric model for calculated metrics.
"""

from datetime import datetime, date
from typing import Optional
from pydantic import BaseModel, Field
from uuid import UUID


class Metric(BaseModel):
    """Calculated metric model."""
    id: UUID = Field(..., description="Metric ID")
    task_id: str = Field(..., description="Task ID")
    date: date = Field(..., description="Metric date")
    lead_time_hours: float = Field(..., description="Lead time in hours")
    cycle_time_hours: float = Field(..., description="Cycle time in hours")
    blocked_time_hours: float = Field(default=0, description="Blocked time in hours")
    transition_count: int = Field(..., description="Number of transitions")
    regression_count: int = Field(
        default=0, description="Number of regressions (backward transitions)"
    )
    sla_met: bool = Field(..., description="Whether SLA was met")
    calculated_at: datetime = Field(..., description="When metric was calculated")
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": "550e8400-e29b-41d4-a716-446655440000",
                "task_id": "BT-1234",
                "date": "2024-01-15",
                "lead_time_hours": 48.5,
                "cycle_time_hours": 36.2,
                "blocked_time_hours": 8.0,
                "transition_count": 5,
                "regression_count": 1,
                "sla_met": True
            }
        }
