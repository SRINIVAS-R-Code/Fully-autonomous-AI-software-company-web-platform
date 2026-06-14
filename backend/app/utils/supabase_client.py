"""
AutoForge AI — Supabase Client
Handles all database operations: saving projects, fetching history.
"""
import os
from typing import Optional, List, Dict, Any
from dotenv import load_dotenv

load_dotenv()

_client = None


def get_supabase():
    """Returns a lazily-initialized Supabase client."""
    global _client
    if _client is not None:
        return _client

    url = os.getenv("SUPABASE_URL", "").strip()
    key = os.getenv("SUPABASE_KEY", "").strip()

    if not url or not key:
        return None

    try:
        from supabase import create_client
        _client = create_client(url, key)
        print("[AutoForge] >> Supabase connected OK")
        return _client
    except Exception as e:
        print(f"[AutoForge] >> Supabase init failed: {e}")
        return None


# ---------------------------------------------------------------------------
# Projects table helpers
# ---------------------------------------------------------------------------

def save_project(project_data: Dict[str, Any]) -> Optional[Dict]:
    """
    Save an analysis result to the 'projects' table in Supabase.
    Returns the inserted record or None if Supabase is not configured.
    """
    client = get_supabase()
    if not client:
        return None

    try:
        record = {
            "project_id":         project_data.get("project_id"),
            "description":        project_data.get("description"),
            "budget":             project_data.get("budget"),
            "timeline":           project_data.get("timeline"),
            "tech_stack":         project_data.get("tech_stack", []),
            "estimated_cost":     project_data.get("estimated_cost"),
            "timeline_weeks":     project_data.get("timeline_weeks"),
            "analysis":           project_data.get("analysis"),
            "proposal":           project_data.get("proposal"),
            "architecture_diagram": project_data.get("architecture_diagram"),
            "status":             project_data.get("status", "success"),
        }
        result = client.table("projects").insert(record).execute()
        return result.data[0] if result.data else None
    except Exception as e:
        print(f"[AutoForge] >> Supabase save_project failed: {e}")
        return None


def get_all_projects(limit: int = 20) -> List[Dict]:
    """Fetch recent projects from Supabase, ordered by newest first."""
    client = get_supabase()
    if not client:
        return []

    try:
        result = (
            client.table("projects")
            .select("project_id, description, budget, timeline, estimated_cost, timeline_weeks, tech_stack, status, created_at")
            .order("created_at", desc=True)
            .limit(limit)
            .execute()
        )
        return result.data or []
    except Exception as e:
        print(f"[AutoForge] >> Supabase get_all_projects failed: {e}")
        return []


def get_project_by_id(project_id: str) -> Optional[Dict]:
    """Fetch a single project by its ID."""
    client = get_supabase()
    if not client:
        return None

    try:
        result = (
            client.table("projects")
            .select("*")
            .eq("project_id", project_id)
            .single()
            .execute()
        )
        return result.data
    except Exception as e:
        print(f"[AutoForge] >> Supabase get_project_by_id failed: {e}")
        return None
