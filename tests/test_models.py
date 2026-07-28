"""
Tests for data models.
"""

import pytest
from datetime import datetime
from uuid import uuid4

from src.models.task import Task, TaskType, Priority
from src.models.transition import Transition
from src.models.user import User
from src.models.metric import Metric


def test_task_model_creation():
    """Test Task model creation."""
    task = Task(
        id="TEST-1",
        project_id="10001",
        summary="Test Issue",
        type=TaskType.BUG,
        priority=Priority.HIGH,
        status="Open",
        creator_id="user1",
        creator_name="Creator Name",
        created_at=datetime.now(),
        updated_at=datetime.now()
    )
    
    assert task.id == "TEST-1"
    assert task.type == TaskType.BUG
    assert task.priority == Priority.HIGH


def test_user_model_creation():
    """Test User model creation."""
    user = User(
        id="user1",
        name="Test User",
        email="test@example.com",
        active=True
    )
    
    assert user.id == "user1"
    assert user.name == "Test User"
    assert user.active is True


def test_transition_model_creation():
    """Test Transition model creation."""
    transition = Transition(
        id=uuid4(),
        task_id="TEST-1",
        from_status="Open",
        to_status="In Progress",
        timestamp=datetime.now(),
        user_id="user1",
        user_name="User Name",
        duration_previous_status_seconds=3600
    )
    
    assert transition.task_id == "TEST-1"
    assert transition.from_status == "Open"
    assert transition.to_status == "In Progress"
