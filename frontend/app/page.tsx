import Link from "next/link";

const features = [
  {
    icon: "🔍",
    title: "AI Requirement Analyst",
    desc: "Deeply understands your project idea, extracts MVP features, risks, and non-functional requirements.",
    badge: "Agent 1",
  },
  {
    icon: "🏗️",
    title: "System Architect",
    desc: "Designs your tech stack, database schema, API contracts, and generates a visual architecture diagram.",
    badge: "Agent 2",
  },
  {
    icon: "📅",
    title: "Agile Planner",
    desc: "Breaks your project into sprints, milestones, and a realistic timeline with team composition.",
    badge: "Agent 3",
  },
  {
    icon: "🤖",
    title: "AI CEO Supervisor",
    desc: "Synthesizes all outputs into a winning client proposal with accurate cost breakdown in INR.",
    badge: "Agent 4",
  },
];

const stats = [
  { value: "4", label: "AI Agents" },
  { value: "< 2min", label: "Analysis Time" },
  { value: "100%", label: "Free (Local AI)" },
  { value: "∞", label: "Projects" },
];

export default function HomePage() {
  return (
    <main className="bg-forge grid-bg min-h-screen">
      {/* ── Navbar ── */}
      <nav className="sticky top-0 z-50 border-b border-white/5 backdrop-blur-xl bg-black/20">
        <div className="max-w-7xl mx-auto px-6 h-16 flex items-center justify-between">
          <div className="flex items-center gap-3">
            <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-indigo-500 to-purple-600 flex items-center justify-center text-sm font-bold">
              A
            </div>
            <span className="font-bold text-lg text-white">AutoForge AI</span>
            <span className="badge badge-purple ml-2">Beta</span>
          </div>
          <div className="flex items-center gap-6">
            <a href="#features" className="nav-link hidden md:block">Features</a>
            <a href="#how-it-works" className="nav-link hidden md:block">How it Works</a>
            <Link href="/analyze" className="btn-primary text-sm py-2.5 px-5">
              Try Now →
            </Link>
          </div>
        </div>
      </nav>

      {/* ── Hero ── */}
      <section className="relative pt-28 pb-24 px-6 text-center overflow-hidden">
        {/* Glow orbs */}
        <div className="absolute top-20 left-1/4 w-96 h-96 bg-indigo-600/10 rounded-full blur-3xl pointer-events-none" />
        <div className="absolute top-10 right-1/4 w-72 h-72 bg-purple-600/10 rounded-full blur-3xl pointer-events-none" />

        <div className="relative max-w-4xl mx-auto">
          <div className="inline-flex items-center gap-2 badge badge-purple mb-6 text-sm py-2 px-4">
            <span className="w-2 h-2 bg-indigo-400 rounded-full animate-pulse" />
            Powered by CrewAI + Ollama — 100% Local & Free
          </div>

          <h1 className="text-5xl md:text-7xl font-black leading-tight mb-6">
            Your{" "}
            <span className="gradient-text">Autonomous</span>
            <br />
            AI Software Company
          </h1>

          <p className="text-xl text-gray-400 max-w-2xl mx-auto mb-10 leading-relaxed">
            Describe your software idea. Our AI agents instantly analyze it,
            design the architecture, plan the sprints, and deliver a
            professional proposal — all in under 2 minutes.
          </p>

          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <Link href="/analyze" className="btn-primary text-base py-4 px-8">
              🚀 Start Your Project Analysis
            </Link>
            <a
              href="http://localhost:8000/docs"
              target="_blank"
              rel="noreferrer"
              className="btn-secondary text-base py-4 px-8"
            >
              📡 API Docs
            </a>
          </div>
        </div>
      </section>

      {/* ── Stats ── */}
      <section className="py-10 px-6 border-y border-white/5">
        <div className="max-w-4xl mx-auto grid grid-cols-2 md:grid-cols-4 gap-8">
          {stats.map((s) => (
            <div key={s.label} className="text-center">
              <div className="text-3xl font-black gradient-text mb-1">{s.value}</div>
              <div className="text-sm text-gray-500">{s.label}</div>
            </div>
          ))}
        </div>
      </section>

      {/* ── Features / Agents ── */}
      <section id="features" className="py-24 px-6">
        <div className="max-w-6xl mx-auto">
          <div className="text-center mb-16">
            <h2 className="text-4xl font-black mb-4">
              Meet Your <span className="gradient-text">AI Team</span>
            </h2>
            <p className="text-gray-400 text-lg max-w-xl mx-auto">
              Four specialized AI agents work together like a real software company.
            </p>
          </div>

          <div className="grid md:grid-cols-2 gap-6">
            {features.map((f, i) => (
              <div key={i} className="glass-card p-8">
                <div className="flex items-start justify-between mb-4">
                  <div className="text-4xl">{f.icon}</div>
                  <span className="badge badge-purple">{f.badge}</span>
                </div>
                <h3 className="text-xl font-bold mb-3 text-white">{f.title}</h3>
                <p className="text-gray-400 leading-relaxed">{f.desc}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* ── How It Works ── */}
      <section id="how-it-works" className="py-24 px-6 border-t border-white/5">
        <div className="max-w-4xl mx-auto">
          <div className="text-center mb-16">
            <h2 className="text-4xl font-black mb-4">
              How It <span className="gradient-text">Works</span>
            </h2>
          </div>

          <div className="space-y-6">
            {[
              { step: "01", title: "Describe Your Project", desc: "Fill in the intake form — describe your idea, budget, timeline, and tech preferences." },
              { step: "02", title: "AI Agents Analyze", desc: "4 specialized CrewAI agents collaborate: Analyst → Architect → Planner → Supervisor." },
              { step: "03", title: "Get Full Analysis", desc: "Receive requirements, architecture diagram, sprint plan, and a professional proposal." },
              { step: "04", title: "Download & Build", desc: "Export your proposal as PDF or share the link. Start building with confidence." },
            ].map((item) => (
              <div key={item.step} className="glass-card-flat p-6 flex gap-6 items-start">
                <div className="text-3xl font-black gradient-text min-w-[48px]">{item.step}</div>
                <div>
                  <h3 className="text-lg font-bold text-white mb-1">{item.title}</h3>
                  <p className="text-gray-400">{item.desc}</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* ── CTA ── */}
      <section className="py-24 px-6 text-center border-t border-white/5">
        <div className="max-w-2xl mx-auto">
          <div className="glass-card p-12">
            <div className="text-5xl mb-6">🚀</div>
            <h2 className="text-4xl font-black mb-4">
              Ready to <span className="gradient-text">Build Something?</span>
            </h2>
            <p className="text-gray-400 mb-8">
              Tell us your software idea. We&apos;ll handle the rest.
            </p>
            <Link href="/analyze" className="btn-primary text-base py-4 px-10">
              Start Free Analysis →
            </Link>
          </div>
        </div>
      </section>

      {/* ── Footer ── */}
      <footer className="py-8 px-6 border-t border-white/5 text-center text-gray-600 text-sm">
        <p>Built with ❤️ using CrewAI + Ollama + Next.js + FastAPI</p>
      </footer>
    </main>
  );
}
