import type {
  RuntimeAgent,
  RuntimeCommandTemplate,
  RuntimeEvent,
  RuntimeStatusDefinition,
  RuntimeTask,
} from "@clawperch/runtime-contract";
import { formatHeartbeat } from "../copy";
import { AgentRowExpandedContext } from "./AgentRowExpandedContext";

export interface AgentRowProps {
  agent: RuntimeAgent;
  commands: RuntimeCommandTemplate[];
  currentTask?: RuntimeTask;
  isExpanded: boolean;
  isSelected: boolean;
  lastEvent?: RuntimeEvent;
  onSelect(agentId: string): void;
  onToggleExpanded(agentId: string): void;
  statusDefinition?: RuntimeStatusDefinition;
}

export function AgentRow({
  agent,
  commands,
  currentTask,
  isExpanded,
  isSelected,
  lastEvent,
  onSelect,
  onToggleExpanded,
  statusDefinition,
}: AgentRowProps) {
  const statusLabel = statusDefinition?.label ?? String(agent.status);
  const heartbeatLabel = formatHeartbeat(agent.heartbeat.secondsAgo);
  const taskTitle = currentTask?.title ?? "暂无任务";
  const selectLabel = `选择 ${agent.name}，状态 ${statusLabel}，任务 ${taskTitle}，心跳 ${heartbeatLabel}`;
  const expandLabel = isExpanded
    ? `收起 ${agent.name} 运行上下文`
    : `展开 ${agent.name} 运行上下文`;

  return (
    <article
      className={`agent-row${isSelected ? " agent-row--selected" : ""}`}
      role="option"
      aria-selected={isSelected}
    >
      <div className="agent-row__compact" data-testid="agent-row">
        <button
          className="agent-row__select"
          type="button"
          aria-label={selectLabel}
          onClick={() => onSelect(agent.id)}
        >
          <span className="agent-row__name">{agent.name}</span>
          <span className={`agent-row__status agent-row__status--${agent.status}`}>
            {statusLabel}
          </span>
          <span className="agent-row__task">{taskTitle}</span>
          <span className="agent-row__heartbeat">{heartbeatLabel}</span>
        </button>
        <button
          className="agent-row__expand"
          type="button"
          aria-expanded={isExpanded}
          aria-label={expandLabel}
          onClick={() => onToggleExpanded(agent.id)}
        >
          {isExpanded ? "收起" : "展开"}
        </button>
      </div>
      {isExpanded ? (
        <AgentRowExpandedContext
          agent={agent}
          commands={commands}
          currentTask={currentTask}
          lastEvent={lastEvent}
        />
      ) : null}
    </article>
  );
}
