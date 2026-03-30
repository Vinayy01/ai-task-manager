# TaskAI — AI-Powered Task Manager with Smart Prioritization

A production-ready full-stack task management application that uses AI to automatically suggest task priorities, generate summaries, and provide explainable reasoning — all without requiring external API keys.

---

## 🏗️ Architecture

```
┌─────────────────┐     HTTP/JSON      ┌──────────────────────┐
│   React SPA     │ ◄────────────────► │   Flask REST API     │
│   (Vite, :3000) │                    │   (Port 5000)        │
│                 │                    │                      │
│  • Auth Pages   │                    │  Routes → Services   │
│  • Dashboard    │                    │  → Repositories      │
│  • Task Manager │                    │  → SQLAlchemy ORM    │
│                 │                    │                      │
│  Axios + JWT    │                    │  AI Engine           │
│  React Router   │                    │  (Keyword NLP +      │
│  Context API    │                    │   Heuristic Scoring) │
└─────────────────┘                    └──────────┬───────────┘
                                                  │
                                          ┌───────▼───────┐
                                          │   SQLite DB   │
                                          │  Users, Tasks │
                                          └───────────────┘
```

### Clean Architecture Layers

| Layer | Responsibility |
|-------|---------------|
| **Routes** | HTTP handling, request parsing, response formatting |
| **Services** | Business logic, validation orchestration |
| **Repositories** | Database queries, data access |
| **Models** | SQLAlchemy ORM definitions |
| **AI Engine** | Self-contained priority analysis (separated from business logic) |

---

## 📁 Project Structure

```
├── backend/
│   ├── app/
│   │   ├── __init__.py          # Flask app factory
│   │   ├── config.py            # Dev/test/prod configs
│   │   ├── extensions.py        # DB, JWT, CORS initialization
│   │   ├── models/              # SQLAlchemy models (User, Task)
│   │   ├── routes/              # API blueprints (auth, tasks)
│   │   ├── services/            # Business logic layer
│   │   ├── repositories/        # Data access layer
│   │   ├── schemas/             # Marshmallow validation schemas
│   │   ├── ai/                  # AI engine (engine, safety, prompts)
│   │   └── utils/               # Error handlers, logging
│   ├── tests/                   # Pytest test suite
│   ├── requirements.txt
│   └── run.py
├── frontend/
│   ├── src/
│   │   ├── api/                 # Axios client with JWT interceptors
│   │   ├── components/          # Reusable UI components
│   │   ├── pages/               # Route-level page components
│   │   ├── hooks/               # Custom React hooks
│   │   ├── context/             # Auth context provider
│   │   └── utils/               # Helper functions
│   └── package.json
├── docs/
│   └── api.md                   # Full API documentation
├── ai-guidance/
│   ├── prompts.md               # Prompt design & methodology
│   └── ai_rules.md              # AI safety & constraints
├── schema.sql                   # Database schema (reference)
└── README.md
```

---

## 🚀 Setup Instructions

### Prerequisites
- Python 3.9+
- Node.js 18+
- npm 9+

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Copy environment file
copy .env.example .env       # Windows
# cp .env.example .env       # Mac/Linux

# Run the server
python run.py
```

Server starts at `http://localhost:5000`

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

App opens at `http://localhost:5173`

### Running Tests

```bash
cd backend
pytest -v
```

---

## 🤖 AI Integration

### How It Works

The AI engine analyzes task titles and descriptions using a **multi-signal scoring system**:

1. **Keyword Analysis** — Scans for urgency keywords across 4 priority levels (50+ keywords)
2. **Temporal Detection** — Regex patterns detect time references ("today", "ASAP", "by Friday")
3. **Complexity Heuristic** — Long descriptions get a small priority boost
4. **Extractive Summarization** — Scores sentences by relevance, picks top 2

### Key Design Decisions

- **No external API dependency** — The engine is fully self-contained using NLP heuristics
- **Explainable** — Every suggestion includes human-readable reasoning
- **Safe** — Input/output validation with fallback to medium priority on any failure
- **Non-intrusive** — AI suggestions are stored separately; users must explicitly accept them

### See Also
- [`ai-guidance/prompts.md`](ai-guidance/prompts.md) — Detailed prompt methodology
- [`ai-guidance/ai_rules.md`](ai-guidance/ai_rules.md) — Safety constraints and rules

---

## 🔑 Key Technical Decisions

| Decision | Rationale |
|----------|-----------|
| **SQLite** over PostgreSQL | Zero-config, portable. Switch to Postgres by changing `DATABASE_URL` — same SQLAlchemy ORM |
| **Rule-based AI** over LLM | No API keys, no cost, deterministic, explainable. LLM fallback module included but disabled |
| **Marshmallow** for validation | Mature, well-documented, integrates cleanly with Flask |
| **JWT in headers** | Standard Bearer token approach; tokens stored in localStorage |
| **Vite** over CRA | Faster builds, ESM-native, better DX |
| **Vanilla CSS** | Full control, no framework overhead, custom glassmorphism design |
| **Context API** over Redux | Simpler for this scale; single global state (auth) + local hook state (tasks) |

---

## ⚖️ Tradeoffs & Limitations

| Tradeoff | Impact |
|----------|--------|
| SQLite (single-writer) | Not suitable for high-concurrency production; use PostgreSQL |
| JWT in localStorage | Vulnerable to XSS (httpOnly cookies would be more secure) |
| Rule-based AI | Less accurate than LLM for nuanced text; keyword dictionaries need maintenance |
| No email verification | Users can register with any email |
| No pagination | All tasks loaded at once; would need cursor/offset pagination at scale |
| No WebSocket | Task list doesn't auto-refresh; manual refresh required |

---

## 📊 API Documentation

See [`docs/api.md`](docs/api.md) for the complete API reference with request/response examples.

---

## 🧪 Testing

The test suite covers:
- **Auth endpoints** — Register, login, validation errors, duplicate checks, protected routes
- **Task CRUD** — Create, read, update, delete, filtering, ownership checks
- **AI Engine** — Priority detection, temporal analysis, summarization, safety, edge cases

```bash
cd backend
pytest -v               # Run all tests
pytest tests/test_auth.py -v    # Auth tests only
pytest tests/test_ai_engine.py  # AI engine tests only
```

---

## 📝 License

MIT
