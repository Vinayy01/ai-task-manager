# API Documentation — TaskAI

Base URL: `http://localhost:5000/api`

All protected endpoints require the header:
```
Authorization: Bearer <JWT_TOKEN>
```

---

## Authentication

### POST `/auth/register`

Register a new user.

**Request Body:**
```json
{
  "username": "johndoe",
  "email": "john@example.com",
  "password": "securepass123"
}
```

**Validation:**
- `username`: 3-80 chars, alphanumeric + underscores
- `email`: valid email format
- `password`: 6-128 chars

**Response (201):**
```json
{
  "user": { "id": 1, "username": "johndoe", "email": "john@example.com", "created_at": "..." },
  "access_token": "eyJ..."
}
```

**Errors:** `400` validation, `409` duplicate email/username

---

### POST `/auth/login`

Authenticate and receive a JWT token.

**Request Body:**
```json
{
  "email": "john@example.com",
  "password": "securepass123"
}
```

**Response (200):**
```json
{
  "user": { "id": 1, "username": "johndoe", "email": "john@example.com", "created_at": "..." },
  "access_token": "eyJ..."
}
```

**Errors:** `401` invalid credentials

---

### GET `/auth/me` 🔒

Get current user info.

**Response (200):**
```json
{ "id": 1, "username": "johndoe", "email": "john@example.com", "created_at": "..." }
```

---

## Tasks

### GET `/tasks` 🔒

List all tasks for the authenticated user.

**Query Parameters:**

| Param | Type | Values | Default |
|-------|------|--------|---------|
| `status` | string | `pending`, `in_progress`, `completed` | all |
| `priority` | string | `low`, `medium`, `high`, `critical` | all |
| `search` | string | free text (max 200 chars) | — |
| `sort_by` | string | `created_at`, `due_date`, `priority`, `status` | `created_at` |
| `order` | string | `asc`, `desc` | `desc` |

**Response (200):**
```json
{
  "tasks": [{ "id": 1, "title": "...", "priority": "high", ... }],
  "count": 5
}
```

---

### POST `/tasks` 🔒

Create a new task. AI analysis runs automatically.

**Request Body:**
```json
{
  "title": "Fix login bug",
  "description": "Users can't login with Google OAuth. Critical for launch.",
  "priority": "high",
  "status": "pending",
  "due_date": "2026-04-01T12:00:00"
}
```

**Required:** `title` (1-200 chars)
**Optional:** `description`, `priority`, `status`, `due_date`

**Response (201):** Full task object with AI fields populated.

---

### GET `/tasks/:id` 🔒

Get a single task.

**Response (200):** Task object

**Errors:** `404` not found or not owned by user

---

### PUT `/tasks/:id` 🔒

Update a task. Only send fields you want to change.

**Request Body:**
```json
{
  "title": "Updated title",
  "status": "in_progress"
}
```

**Response (200):** Updated task object

---

### DELETE `/tasks/:id` 🔒

Delete a task.

**Response (200):**
```json
{ "message": "Task deleted successfully." }
```

---

### POST `/tasks/:id/ai-suggest` 🔒

Re-run AI analysis on an existing task and save results.

**Response (200):**
```json
{
  "suggestion": {
    "priority": "high",
    "confidence": 0.85,
    "summary": "Critical login bug affecting user authentication.",
    "reasoning": "Suggested high based on: critical keyword signals (score: 8); high temporal signals (score: 3)."
  }
}
```

---

### POST `/tasks/ai-analyze` 🔒

Analyze text without creating a task (preview mode).

**Request Body:**
```json
{
  "title": "Deploy update",
  "description": "Need to push the hotfix to production today."
}
```

**Response (200):**
```json
{
  "analysis": {
    "priority": "critical",
    "confidence": 0.82,
    "summary": "Hotfix deployment needed today.",
    "reasoning": "..."
  }
}
```

---

### GET `/tasks/stats` 🔒

Get task statistics for the current user.

**Response (200):**
```json
{
  "total": 15,
  "by_status": { "pending": 5, "in_progress": 3, "completed": 7 },
  "by_priority": { "low": 2, "medium": 6, "high": 5, "critical": 2 },
  "completion_rate": 46.7
}
```
