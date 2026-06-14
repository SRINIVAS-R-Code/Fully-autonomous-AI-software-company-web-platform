"use client";

type Agent = { id: string; name: string; icon: string };

type Props = {
  agents: Agent[];
  activeIndex: number;
  isLoading: boolean;
};

export default function AgentStatusBar({ agents, activeIndex, isLoading }: Props) {
  if (!isLoading && activeIndex < 0) {
    return (
      <div className="glass-card-flat p-4">
        <p className="text-xs font-semibold text-gray-600 uppercase tracking-widest mb-3">AI Agent Pipeline</p>
        <div className="grid grid-cols-4 gap-2">
          {agents.map((agent) => (
            <div key={agent.id} className="agent-card flex-col text-center py-3 px-2 gap-1">
              <div className="text-2xl">{agent.icon}</div>
              <div className="text-xs text-gray-500">{agent.name.split(" ")[0]}</div>
            </div>
          ))}
        </div>
      </div>
    );
  }

  return (
    <div className="glass-card-flat p-4">
      <p className="text-xs font-semibold text-gray-500 uppercase tracking-widest mb-3">
        {activeIndex >= agents.length ? "✅ All Agents Complete" : "🤖 AI Agents Working..."}
      </p>
      <div className="grid grid-cols-4 gap-2">
        {agents.map((agent, i) => {
          const isDone = activeIndex > i || activeIndex >= agents.length;
          const isActive = activeIndex === i && isLoading;
          return (
            <div
              key={agent.id}
              className={`agent-card flex-col text-center py-3 px-2 gap-1 ${
                isActive ? "active" : isDone ? "done" : ""
              }`}
            >
              <div className="text-2xl">
                {isDone ? "✅" : isActive ? <span className="animate-spin inline-block">⚙️</span> : agent.icon}
              </div>
              <div className={`text-xs ${isActive ? "text-indigo-300" : isDone ? "text-green-400" : "text-gray-600"}`}>
                {agent.name.split(" ")[0]}
              </div>
              {isActive && (
                <div className="dot-pulse mt-1">
                  <span /><span /><span />
                </div>
              )}
            </div>
          );
        })}
      </div>
    </div>
  );
}
