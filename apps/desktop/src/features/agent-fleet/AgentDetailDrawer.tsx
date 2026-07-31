import type {
  RuntimeCommandTemplate,
  RuntimeEvent,
  RuntimeTask,
} from "@clawperch/runtime-contract";
import { copy, formatHeartbeat, formatTokens, formatUsd } from "../copy";
import type {
  GovernanceSummary,
  RuntimeAgentDetail,
  RuntimeHealthSummary,
} from "../runtime-snapshot/runtimeSnapshotSelectors";

interface AgentDetailDrawerProps {
  detail?: RuntimeAgentDetail;
  governanceSummary: GovernanceSummary;
  runtimeHealth: RuntimeHealthSummary;
}

export function AgentDetailDrawer({
  detail,
  governanceSummary,
  runtimeHealth,
}: AgentDetailDrawerProps) {
  if (!detail) {
    return (
      <aside
        className="agent-detail-drawer"
        aria-label={copy.agentFleet.drawerAriaLabel}
        data-testid="agent-detail-drawer"
      >
        <h2>{copy.agentFleet.drawerEmptyTitle}</h2>
        <p>{copy.agentFleet.drawerEmptyBody}</p>
      </aside>
    );
  }

  const { agent, commands, currentTask, isHiddenByFilter, lastEvent, statusDefinition } = detail;

  return (
    <aside
      className="agent-detail-drawer"
      aria-label={copy.agentFleet.drawerAriaLabel}
      data-testid="agent-detail-drawer"
      role="complementary"
    >
      {isHiddenByFilter ? (
        <p className="agent-detail-drawer__warning">{copy.agentFleet.filteredDetailWarning}</p>
      ) : null}

      <div className="agent-detail-drawer__header">
        <div>
          <p className="agent-detail-drawer__eyebrow">{agent.provider}</p>
          <h2>{agent.name}</h2>
        </div>
        <span className={`agent-row__status agent-row__status--${agent.status}`}>
          {statusDefinition?.label ?? agent.status}
        </span>
      </div>

      <dl className="agent-detail-drawer__facts">
        <DetailFact label="状态原因" value={agent.statusReason ?? "无状态说明"} />
        <DetailFact label="心跳" value={formatHeartbeat(agent.heartbeat.secondsAgo)} />
        <DetailFact label="任务" value={currentTask?.title ?? "暂无任务"} />
        <DetailFact label="队列" value={currentTask?.queue ?? "未进入队列"} />
        <DetailFact label="证据" value={formatEvidence(lastEvent)} />
        <DetailFact label="成本" value={formatAgentSpend(agent.spend)} />
      </dl>

      <section className="agent-detail-drawer__section" aria-label="当前任务">
        <h3>当前任务</h3>
        <TaskSummary task={currentTask} />
      </section>

      <section className="agent-detail-drawer__section" aria-label="最近事件">
        <h3>最近事件</h3>
        <EventSummary event={lastEvent} />
      </section>

      <section className="agent-detail-drawer__section" aria-label="可用命令">
        <h3>可用命令</h3>
        <CommandList commands={commands} />
      </section>

      <section className="agent-detail-drawer__section" aria-label="治理信号">
        <h3>治理信号</h3>
        <ul className="agent-detail-drawer__list">
          {governanceSummary.titles.map((title) => (
            <li key={title}>{title}</li>
          ))}
        </ul>
      </section>

      <section className="agent-detail-drawer__section" aria-label="运行时健康">
        <h3>运行时健康</h3>
        <p>
          {copy.runtimeSnapshot.modeLabel}：{runtimeHealth.mode} ·{" "}
          {copy.runtimeSnapshot.privacyLabel}：{runtimeHealth.privacyEvidence}
        </p>
      </section>
    </aside>
  );
}

function DetailFact({ label, value }: { label: string; value: string }) {
  return (
    <div>
      <dt>{label}</dt>
      <dd>{value}</dd>
    </div>
  );
}

function TaskSummary({ task }: { task?: RuntimeTask }) {
  if (!task) {
    return <p>暂无任务上下文。</p>;
  }

  return (
    <p>
      {task.title} · {task.phase ?? "未知阶段"} · {task.requiresApproval ? "需要审批" : "无需审批"}
    </p>
  );
}

function EventSummary({ event }: { event?: RuntimeEvent }) {
  if (!event) {
    return <p>暂无最近事件。</p>;
  }

  return (
    <>
      <p>{event.summary}</p>
      <p className="agent-detail-drawer__evidence">{formatEvidence(event)}</p>
    </>
  );
}

function CommandList({ commands }: { commands: RuntimeCommandTemplate[] }) {
  if (commands.length === 0) {
    return <p>暂无可用命令。</p>;
  }

  return (
    <div className="agent-detail-drawer__commands">
      {commands.map((command) => (
        <span
          key={command.id}
          className={`command-preview-chip command-preview-chip--${command.riskLevel}`}
        >
          {command.label}
        </span>
      ))}
    </div>
  );
}

function formatEvidence(event: RuntimeEvent | undefined): string {
  return event?.evidence || "暂无摘要化证据。";
}

function formatAgentSpend(spend: Record<string, unknown> | undefined): string {
  const tokens = typeof spend?.tokens === "number" ? spend.tokens : 0;
  const costUsd = typeof spend?.costUsd === "number" ? spend.costUsd : 0;

  return `${formatTokens(tokens)} · ${formatUsd(costUsd)}`;
}
