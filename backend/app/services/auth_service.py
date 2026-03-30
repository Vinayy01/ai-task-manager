"""Auth service — business logic for authentication."""

import logging
from flask_jwt_extended import create_access_token

from app.repositories.user_repo import UserRepository
from app.utils.errors import AppError, ConflictError, UnauthorizedError

logger = logging.getLogger(__name__)


class AuthService:
    """Handles authentication business logic."""

    @staticmethod
    def register(username, email, password):
        """Register a new user."""
        if UserRepository.find_by_email(email):
            raise ConflictError("Email is already registered.")
        if UserRepository.find_by_username(username):
            raise ConflictError("Username is already taken.")

        user = UserRepository.create(username, email, password)
        logger.info("User registered: %s (id=%d)", username, user.id)

        token = create_access_token(identity=str(user.id))
        return {"user": user.to_dict(), "access_token": token}

    @staticmethod
    def login(email, password):
        """Authenticate user and return JWT."""
        user = UserRepository.find_by_email(email)
        if not user or not user.check_password(password):
            raise UnauthorizedError("Invalid email or password.")

        token = create_access_token(identity=str(user.id))
        logger.info("User logged in: %s (id=%d)", user.username, user.id)
        return {"user": user.to_dict(), "access_token": token}

    @staticmethod
    def get_current_user(user_id):
        """Get user by ID."""
        user = UserRepository.find_by_id(user_id)
        if not user:
            raise UnauthorizedError("User not found.")
        return user.to_dict()
