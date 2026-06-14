# 🤖 AutoForge AI — Autonomous AI Software Factory

> **The AI-powered platform that autonomously analyzes, architects, plans, and proposes software solutions — powered by local LLMs via Ollama + CrewAI multi-agent system.**

[![FastAPI](https://img.shields.io/badge/FastAPI-0.111-009688?style=flat&logo=fastapi)](https://fastapi.tiangolo.com)
[![CrewAI](https://img.shields.io/badge/CrewAI-0.80-FF6B6B?style=flat)](https://crewai.com)
[![Next.js](https://img.shields.io/badge/Next.js-14-black?style=flat&logo=next.js)](https://nextjs.org)
[![Ollama](https://img.shields.io/badge/Ollama-Local%20AI-blue?style=flat)](https://ollama.com)

---

## 🏗️ Architecture

```
autoforge-ai/
├── backend/          # FastAPI + CrewAI (Python)
│   ├── app/
│   │   ├── agents/   # 4 AI Agents (Analyst, Architect, Planner, Supervisor)
│   │   ├── crew/     # CrewAI orchestration brain
│   │   ├── models/   # Pydantic schemas
│   │   ├── routers/  # API routes
│   │   └── utils/    # Mermaid diagram helpers
│   └── main.py
├── frontend/         # Next.js 14 App Router
├── docs/             # Agent prompts & documentation
├── .env.example      # Environment variables template
└── docker-compose.yml
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- Node.js 18+
- [Ollama](https://ollama.com/download) installed

---

### 1. Clone & Setup

```bash
git clone https://github.com/your-username/autoforge-ai.git
cd autoforge-ai
```

---

### 2. Ollama — Start Local AI

```bash
# Install Ollama from https://ollama.com/download
# Then pull a model (recommended):
ollama pull qwen2.5-coder:7b

# Or use Llama 3.1:
ollama pull llama3.1

# Verify Ollama is running:
curl http://localhost:11434/api/tags
```

---

### 3. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Mac/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
copy .env.example .env    # Windows
# cp .env.example .env    # Mac/Linux
# Edit .env with your values

# Run the server
uvicorn main:app --reload --port 8000
```

Backend will be live at: **http://localhost:8000**
API docs at: **http://localhost:8000/docs**

---

### 4. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Run dev server
npm run dev
```

Frontend will be live at: **http://localhost:3000**

---

## 🤖 AI Agents

| Agent | Role | Responsibility |
|-------|------|---------------|
| 🔍 **Analyst** | Senior Requirement Analyst | Extracts MVP features, risks, non-functional requirements |
| 🏗️ **Architect** | Principal System Architect | Tech stack, system design, Mermaid diagrams |
| 📅 **Planner** | Agile Project Planner | Sprints, milestones, team composition |
| 🤖 **Supervisor** | AI CEO | Final proposal, cost breakdown (INR), timeline |

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Health check |
| `GET` | `/api/health` | Detailed health status |
| `POST` | `/api/analyze` | **Main — analyze a project** |
| `GET` | `/api/agents/status` | List AI agents |
| `GET` | `/api/models` | Available Ollama models |

### Sample API Call

```bash
curl -X POST http://localhost:8000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "description": "Build a SaaS platform for restaurant management with online ordering, inventory tracking, and staff scheduling",
    "budget": "medium",
    "timeline": "normal",
    "tech_preferences": ["React", "FastAPI", "PostgreSQL"],
    "target_users": "Restaurant owners and their staff",
    "special_requirements": "Must support Razorpay payments and WhatsApp order notifications"
  }'
```

---

## 🔧 Configuration

Copy `.env.example` to `.env` and configure:

```env
# Required — Ollama local AI
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=ollama/qwen2.5-coder:7b

# Optional — Supabase database
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your_anon_key

# Optional — Groq (fast cloud inference)
GROQ_API_KEY=your_groq_key
```

---

## 🐳 Docker (Full Stack)

```bash
# Start everything (backend + frontend + Ollama)
docker-compose up -d

# View logs
docker-compose logs -f backend

# Stop
docker-compose down
```

---

## 🌐 Deployment

| Service | Purpose | Free Tier |
|---------|---------|-----------|
| [Vercel](https://vercel.com) | Frontend hosting | ✅ Yes |
| [Render](https://render.com) | Backend hosting | ✅ Yes |
| [Supabase](https://supabase.com) | Database + Auth | ✅ Yes |
| [Groq](https://console.groq.com) | Cloud AI (optional) | ✅ Yes |

---

## 📄 License

MIT License — Built with ❤️ by AutoForge AI Team
