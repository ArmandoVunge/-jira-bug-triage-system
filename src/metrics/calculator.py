"""
Metrics calculation engine.

Calculates Lead Time, Cycle Time, and other workflow metrics.
"""

from typing import List, Tuple, Optional
from datetime import datetime, timedelta
from src.models.task import Task
from src.models.transition import Transition
from src.models.metric import Metric
from src.utils.logger import get_logger

logger = get_logger(__name__)


class MetricsCalculator:
    """Calculator for workflow metrics."""
    
    # Status definitions
    IN_PROGRESS_STATUSES = {
        "In Progress",
        "Em Progresso",
        "In Development",
        "WIP"
    }
    
    BLOCKED_STATUSES = {
        "Blocked",
        "Bloqueado",
        "On Hold"
    }
    
    DONE_STATUSES = {
        "Done",
        "Resolvido",
        "Concluído",
        "Closed"
    }
    
    @staticmethod
    def calculate_lead_time(
        task: Task,
        transitions: List[Transition]
    ) -> float:
        """Calculate Lead Time in hours.
        
        Lead Time = Time from task creation to completion
        
        Args:
            task: Task object
            transitions: List of transitions
            
        Returns:
            Lead Time in hours
        """
        if not task.resolved_at:
            # Task not yet resolved, return time since creation
            elapsed = datetime.now(task.created_at.tzinfo) - task.created_at
        else:
            elapsed = task.resolved_at - task.created_at
        
        return elapsed.total_seconds() / 3600
    
    @staticmethod
    def calculate_cycle_time(
        task: Task,
        transitions: List[Transition]
    ) -> float:
        """Calculate Cycle Time in hours.
        
        Cycle Time = Time from first "In Progress" to completion
        
        Args:
            task: Task object
            transitions: List of transitions
            
        Returns:
            Cycle Time in hours
        """
        if not transitions:
            return 0.0
        
        # Find first In Progress transition
        first_in_progress = None
        for transition in sorted(transitions, key=lambda t: t.timestamp):
            if transition.to_status in MetricsCalculator.IN_PROGRESS_STATUSES:
                first_in_progress = transition
                break
        
        if not first_in_progress:
            return 0.0
        
        if not task.resolved_at:
            end_time = datetime.now(first_in_progress.timestamp.tzinfo)
        else:
            end_time = task.resolved_at
        
        elapsed = end_time - first_in_progress.timestamp
        return elapsed.total_seconds() / 3600
    
    @staticmethod
    def calculate_blocked_time(
        transitions: List[Transition]
    ) -> float:
        """Calculate time spent in Blocked status.
        
        Args:
            transitions: List of transitions
            
        Returns:
            Blocked time in hours
        """
        blocked_time = 0.0
        sorted_transitions = sorted(transitions, key=lambda t: t.timestamp)
        
        blocked_start = None
        
        for transition in sorted_transitions:
            if transition.to_status in MetricsCalculator.BLOCKED_STATUSES:
                blocked_start = transition.timestamp
            elif blocked_start and transition.to_status not in MetricsCalculator.BLOCKED_STATUSES:
                elapsed = transition.timestamp - blocked_start
                blocked_time += elapsed.total_seconds() / 3600
                blocked_start = None
        
        # If still blocked, count until now
        if blocked_start:
            elapsed = datetime.now(blocked_start.tzinfo) - blocked_start
            blocked_time += elapsed.total_seconds() / 3600
        
        return blocked_time
    
    @staticmethod
    def calculate_regression_count(transitions: List[Transition]) -> int:
        """Count number of regressions (backward transitions).
        
        Args:
            transitions: List of transitions
            
        Returns:
            Number of regressions
        """
        regression_count = 0
        
        # Simple heuristic: transitions back to earlier stages
        # E.g., from "Done" back to "In Progress"
        done_reached = False
        
        sorted_transitions = sorted(transitions, key=lambda t: t.timestamp)
        
        for transition in sorted_transitions:
            if transition.to_status in MetricsCalculator.DONE_STATUSES:
                done_reached = True
            elif done_reached and transition.to_status not in MetricsCalculator.DONE_STATUSES:
                regression_count += 1
        
        return regression_count
