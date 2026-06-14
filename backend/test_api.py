import urllib.request, json, time

payload = json.dumps({
    "description": "Build a simple task management app with user authentication and team collaboration",
    "budget": "low",
    "timeline": "rush",
    "tech_preferences": ["React", "FastAPI"],
    "target_users": "Small teams",
    "special_requirements": "Mobile responsive"
}).encode()

print("Sending request to Grok-4 via AutoForge AI...")
start = time.time()

req = urllib.request.Request(
    "http://localhost:8000/api/analyze",
    data=payload,
    headers={"Content-Type": "application/json"}
)

try:
    r = urllib.request.urlopen(req, timeout=300)
    data = json.loads(r.read())
    elapsed = time.time() - start

    print(f"\nStatus      : {data['status']}")
    print(f"Project ID  : {data.get('project_id')}")
    print(f"Cost        : {data.get('estimated_cost')}")
    print(f"Timeline    : {data.get('timeline_weeks')} weeks")
    print(f"Tech Stack  : {data.get('tech_stack')}")
    print(f"Time taken  : {elapsed:.1f}s")
    print("\n--- Analysis preview (first 300 chars) ---")
    print(data.get("analysis", "")[:300])
    print("\n--- SUCCESS: Grok-4 is powering AutoForge AI! ---")
except Exception as e:
    print(f"Error: {e}")
