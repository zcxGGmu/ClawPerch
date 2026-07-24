import { useState, type KeyboardEvent } from "react";
import { copy } from "../copy";
import type { RuntimeSnapshotState } from "../runtime-snapshot/runtimeSnapshotStore";
import {
  selectVisibleAgentRows,
  type RuntimeAgentRowDetail,
} from "../runtime-snapshot/runtimeSnapshotSelectors";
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
  const [densityAgentCount, setDensityAgentCount] = useState<number | undefined>();
  const visibleAgentRows = selectVisibleAgentRows(state);
  const displayAgentRows = expandRowsForDensity(visibleAgentRows, densityAgentCount);
  const statusDefinitions = state.snapshot?.statusDefinitions ?? [];
  const scenarioPresets = state.snapshot?.scenarioPresets ?? [];
  const selectedIndex = displayAgentRows.findIndex(
    ({ row }) => row.agent.id === state.selectedAgentId,
  );

  function handleRowListKeyDown(event: KeyboardEvent<HTMLDivElement>) {
    if (displayAgentRows.length === 0) {
      return;
    }

    if (event.key === "ArrowDown" || event.key === "ArrowUp") {
      event.preventDefault();
      const direction = event.key === "ArrowDown" ? 1 : -1;
      const currentIndex =
        selectedIndex === -1 ? (direction > 0 ? -1 : displayAgentRows.length) : selectedIndex;
      const nextIndex = Math.min(
        Math.max(currentIndex + direction, 0),
        displayAgentRows.length - 1,
      );

      onSelectAgent(displayAgentRows[nextIndex].row.agent.id);
      return;
    }

    if (event.key === "Enter" && state.selectedAgentId) {
      event.preventDefault();
      onToggleExpanded(state.selectedAgentId);
    }
  }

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
          <label>
            {copy.agentFleet.densityLabel}
            <select
              value={densityAgentCount ?? ""}
              onChange={(event) => {
                const value = event.currentTarget.value;
                setDensityAgentCount(value ? Number(value) : undefined);
              }}
            >
              <option value="">{copy.agentFleet.baseDensity}</option>
              {scenarioPresets.map((preset) => (
                <option key={preset.id} value={preset.agentCount}>
                  {preset.label}
                </option>
              ))}
            </select>
          </label>
        </div>
      </div>

      <div
        className="agent-fleet__rows"
        role="listbox"
        aria-label={copy.agentFleet.rowListAriaLabel}
        tabIndex={0}
        onKeyDown={handleRowListKeyDown}
      >
        {displayAgentRows.length === 0 ? <p>{copy.agentFleet.empty}</p> : null}
        {displayAgentRows.map(({ row, rowKey }) => (
          <AgentRow
            key={rowKey}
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

function expandRowsForDensity(
  rows: RuntimeAgentRowDetail[],
  requestedCount: number | undefined,
): { row: RuntimeAgentRowDetail; rowKey: string }[] {
  if (!requestedCount || requestedCount <= rows.length || rows.length === 0) {
    return rows.map((row) => ({ row, rowKey: row.agent.id }));
  }

  return Array.from({ length: requestedCount }, (_, index) => {
    const row = rows[index % rows.length];
    return {
      row,
      rowKey: `${row.agent.id}-${index + 1}`,
    };
  });
}
