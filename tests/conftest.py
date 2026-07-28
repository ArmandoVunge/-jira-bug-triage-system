"""
Shared fixtures and configuration for tests.
"""

import pytest
from datetime import datetime
from uuid import uuid4

from src.models.task import Task, TaskType, Priority
from src.models.transition import Transition
from src.models.user import User
from src.config.settings import Settings


@pytest.fixture
def test_user():
    """Create a test user."""
    return User(
        id="test_user_1",
        name="Test User",
        email="test@example.com",
        active=True
    )


@pytest.fixture
def test_task():
    """Create a test task."""
    return Task(
        id="TEST-1",
        project_id="10001",
        summary="Test Issue",
        type=TaskType.BUG,
        priority=Priority.HIGH,
        status="Open",
        creator_id="user1",
        creator_name="Creator",
        assignee_id="user2",
        assignee_name="Assignee",
        created_at=datetime(2024, 1, 1, 10, 0, 0),
        updated_at=datetime(2024, 1, 2, 10, 0, 0),
        resolved_at=datetime(2024, 1, 3, 10, 0, 0),
        labels=["bug", "urgent"],
        components=["backend"]
    )


@pytest.fixture
def test_transitions():
    """Create test transitions."""
    return [
        Transition(
            id=uuid4(),
            task_id="TEST-1",
            from_status="Open",
            to_status="In Progress",
            timestamp=datetime(2024, 1, 1, 11, 0, 0),
            user_id="user2",
            user_name="Assignee",
            duration_previous_status_seconds=3600
        ),
        Transition(
            id=uuid4(),
            task_id="TEST-1",
            from_status="In Progress",
            to_status="Done",
            timestamp=datetime(2024, 1, 2, 15, 0, 0),
            user_id="user2",
            user_name="Assignee",
            duration_previous_status_seconds=86400
        )
    ]
