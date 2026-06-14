"""
AutoForge AI — FastAPI Application Entry Point
"""
import sys
import io

# ── Windows UTF-8 fix ────────────────────────────────────────────────────────
# CrewAI uses emoji in its console output. Windows cp1252 terminals crash on
# these characters. Wrapping stdout/stderr in UTF-8 prevents the crash.
if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")
# ─────────────────────────────────────────────────────────────────────────────

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from dotenv import load_dotenv
import os

from app.routers import projects, dashboard

load_dotenv()

app = FastAPI(
    title="AutoForge AI",
    description="Fully Autonomous AI Software Factory Platform",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# ---------------------------------------------------------------------------
# CORS
# ---------------------------------------------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],          # tighten in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------------------------------------------------------
# Routers
# ---------------------------------------------------------------------------
app.include_router(projects.router,   prefix="/api", tags=["projects"])
app.include_router(dashboard.router,  prefix="/api", tags=["dashboard"])


# ---------------------------------------------------------------------------
# Root / Health
# ---------------------------------------------------------------------------
@app.get("/", tags=["health"])
async def root():
    return {"message": "AutoForge AI is running 🚀", "docs": "/docs"}


@app.get("/api/health", tags=["health"])
async def health():
    from app.utils.supabase_client import get_supabase
    sb = get_supabase()
    return {
        "status": "ok",
        "service": "AutoForge AI Backend",
        "version": "1.0.0",
        "llm_backend": "xAI Grok-4" if os.getenv("XAI_API_KEY") else "Ollama (local)",
        "supabase": "connected" if sb else "not configured",
        "ollama_url": os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
    }


# ---------------------------------------------------------------------------
# Entry
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
