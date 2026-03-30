"""Custom error handlers and exception classes."""

from flask import jsonify
from marshmallow import ValidationError


class AppError(Exception):
    """Base application error."""
    def __init__(self, message, status_code=400):
        super().__init__(message)
        self.message = message
        self.status_code = status_code


class NotFoundError(AppError):
    """Resource not found."""
    def __init__(self, message="Resource not found"):
        super().__init__(message, 404)


class UnauthorizedError(AppError):
    """Authentication required."""
    def __init__(self, message="Authentication required"):
        super().__init__(message, 401)


class ConflictError(AppError):
    """Resource conflict (e.g., duplicate)."""
    def __init__(self, message="Resource already exists"):
        super().__init__(message, 409)


def register_error_handlers(app):
    """Register global error handlers on the Flask app."""

    @app.errorhandler(AppError)
    def handle_app_error(error):
        app.logger.warning("AppError: %s [%d]", error.message, error.status_code)
        return jsonify({"error": error.message}), error.status_code

    @app.errorhandler(ValidationError)
    def handle_validation_error(error):
        app.logger.warning("ValidationError: %s", error.messages)
        return jsonify({"error": "Validation failed", "details": error.messages}), 400

    @app.errorhandler(404)
    def handle_404(error):
        return jsonify({"error": "Endpoint not found"}), 404

    @app.errorhandler(500)
    def handle_500(error):
        app.logger.error("Internal server error: %s", str(error))
        return jsonify({"error": "Internal server error"}), 500
