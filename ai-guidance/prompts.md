# AI Guidance — Prompts

This document describes the prompt design methodology used in TaskAI's AI engine.

---

## Approach: Rule-Based NLP (Default)

The primary AI engine does **not** use an external LLM. Instead, it uses a deterministic, explainable rule-based system combining:

### 1. Keyword Analysis

The engine maintains curated keyword dictionaries for each priority level:

| Priority | Example Keywords |
|----------|-----------------|
| **Critical** | urgent, ASAP, emergency, blocker, P0, outage, crash, security |
| **High** | important, deadline, overdue, bug, fix, error, regression, client |
| **Medium** | should, need, update, improve, refactor, implement, feature |
| **Low** | nice to have, whenever, optional, minor, cosmetic, docs, typo |

Each match is weighted by severity (critical=4, high=3, medium=2, low=1).

### 2. Temporal Pattern Detection

Regular expressions detect time-urgency signals:

- **Critical**: "today", "now", "immediately", "ASAP"
- **High**: "tomorrow", "this week", "by [day]", "end of day"
- **Medium**: "next week", "soon", "this month"
- **Low**: "someday", "eventually", "no rush"

### 3. Complexity Heuristic

Longer descriptions (50+ words) receive a small priority boost, as complex tasks often indicate higher importance.

### 4. Extractive Summarization

Sentences are scored by keyword density and position (first sentence gets a bonus). Top 2 sentences are selected and joined.

---

## Scoring Formula

```
final_score[level] = keyword_score[level] × 2.0
                   + temporal_score[level] × 1.5
                   + complexity_bonus (if level is high/critical)

priority = argmax(final_score)
confidence = max_score / total_signals (clamped to 0.3–0.99)
```

---

## LLM Fallback Prompts (Optional)

If an external LLM (e.g., OpenAI GPT) is configured, these prompts are used:

### Priority Suggestion Prompt

```
You are a task prioritization assistant. Analyze the following task and suggest a priority level.

Task Title: {title}
Task Description: {description}

Rules:
- Respond with JSON only: {"priority": "...", "confidence": 0.XX, "summary": "...", "reasoning": "..."}
- Priority must be one of: "low", "medium", "high", "critical"
- Confidence must be a float between 0 and 1
- Summary must be under 200 characters
- Do NOT include personal opinions or subjective judgments
- Focus only on urgency, impact, and time-sensitivity
```

### Summary Generation Prompt

```
Summarize the following task description in 1-2 sentences (max 200 chars).
Focus on key action items and deliverables.

Title: {title}
Description: {description}
```

---

## Prompt Design Principles

1. **Structured output**: Always request JSON with a fixed schema
2. **Constraints first**: State what the AI must NOT do before what it should do
3. **Bounded output**: Cap summary length, restrict priority to enum values
4. **No hallucination tolerance**: Prompts say "focus only on" to prevent scope creep
5. **Deterministic parsing**: Output format is machine-parseable, not free-text
