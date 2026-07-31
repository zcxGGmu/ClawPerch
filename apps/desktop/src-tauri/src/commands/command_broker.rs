use crate::command_broker::broker::{CommandBroker, CommandSnapshotContext};
use crate::command_broker::contracts::{CommandPreview, CommandRequest, CommandResult};
use crate::runtime_error::CommandResponse;
use crate::storage::RuntimeMode;

use super::settings::LocalStorageState;

#[tauri::command]
pub fn preview_command(
    state: tauri::State<'_, LocalStorageState>,
    request: CommandRequest,
) -> CommandResponse<CommandPreview> {
    preview_command_with_storage(state.storage(), request)
}

#[tauri::command]
pub fn execute_command(
    state: tauri::State<'_, LocalStorageState>,
    request: CommandRequest,
) -> CommandResponse<CommandResult> {
    execute_command_with_storage(state.storage(), request)
}

pub fn preview_command_with_storage(
    storage: &crate::storage::SqliteStorage,
    request: CommandRequest,
) -> CommandResponse<CommandPreview> {
    CommandBroker::new(storage).preview(request)
}

pub fn execute_command_with_storage(
    storage: &crate::storage::SqliteStorage,
    request: CommandRequest,
) -> CommandResponse<CommandResult> {
    let context = CommandSnapshotContext {
        snapshot_id: request.snapshot_id.clone(),
        mode: RuntimeMode::Fixture,
        stale: false,
    };

    CommandBroker::new(storage).execute(request, context)
}
