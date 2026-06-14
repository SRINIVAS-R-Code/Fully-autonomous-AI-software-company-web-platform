"""
AutoForge AI — Mermaid Diagram Utilities
Helpers to build and parse Mermaid.js architecture diagrams.
"""
from typing import List, Optional


def build_default_diagram(
    project_name: str = "Your Project",
    has_auth: bool = True,
    has_payments: bool = False,
    has_realtime: bool = False,
    tech_stack: Optional[List[str]] = None,
) -> str:
    """
    Generate a generic Mermaid flowchart diagram based on project attributes.
    Returns a raw Mermaid diagram string (without the fenced code block markers).
    """
    nodes = [
        "graph TD",
        f'    User["👤 End User"]',
        f'    FE["🌐 Frontend\\n{_pick_frontend(tech_stack)}"]',
        f'    API["⚡ API Gateway\\nFastAPI / Express"]',
        f'    BL["🧠 Business Logic\\nService Layer"]',
        f'    DB["🗄️ Database\\n{_pick_db(tech_stack)}"]',
        f'    Cache["⚡ Cache\\nRedis"]',
    ]

    edges = [
        "    User --> FE",
        "    FE --> API",
        "    API --> BL",
        "    BL --> DB",
        "    BL --> Cache",
    ]

    if has_auth:
        nodes.append('    Auth["🔐 Auth\\nJWT / Supabase"]')
        edges.append("    API --> Auth")

    if has_payments:
        nodes.append('    Pay["💳 Payments\\nRazorpay / Stripe"]')
        edges.append("    BL --> Pay")

    if has_realtime:
        nodes.append('    WS["🔄 WebSocket\\nReal-time Events"]')
        edges.append("    FE --> WS")
        edges.append("    WS --> BL")

    nodes.append('    Deploy["☁️ Cloud\\nVercel + Render"]')
    edges.append("    FE -.-> Deploy")
    edges.append("    API -.-> Deploy")

    return "\n".join(nodes + edges)


def extract_mermaid_from_text(text: str) -> Optional[str]:
    """
    Attempt to extract a Mermaid diagram embedded in LLM output.
    Looks for ```mermaid ... ``` code fences.
    Returns the diagram content (without fences) or None.
    """
    import re
    pattern = r"```mermaid\s*([\s\S]*?)```"
    match = re.search(pattern, text)
    if match:
        return match.group(1).strip()
    return None


def wrap_mermaid(diagram: str) -> str:
    """Wrap a raw Mermaid string in a fenced code block for display."""
    return f"```mermaid\n{diagram}\n```"


# ---------------------------------------------------------------------------
# Private helpers
# ---------------------------------------------------------------------------
def _pick_frontend(tech_stack: Optional[List[str]]) -> str:
    if not tech_stack:
        return "Next.js / React"
    stack_lower = [t.lower() for t in tech_stack]
    if "vue" in stack_lower:
        return "Vue.js"
    if "angular" in stack_lower:
        return "Angular"
    if "flutter" in stack_lower:
        return "Flutter"
    if "react" in stack_lower or "next" in stack_lower or "nextjs" in stack_lower:
        return "React / Next.js"
    return "Next.js / React"


def _pick_db(tech_stack: Optional[List[str]]) -> str:
    if not tech_stack:
        return "PostgreSQL"
    stack_lower = [t.lower() for t in tech_stack]
    if "mongodb" in stack_lower or "mongo" in stack_lower:
        return "MongoDB"
    if "mysql" in stack_lower:
        return "MySQL"
    if "supabase" in stack_lower:
        return "Supabase (Postgres)"
    if "firebase" in stack_lower:
        return "Firebase"
    return "PostgreSQL"
