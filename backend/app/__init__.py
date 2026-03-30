"""Flask application factory."""

import os
from flask import Flask
from dotenv import load_dotenv

from app.config import config_by_name
from app.extensions import db, jwt, cors
from app.utils.logger import setup_logging
from app.utils.errors import register_error_handlers


def create_app(config_name=None):
    """Create and configure the Flask application."""
    load_dotenv()

    if config_name is None:
        config_name = os.getenv("FLASK_ENV", "development")

    app = Flask(__name__)
    app.config.from_object(config_by_name[config_name])

    # Initialize extensions
    db.init_app(app)
    jwt.init_app(app)
    cors.init_app(app, resources={r"/api/*": {"origins": "*"}})

    # Setup logging
    setup_logging(app)

    # Register error handlers
    register_error_handlers(app)

    # Register blueprints
    from app.routes.auth import auth_bp
    from app.routes.tasks import tasks_bp

    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(tasks_bp, url_prefix="/api/tasks")

    # Create database tables
    with app.app_context():
        db.create_all()

    app.logger.info("Application started successfully [env=%s]", config_name)
    return app
