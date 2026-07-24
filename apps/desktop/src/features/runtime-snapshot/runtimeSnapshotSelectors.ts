import type {
  RuntimeAgent,
  RuntimeCommandTemplate,
  RuntimeEvent,
  RuntimeGovernanceSignal,
  RuntimeSnapshot,
  RuntimeStatusDefinition,
  RuntimeTask,
  SourceHealthState,
} from "@clawperch/runtime-contract";
import type { RuntimeSnapshotState } from "./runtimeSnapshotStore";

const SOURCE_HEALTH_STATES: SourceHealthState[] = [
  "healthy",
  "warn",
  "degraded",
  "offline",
  "unknown",
];

export interface RuntimeAgentDetail {
  agent: RuntimeAgent;
  currentTask?: RuntimeTask;
  lastEvent?: RuntimeEvent;
  statusDefinition?: RuntimeStatusDefinition;
  commands: RuntimeCommandTemplate[];
  isHiddenByFilter: boolean;
}

export interface FilteredDetailState {
  selectedAgentId?: string;
  isHiddenByFilter: boolean;
  selectedAgent?: RuntimeAgent;
}

export interface RuntimeHealthSummary {
  mode: string;
  privacyEvidence: string;
  sourceCounts: Record<SourceHealthState, number>;
  staleAgentCount: number;
  offlineAgentCount: number;
}

export interface GovernanceSummary {
  countsByState: Record<string, number>;
  titles: string[];
}

export function selectVisibleAgents(state: RuntimeSnapshotState): RuntimeAgent[] {
  const snapshot = state.snapshot;

  if (!snapshot) {
    return [];
  }

  return snapshot.agents
    .filter((agent) => matchesFilter(agent, state, snapshot))
    .sort((left, right) => compareAgents(left, right, snapshot));
}

export function selectAgentDetail(state: RuntimeSnapshotState): RuntimeAgentDetail | undefined {
  const snapshot = state.snapshot;
  const selectedAgentId = state.selectedAgentId;

  if (!snapshot || !selectedAgentId) {
    return undefined;
  }

  const agent = snapshot.agents.find((candidate) => candidate.id === selectedAgentId);

  if (!agent) {
    return undefined;
  }

  return {
    agent,
    currentTask: findCurrentTask(agent, snapshot),
    lastEvent: findLastEvent(agent, snapshot),
    statusDefinition: findStatusDefinition(agent, snapshot),
    commands: selectAvailableCommands(state, agent.id),
    isHiddenByFilter: selectFilteredDetailState(state).isHiddenByFilter,
  };
}

export function selectFilteredDetailState(state: RuntimeSnapshotState): FilteredDetailState {
  const snapshot = state.snapshot;
  const selectedAgentId = state.selectedAgentId;

  if (!snapshot || !selectedAgentId) {
    return {
      selectedAgentId,
      isHiddenByFilter: false,
    };
  }

  const selectedAgent = snapshot.agents.find((agent) => agent.id === selectedAgentId);

  if (!selectedAgent) {
    return {
      selectedAgentId,
      isHiddenByFilter: false,
    };
  }

  return {
    selectedAgentId,
    selectedAgent,
    isHiddenByFilter: !matchesFilter(selectedAgent, state, snapshot),
  };
}

export function selectAvailableCommands(
  state: RuntimeSnapshotState,
  agentId = state.selectedAgentId,
): RuntimeCommandTemplate[] {
  const snapshot = state.snapshot;

  if (!snapshot || !agentId) {
    return [];
  }

  const agent = snapshot.agents.find((candidate) => candidate.id === agentId);

  if (!agent?.allowedActionIds?.length) {
    return [];
  }

  const commandById = new Map(snapshot.commandTemplates.map((command) => [command.id, command]));

  return agent.allowedActionIds
    .map((commandId) => commandById.get(commandId))
    .filter((command): command is RuntimeCommandTemplate => Boolean(command));
}

export function selectRuntimeHealth(state: RuntimeSnapshotState): RuntimeHealthSummary {
  const snapshot = state.snapshot;
  const sourceCounts = Object.fromEntries(
    SOURCE_HEALTH_STATES.map((sourceState) => [sourceState, 0]),
  ) as Record<SourceHealthState, number>;

  if (!snapshot) {
    return {
      mode: "fixture",
      privacyEvidence: "unknown",
      sourceCounts,
      staleAgentCount: 0,
      offlineAgentCount: 0,
    };
  }

  Object.values(snapshot.sourceHealth).forEach((sourceHealth) => {
    if (sourceHealth.state in sourceCounts) {
      sourceCounts[sourceHealth.state] += 1;
    }
  });

  return {
    mode: snapshot.mode ?? "fixture",
    privacyEvidence: snapshot.privacyMode.visibleEvidence,
    sourceCounts,
    staleAgentCount: snapshot.agents.filter((agent) => agent.heartbeat.stale).length,
    offlineAgentCount: snapshot.agents.filter(
      (agent) => agent.heartbeat.offline || agent.status === "offline",
    ).length,
  };
}

export function selectGovernanceSummary(state: RuntimeSnapshotState): GovernanceSummary {
  const signals = state.snapshot?.governanceSignals ?? [];

  return {
    countsByState: signals.reduce<Record<string, number>>((counts, signal) => {
      counts[signal.state] = (counts[signal.state] ?? 0) + 1;
      return counts;
    }, {}),
    titles: signals.map((signal: RuntimeGovernanceSignal) => signal.title),
  };
}

function matchesFilter(
  agent: RuntimeAgent,
  state: RuntimeSnapshotState,
  snapshot: RuntimeSnapshot,
): boolean {
  if (state.filter.statuses?.length && !state.filter.statuses.includes(String(agent.status))) {
    return false;
  }

  const query = state.searchQuery.trim().toLowerCase();

  if (!query) {
    return true;
  }

  const currentTask = findCurrentTask(agent, snapshot);
  const searchable = [agent.id, agent.name, agent.provider, currentTask?.title]
    .filter(Boolean)
    .join(" ")
    .toLowerCase();

  return searchable.includes(query);
}

function compareAgents(left: RuntimeAgent, right: RuntimeAgent, snapshot: RuntimeSnapshot): number {
  const leftTask = findCurrentTask(left, snapshot);
  const rightTask = findCurrentTask(right, snapshot);
  const leftBucket = getOperationalSortBucket(left, leftTask);
  const rightBucket = getOperationalSortBucket(right, rightTask);

  if (leftBucket !== rightBucket) {
    return leftBucket - rightBucket;
  }

  const leftStatusRank = findStatusDefinition(left, snapshot)?.sortRank ?? Number.MAX_SAFE_INTEGER;
  const rightStatusRank = findStatusDefinition(right, snapshot)?.sortRank ?? Number.MAX_SAFE_INTEGER;

  if (leftStatusRank !== rightStatusRank) {
    return leftStatusRank - rightStatusRank;
  }

  return left.name.localeCompare(right.name, "en", { sensitivity: "base" });
}

function getOperationalSortBucket(agent: RuntimeAgent, task: RuntimeTask | undefined): number {
  if (agent.status === "blocked") {
    return 0;
  }

  if (agent.status === "failed") {
    return 1;
  }

  if (agent.status === "offline" || agent.heartbeat.offline) {
    return 2;
  }

  if (agent.heartbeat.stale) {
    return 3;
  }

  if (task?.priority === "urgent" || task?.priority === "high" || task?.requiresApproval) {
    return 4;
  }

  return 5;
}

function findCurrentTask(agent: RuntimeAgent, snapshot: RuntimeSnapshot): RuntimeTask | undefined {
  if (agent.currentTaskId) {
    const task = snapshot.tasks.find((candidate) => candidate.id === agent.currentTaskId);

    if (task) {
      return task;
    }
  }

  return snapshot.tasks.find((task) => task.ownerAgentId === agent.id);
}

function findLastEvent(agent: RuntimeAgent, snapshot: RuntimeSnapshot): RuntimeEvent | undefined {
  if (agent.lastEventId) {
    const event = snapshot.events.find((candidate) => candidate.id === agent.lastEventId);

    if (event) {
      return event;
    }
  }

  return snapshot.events.find((event) => event.actorId === agent.id);
}

function findStatusDefinition(
  agent: RuntimeAgent,
  snapshot: RuntimeSnapshot,
): RuntimeStatusDefinition | undefined {
  return snapshot.statusDefinitions.find((definition) => definition.status === agent.status);
}
