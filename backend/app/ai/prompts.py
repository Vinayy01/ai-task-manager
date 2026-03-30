"""
Prompt templates for optional LLM integration.

These prompts are used when an external LLM (e.g., OpenAI) is configured
as a fallback or enhancement to the rule-based engine.
Currently disabled by default — the rule-based engine handles everything.
"""

PRIORITY_PROMPT = """You are a task prioritization assistant. Analyze the following task and suggest a priority level.

Task Title: {title}
Task Description: {description}

Rules:
- You MUST respond with a JSON object only.
- Priority must be one of: "low", "medium", "high", "critical"
- Confidence must be a float between 0 and 1
- Summary must be under 200 characters
- Do NOT include any personal opinions or subjective judgments
- Focus only on urgency, impact, and time-sensitivity

Respond with:
{{"priority": "...", "confidence": 0.XX, "summary": "...", "reasoning": "..."}}
"""

SUMMARY_PROMPT = """Summarize the following task description in 1-2 sentences (max 200 chars).
Focus on the key action items and deliverables.

Title: {title}
Description: {description}

Summary:"""
