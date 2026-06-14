"""
AutoForge AI — Software Factory Crew
Supports both xAI Grok (cloud) and Ollama (local) as LLM backends.
Set XAI_API_KEY in .env to use Grok. Falls back to Ollama if not set.
"""
import os
import sys
import io
import uuid
from crewai import Task, Crew, LLM
from dotenv import load_dotenv

# ── Windows UTF-8 fix (must be before crewai EventBus fires) ─────────────────
if sys.platform == "win32":
    if hasattr(sys.stdout, "buffer"):
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "buffer"):
        sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")
# ─────────────────────────────────────────────────────────────────────────────

from app.agents.analyst import create_analyst
from app.agents.architect import create_architect
from app.agents.planner import create_planner
from app.agents.supervisor import create_supervisor
from app.models.schemas import (
    AnalysisResponse,
    AgentOutput,
    CostBreakdown,
    ProjectStatus,
)
from app.utils.diagram import (
    build_default_diagram,
    extract_mermaid_from_text,
    wrap_mermaid,
)

load_dotenv()

# ---------------------------------------------------------------------------
# Cost estimation tables
# ---------------------------------------------------------------------------
BUDGET_RANGES = {
    "low":        ("₹25,000",   "₹75,000",    4),
    "medium":     ("₹75,000",   "₹2,00,000",  8),
    "high":       ("₹2,00,000", "₹8,00,000",  16),
    "enterprise": ("₹8,00,000", "₹25,00,000", 24),
}

TIMELINE_MULTIPLIER = {
    "rush":    0.6,
    "normal":  1.0,
    "relaxed": 1.4,
}


def _build_llm() -> LLM:
    """
    Builds the LLM instance. Priority:
      1. xAI Grok  - if XAI_API_KEY is set
         Uses xAI's OpenAI-compatible API endpoint (api.x.ai/v1)
         with the 'openai/' provider prefix supported natively by CrewAI 1.x
      2. Ollama    - free local fallback

    CrewAI 1.x natively supports 'openai/' provider prefix,
    allowing any OpenAI-compatible API (like xAI) without litellm.
    """
    xai_key = os.getenv("XAI_API_KEY", "").strip()

    if xai_key:
        raw_model = os.getenv("XAI_MODEL", "grok-4")
        # Strip any existing prefix to get the bare model name
        bare_model = raw_model.replace("xai/", "").replace("openai/", "")
        # Use openai/ prefix — CrewAI 1.x natively supports OpenAI-compatible APIs
        model_name = f"openai/{bare_model}"
        print(f"[AutoForge] >> Using xAI Grok via OpenAI-compatible endpoint: {bare_model}")
        return LLM(
            model=model_name,
            api_key=xai_key,
            base_url="https://api.x.ai/v1",
            temperature=0.7,
            max_tokens=4096,
        )

    # Fallback to local Ollama
    ollama_url   = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    ollama_model = os.getenv("OLLAMA_MODEL", "ollama/llama3.1")
    print(f"[AutoForge] >> Using Ollama: {ollama_model} @ {ollama_url}")
    return LLM(
        model=ollama_model,
        base_url=ollama_url,
    )



class SoftwareFactoryCrew:
    """
    Orchestrates the AutoForge AI multi-agent crew to analyze a project
    and produce a structured proposal.

    LLM backend is selected automatically:
    - xAI Grok if XAI_API_KEY is present in .env
    - Ollama (local) otherwise
    """

    def __init__(self):
        self.llm = _build_llm()
        self.analyst   = create_analyst(self.llm)
        self.architect = create_architect(self.llm)
        self.planner   = create_planner(self.llm)
        self.supervisor = create_supervisor(self.llm)

    def kickoff(self, request) -> AnalysisResponse:
        project_id   = str(uuid.uuid4())[:8].upper()
        tech_prefs   = ", ".join(request.tech_preferences) if request.tech_preferences else "No preference — recommend best fit"
        target_users = request.target_users or "General users"
        special_req  = request.special_requirements or "None specified"

        # ── Task 1: Requirements Analysis ────────────────────────────────
        analysis_task = Task(
            description=(
                f"Analyze the following software project request thoroughly:\n\n"
                f"PROJECT: {request.description}\n"
                f"BUDGET: {request.budget}\n"
                f"TIMELINE: {request.timeline}\n"
                f"TARGET USERS: {target_users}\n"
                f"TECH PREFERENCES: {tech_prefs}\n"
                f"SPECIAL REQUIREMENTS: {special_req}\n\n"
                f"Produce a structured markdown document with:\n"
                f"1. Project Summary\n"
                f"2. Core MVP Features\n"
                f"3. Phase 2 Features\n"
                f"4. Non-Functional Requirements (performance, security, scalability)\n"
                f"5. Key Risks & Mitigation\n"
                f"6. Assumptions"
            ),
            agent=self.analyst,
            expected_output="A detailed structured requirements document in markdown (6 sections).",
        )

        # ── Task 2: Architecture Design ──────────────────────────────────
        architecture_task = Task(
            description=(
                f"Based on the requirements, design the complete software architecture.\n\n"
                f"TECH PREFERENCES: {tech_prefs}\n"
                f"BUDGET: {request.budget}\n\n"
                f"Provide:\n"
                f"1. Recommended Tech Stack (with justification)\n"
                f"2. System Architecture Overview\n"
                f"3. Database Schema Overview\n"
                f"4. Key API Endpoints\n"
                f"5. A Mermaid.js diagram — MUST use exactly:\n"
                f"```mermaid\ngraph TD\n    ...\n```\n"
                f"6. Deployment Strategy"
            ),
            agent=self.architect,
            expected_output="Complete architecture doc in markdown with a valid ```mermaid graph TD``` diagram.",
            context=[analysis_task],
        )

        # ── Task 3: Sprint Plan ───────────────────────────────────────────
        planning_task = Task(
            description=(
                f"Create a detailed Agile project plan.\n\n"
                f"TIMELINE: {request.timeline}\nBUDGET: {request.budget}\n\n"
                f"Provide:\n"
                f"1. Week-by-week sprint breakdown\n"
                f"2. Milestones: MVP → Beta → Launch\n"
                f"3. Recommended team composition\n"
                f"4. Risk register\n"
                f"5. Total estimated weeks"
            ),
            agent=self.planner,
            expected_output="Detailed project plan in markdown with sprints, milestones, and timeline.",
            context=[analysis_task, architecture_task],
        )

        # ── Task 4: Business Proposal ─────────────────────────────────────
        proposal_task = Task(
            description=(
                f"Synthesize all outputs into a professional client proposal.\n\n"
                f"PROJECT ID: {project_id}\n"
                f"BUDGET: {request.budget}\nTIMELINE: {request.timeline}\n\n"
                f"The proposal MUST include:\n"
                f"1. Executive Summary\n"
                f"2. Scope & Deliverables\n"
                f"3. Recommended Tech Stack\n"
                f"4. Cost Breakdown in INR (design, frontend, backend, database, deployment)\n"
                f"5. Total Cost Range\n"
                f"6. Timeline (weeks)\n"
                f"7. Why AutoForge AI?\n"
                f"8. Next Steps\n\n"
                f"Be professional, confident, and persuasive. This proposal must WIN the client."
            ),
            agent=self.supervisor,
            expected_output="Complete professional business proposal in markdown, ready to send to client.",
            context=[analysis_task, architecture_task, planning_task],
        )

        # ── Assemble & run ────────────────────────────────────────────────
        crew = Crew(
            agents=[self.analyst, self.architect, self.planner, self.supervisor],
            tasks=[analysis_task, architecture_task, planning_task, proposal_task],
            verbose=True,
        )

        try:
            result = crew.kickoff()
            raw_output = str(result)
        except Exception as e:
            import traceback
            err_detail = traceback.format_exc()
            print(f"[AutoForge] CREW ERROR:\n{err_detail}", flush=True)
            return self._error_response(f"{type(e).__name__}: {e}\n\n{err_detail}")


        # ── Extract per-agent outputs ─────────────────────────────────────
        analysis_out     = str(analysis_task.output)     if analysis_task.output     else ""
        architecture_out = str(architecture_task.output) if architecture_task.output else ""
        planning_out     = str(planning_task.output)     if planning_task.output     else ""
        proposal_out     = str(proposal_task.output)     if proposal_task.output     else raw_output

        # ── Extract Mermaid diagram ───────────────────────────────────────
        mermaid = extract_mermaid_from_text(architecture_out)
        if not mermaid:
            mermaid = build_default_diagram(
                has_auth=True,
                has_payments="payment" in request.description.lower(),
                has_realtime="realtime" in request.description.lower() or "real-time" in request.description.lower(),
                tech_stack=request.tech_preferences,
            )
        diagram_str = wrap_mermaid(mermaid)

        # ── Cost & timeline ───────────────────────────────────────────────
        tech_stack = request.tech_preferences or self._infer_tech_stack(architecture_out)
        cost_min, cost_max, base_weeks = BUDGET_RANGES.get(request.budget, BUDGET_RANGES["medium"])
        multiplier    = TIMELINE_MULTIPLIER.get(request.timeline, 1.0)
        timeline_weeks = max(1, int(base_weeks * multiplier))

        def _parse_inr(s: str) -> int:
            return int(s.replace("₹", "").replace(",", ""))

        min_val = _parse_inr(cost_min)
        # Breakdown: design 15% + frontend 25% + backend 30% + database 15% + deployment 15% = 100%
        cost_breakdown = CostBreakdown(
            design=f"₹{int(min_val * 0.15):,}",
            frontend=f"₹{int(min_val * 0.25):,}",
            backend=f"₹{int(min_val * 0.30):,}",
            database=f"₹{int(min_val * 0.15):,}",
            deployment=f"₹{int(min_val * 0.15):,}",
            total_min=cost_min,
            total_max=cost_max,
        )

        agent_outputs = [
            AgentOutput(agent_name="analyst",    role="Senior Requirement Analyst",    output=analysis_out),
            AgentOutput(agent_name="architect",  role="Principal System Architect",    output=architecture_out),
            AgentOutput(agent_name="planner",    role="Agile Project Planner",         output=planning_out),
            AgentOutput(agent_name="supervisor", role="AI Project Supervisor & CEO",   output=proposal_out),
        ]

        response = AnalysisResponse(
            status=ProjectStatus.success,
            project_id=project_id,
            analysis=analysis_out or "Analysis completed.",
            proposal=proposal_out or "Proposal generated.",
            architecture_diagram=diagram_str,
            tech_stack=tech_stack,
            estimated_cost=f"{cost_min} – {cost_max}",
            cost_breakdown=cost_breakdown,
            timeline_weeks=timeline_weeks,
            agent_outputs=agent_outputs,
        )

        # ── Auto-save to Supabase (if configured) ────────────────────────────
        try:
            from app.utils.supabase_client import save_project
            save_project({
                "project_id":           project_id,
                "description":          request.description,
                "budget":               request.budget,
                "timeline":             request.timeline,
                "tech_stack":           tech_stack,
                "estimated_cost":       f"{cost_min} – {cost_max}",
                "timeline_weeks":       timeline_weeks,
                "analysis":             analysis_out,
                "proposal":             proposal_out,
                "architecture_diagram": diagram_str,
                "status":               "success",
            })
        except Exception as sb_err:
            print(f"[AutoForge] >> Supabase save skipped: {sb_err}")

        return response


    # ── Helpers ───────────────────────────────────────────────────────────
    def _error_response(self, error_msg: str) -> AnalysisResponse:
        return AnalysisResponse(
            status=ProjectStatus.error,
            analysis="An error occurred during analysis.",
            proposal="",
            architecture_diagram=wrap_mermaid(build_default_diagram()),
            tech_stack=[],
            estimated_cost="Contact us for a quote",
            timeline_weeks=0,
            error_message=error_msg,
        )

    def _infer_tech_stack(self, architecture_text: str) -> list:
        keywords = [
            "React", "Next.js", "Vue", "Angular", "FastAPI", "Django",
            "Node.js", "Express", "PostgreSQL", "MongoDB", "MySQL",
            "Redis", "Supabase", "Firebase", "Docker", "Kubernetes",
            "AWS", "Vercel", "Tailwind", "TypeScript", "Python",
        ]
        found = [kw for kw in keywords if kw.lower() in architecture_text.lower()]
        return found[:8] if found else ["Next.js", "FastAPI", "PostgreSQL", "Redis", "Docker"]
