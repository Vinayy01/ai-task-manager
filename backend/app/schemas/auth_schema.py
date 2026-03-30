"""Marshmallow schemas for auth validation."""

from marshmallow import Schema, fields, validate, validates, ValidationError


class RegisterSchema(Schema):
    """Validates user registration input."""
    username = fields.String(
        required=True,
        validate=[
            validate.Length(min=3, max=80, error="Username must be 3-80 characters."),
            validate.Regexp(r"^[a-zA-Z0-9_]+$", error="Username: letters, numbers, underscores only."),
        ],
    )
    email = fields.Email(required=True, error_messages={"invalid": "Invalid email address."})
    password = fields.String(
        required=True,
        validate=validate.Length(min=6, max=128, error="Password must be 6-128 characters."),
    )


class LoginSchema(Schema):
    """Validates user login input."""
    email = fields.Email(required=True)
    password = fields.String(required=True, validate=validate.Length(min=1))
