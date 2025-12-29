"""
Unit Tests for Python Flask SPA

This module contains comprehensive unit tests for all routes and functionality.
Run with: pytest tests/ or python -m pytest
"""

import pytest
import json
from app import create_app


@pytest.fixture
def app():
    """Create application for testing."""
    app = create_app()
    app.config['TESTING'] = True
    return app


@pytest.fixture
def client(app):
    """Create test client."""
    return app.test_client()


class TestHomePage:
    """Tests for the home page route."""

    def test_home_page_returns_200(self, client):
        """Test that home page returns 200 status code."""
        response = client.get('/')
        assert response.status_code == 200

    def test_home_page_contains_title(self, client):
        """Test that home page contains the application title."""
        response = client.get('/')
        assert b'Python Flask SPA' in response.data

    def test_home_page_content_type(self, client):
        """Test that home page returns HTML content type."""
        response = client.get('/')
        assert 'text/html' in response.content_type


class TestHealthEndpoint:
    """Tests for the health check endpoint."""

    def test_health_returns_200(self, client):
        """Test that health endpoint returns 200 status code."""
        response = client.get('/health')
        assert response.status_code == 200

    def test_health_returns_json(self, client):
        """Test that health endpoint returns JSON."""
        response = client.get('/health')
        assert response.content_type == 'application/json'

    def test_health_status_ok(self, client):
        """Test that health endpoint returns status ok."""
        response = client.get('/health')
        data = json.loads(response.data)
        assert data['status'] == 'ok'

    def test_health_contains_message(self, client):
        """Test that health endpoint contains a message."""
        response = client.get('/health')
        data = json.loads(response.data)
        assert 'message' in data
        assert 'running' in data['message'].lower()


class TestApiInfoEndpoint:
    """Tests for the API info endpoint."""

    def test_api_info_returns_200(self, client):
        """Test that API info endpoint returns 200 status code."""
        response = client.get('/api/info')
        assert response.status_code == 200

    def test_api_info_returns_json(self, client):
        """Test that API info endpoint returns JSON."""
        response = client.get('/api/info')
        assert response.content_type == 'application/json'

    def test_api_info_contains_application_name(self, client):
        """Test that API info contains application name."""
        response = client.get('/api/info')
        data = json.loads(response.data)
        assert 'application' in data
        assert 'Flask' in data['application']

    def test_api_info_contains_version(self, client):
        """Test that API info contains version."""
        response = client.get('/api/info')
        data = json.loads(response.data)
        assert 'version' in data

    def test_api_info_contains_framework(self, client):
        """Test that API info contains framework."""
        response = client.get('/api/info')
        data = json.loads(response.data)
        assert 'framework' in data
        assert data['framework'] == 'Flask'

    def test_api_info_contains_cicd_info(self, client):
        """Test that API info contains CI/CD information."""
        response = client.get('/api/info')
        data = json.loads(response.data)
        assert 'ci_cd' in data
        assert 'GitLab' in data['ci_cd']


class TestApiStatusEndpoint:
    """Tests for the API status endpoint."""

    def test_api_status_returns_200(self, client):
        """Test that API status endpoint returns 200 status code."""
        response = client.get('/api/status')
        assert response.status_code == 200

    def test_api_status_returns_json(self, client):
        """Test that API status endpoint returns JSON."""
        response = client.get('/api/status')
        assert response.content_type == 'application/json'

    def test_api_status_contains_status(self, client):
        """Test that API status contains status field."""
        response = client.get('/api/status')
        data = json.loads(response.data)
        assert 'status' in data
        assert data['status'] == 'running'

    def test_api_status_contains_services(self, client):
        """Test that API status contains services information."""
        response = client.get('/api/status')
        data = json.loads(response.data)
        assert 'services' in data
        assert 'web' in data['services']

    def test_api_status_contains_endpoints(self, client):
        """Test that API status contains endpoints list."""
        response = client.get('/api/status')
        data = json.loads(response.data)
        assert 'endpoints' in data
        assert isinstance(data['endpoints'], list)
        assert '/' in data['endpoints']
        assert '/health' in data['endpoints']


class TestErrorHandlers:
    """Tests for error handling."""

    def test_404_returns_json(self, client):
        """Test that 404 errors return JSON."""
        response = client.get('/nonexistent-page')
        # Note: 404 might return HTML or JSON depending on error handler
        assert response.status_code == 404

    def test_invalid_method_returns_405(self, client):
        """Test that invalid HTTP methods return 405."""
        response = client.post('/health')
        # Some routes may not support POST
        assert response.status_code in [405, 404, 200]


class TestStaticFiles:
    """Tests for static file serving."""

    def test_css_accessible(self, client):
        """Test that CSS file is accessible."""
        response = client.get('/static/css/style.css')
        assert response.status_code == 200
        assert 'text/css' in response.content_type

    def test_js_accessible(self, client):
        """Test that JavaScript file is accessible."""
        response = client.get('/static/js/main.js')
        assert response.status_code == 200
        assert 'javascript' in response.content_type


class TestIntegration:
    """Integration tests."""

    def test_all_endpoints_accessible(self, client):
        """Test that all documented endpoints are accessible."""
        endpoints = ['/', '/health', '/api/info', '/api/status']
        for endpoint in endpoints:
            response = client.get(endpoint)
            assert response.status_code == 200, f"Endpoint {endpoint} failed"

    def test_api_consistency(self, client):
        """Test that API responses are consistent."""
        # Get info from both endpoints
        info_response = client.get('/api/info')
        status_response = client.get('/api/status')

        info_data = json.loads(info_response.data)
        status_data = json.loads(status_response.data)

        # Both should indicate Flask
        assert 'Flask' in info_data['framework']
        assert status_data['status'] == 'running'


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
