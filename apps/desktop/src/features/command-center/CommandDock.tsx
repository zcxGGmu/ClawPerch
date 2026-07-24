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
    <ul className="command-dock__buttons" aria-label={copy.commandDock.commandListAriaLabel}>
      {commands.map((command) => (
        <li
          key={command.id}
          className={`command-preview-chip command-preview-chip--${command.riskLevel}`}
        >
          <span>{command.label}</span>
          <small>
            {formatRiskLabel(command.riskLevel)} · {command.requiresApproval ? "需要审批" : "无需审批"}
          </small>
        </li>
      ))}
    </ul>
  );
}

function formatRiskLabel(riskLevel: RuntimeCommandTemplate["riskLevel"]): string {
  return riskLevel === "safe" ? "Safe" : "Guarded";
}
