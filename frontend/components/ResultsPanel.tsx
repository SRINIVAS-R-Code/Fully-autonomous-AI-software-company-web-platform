"use client";

import { useState, useEffect, useRef } from "react";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";

type CostBreakdown = {
  design: string;
  frontend: string;
  backend: string;
  database: string;
  deployment: string;
  total_min: string;
  total_max: string;
};

type AgentOutput = {
  agent_name: string;
  role: string;
  output: string;
};

type Result = {
  status: string;
  project_id?: string;
  analysis: string;
  proposal: string;
  architecture_diagram: string;
  tech_stack: string[];
  estimated_cost: string;
  cost_breakdown?: CostBreakdown;
  timeline_weeks: number;
  agent_outputs?: AgentOutput[];
  error_message?: string;
};

type Props = { result: Result };

type Tab = "overview" | "analysis" | "architecture" | "proposal";

export default function ResultsPanel({ result }: Props) {
  const [activeTab, setActiveTab] = useState<Tab>("overview");
  const mermaidRef = useRef<HTMLDivElement>(null);

  // Render mermaid diagram
  useEffect(() => {
    if (activeTab === "architecture" && result.architecture_diagram && mermaidRef.current) {
      const raw = result.architecture_diagram
        .replace(/```mermaid\s*/g, "")
        .replace(/```\s*/g, "")
        .trim();

      import("mermaid").then((m) => {
        m.default.initialize({
          startOnLoad: false,
          theme: "dark",
          themeVariables: {
            primaryColor: "#6366f1",
            primaryTextColor: "#f0f0ff",
            primaryBorderColor: "#4f46e5",
            lineColor: "#6366f1",
            secondaryColor: "#1e1b4b",
            tertiaryColor: "#0f0c29",
            background: "#0a0a0f",
            nodeBorder: "#6366f1",
          },
        });
        const id = `mermaid-${Date.now()}`;
        m.default.render(id, raw).then(({ svg }) => {
          if (mermaidRef.current) {
            mermaidRef.current.innerHTML = svg;
          }
        }).catch(() => {
          if (mermaidRef.current) {
            mermaidRef.current.innerHTML = `<pre class="text-xs text-gray-500 p-4">${raw}</pre>`;
          }
        });
      });
    }
  }, [activeTab, result.architecture_diagram]);

  const tabs: { key: Tab; label: string; icon: string }[] = [
    { key: "overview", label: "Overview", icon: "📊" },
    { key: "analysis", label: "Analysis", icon: "🔍" },
    { key: "architecture", label: "Architecture", icon: "🏗️" },
    { key: "proposal", label: "Proposal", icon: "📄" },
  ];

  return (
    <div className="space-y-4">
      {/* Header */}
      <div className="glass-card p-6">
        <div className="flex items-center justify-between mb-4">
          <div>
            <div className="flex items-center gap-3 mb-1">
              <span className="badge badge-green">✅ Analysis Complete</span>
              {result.project_id && (
                <span className="text-xs text-gray-600 font-mono">#{result.project_id}</span>
              )}
            </div>
            <h2 className="text-2xl font-black text-white">Your Project Report</h2>
          </div>
          <button
            onClick={() => window.print()}
            className="btn-secondary text-sm py-2 px-4"
          >
            🖨️ Export
          </button>
        </div>

        {/* Key Metrics */}
        <div className="grid grid-cols-3 gap-4">
          <div className="bg-white/4 rounded-xl p-4 text-center">
            <div className="text-xs text-gray-500 mb-1 uppercase tracking-wide">Cost Range</div>
            <div className="text-lg font-bold gradient-text">{result.estimated_cost}</div>
          </div>
          <div className="bg-white/4 rounded-xl p-4 text-center">
            <div className="text-xs text-gray-500 mb-1 uppercase tracking-wide">Timeline</div>
            <div className="text-lg font-bold text-white">{result.timeline_weeks} weeks</div>
          </div>
          <div className="bg-white/4 rounded-xl p-4 text-center">
            <div className="text-xs text-gray-500 mb-1 uppercase tracking-wide">Tech Stack</div>
            <div className="text-lg font-bold text-white">{result.tech_stack?.length ?? 0} tools</div>
          </div>
        </div>

        {/* Tech Tags */}
        {result.tech_stack && result.tech_stack.length > 0 && (
          <div className="flex flex-wrap gap-2 mt-4">
            {result.tech_stack.map((tech) => (
              <span key={tech} className="badge badge-purple">{tech}</span>
            ))}
          </div>
        )}
      </div>

      {/* Tabs */}
      <div className="glass-card-flat">
        <div className="flex border-b border-white/8">
          {tabs.map((tab) => (
            <button
              key={tab.key}
              onClick={() => setActiveTab(tab.key)}
              className={`flex-1 py-3 px-2 text-sm font-medium transition-all border-b-2 ${
                activeTab === tab.key
                  ? "border-indigo-500 text-indigo-300"
                  : "border-transparent text-gray-500 hover:text-gray-300"
              }`}
            >
              {tab.icon} <span className="hidden sm:inline ml-1">{tab.label}</span>
            </button>
          ))}
        </div>

        <div className="p-6">
          {/* Overview Tab */}
          {activeTab === "overview" && (
            <div className="space-y-4">
              {result.cost_breakdown && (
                <div>
                  <h3 className="text-sm font-semibold text-gray-400 mb-3 uppercase tracking-wide">Cost Breakdown</h3>
                  <div className="space-y-2">
                    {Object.entries({
                      "🎨 Design": result.cost_breakdown.design,
                      "🌐 Frontend": result.cost_breakdown.frontend,
                      "⚡ Backend": result.cost_breakdown.backend,
                      "🗄️ Database": result.cost_breakdown.database,
                      "☁️ Deployment": result.cost_breakdown.deployment,
                    }).map(([label, val]) => (
                      <div key={label} className="flex justify-between items-center py-2 border-b border-white/5">
                        <span className="text-sm text-gray-400">{label}</span>
                        <span className="text-sm font-semibold text-white">{val}</span>
                      </div>
                    ))}
                    <div className="flex justify-between items-center py-2 mt-1">
                      <span className="font-bold text-white">Total</span>
                      <span className="font-bold gradient-text text-lg">{result.estimated_cost}</span>
                    </div>
                  </div>
                </div>
              )}

              {result.agent_outputs && (
                <div>
                  <h3 className="text-sm font-semibold text-gray-400 mb-3 uppercase tracking-wide">Agent Contributions</h3>
                  <div className="space-y-2">
                    {result.agent_outputs.map((ao) => (
                      <div key={ao.agent_name} className="flex items-center gap-3 p-3 bg-white/3 rounded-xl">
                        <span className="badge badge-green">✅</span>
                        <div>
                          <div className="text-sm font-semibold text-white">{ao.role}</div>
                          <div className="text-xs text-gray-500">{ao.output.slice(0, 80)}...</div>
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              )}
            </div>
          )}

          {/* Analysis Tab */}
          {activeTab === "analysis" && (
            <div className="markdown-content max-h-[500px] overflow-y-auto">
              <ReactMarkdown remarkPlugins={[remarkGfm]}>
                {result.analysis || "No analysis available."}
              </ReactMarkdown>
            </div>
          )}

          {/* Architecture Tab */}
          {activeTab === "architecture" && (
            <div>
              <p className="text-xs text-gray-600 mb-4">Auto-generated architecture diagram from the System Architect agent</p>
              <div ref={mermaidRef} className="mermaid-container min-h-[200px] flex items-center justify-center">
                <div className="dot-pulse">
                  <span /><span /><span />
                </div>
              </div>
            </div>
          )}

          {/* Proposal Tab */}
          {activeTab === "proposal" && (
            <div className="markdown-content max-h-[500px] overflow-y-auto">
              <ReactMarkdown remarkPlugins={[remarkGfm]}>
                {result.proposal || "No proposal available."}
              </ReactMarkdown>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
