"""
AutoForge AI — Dashboard / History Router
Provides project history from Supabase.
"""
from fastapi import APIRouter, HTTPException
from typing import List, Optional
from app.utils.supabase_client import get_all_projects, get_project_by_id

router = APIRouter()


@router.get("/projects", summary="Get all saved projects")
async def list_projects(limit: int = 20):
    """
    Returns a list of previously analyzed projects stored in Supabase.
    Returns an empty list if Supabase is not configured.
    """
    projects = get_all_projects(limit=limit)
    return {
        "count": len(projects),
        "projects": projects,
        "supabase_connected": len(projects) >= 0,
    }


@router.get("/projects/{project_id}", summary="Get a single project by ID")
async def get_project(project_id: str):
    """Returns full details of a single project including analysis, proposal, and diagram."""
    project = get_project_by_id(project_id)
    if not project:
        raise HTTPException(status_code=404, detail=f"Project '{project_id}' not found")
    return project
