"""
Pytest Configuration and Fixtures

This module contains shared fixtures and configuration for pytest.
"""

import pytest
import os
import sys

# Add the parent directory to the path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app


@pytest.fixture(scope='session')
def app():
    """
    Create application for the testing session.

    This fixture has session scope, meaning the app is created once
    for all tests in the session.
    """
    app = create_app()
    app.config.update({
        'TESTING': True,
        'DEBUG': False,
    })
    return app


@pytest.fixture(scope='function')
def client(app):
    """
    Create a test client for each test function.

    This fixture has function scope, meaning a new client is created
    for each test function.
    """
    return app.test_client()


@pytest.fixture(scope='function')
def runner(app):
    """
    Create a CLI runner for testing CLI commands.
    """
    return app.test_cli_runner()


@pytest.fixture
def sample_json_data():
    """
    Provide sample JSON data for testing.
    """
    return {
        'name': 'Test Application',
        'version': '1.0.0',
        'environment': 'testing'
    }
