use serde::Serialize;

#[derive(Clone, Debug, PartialEq, Eq, Serialize)]
pub enum RuntimeErrorCode {
    AdapterUnavailable,
    AdapterValidationFailed,
    PrivacyBlocked,
    SourceConfigInvalid,
    SourceDegraded,
    StorageUnavailable,
    ValidationFailed,
    CommandBlocked,
    CommandFailed,
    Unknown,
}

#[derive(Clone, Debug, PartialEq, Eq, Serialize)]
#[serde(rename_all = "camelCase")]
pub struct RuntimeError {
    pub code: RuntimeErrorCode,
    pub message: String,
    pub source: Option<String>,
    pub retryable: bool,
    pub evidence_event_ids: Option<Vec<String>>,
}

impl RuntimeError {
    pub fn new(code: RuntimeErrorCode, message: impl Into<String>, retryable: bool) -> Self {
        Self {
            code,
            message: sanitize_message(message.into()),
            source: None,
            retryable,
            evidence_event_ids: None,
        }
    }
}

#[derive(Clone, Debug, Serialize)]
#[serde(rename_all = "camelCase")]
pub struct CommandResponse<T>
where
    T: Serialize,
{
    pub ok: bool,
    pub data: Option<T>,
    pub error: Option<RuntimeError>,
    pub request_id: String,
    pub completed_at: String,
}

impl<T> CommandResponse<T>
where
    T: Serialize,
{
    pub fn ok(data: T, request_id: String, completed_at: String) -> Self {
        Self {
            ok: true,
            data: Some(data),
            error: None,
            request_id,
            completed_at,
        }
    }

    pub fn error(
        data: Option<T>,
        error: RuntimeError,
        request_id: String,
        completed_at: String,
    ) -> Self {
        Self {
            ok: false,
            data,
            error: Some(error),
            request_id,
            completed_at,
        }
    }
}

fn sanitize_message(message: String) -> String {
    let trimmed = message.trim();
    if trimmed.is_empty() {
        return "Runtime operation failed".to_string();
    }

    let lower = trimmed.to_ascii_lowercase();
    if lower.contains("secret")
        || lower.contains("token")
        || lower.contains("api_key")
        || lower.contains("password")
    {
        return "Runtime operation failed with sanitized details".to_string();
    }

    trimmed.to_string()
}
