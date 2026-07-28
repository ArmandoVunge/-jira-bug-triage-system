"""
JIRA API client for interacting with JIRA.
"""

import requests
from typing import Optional, List, Dict, Any
from datetime import datetime
from requests.auth import HTTPBasicAuth
from requests.exceptions import RequestException, Timeout, ConnectionError as RequestsConnectionError

from src.utils.logger import get_logger
from src.utils.exceptions import JiraConnectionError
from src.config.settings import JiraSettings
from src.models.task import Task, TaskType, Priority

logger = get_logger(__name__)


class JiraClient:
    """Client for JIRA API communication."""
    
    def __init__(self, settings: JiraSettings):
        """Initialize JIRA client.
        
        Args:
            settings: JIRA settings
        """
        self.settings = settings
        self.base_url = settings.url.rstrip('/')
        self.auth = HTTPBasicAuth(settings.username, settings.api_token)
        self.session = requests.Session()
        self.session.auth = self.auth
        self.session.timeout = settings.timeout
    
    def get_issue(self, issue_id: str) -> Dict[str, Any]:
        """Get a single issue from JIRA.
        
        Args:
            issue_id: Issue ID (e.g., "BT-1234")
            
        Returns:
            Issue data
            
        Raises:
            JiraConnectionError: If connection fails
        """
        url = f"{self.base_url}/rest/api/3/issues/{issue_id}"
        
        try:
            response = self.session.get(url)
            response.raise_for_status()
            return response.json()
        except (RequestException, Timeout, RequestsConnectionError) as e:
            logger.error(f"Failed to get issue {issue_id}: {str(e)}")
            raise JiraConnectionError(f"Failed to get issue {issue_id}: {str(e)}") from e
    
    def get_issues_by_project(self, project_key: str, max_results: int = 50) -> List[Dict[str, Any]]:
        """Get all issues for a project.
        
        Args:
            project_key: Project key (e.g., "BT")
            max_results: Maximum results to return
            
        Returns:
            List of issue data
            
        Raises:
            JiraConnectionError: If connection fails
        """
        url = f"{self.base_url}/rest/api/3/search"
        params = {
            'jql': f'project = {project_key}',
            'maxResults': max_results,
            'expand': 'changelog'
        }
        
        try:
            response = self.session.get(url, params=params)
            response.raise_for_status()
            data = response.json()
            return data.get('issues', [])
        except (RequestException, Timeout, RequestsConnectionError) as e:
            logger.error(f"Failed to get issues for project {project_key}: {str(e)}")
            raise JiraConnectionError(
                f"Failed to get issues for project {project_key}: {str(e)}"
            ) from e
    
    def get_issue_changelog(self, issue_id: str) -> List[Dict[str, Any]]:
        """Get changelog for an issue.
        
        Args:
            issue_id: Issue ID
            
        Returns:
            List of changelog entries
            
        Raises:
            JiraConnectionError: If connection fails
        """
        url = f"{self.base_url}/rest/api/3/issues/{issue_id}"
        params = {'expand': 'changelog'}
        
        try:
            response = self.session.get(url, params=params)
            response.raise_for_status()
            data = response.json()
            
            changelog = data.get('changelog', {})
            return changelog.get('histories', [])
        except (RequestException, Timeout, RequestsConnectionError) as e:
            logger.error(f"Failed to get changelog for {issue_id}: {str(e)}")
            raise JiraConnectionError(
                f"Failed to get changelog for {issue_id}: {str(e)}"
            ) from e
    
    def validate_connection(self) -> bool:
        """Validate connection to JIRA.
        
        Returns:
            True if connection is valid
            
        Raises:
            JiraConnectionError: If connection fails
        """
        url = f"{self.base_url}/rest/api/3/myself"
        
        try:
            response = self.session.get(url)
            response.raise_for_status()
            logger.info("JIRA connection validated successfully")
            return True
        except (RequestException, Timeout, RequestsConnectionError) as e:
            logger.error(f"JIRA connection validation failed: {str(e)}")
            raise JiraConnectionError(f"JIRA connection failed: {str(e)}") from e
