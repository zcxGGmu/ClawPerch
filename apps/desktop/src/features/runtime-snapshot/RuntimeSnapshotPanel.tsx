import { useEffect, useRef, useState } from "react";
import { AgentDetailDrawer } from "../agent-fleet/AgentDetailDrawer";
import { AgentFleetView } from "../agent-fleet/AgentFleetView";
import { CommandDock } from "../command-center/CommandDock";
import { ActivityStream } from "../control-plane/ActivityStream";
import { GovernancePanel } from "../control-plane/GovernancePanel";
import { TaskPipeline } from "../control-plane/TaskPipeline";
import { copy } from "../copy";
import { SettingsPanel } from "../settings/SettingsPanel";
import { FeatureErrorBoundary } from "./FeatureErrorBoundary";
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
      await refreshRuntimeSnapshot(mounted);
    }

    void refreshFixtureSnapshot();

    return () => {
      mounted = false;
    };
  }, []);

  async function refreshRuntimeSnapshot(mounted = true) {
    const refresh = storeRef.current!.refresh();

    if (mounted) {
      setState({ ...storeRef.current!.getState() });
    }

    const nextState = await refresh;

    if (mounted) {
      setState({ ...nextState });
    }
  }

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

  return (
    <RuntimeSnapshotSurface
      state={state}
      onCommandResult={() => {
        void refreshRuntimeSnapshot();
      }}
      onSearchQueryChange={handleSearchQueryChange}
      onSelectAgent={handleSelectAgent}
      onStatusFilterChange={handleStatusFilterChange}
      onToggleExpanded={handleToggleExpanded}
    />
  );
}

export interface RuntimeSnapshotSurfaceProps {
  state: RuntimeSnapshotState;
  onCommandResult(): void;
  onSearchQueryChange(searchQuery: string): void;
  onSelectAgent(agentId: string): void;
  onStatusFilterChange(statuses: string[]): void;
  onToggleExpanded(agentId: string): void;
}

export function RuntimeSnapshotSurface({
  state,
  onCommandResult,
  onSearchQueryChange,
  onSelectAgent,
  onStatusFilterChange,
  onToggleExpanded,
}: RuntimeSnapshotSurfaceProps) {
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
      <section
        className="runtime-empty runtime-empty--error"
        aria-label={copy.runtimeSnapshot.ariaLabel}
      >
        <h2>{copy.runtimeSnapshot.errorTitle}</h2>
        <p>{state.adapterError?.message ?? "未知错误"}</p>
      </section>
    );
  }

  const runtimeHealth = selectRuntimeHealth(state);
  const governanceSummary = selectGovernanceSummary(state);
  const selectedDetail = selectAgentDetail(state);

  return (
    <section className="runtime-snapshot" aria-label={copy.runtimeSnapshot.ariaLabel}>
      <SnapshotStatusBanner state={state} />
      <dl className="runtime-snapshot__summary">
        <SummaryMetric label={copy.runtimeSnapshot.modeLabel} value={runtimeHealth.mode} />
        <SummaryMetric
          label={copy.runtimeSnapshot.privacyLabel}
          value={runtimeHealth.privacyEvidence}
        />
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
          <FeatureErrorBoundary featureName="Agent Fleet">
            <AgentFleetView
              state={state}
              onSearchQueryChange={onSearchQueryChange}
              onSelectAgent={onSelectAgent}
              onStatusFilterChange={onStatusFilterChange}
              onToggleExpanded={onToggleExpanded}
            />
          </FeatureErrorBoundary>
          <div className="runtime-snapshot__control-plane">
            <FeatureErrorBoundary featureName={copy.controlPlane.taskPipeline}>
              <TaskPipeline snapshot={state.snapshot} />
            </FeatureErrorBoundary>
            <FeatureErrorBoundary featureName={copy.controlPlane.activityStream}>
              <ActivityStream snapshot={state.snapshot} />
            </FeatureErrorBoundary>
          </div>
          <CommandDock
            detail={selectedDetail}
            onCommandResult={onCommandResult}
            snapshotId={state.snapshot.snapshotId ?? state.snapshot.updatedAt}
          />
        </div>
        <div className="runtime-snapshot__side">
          <AgentDetailDrawer
            detail={selectedDetail}
            governanceSummary={governanceSummary}
            runtimeHealth={runtimeHealth}
          />
          <FeatureErrorBoundary featureName={copy.controlPlane.governancePanel}>
            <GovernancePanel snapshot={state.snapshot} />
          </FeatureErrorBoundary>
          <SettingsPanel />
        </div>
      </div>
    </section>
  );
}

function SnapshotStatusBanner({ state }: { state: RuntimeSnapshotState }) {
  if (state.status !== "stale") {
    return null;
  }

  return (
    <div className="runtime-snapshot__status-banner" role="status" aria-label="快照状态">
      <strong>{copy.snapshotStatus.staleTitle}</strong>
      <span>{state.adapterError?.message ?? "刷新暂不可用"}</span>
      {state.lastRefreshCompletedAt ? <time>{state.lastRefreshCompletedAt}</time> : null}
    </div>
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
