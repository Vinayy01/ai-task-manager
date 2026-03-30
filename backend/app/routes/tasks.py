"""Task routes — CRUD operations, AI suggestions, and stats."""

from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from app.schemas.task_schema import TaskCreateSchema, TaskUpdateSchema, TaskFilterSchema
from app.services.task_service import TaskService

tasks_bp = Blueprint("tasks", __name__)

create_schema = TaskCreateSchema()
update_schema = TaskUpdateSchema()
filter_schema = TaskFilterSchema()


@tasks_bp.route("", methods=["GET"])
@jwt_required()
def list_tasks():
    """List all tasks for the current user with optional filters."""
    user_id = int(get_jwt_identity())
    filters = filter_schema.load(request.args.to_dict())
    tasks = TaskService.get_tasks(user_id, filters)
    return jsonify({"tasks": tasks, "count": len(tasks)}), 200


@tasks_bp.route("", methods=["POST"])
@jwt_required()
def create_task():
    """Create a new task."""
    user_id = int(get_jwt_identity())
    data = create_schema.load(request.get_json() or {})
    task = TaskService.create_task(user_id, data)
    return jsonify(task), 201


@tasks_bp.route("/<int:task_id>", methods=["GET"])
@jwt_required()
def get_task(task_id):
    """Get a single task."""
    user_id = int(get_jwt_identity())
    task = TaskService.get_task(task_id, user_id)
    return jsonify(task), 200


@tasks_bp.route("/<int:task_id>", methods=["PUT"])
@jwt_required()
def update_task(task_id):
    """Update a task."""
    user_id = int(get_jwt_identity())
    data = update_schema.load(request.get_json() or {})
    task = TaskService.update_task(task_id, user_id, data)
    return jsonify(task), 200


@tasks_bp.route("/<int:task_id>", methods=["DELETE"])
@jwt_required()
def delete_task(task_id):
    """Delete a task."""
    user_id = int(get_jwt_identity())
    TaskService.delete_task(task_id, user_id)
    return jsonify({"message": "Task deleted successfully."}), 200


@tasks_bp.route("/<int:task_id>/ai-suggest", methods=["POST"])
@jwt_required()
def ai_suggest(task_id):
    """Get AI priority suggestion for a task."""
    user_id = int(get_jwt_identity())
    result = TaskService.ai_suggest(task_id, user_id)
    return jsonify({"suggestion": result}), 200


@tasks_bp.route("/ai-analyze", methods=["POST"])
@jwt_required()
def ai_analyze():
    """Analyze task text without creating a task (preview)."""
    body = request.get_json() or {}
    title = body.get("title", "")
    description = body.get("description", "")
    if not title:
        return jsonify({"error": "Title is required."}), 400
    result = TaskService.ai_analyze_text(title, description)
    return jsonify({"analysis": result}), 200


@tasks_bp.route("/stats", methods=["GET"])
@jwt_required()
def stats():
    """Get task statistics for the current user."""
    user_id = int(get_jwt_identity())
    data = TaskService.get_stats(user_id)
    return jsonify(data), 200
