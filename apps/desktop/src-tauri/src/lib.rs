pub mod adapter_runner;
pub mod command_broker;
pub mod commands;
pub mod runtime_error;
pub mod storage;

use commands::runtime_snapshot::LocalRuntimeState;
use commands::settings::LocalStorageState;

pub fn build_app() -> tauri::Builder<tauri::Wry> {
    tauri::Builder::default()
        .manage(LocalRuntimeState::default())
        .manage(LocalStorageState::default())
        .invoke_handler(tauri::generate_handler![
            commands::app_info::get_app_info,
            commands::command_broker::execute_command,
            commands::command_broker::preview_command,
            commands::settings::clear_snapshot_cache,
            commands::settings::get_diagnostic_retention_status,
            commands::settings::get_settings,
            commands::settings::save_settings,
            commands::source_config::get_source_config,
            commands::source_config::preview_source_config_path,
            commands::source_config::save_source_config,
            commands::runtime_snapshot::get_source_health_history,
            commands::runtime_snapshot::get_runtime_snapshot,
            commands::runtime_snapshot::refresh_runtime_snapshot,
        ])
}

pub fn run() {
    build_app()
        .run(tauri::generate_context!())
        .expect("failed to run ClawPerch desktop app");
}
