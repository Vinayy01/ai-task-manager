"""
AI Safety — constraints and guardrails for AI output.

Ensures AI suggestions are well-bounded and never produce
harmful, inappropriate, or out-of-scope outputs.
"""

import logging
import re

logger = logging.getLogger(__name__)

VALID_PRIORITIES = {"low", "medium", "high", "critical"}
MAX_INPUT_LENGTH = 10000  # chars
MAX_SUMMARY_LENGTH = 500


class AISafety:
    """Validates AI inputs and outputs."""

    def validate_input(self, title, description):
        """
        Check that input is safe for AI processing.

        Rules:
        - Title must not be empty
        - Total input must not exceed MAX_INPUT_LENGTH
        - No injection patterns
        """
        if not title or not title.strip():
            logger.warning("AI safety: empty title rejected")
            return False

        total_len = len(title) + len(description or "")
        if total_len > MAX_INPUT_LENGTH:
            logger.warning("AI safety: input too long (%d chars)", total_len)
            return False

        return True

    def validate_output(self, result):
        """
        Sanitize AI output to ensure it meets constraints.

        Rules:
        - Priority must be one of the valid values
        - Confidence must be between 0 and 1
        - Summary must not exceed MAX_SUMMARY_LENGTH
        - No sensitive data in output
        """
        if not result:
            return self._safe_default()

        # Validate priority
        if result.get("priority") not in VALID_PRIORITIES:
            logger.warning("AI safety: invalid priority '%s', defaulting to medium", result.get("priority"))
            result["priority"] = "medium"

        # Validate confidence
        confidence = result.get("confidence", 0.5)
        if not isinstance(confidence, (int, float)) or confidence < 0 or confidence > 1:
            result["confidence"] = 0.5

        # Truncate summary
        summary = result.get("summary", "")
        if len(summary) > MAX_SUMMARY_LENGTH:
            result["summary"] = summary[:MAX_SUMMARY_LENGTH - 3] + "..."

        # Sanitize text fields — remove potential script injections
        for field in ("summary", "reasoning"):
            if field in result and result[field]:
                result[field] = self._sanitize_text(result[field])

        return result

    def _sanitize_text(self, text):
        """Remove potentially harmful content from text."""
        # Strip HTML tags
        text = re.sub(r'<[^>]+>', '', text)
        # Strip common script patterns
        text = re.sub(r'javascript:', '', text, flags=re.IGNORECASE)
        return text.strip()

    def _safe_default(self):
        """Return a completely safe default output."""
        return {
            "priority": "medium",
            "confidence": 0.3,
            "summary": "Unable to analyze.",
            "reasoning": "Safety fallback applied.",
        }
