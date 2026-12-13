
from unittest.mock import patch, Mock

import requests

from app.data.collectors.rbi_collector import fetch_rbi_context


def test_rbi_source_reachable():
    mock_response = Mock()
    mock_response.text = "<html><body>Reserve Bank of India</body></html>"
    mock_response.raise_for_status.return_value = None

    with patch(
        "app.data.collectors.rbi_collector.requests.get",
        return_value=mock_response
    ):
        result = fetch_rbi_context()

    assert result["status"] == "SOURCE_REACHABLE"
    assert result["repo_rate_percent"] is None


def test_rbi_source_unavailable():
    with patch(
        "app.data.collectors.rbi_collector.requests.get",
        side_effect=requests.RequestException("Network error")
    ):
        result = fetch_rbi_context()

    assert result["status"] == "SOURCE_UNAVAILABLE"
    assert result["repo_rate_percent"] is None
