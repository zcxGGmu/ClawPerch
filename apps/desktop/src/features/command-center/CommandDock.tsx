import type { RuntimeCommandTemplate } from "@clawperch/runtime-contract";
import { copy } from "../copy";
import type { RuntimeAgentDetail } from "../runtime-snapshot/runtimeSnapshotSelectors";

interface CommandDockProps {
  detail?: RuntimeAgentDetail;
}

export function CommandDock({ detail }: CommandDockProps) {
  const commands = detail?.commands ?? [];

  return (
    <section className="command-dock" aria-label={copy.commandDock.title}>
      <div className="panel-heading">
        <h2>{copy.commandDock.title}</h2>
        <p>{copy.commandDock.previewOnly}</p>
      </div>
      {commands.length === 0 ? <p>{copy.commandDock.empty}</p> : <CommandButtons commands={commands} />}
    </section>
  );
}

function CommandButtons({ commands }: { commands: RuntimeCommandTemplate[] }) {
  return (
    <div className="command-dock__buttons">
      {commands.map((command) => (
        <span
          key={command.id}
          className={`command-preview-chip command-preview-chip--${command.riskLevel}`}
        >
          <span>{command.label}</span>
          <small>{command.riskLevel === "safe" ? "Safe" : "Guarded"}</small>
        </span>
      ))}
    </div>
  );
}
