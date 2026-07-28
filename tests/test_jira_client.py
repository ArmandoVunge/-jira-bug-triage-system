"""
Tests for JIRA client.
"""

import pytest
from unittest.mock import Mock, patch, MagicMock

from src.integrations.jira_client import JiraClient
from src.config.settings import JiraSettings
from src.utils.exceptions import JiraConnectionError


@pytest.fixture
def jira_settings():
    """Create JIRA settings for testing."""
    return JiraSettings(
        url="https://test.atlassian.net",
        username="test@example.com",
        api_token="test_token",
        project_key="TEST"
    )


@pytest.fixture
def jira_client(jira_settings):
    """Create JIRA client for testing."""
    return JiraClient(jira_settings)


def test_jira_client_initialization(jira_client):
    """Test JIRA client initialization."""
    assert jira_client.settings.url == "https://test.atlassian.net"
    assert jira_client.settings.project_key == "TEST"


@patch('src.integrations.jira_client.requests.Session')
def test_validate_connection_success(mock_session, jira_client):
    """Test successful JIRA connection validation."""
    mock_response = Mock()
    mock_response.json.return_value = {"name": "Test User"}
    mock_response.raise_for_status.return_value = None
    
    jira_client.session.get = Mock(return_value=mock_response)
    
    result = jira_client.validate_connection()
    
    assert result is True
