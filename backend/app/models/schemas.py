"""
AutoForge AI — Pydantic Schemas
Defines all request/response models used across the API.
"""
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from enum import Enum


# ---------------------------------------------------------------------------
# Enums
# ---------------------------------------------------------------------------
class BudgetLevel(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"
    enterprise = "enterprise"


class TimelineType(str, Enum):
    rush = "rush"           # < 2 weeks
    normal = "normal"       # 4–8 weeks
    relaxed = "relaxed"     # 3+ months


class ProjectStatus(str, Enum):
    pending = "pending"
    analyzing = "analyzing"
    success = "success"
    error = "error"


# ---------------------------------------------------------------------------
# Request Models
# ---------------------------------------------------------------------------
class ProjectRequest(BaseModel):
    description: str = Field(
        ...,
        min_length=20,
        max_length=5000,
        description="Detailed description of the software project",
        example="Build an e-commerce platform for handmade crafts with AI recommendations",
    )
    budget: BudgetLevel = Field(
        BudgetLevel.medium,
        description="Budget level: low | medium | high | enterprise",
    )
    timeline: TimelineType = Field(
        TimelineType.normal,
        description="Timeline preference: rush | normal | relaxed",
    )
    tech_preferences: Optional[List[str]] = Field(
        None,
        description="Preferred technologies (e.g. ['React', 'FastAPI', 'PostgreSQL'])",
        example=["React", "Node.js", "MongoDB"],
    )
    target_users: Optional[str] = Field(
        None,
        description="Who will use this software?",
        example="Small business owners and their customers",
    )
    special_requirements: Optional[str] = Field(
        None,
        description="Any special requirements (auth, payments, real-time, etc.)",
        example="Must support Razorpay payments and WhatsApp notifications",
    )


# ---------------------------------------------------------------------------
# Response Models
# ---------------------------------------------------------------------------
class AgentOutput(BaseModel):
    agent_name: str
    role: str
    output: str


class CostBreakdown(BaseModel):
    design: str
    frontend: str
    backend: str
    database: str
    deployment: str
    total_min: str
    total_max: str


class AnalysisResponse(BaseModel):
    status: ProjectStatus = ProjectStatus.success
    project_id: Optional[str] = None
    analysis: str = Field(..., description="Detailed requirements analysis from the Analyst agent")
    proposal: str = Field(..., description="Full business proposal from the Supervisor agent")
    architecture_diagram: str = Field(..., description="Mermaid.js diagram string")
    tech_stack: List[str] = Field(default_factory=list, description="Recommended tech stack")
    estimated_cost: str = Field(..., description="Human-readable cost range")
    cost_breakdown: Optional[CostBreakdown] = None
    timeline_weeks: int = Field(..., description="Estimated delivery weeks")
    agent_outputs: Optional[List[AgentOutput]] = None
    error_message: Optional[str] = None

    model_config = {"use_enum_values": True}


class HealthResponse(BaseModel):
    status: str
    service: str
    version: str
    ollama_url: str


class AgentStatusResponse(BaseModel):
    agents: List[Dict[str, Any]]
    crew_status: str
