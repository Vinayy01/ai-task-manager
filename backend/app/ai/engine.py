"""
AI Engine — rule-based NLP priority scorer.

Uses keyword analysis, temporal detection, and sentence scoring
to suggest task priority and generate summaries.
No external API required — fully self-contained.
"""

import re
import logging
from app.ai.safety import AISafety

logger = logging.getLogger(__name__)


# ── Keyword dictionaries ──────────────────────────────────────────────
URGENCY_KEYWORDS = {
    "critical": {
        "words": ["urgent", "asap", "emergency", "critical", "immediately", "blocker",
                  "showstopper", "p0", "outage", "broken", "crash", "down", "security"],
        "weight": 4,
    },
    "high": {
        "words": ["important", "high priority", "deadline", "overdue", "escalated",
                  "customer", "client", "production", "bug", "fix", "error", "failing",
                  "regression", "hotfix"],
        "weight": 3,
    },
    "medium": {
        "words": ["should", "need", "update", "improve", "refactor", "review",
                  "enhancement", "feature", "implement", "add", "change", "modify"],
        "weight": 2,
    },
    "low": {
        "words": ["nice to have", "whenever", "low priority", "someday", "optional",
                  "minor", "cosmetic", "cleanup", "chore", "documentation", "docs",
                  "typo", "style", "formatting"],
        "weight": 1,
    },
}

TIME_PATTERNS = {
    "critical": [r"\btoday\b", r"\btonigh?t\b", r"\bnow\b", r"\bimmediately\b", r"\basap\b"],
    "high": [r"\btomorrow\b", r"\bby\s+(monday|tuesday|wednesday|thursday|friday|saturday|sunday)\b",
             r"\bthis\s+week\b", r"\bend\s+of\s+day\b", r"\beod\b"],
    "medium": [r"\bnext\s+week\b", r"\bsoon\b", r"\bthis\s+month\b"],
    "low": [r"\bsomeday\b", r"\beventually\b", r"\bno\s+rush\b", r"\bwhenever\b"],
}


class AIEngine:
    """
    Rule-based AI engine for task priority suggestion and summarization.

    Scoring methodology:
    1. Scan title + description for urgency keywords → weighted score
    2. Detect temporal references → adjust priority
    3. Assess description length/complexity → minor adjustment
    4. Generate extractive summary from description sentences
    5. Compute confidence based on signal strength
    """

    def __init__(self):
        self.safety = AISafety()

    def analyze(self, title, description):
        """
        Analyze a task and return priority suggestion + summary.

        Returns:
            dict with keys: priority, confidence, summary, reasoning
            or None if analysis fails safety checks
        """
        try:
            # Safety check
            if not self.safety.validate_input(title, description):
                logger.warning("AI safety check failed for input")
                return self._fallback_result()

            combined = f"{title} {description}".lower()

            # 1. Keyword scoring
            keyword_scores = self._score_keywords(combined)

            # 2. Temporal scoring
            temporal_scores = self._score_temporal(combined)

            # 3. Complexity scoring
            complexity_bonus = self._score_complexity(description)

            # 4. Compute final priority
            final_scores = {}
            for level in ["critical", "high", "medium", "low"]:
                final_scores[level] = (
                    keyword_scores.get(level, 0) * 2.0
                    + temporal_scores.get(level, 0) * 1.5
                    + (complexity_bonus if level in ("high", "critical") else 0)
                )

            priority = max(final_scores, key=final_scores.get)
            max_score = final_scores[priority]

            # 5. Confidence calculation
            total_signals = sum(final_scores.values())
            confidence = round(max_score / max(total_signals, 1), 2)
            confidence = min(max(confidence, 0.3), 0.99)  # clamp between 0.3 and 0.99

            # If no strong signals, default to medium
            if total_signals < 1.0:
                priority = "medium"
                confidence = 0.4

            # 6. Generate summary
            summary = self._generate_summary(title, description)

            # 7. Build reasoning
            reasoning = self._build_reasoning(keyword_scores, temporal_scores, priority)

            result = {
                "priority": priority,
                "confidence": confidence,
                "summary": summary,
                "reasoning": reasoning,
            }

            result = self.safety.validate_output(result)
            logger.info("AI analysis: priority=%s confidence=%.2f", priority, confidence)
            return result

        except Exception as e:
            logger.error("AI engine error: %s", str(e))
            return self._fallback_result()

    def _score_keywords(self, text):
        """Score text against keyword dictionaries."""
        scores = {}
        for level, config in URGENCY_KEYWORDS.items():
            count = sum(1 for word in config["words"] if word in text)
            scores[level] = count * config["weight"]
        return scores

    def _score_temporal(self, text):
        """Score text for temporal urgency patterns."""
        scores = {}
        for level, patterns in TIME_PATTERNS.items():
            count = sum(1 for p in patterns if re.search(p, text, re.IGNORECASE))
            scores[level] = count * URGENCY_KEYWORDS[level]["weight"]
        return scores

    def _score_complexity(self, description):
        """Assign a small bonus for complex/long descriptions."""
        if not description:
            return 0
        word_count = len(description.split())
        if word_count > 100:
            return 1.5
        elif word_count > 50:
            return 1.0
        elif word_count > 20:
            return 0.5
        return 0

    def _generate_summary(self, title, description):
        """Generate an extractive summary from the description."""
        if not description or len(description.strip()) < 10:
            return title

        sentences = re.split(r'[.!?]+', description)
        sentences = [s.strip() for s in sentences if len(s.strip()) > 10]

        if not sentences:
            return title

        # Score sentences by keyword relevance
        scored = []
        for s in sentences:
            score = 0
            lower = s.lower()
            for level_config in URGENCY_KEYWORDS.values():
                for word in level_config["words"]:
                    if word in lower:
                        score += level_config["weight"]
            # Boost first sentence (topic sentence heuristic)
            if s == sentences[0]:
                score += 2
            scored.append((score, s))

        scored.sort(key=lambda x: x[0], reverse=True)

        # Take top 2 sentences
        top = scored[:2]
        # Re-order by original position
        top.sort(key=lambda x: sentences.index(x[1]))

        summary = ". ".join(s for _, s in top)
        if not summary.endswith("."):
            summary += "."

        # Cap length
        if len(summary) > 300:
            summary = summary[:297] + "..."

        return summary

    def _build_reasoning(self, keyword_scores, temporal_scores, priority):
        """Build a human-readable reasoning string."""
        reasons = []
        for level in ["critical", "high", "medium", "low"]:
            ks = keyword_scores.get(level, 0)
            ts = temporal_scores.get(level, 0)
            if ks > 0:
                reasons.append(f"{level} keyword signals (score: {ks})")
            if ts > 0:
                reasons.append(f"{level} temporal signals (score: {ts})")

        if not reasons:
            return f"No strong signals detected; defaulting to {priority}."

        return f"Suggested {priority} based on: " + "; ".join(reasons) + "."

    def _fallback_result(self):
        """Return a safe fallback when analysis fails."""
        return {
            "priority": "medium",
            "confidence": 0.3,
            "summary": "Unable to generate AI summary.",
            "reasoning": "Fallback: AI analysis could not complete. Default priority assigned.",
        }
