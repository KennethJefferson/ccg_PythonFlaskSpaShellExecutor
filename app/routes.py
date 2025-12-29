"""
Application Routes

This module defines all the routes/endpoints for the Flask application.
Uses Blueprint for modular route organization.
"""

from flask import Blueprint, render_template, jsonify

# Create the main blueprint
main_bp = Blueprint('main', __name__)


@main_bp.route('/')
def index():
    """
    Home page route.

    Returns:
        Rendered index.html template
    """
    return render_template('index.html')


@main_bp.route('/health')
def health():
    """
    Health check endpoint for Kubernetes probes.

    Returns:
        JSON response with status ok
    """
    return jsonify({
        'status': 'ok',
        'message': 'Python Flask application is running'
    })


@main_bp.route('/api/info')
def api_info():
    """
    API information endpoint.

    Returns:
        JSON response with application information
    """
    return jsonify({
        'application': 'Python Flask SPA',
        'version': '1.0.0',
        'framework': 'Flask',
        'python_version': '3.x',
        'ci_cd': 'GitLab CI/CD with Shell Executor',
        'deployment': 'Kubernetes (EKS)'
    })


@main_bp.route('/api/status')
def api_status():
    """
    Application status endpoint.

    Returns:
        JSON response with detailed status information
    """
    return jsonify({
        'status': 'running',
        'services': {
            'web': 'active',
            'database': 'not_configured'
        },
        'endpoints': [
            '/',
            '/health',
            '/api/info',
            '/api/status'
        ]
    })


@main_bp.errorhandler(404)
def not_found(error):
    """
    404 error handler.

    Args:
        error: The error object

    Returns:
        JSON response with error message
    """
    return jsonify({
        'error': 'Not Found',
        'message': 'The requested resource was not found'
    }), 404


@main_bp.errorhandler(500)
def internal_error(error):
    """
    500 error handler.

    Args:
        error: The error object

    Returns:
        JSON response with error message
    """
    return jsonify({
        'error': 'Internal Server Error',
        'message': 'An internal server error occurred'
    }), 500
