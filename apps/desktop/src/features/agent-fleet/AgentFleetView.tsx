import { copy } from "../copy";
import type { RuntimeSnapshotState } from "../runtime-snapshot/runtimeSnapshotStore";
import { selectVisibleAgentRows } from "../runtime-snapshot/runtimeSnapshotSelectors";
import { AgentRow } from "./AgentRow";

export interface AgentFleetViewProps {
  state: RuntimeSnapshotState;
  onSearchQueryChange(searchQuery: string): void;
  onSelectAgent(agentId: string): void;
  onStatusFilterChange(statuses: string[]): void;
  onToggleExpanded(agentId: string): void;
}

export function AgentFleetView({
  state,
  onSearchQueryChange,
  onSelectAgent,
  onStatusFilterChange,
  onToggleExpanded,
}: AgentFleetViewProps) {
  const visibleAgentRows = selectVisibleAgentRows(state);
  const statusDefinitions = state.snapshot?.statusDefinitions ?? [];

  return (
    <section className="agent-fleet" aria-label={copy.agentFleet.title}>
      <div className="agent-fleet__header">
        <div>
          <h2>{copy.agentFleet.title}</h2>
          <p>{copy.agentFleet.compactRule}</p>
        </div>
        <div className="agent-fleet__filters" aria-label="Agent 筛选">
          <label>
            {copy.agentFleet.searchLabel}
            <input
              type="search"
              value={state.searchQuery}
              placeholder={copy.agentFleet.searchPlaceholder}
              onChange={(event) => onSearchQueryChange(event.currentTarget.value)}
            />
          </label>
          <label>
            状态
            <select
              value={state.filter.statuses?.[0] ?? ""}
              onChange={(event) => {
                const value = event.currentTarget.value;
                onStatusFilterChange(value ? [value] : []);
              }}
            >
              <option value="">{copy.agentFleet.allStatuses}</option>
              {statusDefinitions.map((definition) => (
                <option key={definition.status} value={definition.status}>
                  {definition.label}
                </option>
              ))}
            </select>
          </label>
        </div>
      </div>

      <div className="agent-fleet__rows">
        {visibleAgentRows.length === 0 ? <p>{copy.agentFleet.empty}</p> : null}
        {visibleAgentRows.map((row) => (
          <AgentRow
            key={row.agent.id}
            {...row}
            isExpanded={state.expandedAgentId === row.agent.id}
            isSelected={state.selectedAgentId === row.agent.id}
            onSelect={onSelectAgent}
            onToggleExpanded={onToggleExpanded}
          />
        ))}
      </div>
    </section>
  );
}
