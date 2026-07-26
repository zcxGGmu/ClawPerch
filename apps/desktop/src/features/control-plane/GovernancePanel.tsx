import { useEffect, useMemo, useState } from "react";
import type { RuntimeSnapshot } from "@clawperch/runtime-contract";
import {
  createSourceHealthHistoryService,
  sanitizeHistoryText,
  type SourceHealthHistoryEntry,
  type SourceHealthHistoryService,
} from "../../services/sourceHealthService";
import { copy, formatUsd } from "../copy";

interface GovernancePanelProps {
  snapshot: RuntimeSnapshot;
  sourceHealthHistoryService?: SourceHealthHistoryService;
}

export function GovernancePanel({
  snapshot,
  sourceHealthHistoryService,
}: GovernancePanelProps) {
  const historyService = useMemo(
    () => sourceHealthHistoryService ?? createSourceHealthHistoryService(),
    [sourceHealthHistoryService],
  );
  const [history, setHistory] = useState<SourceHealthHistoryEntry[]>([]);
  const [historyStatus, setHistoryStatus] = useState("来源健康历史正在加载");

  useEffect(() => {
    let mounted = true;

    async function loadHistory() {
      const result = await historyService.load({ limit: 12 });

      if (!mounted) {
        return;
      }

      if (result.ok) {
        setHistory(result.history);
        setHistoryStatus(result.history.length ? "来源健康历史已加载" : "暂无来源健康历史");
        return;
      }

      setHistory([]);
      setHistoryStatus(sanitizeHistoryText(result.error.message));
    }

    void loadHistory();

    return () => {
      mounted = false;
    };
  }, [historyService]);

  const counts = snapshot.governanceSignals.reduce<Record<string, number>>((accumulator, signal) => {
    accumulator[signal.state] = (accumulator[signal.state] ?? 0) + 1;
    return accumulator;
  }, {});

  return (
    <section className="control-panel governance-panel" aria-label={copy.controlPlane.governancePanel}>
      <div className="panel-heading">
        <h2>{copy.controlPlane.governancePanel}</h2>
        <p>{copy.controlPlane.governancePanelBody}</p>
      </div>
      <div className="governance-panel__counts" aria-label="治理信号计数">
        {Object.entries(counts).map(([state, count]) => (
          <span key={state}>{formatSignalState(state)} {count}</span>
        ))}
      </div>
      <ul className="governance-panel__signals">
        {snapshot.governanceSignals.map((signal) => (
          <li key={`${signal.state}-${signal.title}`}>
            <strong>{signal.title}</strong>
            <span>{signal.body}</span>
          </li>
        ))}
      </ul>
      <div className="governance-panel__source-health" data-testid="source-health-panel">
        <h3>来源健康</h3>
        <ul>
          {Object.entries(snapshot.sourceHealth).map(([provider, health]) => (
            <li key={provider}>
              <span>{health.label}</span>
              <strong>{health.state}</strong>
            </li>
          ))}
        </ul>
      </div>
      <section className="governance-panel__source-history" aria-label="来源健康历史">
        <h3>来源健康历史</h3>
        <p role="status" aria-label="来源健康历史状态">{historyStatus}</p>
        {history.length ? (
          <ol>
            {history.map((entry) => (
              <li key={`${entry.runId}-${entry.provider}-${entry.startedAt}`}>
                <div>
                  <strong>{sanitizeHistoryText(entry.label)}</strong>
                  <span>{entry.state}</span>
                </div>
                <p>
                  {sanitizeHistoryText(entry.provider)} · {sanitizeHistoryText(entry.status)} · {sanitizeHistoryText(entry.startedAt)}
                </p>
                {entry.reason ? <p>{sanitizeHistoryText(entry.reason)}</p> : null}
              </li>
            ))}
          </ol>
        ) : null}
      </section>
      <div className="governance-panel__cost">
        <h3>成本阈值</h3>
        <p>
          {formatUsd(snapshot.costSummary.costUsdToday)} / {formatUsd(snapshot.costSummary.thresholdUsd)}
        </p>
      </div>
    </section>
  );
}

function formatSignalState(state: string): string {
  return `${state.charAt(0).toUpperCase()}${state.slice(1)}`;
}
