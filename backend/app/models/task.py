"""Task model."""

from datetime import datetime, timezone
from app.extensions import db


class Task(db.Model):
    """Task model with AI-suggestion fields."""
    __tablename__ = "tasks"

    PRIORITY_LEVELS = ("low", "medium", "high", "critical")
    STATUS_OPTIONS = ("pending", "in_progress", "completed")

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, default="")
    priority = db.Column(db.String(20), default="medium")
    status = db.Column(db.String(20), default="pending", index=True)
    due_date = db.Column(db.DateTime, nullable=True)

    # AI-generated fields
    ai_suggested_priority = db.Column(db.String(20), nullable=True)
    ai_summary = db.Column(db.Text, nullable=True)
    ai_confidence = db.Column(db.Float, nullable=True)

    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    def to_dict(self):
        """Serialize task to dictionary."""
        return {
            "id": self.id,
            "user_id": self.user_id,
            "title": self.title,
            "description": self.description,
            "priority": self.priority,
            "status": self.status,
            "due_date": self.due_date.isoformat() if self.due_date else None,
            "ai_suggested_priority": self.ai_suggested_priority,
            "ai_summary": self.ai_summary,
            "ai_confidence": self.ai_confidence,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }

    def __repr__(self):
        return f"<Task {self.title[:30]}>"
