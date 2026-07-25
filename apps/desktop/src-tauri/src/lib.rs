pub mod command_broker;
pub mod adapter_runner;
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
            commands::settings::get_settings,
            commands::settings::save_settings,
            commands::runtime_snapshot::get_runtime_snapshot,
            commands::runtime_snapshot::refresh_runtime_snapshot,
        ])
}

pub fn run() {
    build_app()
        .run(tauri::generate_context!())
        .expect("failed to run ClawPerch desktop app");
}
