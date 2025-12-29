#!/usr/bin/env python3
"""
Python Flask SPA - Application Entry Point

This is the main entry point for the Flask application.
Run with: python3 run.py

The application will start on port 5000 by default.
"""

import os
from app import create_app

# Create the Flask application
app = create_app()

if __name__ == '__main__':
    # Get configuration from environment variables
    host = os.environ.get('FLASK_HOST', '0.0.0.0')
    port = int(os.environ.get('FLASK_PORT', 5000))
    debug = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'

    print(f"""
    ╔════════════════════════════════════════════════════════════╗
    ║         Python Flask SPA - GitLab CI/CD                   ║
    ║              Shell Executor Edition                        ║
    ╠════════════════════════════════════════════════════════════╣
    ║  Server: http://{host}:{port}                              ║
    ║  Debug:  {debug}                                           ║
    ╚════════════════════════════════════════════════════════════╝
    """)

    # Start the Flask development server
    app.run(
        host=host,
        port=port,
        debug=debug
    )
