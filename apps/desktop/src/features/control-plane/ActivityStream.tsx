import type { RuntimeEvent, RuntimeSnapshot } from "@clawperch/runtime-contract";
import { copy } from "../copy";

interface ActivityStreamProps {
  snapshot: RuntimeSnapshot;
}

const SEVERITY_RANK: Record<string, number> = {
  error: 0,
  risk: 1,
  warn: 2,
  info: 3,
  success: 4,
};

const EVENT_TYPE_RANK: Record<string, number> = {
  command: 0,
  cost: 1,
  governance: 2,
  agent: 3,
  log: 4,
  task: 5,
};

export function ActivityStream({ snapshot }: ActivityStreamProps) {
  const events = [...snapshot.events].sort(compareEvents).slice(0, 8);

  return (
    <section className="control-panel activity-stream-panel" aria-label={copy.controlPlane.activityStream}>
      <div className="panel-heading">
        <h2>{copy.controlPlane.activityStream}</h2>
        <p>{copy.controlPlane.activityStreamBody}</p>
      </div>
      <div className="activity-stream" role="feed" aria-label={copy.controlPlane.activityStream}>
        {events.map((event) => (
          <article
            key={event.id}
            className={`activity-stream__event activity-stream__event--${event.severity}`}
            data-testid="activity-event"
            aria-label={event.summary}
          >
            <div className="activity-stream__event-header">
              <span>{event.severity}</span>
              <time dateTime={event.timestamp}>{event.timestamp}</time>
            </div>
            <p>{event.summary}</p>
            <small>{event.evidence || "暂无摘要化证据。"}</small>
          </article>
        ))}
      </div>
    </section>
  );
}

function compareEvents(left: RuntimeEvent, right: RuntimeEvent): number {
  const timeDiff = Date.parse(right.timestamp) - Date.parse(left.timestamp);

  if (timeDiff !== 0) {
    return timeDiff;
  }

  const severityDiff =
    (SEVERITY_RANK[left.severity] ?? 99) - (SEVERITY_RANK[right.severity] ?? 99);

  if (severityDiff !== 0) {
    return severityDiff;
  }

  const typeDiff = (EVENT_TYPE_RANK[left.type] ?? 99) - (EVENT_TYPE_RANK[right.type] ?? 99);

  if (typeDiff !== 0) {
    return typeDiff;
  }

  return left.id.localeCompare(right.id, "en");
}
