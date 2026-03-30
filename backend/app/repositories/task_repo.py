"""Task repository — database operations for tasks."""

from app.extensions import db
from app.models.task import Task


PRIORITY_ORDER = {"low": 0, "medium": 1, "high": 2, "critical": 3}


class TaskRepository:
    """Encapsulates all DB queries for tasks."""

    @staticmethod
    def create(user_id, data):
        """Create a new task."""
        task = Task(user_id=user_id, **data)
        db.session.add(task)
        db.session.commit()
        return task

    @staticmethod
    def find_by_id(task_id):
        """Find a task by ID."""
        return Task.query.get(task_id)

    @staticmethod
    def find_by_user(user_id, filters=None):
        """Find all tasks for a user with optional filters."""
        query = Task.query.filter_by(user_id=user_id)

        if filters:
            if filters.get("status"):
                query = query.filter_by(status=filters["status"])
            if filters.get("priority"):
                query = query.filter_by(priority=filters["priority"])
            if filters.get("search"):
                search_term = f"%{filters['search']}%"
                query = query.filter(
                    db.or_(
                        Task.title.ilike(search_term),
                        Task.description.ilike(search_term),
                    )
                )

            # Sorting
            sort_by = filters.get("sort_by", "created_at")
            order = filters.get("order", "desc")
            sort_column = getattr(Task, sort_by, Task.created_at)
            if order == "desc":
                query = query.order_by(sort_column.desc())
            else:
                query = query.order_by(sort_column.asc())
        else:
            query = query.order_by(Task.created_at.desc())

        return query.all()

    @staticmethod
    def update(task, data):
        """Update a task with provided data."""
        for key, value in data.items():
            if hasattr(task, key):
                setattr(task, key, value)
        db.session.commit()
        return task

    @staticmethod
    def delete(task):
        """Delete a task."""
        db.session.delete(task)
        db.session.commit()

    @staticmethod
    def get_stats(user_id):
        """Get task statistics for a user."""
        tasks = Task.query.filter_by(user_id=user_id).all()
        total = len(tasks)
        if total == 0:
            return {
                "total": 0,
                "by_status": {"pending": 0, "in_progress": 0, "completed": 0},
                "by_priority": {"low": 0, "medium": 0, "high": 0, "critical": 0},
                "completion_rate": 0,
            }

        by_status = {"pending": 0, "in_progress": 0, "completed": 0}
        by_priority = {"low": 0, "medium": 0, "high": 0, "critical": 0}
        for t in tasks:
            by_status[t.status] = by_status.get(t.status, 0) + 1
            by_priority[t.priority] = by_priority.get(t.priority, 0) + 1

        return {
            "total": total,
            "by_status": by_status,
            "by_priority": by_priority,
            "completion_rate": round(by_status["completed"] / total * 100, 1),
        }
