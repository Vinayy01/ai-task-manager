# AI Guidance — Rules & Safety Constraints

This document defines what the AI engine is **allowed** and **not allowed** to do, along with safety constraints and fallback behavior.

---

## What AI Is Allowed To Do

1. **Suggest task priority** — Based on title + description analysis, suggest one of: `low`, `medium`, `high`, `critical`
2. **Generate summaries** — Extract key sentences from descriptions to create concise summaries (≤500 chars)
3. **Provide confidence scores** — Output a 0-1 float indicating how confident the suggestion is
4. **Provide reasoning** — Explain _why_ a priority was suggested (for transparency)

---

## What AI Is NOT Allowed To Do

1. ❌ **Modify tasks directly** — AI suggestions are stored in separate fields (`ai_suggested_priority`, `ai_summary`). The user must explicitly apply them.
2. ❌ **Access user data across accounts** — AI operates only on the input text provided; it has no access to other users' data.
3. ❌ **Generate executable code** — AI output is text-only; no code execution happens.
4. ❌ **Make network requests** — The rule-based engine is fully offline. The LLM fallback (if enabled) only calls the configured API endpoint.
5. ❌ **Store conversation history** — Each analysis is stateless. No task data is retained by the AI engine.
6. ❌ **Override user decisions** — If a user sets a priority manually, AI suggestions are advisory only. They never auto-apply.

---

## Safety Constraints

### Input Validation
- **Title cannot be empty** — Empty titles are rejected
- **Max input length: 10,000 characters** — Prevents resource exhaustion
- **No injection protection** — HTML tags and script patterns are stripped from AI output

### Output Validation
- **Priority must be in enum** — If AI returns an invalid priority, it defaults to `medium`
- **Confidence clamped to [0, 1]** — Out-of-range values are corrected
- **Summary max length: 500 chars** — Truncated with "..." if exceeded
- **XSS sanitization** — HTML tags and `javascript:` patterns are stripped from all text outputs

### Fallback Behavior
If the AI engine fails for any reason (error, timeout, invalid input):
1. Priority defaults to `medium`
2. Confidence is set to `0.3`
3. Summary reads: "Unable to generate AI summary."
4. Reasoning reads: "Fallback: AI analysis could not complete."
5. The error is logged for debugging

---

## Confidence Interpretation Guide

| Confidence | Interpretation |
|-----------|---------------|
| 0.8–0.99 | **High** — Strong signals detected, suggestion is reliable |
| 0.6–0.79 | **Medium** — Some signals detected, review suggested |
| 0.3–0.59 | **Low** — Weak/ambiguous signals, likely defaulting |

---

## Transparency & Explainability

Every AI suggestion includes a `reasoning` field that explains:
- Which keyword categories were detected
- Which temporal patterns matched
- The scoring breakdown

This ensures users can understand and trust (or override) the suggestion.

---

## Future Considerations

- **Rate limiting**: If LLM fallback is enabled, implement per-user rate limits
- **Content filtering**: Add profanity/harassment detection before processing
- **Audit logging**: Log all AI suggestions for review and model improvement
- **A/B testing**: Compare rule-based vs LLM accuracy over time
