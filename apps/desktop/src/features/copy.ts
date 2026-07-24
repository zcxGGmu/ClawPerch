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
    searchLabel: "搜索 Agent",
    searchPlaceholder: "搜索 Agent / 任务 / 来源",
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
    previewOnly: "当前为 fixture 模式，仅展示命令预览。",
  },
  settings: {
    title: "设置",
    placeholder: "设置面板占位",
    body: "后续阶段将接入刷新间隔、来源配置和本地持久化。",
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
