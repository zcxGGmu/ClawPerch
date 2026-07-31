import { type RuntimeSnapshot } from "@clawperch/runtime-contract";
import {
  createRuntimeSnapshotService,
  type RuntimeSnapshotError,
  type RuntimeSnapshotService,
} from "../../services/runtimeSnapshotService";

export type RuntimeSnapshotLoadStatus = "idle" | "loading" | "ready" | "stale" | "error";

export interface RuntimeSnapshotFilter {
  statuses?: string[];
}

export interface RuntimeSnapshotState {
  snapshot?: RuntimeSnapshot;
  status: RuntimeSnapshotLoadStatus;
  selectedAgentId?: string;
  expandedAgentId?: string;
  filter: RuntimeSnapshotFilter;
  searchQuery: string;
  lastRefreshStartedAt?: string;
  lastRefreshCompletedAt?: string;
  adapterError?: RuntimeSnapshotError;
}

export interface RuntimeSnapshotStoreOptions {
  service?: RuntimeSnapshotService;
  now?: () => string;
  initialState?: Partial<RuntimeSnapshotState>;
}

export class RuntimeSnapshotStore {
  private readonly service: RuntimeSnapshotService;
  private readonly now: () => string;
  private state: RuntimeSnapshotState;

  constructor(options: RuntimeSnapshotStoreOptions = {}) {
    this.service = options.service ?? createRuntimeSnapshotService();
    this.now = options.now ?? (() => new Date().toISOString());
    this.state = {
      status: "idle",
      filter: {},
      searchQuery: "",
      ...options.initialState,
    };
  }

  getState(): RuntimeSnapshotState {
    return this.state;
  }

  async refresh(): Promise<RuntimeSnapshotState> {
    this.state = {
      ...this.state,
      status: "loading",
      adapterError: undefined,
      lastRefreshStartedAt: this.now(),
    };

    try {
      const result = await this.service.refresh();

      if (result.ok) {
        this.state = {
          ...this.state,
          status: "ready",
          snapshot: result.snapshot,
          adapterError: undefined,
          lastRefreshCompletedAt: result.completedAt,
        };
        return this.state;
      }

      if (result.snapshot && result.error.code === "SourceDegraded") {
        this.state = {
          ...this.state,
          status: "stale",
          snapshot: result.snapshot,
          adapterError: result.error,
          lastRefreshCompletedAt: result.completedAt,
        };
        return this.state;
      }

      this.state = {
        ...this.state,
        status: "error",
        snapshot: result.snapshot ?? this.state.snapshot,
        adapterError: result.error,
        lastRefreshCompletedAt: result.completedAt,
      };
      return this.state;
    } catch {
      this.state = {
        ...this.state,
        status: "error",
        adapterError: {
          code: "Unknown",
          message: "Runtime Snapshot refresh failed",
          retryable: true,
        },
        lastRefreshCompletedAt: this.now(),
      };
      return this.state;
    }
  }

  selectAgent(agentId: string | undefined): RuntimeSnapshotState {
    this.state = {
      ...this.state,
      selectedAgentId: agentId,
    };
    return this.state;
  }

  toggleExpandedAgent(agentId: string): RuntimeSnapshotState {
    this.state = {
      ...this.state,
      expandedAgentId: this.state.expandedAgentId === agentId ? undefined : agentId,
    };
    return this.state;
  }

  setFilter(filter: RuntimeSnapshotFilter): RuntimeSnapshotState {
    this.state = {
      ...this.state,
      filter,
    };
    return this.state;
  }

  setSearchQuery(searchQuery: string): RuntimeSnapshotState {
    this.state = {
      ...this.state,
      searchQuery,
    };
    return this.state;
  }
}
