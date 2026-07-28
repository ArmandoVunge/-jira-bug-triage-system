"""
Custom exceptions for the application.
"""


class JiraTriageException(Exception):
    """Base exception for JIRA Triage System."""
    pass


class JiraConnectionError(JiraTriageException):
    """Exception raised when JIRA connection fails."""
    pass


class JiraWebhookError(JiraTriageException):
    """Exception raised for webhook processing errors."""
    pass


class MetricsCalculationError(JiraTriageException):
    """Exception raised during metrics calculation."""
    pass


class DatabaseError(JiraTriageException):
    """Exception raised for database operations."""
    pass


class ValidationError(JiraTriageException):
    """Exception raised for data validation errors."""
    pass
