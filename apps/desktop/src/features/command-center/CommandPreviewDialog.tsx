import type { CommandPreview, CommandResult } from "../../services/commandService";

interface CommandPreviewDialogProps {
  preview?: CommandPreview;
  result?: CommandResult;
  onCancel(): void;
  onConfirm(): void;
}

export function CommandPreviewDialog({
  preview,
  result,
  onCancel,
  onConfirm,
}: CommandPreviewDialogProps) {
  if (result) {
    return (
      <section
        className="command-preview-dialog"
        data-testid="command-preview-dialog"
        role="dialog"
        aria-label="命令结果"
      >
        <div className="panel-heading">
          <h2>命令结果</h2>
          <p>{formatStatus(result.status)}</p>
        </div>
        <dl>
          <div>
            <dt>状态</dt>
            <dd>{formatStatus(result.status)}</dd>
          </div>
          <div>
            <dt>摘要</dt>
            <dd>{result.summary}</dd>
          </div>
          <div>
            <dt>预期变化</dt>
            <dd>{result.expectedTransition}</dd>
          </div>
          <div>
            <dt>审计</dt>
            <dd>{result.auditId}</dd>
          </div>
          {result.error ? (
            <div>
              <dt>错误</dt>
              <dd>{result.error.code}</dd>
            </div>
          ) : null}
        </dl>
        <div className="command-preview-dialog__actions">
          <button type="button" onClick={onCancel}>关闭</button>
        </div>
      </section>
    );
  }

  if (!preview) {
    return null;
  }

  const confirmLabel = preview.riskLevel === "guarded" ? "记录审批并继续" : "执行安全命令";

  return (
    <section
      className="command-preview-dialog"
      data-testid="command-preview-dialog"
      role="dialog"
      aria-label="命令预览"
    >
      <div className="panel-heading">
        <h2>命令预览</h2>
        <p>通过 Command Broker 预览，不构造本地 shell 字符串。</p>
      </div>
      <dl>
        <div>
          <dt>风险</dt>
          <dd>{formatRisk(preview)}</dd>
        </div>
        <div>
          <dt>摘要</dt>
          <dd>{preview.summary}</dd>
        </div>
        <div>
          <dt>预期变化</dt>
          <dd>{preview.expectedTransition}</dd>
        </div>
        {preview.rollbackActionId ? (
          <div>
            <dt>回滚</dt>
            <dd>回滚动作：{preview.rollbackActionId}</dd>
          </div>
        ) : null}
      </dl>
      <div className="command-preview-dialog__actions">
        <button type="button" onClick={onCancel}>取消</button>
        <button type="button" onClick={onConfirm}>{confirmLabel}</button>
      </div>
    </section>
  );
}

function formatRisk(preview: CommandPreview): string {
  const risk = preview.riskLevel === "safe" ? "Safe" : preview.riskLevel === "guarded" ? "Guarded" : "Dangerous";
  return `${risk} · ${preview.approvalRequired ? "需要审批" : "无需审批"}`;
}

function formatStatus(status: CommandResult["status"]): string {
  switch (status) {
    case "approved":
      return "已审批";
    case "blocked":
      return "已阻止";
    case "failed":
      return "失败";
    case "previewed":
      return "已预览";
    case "rolled_back":
      return "已回滚";
    case "sent":
      return "已发送";
  }
}
