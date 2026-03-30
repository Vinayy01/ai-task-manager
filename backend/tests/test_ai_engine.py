"""Tests for the AI engine."""

from app.ai.engine import AIEngine


engine = AIEngine()


def test_critical_priority_detection():
    """Test that urgent keywords yield critical priority."""
    result = engine.analyze(
        "URGENT: Server crash",
        "Production server is down. Emergency fix needed immediately. This is a P0 blocker."
    )
    assert result["priority"] in ("critical", "high")
    assert result["confidence"] >= 0.5


def test_low_priority_detection():
    """Test that low-signal tasks get low/medium priority."""
    result = engine.analyze(
        "Fix typo in documentation",
        "There's a minor typo in the README. Nice to have, no rush."
    )
    assert result["priority"] in ("low", "medium")


def test_temporal_detection():
    """Test that time references are detected."""
    result = engine.analyze(
        "Fix server issue now",
        "The production server needs a fix immediately today. This is urgent, do it ASAP."
    )
    assert result["priority"] in ("critical", "high")


def test_summary_generation():
    """Test that AI generates a summary."""
    result = engine.analyze(
        "Refactor auth module",
        "The authentication module needs refactoring. The current implementation has "
        "too many nested conditions. We should extract validation logic into separate "
        "functions and improve error handling."
    )
    assert result["summary"]
    assert len(result["summary"]) > 0
    assert len(result["summary"]) <= 500


def test_empty_description():
    """Test handling of empty description."""
    result = engine.analyze("Simple task", "")
    assert result["priority"] is not None
    assert result["summary"] == "Simple task"


def test_safety_rejects_empty_title():
    """Test that empty title returns fallback."""
    result = engine.analyze("", "Some description")
    assert result["priority"] == "medium"
    assert result["confidence"] == 0.3


def test_confidence_bounds():
    """Test that confidence is always between 0 and 1."""
    result = engine.analyze(
        "Build new feature",
        "Implement the new dashboard with charts and reports."
    )
    assert 0 <= result["confidence"] <= 1


def test_reasoning_present():
    """Test that reasoning is always included."""
    result = engine.analyze("Fix critical bug", "Server is crashing urgently")
    assert "reasoning" in result
    assert len(result["reasoning"]) > 0


def test_very_long_input():
    """Test handling of very long input (under limit)."""
    long_desc = "This is a task description. " * 200  # ~6000 chars
    result = engine.analyze("Long task", long_desc)
    assert result is not None
    assert result["priority"] in ("low", "medium", "high", "critical")
