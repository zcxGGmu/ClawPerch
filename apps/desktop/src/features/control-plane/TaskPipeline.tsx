import type {
  RuntimeAgent,
  RuntimeCommandTemplate,
  RuntimeSnapshot,
  RuntimeTask,
} from "@clawperch/runtime-contract";
import { copy } from "../copy";

interface TaskPipelineProps {
  snapshot: RuntimeSnapshot;
}

export function TaskPipeline({ snapshot }: TaskPipelineProps) {
  const agentsById = new Map(snapshot.agents.map((agent) => [agent.id, agent]));
  const commandsById = new Map(snapshot.commandTemplates.map((command) => [command.id, command]));
  const tasks = [...snapshot.tasks].sort(compareTasks).slice(0, 6);

  return (
    <section className="control-panel task-pipeline" aria-label={copy.controlPlane.taskPipeline}>
      <div className="panel-heading">
        <h2>{copy.controlPlane.taskPipeline}</h2>
        <p>{copy.controlPlane.taskPipelineBody}</p>
      </div>
      <ol className="task-pipeline__list">
        {tasks.map((task) => (
          <TaskPipelineItem
            key={task.id}
            agent={task.ownerAgentId ? agentsById.get(task.ownerAgentId) : undefined}
            command={task.nextActionId ? commandsById.get(task.nextActionId) : undefined}
            task={task}
          />
        ))}
      </ol>
    </section>
  );
}

function TaskPipelineItem({
  agent,
  command,
  task,
}: {
  agent?: RuntimeAgent;
  command?: RuntimeCommandTemplate;
  task: RuntimeTask;
}) {
  return (
    <li className="task-pipeline__item" data-testid="task-pipeline-item">
      <div>
        <h3>{task.title}</h3>
        <p>
          {agent?.name ?? "未分配"} · {task.queue ?? "无队列"} · {task.phase ?? "未知阶段"}
        </p>
      </div>
      <div className="task-pipeline__meta">
        <span>{task.priority ?? "normal"}</span>
        <span>{task.state}</span>
      </div>
      <p className="task-pipeline__reason">
        {task.blockedReason ?? (task.requiresApproval ? "需要审批" : "未阻塞")}
      </p>
      <span className="task-pipeline__action">{command?.label ?? task.nextActionId ?? "无动作"}</span>
    </li>
  );
}

function compareTasks(left: RuntimeTask, right: RuntimeTask): number {
  const leftRank = getTaskRiskRank(left);
  const rightRank = getTaskRiskRank(right);

  if (leftRank !== rightRank) {
    return leftRank - rightRank;
  }

  return left.title.localeCompare(right.title, "zh-Hans-CN");
}

function getTaskRiskRank(task: RuntimeTask): number {
  if (task.state === "failed" || task.priority === "urgent") {
    return 0;
  }

  if (task.state === "blocked") {
    return 1;
  }

  if (task.requiresApproval) {
    return 2;
  }

  if (task.priority === "high") {
    return 3;
  }

  if (task.state === "review") {
    return 4;
  }

  return 5;
}
