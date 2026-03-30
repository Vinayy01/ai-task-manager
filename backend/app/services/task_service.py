"""Task service — business logic for tasks."""

import logging
from app.repositories.task_repo import TaskRepository
from app.utils.errors import NotFoundError, AppError
from app.ai.engine import AIEngine

logger = logging.getLogger(__name__)
ai_engine = AIEngine()


class TaskService:
    """Handles task business logic."""

    @staticmethod
    def create_task(user_id, data):
        """Create a new task, optionally with AI suggestions."""
        # Run AI analysis on the task
        ai_result = ai_engine.analyze(data.get("title", ""), data.get("description", ""))
        if ai_result:
            data["ai_suggested_priority"] = ai_result.get("priority")
            data["ai_summary"] = ai_result.get("summary")
            data["ai_confidence"] = ai_result.get("confidence")

        task = TaskRepository.create(user_id, data)
        logger.info("Task created: id=%d user=%d title='%s'", task.id, user_id, task.title[:50])
        return task.to_dict()

    @staticmethod
    def get_tasks(user_id, filters=None):
        """Get all tasks for a user with optional filters."""
        tasks = TaskRepository.find_by_user(user_id, filters)
        return [t.to_dict() for t in tasks]

    @staticmethod
    def get_task(task_id, user_id):
        """Get a single task, verifying ownership."""
        task = TaskRepository.find_by_id(task_id)
        if not task or task.user_id != user_id:
            raise NotFoundError("Task not found.")
        return task.to_dict()

    @staticmethod
    def update_task(task_id, user_id, data):
        """Update a task, verifying ownership."""
        task = TaskRepository.find_by_id(task_id)
        if not task or task.user_id != user_id:
            raise NotFoundError("Task not found.")

        task = TaskRepository.update(task, data)
        logger.info("Task updated: id=%d", task_id)
        return task.to_dict()

    @staticmethod
    def delete_task(task_id, user_id):
        """Delete a task, verifying ownership."""
        task = TaskRepository.find_by_id(task_id)
        if not task or task.user_id != user_id:
            raise NotFoundError("Task not found.")

        TaskRepository.delete(task)
        logger.info("Task deleted: id=%d", task_id)

    @staticmethod
    def ai_suggest(task_id, user_id):
        """Run AI analysis on an existing task and save suggestions."""
        task = TaskRepository.find_by_id(task_id)
        if not task or task.user_id != user_id:
            raise NotFoundError("Task not found.")

        result = ai_engine.analyze(task.title, task.description or "")
        if result:
            TaskRepository.update(task, {
                "ai_suggested_priority": result.get("priority"),
                "ai_summary": result.get("summary"),
                "ai_confidence": result.get("confidence"),
            })
            logger.info("AI suggestion generated for task id=%d", task_id)

        return result

    @staticmethod
    def ai_analyze_text(title, description):
        """Analyze text without creating a task (preview)."""
        return ai_engine.analyze(title, description)

    @staticmethod
    def get_stats(user_id):
        """Get task statistics for a user."""
        return TaskRepository.get_stats(user_id)
