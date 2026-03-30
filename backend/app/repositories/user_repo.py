"""User repository — database operations for users."""

from app.extensions import db
from app.models.user import User


class UserRepository:
    """Encapsulates all DB queries for users."""

    @staticmethod
    def create(username, email, password):
        """Create a new user and return it."""
        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        return user

    @staticmethod
    def find_by_email(email):
        """Find a user by email."""
        return User.query.filter_by(email=email).first()

    @staticmethod
    def find_by_username(username):
        """Find a user by username."""
        return User.query.filter_by(username=username).first()

    @staticmethod
    def find_by_id(user_id):
        """Find a user by ID."""
        return User.query.get(user_id)
