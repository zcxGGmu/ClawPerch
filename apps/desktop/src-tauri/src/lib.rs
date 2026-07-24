pub mod adapter_runner;
pub mod commands;
pub mod runtime_error;

use commands::runtime_snapshot::LocalRuntimeState;

pub fn build_app() -> tauri::Builder<tauri::Wry> {
    tauri::Builder::default()
        .manage(LocalRuntimeState::default())
        .invoke_handler(tauri::generate_handler![
            commands::app_info::get_app_info,
            commands::runtime_snapshot::get_runtime_snapshot,
            commands::runtime_snapshot::refresh_runtime_snapshot,
        ])
}

pub fn run() {
    build_app()
        .run(tauri::generate_context!())
        .expect("failed to run ClawPerch desktop app");
}
