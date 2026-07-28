"""
Tests for metrics calculator.
"""

import pytest
from datetime import datetime, timedelta

from src.metrics.calculator import MetricsCalculator
from src.models.task import Task, TaskType, Priority
from src.models.transition import Transition


def test_calculate_lead_time_simple(test_task, test_transitions):
    """Test lead time calculation."""
    lead_time = MetricsCalculator.calculate_lead_time(test_task, test_transitions)
    
    # Should be 2 days = 48 hours
    assert lead_time > 0
    assert isinstance(lead_time, float)


def test_calculate_cycle_time_simple(test_task, test_transitions):
    """Test cycle time calculation."""
    cycle_time = MetricsCalculator.calculate_cycle_time(test_task, test_transitions)
    
    # Should be less than lead time (starts from "In Progress")
    assert cycle_time > 0
    assert isinstance(cycle_time, float)


def test_calculate_blocked_time_no_blocked(test_transitions):
    """Test blocked time when no blocked status exists."""
    blocked_time = MetricsCalculator.calculate_blocked_time(test_transitions)
    
    assert blocked_time == 0.0


def test_regression_count_no_regression(test_transitions):
    """Test regression count with no regressions."""
    regression_count = MetricsCalculator.calculate_regression_count(test_transitions)
    
    assert regression_count == 0
