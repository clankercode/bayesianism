//! Tool implementations for the built-in LLM agent.
//!
//! Each tool implements rig's `Tool` trait, providing the agent with
//! capabilities to interact with the filesystem and execute commands.

use anyhow::Result;
use rig::completion::ToolDefinition;
use rig::tool::Tool;
use serde::{Deserialize, Serialize};
use serde_json::json;
use std::path::{Path, PathBuf};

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
    #[error("Command failed: {0}")]
    CommandFailed(String),
    #[error("Path not allowed: {0}")]
    PathNotAllowed(String),
}

/// Sandbox configuration that restricts file operations to allowed paths.
#[derive(Debug, Clone)]
pub struct Sandbox {
    /// Directories the agent is allowed to read from.
    pub read_paths: Vec<PathBuf>,
    /// Directories the agent is allowed to write to.
    pub write_paths: Vec<PathBuf>,
}

impl Sandbox {
    /// Create a sandbox for a specific run directory and role.
    pub fn for_run(run_dir: &Path, role: &str) -> Self {
        Self {
            read_paths: vec![
                run_dir.to_path_buf(),
            ],
            write_paths: vec![
                run_dir.to_path_buf(),                    // transcript files
                run_dir.join(role),                        // role-specific directory
                run_dir.join("tmp"),                       // atomic write temp dir
            ],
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
        eprintln!("  [tool] file_read: {} ({} bytes)", short_path(&path), content.len());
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

        // Create parent directories if needed
        if let Some(parent) = path.parent() {
            std::fs::create_dir_all(parent).map_err(ToolError::Io)?;
        }

        eprintln!("  [tool] file_write: {} ({} bytes)", short_path(&path), args.content.len());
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

        eprintln!("  [tool] file_append: {} ({} bytes)", short_path(&path), args.content.len());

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
        let cmd_preview = if args.command.len() > 80 {
            format!("{}...", &args.command[..77])
        } else {
            args.command.clone()
        };
        eprintln!("  [tool] bash: {}", cmd_preview);

        let cwd = args
            .cwd
            .as_deref()
            .map(PathBuf::from)
            .unwrap_or_else(|| self.default_cwd.clone());

        let timeout = std::time::Duration::from_secs(args.timeout_secs.unwrap_or(30));

        let child = std::process::Command::new("bash")
            .arg("-c")
            .arg(&args.command)
            .current_dir(&cwd)
            .stdout(std::process::Stdio::piped())
            .stderr(std::process::Stdio::piped())
            .spawn()
            .map_err(ToolError::Io)?;

        let output = child.wait_with_output().map_err(ToolError::Io)?;

        // Truncate very long outputs to avoid blowing up context
        let max_len = 8192;
        let stdout = String::from_utf8_lossy(&output.stdout);
        let stderr = String::from_utf8_lossy(&output.stderr);

        let stdout = if stdout.len() > max_len {
            format!("{}...\n[truncated, {} bytes total]", &stdout[..max_len], stdout.len())
        } else {
            stdout.into_owned()
        };

        let stderr = if stderr.len() > max_len {
            format!("{}...\n[truncated, {} bytes total]", &stderr[..max_len], stderr.len())
        } else {
            stderr.into_owned()
        };

        let _ = timeout; // TODO: implement actual timeout with tokio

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
        eprintln!("  [tool] list_files: {}", short_path(&path));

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
