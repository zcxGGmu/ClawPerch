import type { RuntimeSnapshot } from "@clawperch/runtime-contract";
import { copy, formatUsd } from "../copy";

interface GovernancePanelProps {
  snapshot: RuntimeSnapshot;
}

export function GovernancePanel({ snapshot }: GovernancePanelProps) {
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
