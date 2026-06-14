"""
AutoForge AI — Projects Router
Handles all project-related API endpoints.
"""
from fastapi import APIRouter, HTTPException, BackgroundTasks
from fastapi.responses import JSONResponse

from app.models.schemas import ProjectRequest, AnalysisResponse, AgentStatusResponse
from app.crew.software_factory_crew import SoftwareFactoryCrew

router = APIRouter()


# ---------------------------------------------------------------------------
# POST /api/analyze  — Main analysis endpoint
# ---------------------------------------------------------------------------
@router.post("/analyze", response_model=AnalysisResponse, summary="Analyze a project request")
async def analyze_project(request: ProjectRequest):
    """
    Submit a software project description and receive a full AI-generated analysis:
    - Requirements breakdown
    - Architecture design with Mermaid diagram
    - Professional business proposal
    - Cost estimate (INR) and timeline
    """
    try:
        crew = SoftwareFactoryCrew()
        result = crew.kickoff(request)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


# ---------------------------------------------------------------------------
# GET /api/agents/status  — Show available agents
# ---------------------------------------------------------------------------
@router.get("/agents/status", response_model=AgentStatusResponse, summary="Get agent info")
async def get_agents_status():
    """
    Returns information about the available AI agents and their roles.
    """
    agents = [
        {
            "id": "analyst",
            "name": "Senior Requirement Analyst",
            "role": "Extracts and structures project requirements",
            "icon": "🔍",
            "status": "ready",
        },
        {
            "id": "architect",
            "name": "Principal System Architect",
            "role": "Designs tech stack, architecture, and Mermaid diagrams",
            "icon": "🏗️",
            "status": "ready",
        },
        {
            "id": "planner",
            "name": "Agile Project Planner",
            "role": "Breaks down projects into sprints and milestones",
            "icon": "📅",
            "status": "ready",
        },
        {
            "id": "supervisor",
            "name": "AI Project Supervisor & CEO",
            "role": "Synthesizes outputs into a winning client proposal",
            "icon": "🤖",
            "status": "ready",
        },
    ]
    return AgentStatusResponse(agents=agents, crew_status="operational")


# ---------------------------------------------------------------------------
# GET /api/models  — List available Ollama models
# ---------------------------------------------------------------------------
@router.get("/models", summary="List available AI models")
async def list_models():
    """
    Returns information about which Ollama models are supported.
    """
    import os
    current_model = os.getenv("OLLAMA_MODEL", "ollama/llama3.1")
    return {
        "current_model": current_model,
        "supported_models": [
            {"id": "ollama/llama3.1", "name": "Llama 3.1 8B", "recommended_for": "General analysis"},
            {"id": "ollama/qwen2.5-coder:7b", "name": "Qwen 2.5 Coder 7B", "recommended_for": "Architecture & code generation"},
            {"id": "ollama/mistral", "name": "Mistral 7B", "recommended_for": "Fast responses"},
            {"id": "ollama/deepseek-coder:6.7b", "name": "DeepSeek Coder 6.7B", "recommended_for": "Code-heavy projects"},
        ],
    }
