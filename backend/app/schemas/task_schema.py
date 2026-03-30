"""Marshmallow schemas for task validation."""

from marshmallow import Schema, fields, validate


class TaskCreateSchema(Schema):
    """Validates task creation input."""
    title = fields.String(
        required=True,
        validate=validate.Length(min=1, max=200, error="Title must be 1-200 characters."),
    )
    description = fields.String(load_default="", validate=validate.Length(max=5000))
    priority = fields.String(
        load_default="medium",
        validate=validate.OneOf(["low", "medium", "high", "critical"], error="Invalid priority."),
    )
    status = fields.String(
        load_default="pending",
        validate=validate.OneOf(["pending", "in_progress", "completed"], error="Invalid status."),
    )
    due_date = fields.DateTime(load_default=None, format="iso")


class TaskUpdateSchema(Schema):
    """Validates task update input — all fields optional."""
    title = fields.String(validate=validate.Length(min=1, max=200))
    description = fields.String(validate=validate.Length(max=5000))
    priority = fields.String(validate=validate.OneOf(["low", "medium", "high", "critical"]))
    status = fields.String(validate=validate.OneOf(["pending", "in_progress", "completed"]))
    due_date = fields.DateTime(format="iso", allow_none=True)


class TaskFilterSchema(Schema):
    """Validates task list query parameters."""
    status = fields.String(validate=validate.OneOf(["pending", "in_progress", "completed"]))
    priority = fields.String(validate=validate.OneOf(["low", "medium", "high", "critical"]))
    search = fields.String(validate=validate.Length(max=200))
    sort_by = fields.String(
        load_default="created_at",
        validate=validate.OneOf(["created_at", "due_date", "priority", "status"]),
    )
    order = fields.String(load_default="desc", validate=validate.OneOf(["asc", "desc"]))
