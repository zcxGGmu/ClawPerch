import type {
  RuntimeAgent,
  RuntimeCommandTemplate,
  RuntimeEvent,
  RuntimeTask,
} from "@clawperch/runtime-contract";
import { formatTokens, formatUsd } from "../copy";

interface AgentRowExpandedContextProps {
  agent: RuntimeAgent;
  commands: RuntimeCommandTemplate[];
  currentTask?: RuntimeTask;
  lastEvent?: RuntimeEvent;
}

export function AgentRowExpandedContext({
  agent,
  commands,
  currentTask,
  lastEvent,
}: AgentRowExpandedContextProps) {
  const runtimeMinutes = readNumber(agent.runtime, "runtimeMinutes");
  const toolCalls = readNumber(agent.runtime, "toolCalls");
  const successCalls = readNumber(agent.runtime, "successCalls");
  const failureCalls = readNumber(agent.runtime, "failureCalls");
  const tokens = readNumber(agent.spend, "tokens");
  const costUsd = readNumber(agent.spend, "costUsd");

  return (
    <section className="agent-row-expanded" aria-label={`${agent.name} 运行上下文`}>
      <div>
        <p className="agent-row-expanded__label">最近事件</p>
        <p className="agent-row-expanded__value">
          {lastEvent?.summary ?? "暂无最近事件摘要。"}
        </p>
      </div>
      <div>
        <p className="agent-row-expanded__label">成本</p>
        <p className="agent-row-expanded__value">
          {formatTokens(tokens)} · {formatUsd(costUsd)}
        </p>
      </div>
      <div>
        <p className="agent-row-expanded__label">工具 / 运行</p>
        <p className="agent-row-expanded__value">
          {toolCalls} 次工具调用 · 成功 {successCalls} / 失败 {failureCalls} · 运行{" "}
          {runtimeMinutes} 分钟
        </p>
      </div>
      <div>
        <p className="agent-row-expanded__label">队列</p>
        <p className="agent-row-expanded__value">
          {currentTask?.queue ? `队列 ${currentTask.queue}` : "未进入队列"}
        </p>
      </div>
      <div className="agent-row-expanded__actions" aria-label={`${agent.name} 下一步动作`}>
        {commands.map((command) => (
          <span
            key={command.id}
            className={`command-preview-chip command-preview-chip--${command.riskLevel}`}
          >
            {command.label}
          </span>
        ))}
      </div>
    </section>
  );
}

function readNumber(source: Record<string, unknown> | undefined, key: string): number {
  const value = source?.[key];

  return typeof value === "number" ? value : 0;
}
