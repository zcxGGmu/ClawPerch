import { useEffect, useRef, useState } from "react";
import { AgentDetailDrawer } from "../agent-fleet/AgentDetailDrawer";
import { AgentFleetView } from "../agent-fleet/AgentFleetView";
import { CommandDock } from "../command-center/CommandDock";
import { copy } from "../copy";
import { SettingsPanel } from "../settings/SettingsPanel";
import {
  RuntimeSnapshotStore,
  type RuntimeSnapshotState,
} from "./runtimeSnapshotStore";
import {
  selectAgentDetail,
  selectGovernanceSummary,
  selectRuntimeHealth,
} from "./runtimeSnapshotSelectors";

export function RuntimeSnapshotPanel() {
  const storeRef = useRef<RuntimeSnapshotStore>();

  if (!storeRef.current) {
    storeRef.current = new RuntimeSnapshotStore();
  }

  const [state, setState] = useState<RuntimeSnapshotState>(storeRef.current.getState());

  useEffect(() => {
    let mounted = true;

    async function refreshFixtureSnapshot() {
      const refresh = storeRef.current!.refresh();

      if (mounted) {
        setState({ ...storeRef.current!.getState() });
      }

      const nextState = await refresh;

      if (mounted) {
        setState({ ...nextState });
      }
    }

    void refreshFixtureSnapshot();

    return () => {
      mounted = false;
    };
  }, []);

  const runtimeHealth = selectRuntimeHealth(state);
  const governanceSummary = selectGovernanceSummary(state);
  const selectedDetail = selectAgentDetail(state);

  function syncState(nextState: RuntimeSnapshotState) {
    setState({ ...nextState, filter: { ...nextState.filter } });
  }

  function handleSelectAgent(agentId: string) {
    syncState(storeRef.current!.selectAgent(agentId));
  }

  function handleToggleExpanded(agentId: string) {
    const store = storeRef.current!;

    store.selectAgent(agentId);
    syncState(store.toggleExpandedAgent(agentId));
  }

  function handleStatusFilterChange(statuses: string[]) {
    syncState(storeRef.current!.setFilter({ statuses }));
  }

  function handleSearchQueryChange(searchQuery: string) {
    syncState(storeRef.current!.setSearchQuery(searchQuery));
  }

  if (state.status === "idle") {
    return (
      <section className="runtime-empty" aria-label={copy.runtimeSnapshot.ariaLabel}>
        <h2>{copy.runtimeSnapshot.idleTitle}</h2>
        <p>{copy.runtimeSnapshot.idleBody}</p>
      </section>
    );
  }

  if (state.status === "loading" && !state.snapshot) {
    return (
      <section className="runtime-empty" aria-label={copy.runtimeSnapshot.ariaLabel}>
        <h2>{copy.runtimeSnapshot.loadingTitle}</h2>
        <p>{copy.runtimeSnapshot.idleBody}</p>
      </section>
    );
  }

  if (!state.snapshot) {
    return (
      <section className="runtime-empty runtime-empty--error" aria-label={copy.runtimeSnapshot.ariaLabel}>
        <h2>{copy.runtimeSnapshot.errorTitle}</h2>
        <p>{state.adapterError?.message ?? "未知错误"}</p>
      </section>
    );
  }

  return (
    <section className="runtime-snapshot" aria-label={copy.runtimeSnapshot.ariaLabel}>
      <dl className="runtime-snapshot__summary">
        <SummaryMetric label={copy.runtimeSnapshot.modeLabel} value={runtimeHealth.mode} />
        <SummaryMetric label={copy.runtimeSnapshot.privacyLabel} value={runtimeHealth.privacyEvidence} />
        <SummaryMetric
          label={copy.runtimeSnapshot.sourcesLabel}
          value={`${runtimeHealth.sourceCounts.healthy} healthy / ${runtimeHealth.sourceCounts.warn} warn / ${runtimeHealth.sourceCounts.degraded} degraded`}
        />
        <SummaryMetric
          label={copy.runtimeSnapshot.staleAgentsLabel}
          value={String(runtimeHealth.staleAgentCount)}
        />
        <SummaryMetric
          label={copy.runtimeSnapshot.offlineAgentsLabel}
          value={String(runtimeHealth.offlineAgentCount)}
        />
      </dl>

      <div className="runtime-snapshot__layout">
        <div className="runtime-snapshot__main">
          <AgentFleetView
            state={state}
            onSearchQueryChange={handleSearchQueryChange}
            onSelectAgent={handleSelectAgent}
            onStatusFilterChange={handleStatusFilterChange}
            onToggleExpanded={handleToggleExpanded}
          />
          <CommandDock detail={selectedDetail} />
        </div>
        <div className="runtime-snapshot__side">
          <AgentDetailDrawer
            detail={selectedDetail}
            governanceSummary={governanceSummary}
            runtimeHealth={runtimeHealth}
          />
          <SettingsPanel
            mode={runtimeHealth.mode}
            privacyEvidence={runtimeHealth.privacyEvidence}
          />
        </div>
      </div>
    </section>
  );
}

function SummaryMetric({ label, value }: { label: string; value: string }) {
  return (
    <div className="runtime-snapshot__metric">
      <dt>{label}</dt>
      <dd>{value}</dd>
    </div>
  );
}
