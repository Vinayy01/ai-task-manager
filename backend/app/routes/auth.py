"""Auth routes — registration, login, and current user."""

from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from app.schemas.auth_schema import RegisterSchema, LoginSchema
from app.services.auth_service import AuthService

auth_bp = Blueprint("auth", __name__)

register_schema = RegisterSchema()
login_schema = LoginSchema()


@auth_bp.route("/register", methods=["POST"])
def register():
    """Register a new user account."""
    data = register_schema.load(request.get_json() or {})
    result = AuthService.register(
        username=data["username"],
        email=data["email"],
        password=data["password"],
    )
    return jsonify(result), 201


@auth_bp.route("/login", methods=["POST"])
def login():
    """Authenticate and return a JWT."""
    data = login_schema.load(request.get_json() or {})
    result = AuthService.login(email=data["email"], password=data["password"])
    return jsonify(result), 200


@auth_bp.route("/me", methods=["GET"])
@jwt_required()
def me():
    """Return the current authenticated user's data."""
    user_id = int(get_jwt_identity())
    user = AuthService.get_current_user(user_id)
    return jsonify(user), 200
