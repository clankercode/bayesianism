//! Tool implementations for the built-in LLM agent.
//!
//! Each tool implements rig's `Tool` trait, providing the agent with
//! capabilities to interact with the filesystem and execute commands.

use rig::completion::ToolDefinition;
use rig::tool::Tool;
use serde::{Deserialize, Serialize};
use serde_json::json;
use std::path::{Path, PathBuf};
use std::sync::{Arc, Mutex};

/// Display a path relative to cwd if it's under cwd, otherwise absolute.
fn short_path(p: &Path) -> String {
    if let Ok(cwd) = std::env::current_dir() {
        if let Ok(rel) = p.strip_prefix(&cwd) {
            return rel.display().to_string();
        }
    }
    p.display().to_string()
}

/// Error type for tool execution.
#[derive(Debug, thiserror::Error)]
pub enum ToolError {
    #[error("I/O error: {0}")]
    Io(#[from] std::io::Error),
    #[error("Refusing to write empty file content to {path}")]
    EmptyWrite { path: String },
    #[error("Command failed: {0}")]
    CommandFailed(String),
    #[error("Command timed out after {timeout_secs}s: {command}")]
    CommandTimedOut { command: String, timeout_secs: u64 },
    #[error("Path not allowed: {0}")]
    PathNotAllowed(String),
}

/// Writes tool call events to a JSONL stream file.
#[derive(Debug, Clone)]
pub struct StreamWriter {
    path: Arc<Mutex<Option<PathBuf>>>,
}

impl StreamWriter {
    pub fn new(stream_path: Option<PathBuf>) -> Self {
        Self {
            path: Arc::new(Mutex::new(stream_path)),
        }
    }

    pub fn write_event(&self, event: &serde_json::Value) {
        if let Some(path) = self.path.lock().unwrap().as_ref() {
            use std::io::Write;
            if let Ok(mut f) = std::fs::OpenOptions::new()
                .create(true)
                .append(true)
                .open(path)
            {
                let _ = writeln!(f, "{}", event);
            }
        }
    }
}

/// Sandbox configuration that restricts file operations to allowed paths.
#[derive(Debug, Clone)]
pub struct Sandbox {
    /// Directories the agent is allowed to read from.
    pub read_paths: Vec<PathBuf>,
    /// Directories the agent is allowed to write to.
    pub write_paths: Vec<PathBuf>,
    /// Stream writer for tool call events.
    pub stream: StreamWriter,
}

impl Sandbox {
    /// Create a sandbox for a specific run directory and role.
    pub fn for_run(run_dir: &Path, role: &str) -> Self {
        let stream_path = run_dir.join("logs").join(format!("{}.stream", role));
        Self {
            read_paths: vec![
                run_dir.to_path_buf(),
            ],
            write_paths: vec![
                run_dir.to_path_buf(),
                run_dir.join(role),
                run_dir.join("tmp"),
            ],
            stream: StreamWriter::new(Some(stream_path)),
        }
    }

    fn check_read(&self, path: &Path) -> Result<(), ToolError> {
        let canonical = path.canonicalize().map_err(ToolError::Io)?;
        for allowed in &self.read_paths {
            if canonical.starts_with(allowed) {
                return Ok(());
            }
        }
        Err(ToolError::PathNotAllowed(format!(
            "Read not allowed: {}",
            path.display()
        )))
    }

    fn check_write(&self, path: &Path) -> Result<(), ToolError> {
        // For write checks, the file may not exist yet, so check parent
        let check_path = if path.exists() {
            path.canonicalize().map_err(ToolError::Io)?
        } else if let Some(parent) = path.parent() {
            if parent.exists() {
                parent.canonicalize().map_err(ToolError::Io)?.join(
                    path.file_name().unwrap_or_default(),
                )
            } else {
                return Err(ToolError::PathNotAllowed(format!(
                    "Parent directory does not exist: {}",
                    path.display()
                )));
            }
        } else {
            return Err(ToolError::PathNotAllowed(format!(
                "No parent directory: {}",
                path.display()
            )));
        };

        for allowed in &self.write_paths {
            if check_path.starts_with(allowed) {
                return Ok(());
            }
        }
        Err(ToolError::PathNotAllowed(format!(
            "Write not allowed: {}",
            path.display()
        )))
    }
}

// ── file_read ──────────────────────────────────────────────────────

#[derive(Debug, Deserialize)]
pub struct FileReadArgs {
    /// Absolute path to the file to read.
    pub path: String,
}

#[derive(Debug, Clone)]
pub struct FileRead {
    pub sandbox: Sandbox,
}

impl Tool for FileRead {
    const NAME: &'static str = "file_read";
    type Error = ToolError;
    type Args = FileReadArgs;
    type Output = String;

    async fn definition(&self, _prompt: String) -> ToolDefinition {
        ToolDefinition {
            name: "file_read".to_string(),
            description: "Read the contents of a file. Use absolute paths.".to_string(),
            parameters: json!({
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "Absolute path to the file to read"
                    }
                },
                "required": ["path"]
            }),
        }
    }

    async fn call(&self, args: Self::Args) -> Result<Self::Output, Self::Error> {
        let path = PathBuf::from(&args.path);
        self.sandbox.check_read(&path)?;
        let content = std::fs::read_to_string(&path).map_err(ToolError::Io)?;
        let sp = short_path(&path);
        eprintln!("  [tool] file_read: {} ({} bytes)", sp, content.len());
        self.sandbox.stream.write_event(&json!({
            "type": "tool.file_read", "path": sp, "bytes": content.len(),
            "ts": chrono::Local::now().to_rfc3339(),
        }));
        Ok(content)
    }
}

// ── file_write ─────────────────────────────────────────────────────

#[derive(Debug, Deserialize)]
pub struct FileWriteArgs {
    /// Absolute path to the file to write.
    pub path: String,
    /// Content to write to the file.
    pub content: String,
}

#[derive(Debug, Clone)]
pub struct FileWrite {
    pub sandbox: Sandbox,
}

impl Tool for FileWrite {
    const NAME: &'static str = "file_write";
    type Error = ToolError;
    type Args = FileWriteArgs;
    type Output = String;

    async fn definition(&self, _prompt: String) -> ToolDefinition {
        ToolDefinition {
            name: "file_write".to_string(),
            description: "Write content to a file, replacing its contents. Use absolute paths."
                .to_string(),
            parameters: json!({
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "Absolute path to the file to write"
                    },
                    "content": {
                        "type": "string",
                        "description": "Content to write to the file"
                    }
                },
                "required": ["path", "content"]
            }),
        }
    }

    async fn call(&self, args: Self::Args) -> Result<Self::Output, Self::Error> {
        let path = PathBuf::from(&args.path);
        self.sandbox.check_write(&path)?;

        if args.content.trim().is_empty() {
            let sp = short_path(&path);
            eprintln!("  [tool] file_write rejected empty content: {}", sp);
            self.sandbox.stream.write_event(&json!({
                "type": "tool.file_write_rejected",
                "path": sp,
                "reason": "empty_content",
                "ts": chrono::Local::now().to_rfc3339(),
            }));
            return Err(ToolError::EmptyWrite {
                path: path.display().to_string(),
            });
        }

        // Create parent directories if needed
        if let Some(parent) = path.parent() {
            std::fs::create_dir_all(parent).map_err(ToolError::Io)?;
        }

        let sp = short_path(&path);
        eprintln!("  [tool] file_write: {} ({} bytes)", sp, args.content.len());
        self.sandbox.stream.write_event(&json!({
            "type": "tool.file_write", "path": sp, "bytes": args.content.len(),
            "ts": chrono::Local::now().to_rfc3339(),
        }));
        std::fs::write(&path, &args.content).map_err(ToolError::Io)?;
        Ok(format!("Wrote {} bytes to {}", args.content.len(), path.display()))
    }
}

// ── file_append ────────────────────────────────────────────────────

#[derive(Debug, Deserialize)]
pub struct FileAppendArgs {
    /// Absolute path to the file to append to.
    pub path: String,
    /// Content to append.
    pub content: String,
}

#[derive(Debug, Clone)]
pub struct FileAppend {
    pub sandbox: Sandbox,
}

impl Tool for FileAppend {
    const NAME: &'static str = "file_append";
    type Error = ToolError;
    type Args = FileAppendArgs;
    type Output = String;

    async fn definition(&self, _prompt: String) -> ToolDefinition {
        ToolDefinition {
            name: "file_append".to_string(),
            description: "Append content to the end of a file. Creates the file if it doesn't exist."
                .to_string(),
            parameters: json!({
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "Absolute path to the file to append to"
                    },
                    "content": {
                        "type": "string",
                        "description": "Content to append to the file"
                    }
                },
                "required": ["path", "content"]
            }),
        }
    }

    async fn call(&self, args: Self::Args) -> Result<Self::Output, Self::Error> {
        use std::io::Write;
        let path = PathBuf::from(&args.path);
        self.sandbox.check_write(&path)?;

        let sp = short_path(&path);
        eprintln!("  [tool] file_append: {} ({} bytes)", sp, args.content.len());
        self.sandbox.stream.write_event(&json!({
            "type": "tool.file_append", "path": sp, "bytes": args.content.len(),
            "ts": chrono::Local::now().to_rfc3339(),
        }));

        let mut file = std::fs::OpenOptions::new()
            .create(true)
            .append(true)
            .open(&path)
            .map_err(ToolError::Io)?;

        file.write_all(args.content.as_bytes())
            .map_err(ToolError::Io)?;

        Ok(format!(
            "Appended {} bytes to {}",
            args.content.len(),
            path.display()
        ))
    }
}

// ── bash ───────────────────────────────────────────────────────────

#[derive(Debug, Deserialize)]
pub struct BashArgs {
    /// The shell command to execute.
    pub command: String,
    /// Optional working directory.
    pub cwd: Option<String>,
    /// Timeout in seconds (default 30).
    pub timeout_secs: Option<u64>,
}

#[derive(Debug, Serialize)]
pub struct BashOutput {
    pub exit_code: i32,
    pub stdout: String,
    pub stderr: String,
}

impl std::fmt::Display for BashOutput {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        if !self.stdout.is_empty() {
            write!(f, "{}", self.stdout)?;
        }
        if !self.stderr.is_empty() {
            if !self.stdout.is_empty() {
                writeln!(f)?;
            }
            write!(f, "STDERR: {}", self.stderr)?;
        }
        if self.exit_code != 0 {
            write!(f, "\n[exit code: {}]", self.exit_code)?;
        }
        Ok(())
    }
}

#[derive(Debug, Clone)]
pub struct Bash {
    /// Default working directory for commands.
    pub default_cwd: PathBuf,
    /// Stream writer for tool call events.
    pub stream: StreamWriter,
}

impl Tool for Bash {
    const NAME: &'static str = "bash";
    type Error = ToolError;
    type Args = BashArgs;
    type Output = BashOutput;

    async fn definition(&self, _prompt: String) -> ToolDefinition {
        ToolDefinition {
            name: "bash".to_string(),
            description: "Execute a bash command and return its output. Use for git, ls, grep, and other shell operations.".to_string(),
            parameters: json!({
                "type": "object",
                "properties": {
                    "command": {
                        "type": "string",
                        "description": "The bash command to execute"
                    },
                    "cwd": {
                        "type": "string",
                        "description": "Optional working directory (defaults to run directory)"
                    },
                    "timeout_secs": {
                        "type": "integer",
                        "description": "Timeout in seconds (default 30)"
                    }
                },
                "required": ["command"]
            }),
        }
    }

    async fn call(&self, args: Self::Args) -> Result<Self::Output, Self::Error> {
        let cmd_short = if args.command.len() > 120 {
            format!("{}...", &args.command[..117])
        } else {
            args.command.clone()
        };
        eprintln!("  [tool] bash: {}", cmd_short);
        self.stream.write_event(&json!({
            "type": "tool.bash", "command": cmd_short,
            "ts": chrono::Local::now().to_rfc3339(),
        }));

        let cwd = args
            .cwd
            .as_deref()
            .map(PathBuf::from)
            .unwrap_or_else(|| self.default_cwd.clone());

        let timeout = std::time::Duration::from_secs(args.timeout_secs.unwrap_or(30));

        let output = std::process::Command::new("timeout")
            .arg("--signal=TERM")
            .arg(format!("{}s", timeout.as_secs()))
            .arg("bash")
            .arg("-lc")
            .arg(&args.command)
            .current_dir(&cwd)
            .stdout(std::process::Stdio::piped())
            .stderr(std::process::Stdio::piped())
            .output()
            .map_err(ToolError::Io)?;

        let stdout = String::from_utf8_lossy(&output.stdout).into_owned();
        let stderr = String::from_utf8_lossy(&output.stderr).into_owned();

        if output.status.code() == Some(124) {
            return Err(ToolError::CommandTimedOut {
                command: cmd_short,
                timeout_secs: timeout.as_secs(),
            });
        }

        Ok(BashOutput {
            exit_code: output.status.code().unwrap_or(-1),
            stdout,
            stderr,
        })
    }
}

// ── list_files ─────────────────────────────────────────────────────

#[derive(Debug, Deserialize)]
pub struct ListFilesArgs {
    /// Directory to list.
    pub path: String,
}

#[derive(Debug, Clone)]
pub struct ListFiles {
    pub sandbox: Sandbox,
}

impl Tool for ListFiles {
    const NAME: &'static str = "list_files";
    type Error = ToolError;
    type Args = ListFilesArgs;
    type Output = String;

    async fn definition(&self, _prompt: String) -> ToolDefinition {
        ToolDefinition {
            name: "list_files".to_string(),
            description: "List files and directories at a given path.".to_string(),
            parameters: json!({
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "Directory path to list"
                    }
                },
                "required": ["path"]
            }),
        }
    }

    async fn call(&self, args: Self::Args) -> Result<Self::Output, Self::Error> {
        let path = PathBuf::from(&args.path);
        self.sandbox.check_read(&path)?;
        let sp = short_path(&path);
        eprintln!("  [tool] list_files: {}", sp);
        self.sandbox.stream.write_event(&json!({
            "type": "tool.list_files", "path": sp,
            "ts": chrono::Local::now().to_rfc3339(),
        }));

        let mut entries = Vec::new();
        for entry in std::fs::read_dir(&path).map_err(ToolError::Io)? {
            let entry = entry.map_err(ToolError::Io)?;
            let name = entry.file_name().to_string_lossy().to_string();
            let ft = entry.file_type().map_err(ToolError::Io)?;
            if ft.is_dir() {
                entries.push(format!("{}/", name));
            } else {
                entries.push(name);
            }
        }
        entries.sort();
        Ok(entries.join("\n"))
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::time::SystemTime;

    fn unique_temp_dir(prefix: &str) -> PathBuf {
        let nanos = SystemTime::now()
            .duration_since(SystemTime::UNIX_EPOCH)
            .unwrap()
            .as_nanos();
        let dir = std::env::temp_dir().join(format!("{}-{}", prefix, nanos));
        std::fs::create_dir_all(&dir).unwrap();
        dir
    }

    #[test]
    fn bash_output_is_not_truncated() {
        let bash = Bash {
            default_cwd: std::env::current_dir().unwrap(),
            stream: StreamWriter::new(None),
        };
        let rt = tokio::runtime::Runtime::new().unwrap();
        let output = rt
            .block_on(bash.call(BashArgs {
                command: r#"python - <<'PY'
print("x" * 9000)
import sys
sys.stderr.write("y" * 9000)
PY"#
                .to_string(),
                cwd: None,
                timeout_secs: Some(30),
            }))
            .unwrap();

        assert_eq!(output.exit_code, 0);
        assert_eq!(output.stdout.trim_end_matches('\n').len(), 9000);
        assert_eq!(output.stderr.len(), 9000);
        assert!(!output.stdout.contains("[truncated"));
        assert!(!output.stderr.contains("[truncated"));
    }

    #[test]
    fn bash_definition_exists() {
        let bash = Bash {
            default_cwd: std::env::current_dir().unwrap(),
            stream: StreamWriter::new(None),
        };
        let rt = tokio::runtime::Runtime::new().unwrap();
        let def = rt.block_on(bash.definition(String::new()));
        assert_eq!(def.name, "bash");
    }

    #[test]
    fn bash_timeout_is_enforced() {
        let bash = Bash {
            default_cwd: std::env::current_dir().unwrap(),
            stream: StreamWriter::new(None),
        };
        let rt = tokio::runtime::Runtime::new().unwrap();
        let err = rt
            .block_on(bash.call(BashArgs {
                command: "sleep 2".to_string(),
                cwd: None,
                timeout_secs: Some(1),
            }))
            .unwrap_err();

        assert!(matches!(
            err,
            ToolError::CommandTimedOut {
                timeout_secs: 1,
                ..
            }
        ));
    }

    #[test]
    fn file_write_rejects_empty_content() {
        let root = unique_temp_dir("egt-file-write-test");
        let file_write = FileWrite {
            sandbox: Sandbox {
                read_paths: vec![root.clone()],
                write_paths: vec![root.clone()],
                stream: StreamWriter::new(None),
            },
        };
        let rt = tokio::runtime::Runtime::new().unwrap();
        let path = root.join("tmp").join("next_turn.md");
        std::fs::create_dir_all(path.parent().unwrap()).unwrap();

        let err = rt
            .block_on(file_write.call(FileWriteArgs {
                path: path.display().to_string(),
                content: "   \n".to_string(),
            }))
            .unwrap_err();

        assert!(matches!(err, ToolError::EmptyWrite { .. }));
        assert!(!path.exists() || std::fs::read_to_string(&path).unwrap_or_default().is_empty());
        std::fs::remove_dir_all(root).ok();
    }
}
