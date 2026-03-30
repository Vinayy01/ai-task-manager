"""Logging configuration."""

import logging
import sys


def setup_logging(app):
    """Configure application logging."""
    log_level = logging.DEBUG if app.debug else logging.INFO

    # Format
    formatter = logging.Formatter(
        "[%(asctime)s] %(levelname)s in %(module)s: %(message)s"
    )

    # Stream handler (stdout)
    stream_handler = logging.StreamHandler(sys.stdout)
    stream_handler.setLevel(log_level)
    stream_handler.setFormatter(formatter)

    # File handler
    file_handler = logging.FileHandler("app.log", encoding="utf-8")
    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(formatter)

    # Apply to app logger
    app.logger.handlers.clear()
    app.logger.addHandler(stream_handler)
    app.logger.addHandler(file_handler)
    app.logger.setLevel(log_level)

    # Quiet noisy libraries
    logging.getLogger("werkzeug").setLevel(logging.WARNING)
