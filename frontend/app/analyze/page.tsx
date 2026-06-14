"use client";

import { useState } from "react";
import Link from "next/link";
import ResultsPanel from "@/components/ResultsPanel";
import AgentStatusBar from "@/components/AgentStatusBar";

const BUDGET_OPTIONS = [
  { value: "low", label: "Low", range: "₹25K – ₹75K", icon: "💰" },
  { value: "medium", label: "Medium", range: "₹75K – ₹2L", icon: "💎" },
  { value: "high", label: "High", range: "₹2L – ₹8L", icon: "🚀" },
  { value: "enterprise", label: "Enterprise", range: "₹8L+", icon: "🏢" },
];

const TIMELINE_OPTIONS = [
  { value: "rush", label: "Rush", note: "< 2 weeks", icon: "⚡" },
  { value: "normal", label: "Normal", note: "4–8 weeks", icon: "📅" },
  { value: "relaxed", label: "Relaxed", note: "3+ months", icon: "🌿" },
];

const TECH_OPTIONS = [
  "React", "Next.js", "Vue", "Angular", "Flutter", "React Native",
  "Node.js", "FastAPI", "Django", "Express", "Go",
  "PostgreSQL", "MongoDB", "MySQL", "Redis", "Supabase", "Firebase",
  "AWS", "Vercel", "Docker", "Kubernetes",
];

type FormData = {
  description: string;
  budget: string;
  timeline: string;
  tech_preferences: string[];
  target_users: string;
  special_requirements: string;
};

const AGENT_STEPS = [
  { id: "analyst", name: "Requirement Analyst", icon: "🔍" },
  { id: "architect", name: "System Architect", icon: "🏗️" },
  { id: "planner", name: "Project Planner", icon: "📅" },
  { id: "supervisor", name: "AI Supervisor", icon: "🤖" },
];

export default function AnalyzePage() {
  const [form, setForm] = useState<FormData>({
    description: "",
    budget: "medium",
    timeline: "normal",
    tech_preferences: [],
    target_users: "",
    special_requirements: "",
  });

  const [isLoading, setIsLoading] = useState(false);
  const [activeAgent, setActiveAgent] = useState<number>(-1);
  const [result, setResult] = useState<any>(null);
  const [error, setError] = useState<string | null>(null);

  const toggleTech = (tech: string) => {
    setForm((prev) => ({
      ...prev,
      tech_preferences: prev.tech_preferences.includes(tech)
        ? prev.tech_preferences.filter((t) => t !== tech)
        : [...prev.tech_preferences, tech],
    }));
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!form.description.trim() || form.description.length < 20) {
      setError("Please describe your project in at least 20 characters.");
      return;
    }

    setIsLoading(true);
    setError(null);
    setResult(null);
    setActiveAgent(0);

    // Simulate agent progression while waiting for API
    const agentTimer = setInterval(() => {
      setActiveAgent((prev) => {
        if (prev >= AGENT_STEPS.length - 1) {
          clearInterval(agentTimer);
          return prev;
        }
        return prev + 1;
      });
    }, 15000);

    try {
      const apiUrl = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";
      const res = await fetch(`${apiUrl}/api/analyze`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(form),
      });

      clearInterval(agentTimer);

      if (!res.ok) {
        const errData = await res.json();
        throw new Error(errData.detail || `API error: ${res.status}`);
      }

      const data = await res.json();
      setActiveAgent(AGENT_STEPS.length); // all done
      setResult(data);
    } catch (err: any) {
      clearInterval(agentTimer);
      setError(err.message || "Something went wrong. Is the backend running?");
      setActiveAgent(-1);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <main className="bg-forge grid-bg min-h-screen">
      {/* Navbar */}
      <nav className="sticky top-0 z-50 border-b border-white/5 backdrop-blur-xl bg-black/20">
        <div className="max-w-7xl mx-auto px-6 h-16 flex items-center justify-between">
          <Link href="/" className="flex items-center gap-3">
            <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-indigo-500 to-purple-600 flex items-center justify-center text-sm font-bold">
              A
            </div>
            <span className="font-bold text-lg text-white">AutoForge AI</span>
          </Link>
          <span className="badge badge-purple">Project Analyzer</span>
        </div>
      </nav>

      <div className="max-w-7xl mx-auto px-6 py-12 grid lg:grid-cols-2 gap-10 items-start">
        {/* ── Left: Form ── */}
        <div>
          <div className="mb-8">
            <h1 className="text-4xl font-black mb-3">
              Analyze Your <span className="gradient-text">Project</span>
            </h1>
            <p className="text-gray-400">
              Fill in the details below. Our AI agents will do the rest.
            </p>
          </div>

          <form onSubmit={handleSubmit} className="space-y-6">
            {/* Description */}
            <div className="glass-card-flat p-6">
              <label className="form-label">Project Description *</label>
              <textarea
                className="form-textarea h-40"
                placeholder="Describe your software project in detail. For example: Build a SaaS platform for restaurant management with online ordering, inventory tracking, and staff scheduling..."
                value={form.description}
                onChange={(e) => setForm({ ...form, description: e.target.value })}
                required
                minLength={20}
              />
              <p className="text-xs text-gray-600 mt-2">
                {form.description.length} chars — min 20
              </p>
            </div>

            {/* Budget */}
            <div className="glass-card-flat p-6">
              <label className="form-label">Budget Level</label>
              <div className="grid grid-cols-2 gap-3 mt-1">
                {BUDGET_OPTIONS.map((opt) => (
                  <button
                    key={opt.value}
                    type="button"
                    onClick={() => setForm({ ...form, budget: opt.value })}
                    className={`p-4 rounded-xl border text-left transition-all ${
                      form.budget === opt.value
                        ? "border-indigo-500 bg-indigo-500/10 text-white"
                        : "border-white/8 bg-white/3 text-gray-400 hover:border-white/20"
                    }`}
                  >
                    <div className="text-xl mb-1">{opt.icon}</div>
                    <div className="font-semibold text-sm">{opt.label}</div>
                    <div className="text-xs opacity-70">{opt.range}</div>
                  </button>
                ))}
              </div>
            </div>

            {/* Timeline */}
            <div className="glass-card-flat p-6">
              <label className="form-label">Timeline Preference</label>
              <div className="grid grid-cols-3 gap-3 mt-1">
                {TIMELINE_OPTIONS.map((opt) => (
                  <button
                    key={opt.value}
                    type="button"
                    onClick={() => setForm({ ...form, timeline: opt.value })}
                    className={`p-4 rounded-xl border text-center transition-all ${
                      form.timeline === opt.value
                        ? "border-indigo-500 bg-indigo-500/10 text-white"
                        : "border-white/8 bg-white/3 text-gray-400 hover:border-white/20"
                    }`}
                  >
                    <div className="text-2xl mb-1">{opt.icon}</div>
                    <div className="font-semibold text-sm">{opt.label}</div>
                    <div className="text-xs opacity-70">{opt.note}</div>
                  </button>
                ))}
              </div>
            </div>

            {/* Tech Preferences */}
            <div className="glass-card-flat p-6">
              <label className="form-label">Tech Preferences (Optional)</label>
              <div className="flex flex-wrap gap-2 mt-2">
                {TECH_OPTIONS.map((tech) => (
                  <button
                    key={tech}
                    type="button"
                    onClick={() => toggleTech(tech)}
                    className={`px-3 py-1.5 rounded-lg text-sm font-medium border transition-all ${
                      form.tech_preferences.includes(tech)
                        ? "border-indigo-500 bg-indigo-500/20 text-indigo-300"
                        : "border-white/8 bg-white/3 text-gray-500 hover:border-white/20 hover:text-gray-300"
                    }`}
                  >
                    {tech}
                  </button>
                ))}
              </div>
            </div>

            {/* Target Users */}
            <div className="glass-card-flat p-6">
              <label className="form-label">Target Users (Optional)</label>
              <input
                type="text"
                className="form-input"
                placeholder="e.g. Small business owners and their customers"
                value={form.target_users}
                onChange={(e) => setForm({ ...form, target_users: e.target.value })}
              />
            </div>

            {/* Special Requirements */}
            <div className="glass-card-flat p-6">
              <label className="form-label">Special Requirements (Optional)</label>
              <textarea
                className="form-textarea h-24"
                placeholder="e.g. Must support Razorpay payments, WhatsApp notifications, multi-language support..."
                value={form.special_requirements}
                onChange={(e) => setForm({ ...form, special_requirements: e.target.value })}
              />
            </div>

            {/* Error */}
            {error && (
              <div className="p-4 rounded-xl border border-rose-500/30 bg-rose-500/10 text-rose-300 text-sm">
                ⚠️ {error}
              </div>
            )}

            {/* Submit */}
            <button
              type="submit"
              disabled={isLoading}
              className="btn-primary w-full justify-center text-base py-4"
            >
              {isLoading ? (
                <>
                  <span className="dot-pulse">
                    <span /><span /><span />
                  </span>
                  AI Agents Working...
                </>
              ) : (
                "🚀 Launch AI Analysis"
              )}
            </button>
          </form>
        </div>

        {/* ── Right: Results ── */}
        <div className="lg:sticky lg:top-24 space-y-6">
          {/* Agent Status Bar */}
          <AgentStatusBar agents={AGENT_STEPS} activeIndex={activeAgent} isLoading={isLoading} />

          {/* Results or Placeholder */}
          {result ? (
            <ResultsPanel result={result} />
          ) : (
            <div className="glass-card p-10 text-center">
              <div className="text-6xl mb-4 opacity-30">🤖</div>
              <h3 className="text-xl font-bold text-gray-400 mb-2">Awaiting Analysis</h3>
              <p className="text-gray-600 text-sm">
                Fill in the form and click &quot;Launch AI Analysis&quot; to see the results here.
              </p>
              <div className="mt-6 grid grid-cols-2 gap-3 text-left">
                {["Requirements Analysis", "Architecture Diagram", "Sprint Plan", "Cost Proposal"].map((item) => (
                  <div key={item} className="flex items-center gap-2 text-sm text-gray-600">
                    <span className="w-4 h-4 rounded-full border border-white/10 bg-white/5 flex-shrink-0" />
                    {item}
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      </div>
    </main>
  );
}
