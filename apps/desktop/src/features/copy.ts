export const copy = {
  runtimeSnapshot: {
    ariaLabel: "Runtime Snapshot",
    idleTitle: "Runtime Snapshot 尚未加载",
    idleBody: "桌面壳已启动，下一步将接入经过验证的运行时快照。",
    loadingTitle: "Runtime Snapshot 正在加载",
    readyTitle: "Runtime Snapshot",
    errorTitle: "Runtime Snapshot 刷新失败",
    modeLabel: "运行模式",
    privacyLabel: "隐私证据",
    sourcesLabel: "来源健康",
    staleAgentsLabel: "心跳过期",
    offlineAgentsLabel: "离线 Agent",
  },
  agentFleet: {
    title: "Agent Fleet",
    empty: "当前筛选没有匹配的 Agent。",
    rowListAriaLabel: "Agent 行列表",
    searchLabel: "搜索 Agent",
    searchPlaceholder: "搜索 Agent / 任务 / 来源",
    densityLabel: "密度场景",
    baseDensity: "当前快照",
    allStatuses: "全部状态",
    compactRule: "默认单行概览；队列、成本和事件只在展开状态或右侧详情中显示。",
    filteredDetailWarning: "当前筛选隐藏了此 Agent，详情仍保留。",
    drawerAriaLabel: "Agent 详情",
    drawerEmptyTitle: "选择一个 Agent",
    drawerEmptyBody: "选择左侧 Agent 后查看任务、事件、命令和治理上下文。",
  },
  commandDock: {
    title: "Command Dock",
    empty: "选择 Agent 后预览可用命令。",
    commandListAriaLabel: "可用命令预览",
    previewOnly: "当前为 fixture 模式，仅展示命令预览。",
  },
  controlPlane: {
    taskPipeline: "任务管线",
    taskPipelineBody: "按运行风险排序展示当前任务、队列和下一步动作。",
    activityStream: "活动流",
    activityStreamBody: "只展示摘要化事件和证据，不暴露原始日志或命令。",
    governancePanel: "治理面板",
    governancePanelBody: "汇总审批、离线、成本和来源健康风险。",
  },
  snapshotStatus: {
    staleTitle: "正在显示上次有效 Runtime Snapshot",
  },
  settings: {
    title: "设置",
    placeholder: "设置已接入本地持久化",
    body: "管理本地刷新、隐私边界、快照保留和缓存清理。",
    sourcesTitle: "来源配置",
    sourcesBody: "真实来源默认关闭；fixture 模式不读取本机 OpenClaw、Codex、文件或日志。",
  },
} as const;

export function formatHeartbeat(secondsAgo: number): string {
  return `${secondsAgo} 秒前`;
}

export function formatTokens(tokens: number): string {
  return `${new Intl.NumberFormat("en-US").format(tokens)} tokens`;
}

export function formatUsd(value: number): string {
  return `$${value.toFixed(2)}`;
}
