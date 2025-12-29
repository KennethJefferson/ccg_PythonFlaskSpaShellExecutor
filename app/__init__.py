"""
Flask Application Factory

This module initializes the Flask application and registers all blueprints,
configurations, and extensions.
"""

from flask import Flask
import os


def create_app(config_name=None):
    """
    Application factory function.

    Creates and configures the Flask application instance.

    Args:
        config_name: Optional configuration name (development, testing, production)

    Returns:
        Flask application instance
    """
    app = Flask(__name__)

    # Configuration
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
    app.config['DEBUG'] = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'

    # Register routes
    from app.routes import main_bp
    app.register_blueprint(main_bp)

    return app


# Create the application instance for import
app = create_app()
