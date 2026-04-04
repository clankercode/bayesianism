use std::path::Path;

/// The different CLI tools that can run agents.
#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash)]
pub enum LauncherKind {
    Claude,
    Codex,
    OpenCode,
    Kimi,
}

impl LauncherKind {
    /// Parse from string (case-insensitive).
    pub fn from_str_loose(s: &str) -> Option<Self> {
        match s.to_ascii_lowercase().as_str() {
            "claude" => Some(Self::Claude),
            "codex" => Some(Self::Codex),
            "opencode" => Some(Self::OpenCode),
            "kimi" => Some(Self::Kimi),
            _ => None,
        }
    }

    /// Single-char tag used in shortcode signatures.
    pub fn tag(&self) -> char {
        match self {
            Self::Claude => 'c',
            Self::Codex => 'x',
            Self::OpenCode => 'z',
            Self::Kimi => 'k',
        }
    }

    /// Whether this launcher uses tmux sessions (vs nohup+PID).
    pub fn uses_tmux(&self) -> bool {
        matches!(self, Self::OpenCode | Self::Kimi)
    }

    /// Build the shell command string to invoke this agent.
    pub fn build_command(&self, model: &str, run_dir: &Path, prompt_path: &Path) -> String {
        let rd = run_dir.display();
        let pp = prompt_path.display();
        match self {
            Self::Claude => format!(
                r#"cd "{rd}" && claude -p --model "{model}" --dangerously-skip-permissions < "{pp}""#
            ),
            Self::Codex => format!(
                r#"codex exec --model "{model}" --dangerously-bypass-approvals-and-sandbox -C "{rd}" - < "{pp}""#
            ),
            Self::OpenCode => format!(
                r#"opencode run --thinking --model "{model}" --dir "{rd}" < "{pp}""#
            ),
            Self::Kimi => format!(
                r#"kimi --work-dir "{rd}" --yolo --thinking --prompt "$(cat "{pp}")""#
            ),
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::path::PathBuf;

    #[test]
    fn test_from_str_loose() {
        assert_eq!(LauncherKind::from_str_loose("claude"), Some(LauncherKind::Claude));
        assert_eq!(LauncherKind::from_str_loose("Claude"), Some(LauncherKind::Claude));
        assert_eq!(LauncherKind::from_str_loose("OPENCODE"), Some(LauncherKind::OpenCode));
        assert_eq!(LauncherKind::from_str_loose("kimi"), Some(LauncherKind::Kimi));
        assert_eq!(LauncherKind::from_str_loose("codex"), Some(LauncherKind::Codex));
        assert_eq!(LauncherKind::from_str_loose("unknown"), None);
    }

    #[test]
    fn test_tag() {
        assert_eq!(LauncherKind::Claude.tag(), 'c');
        assert_eq!(LauncherKind::Codex.tag(), 'x');
        assert_eq!(LauncherKind::OpenCode.tag(), 'z');
        assert_eq!(LauncherKind::Kimi.tag(), 'k');
    }

    #[test]
    fn test_uses_tmux() {
        assert!(!LauncherKind::Claude.uses_tmux());
        assert!(!LauncherKind::Codex.uses_tmux());
        assert!(LauncherKind::OpenCode.uses_tmux());
        assert!(LauncherKind::Kimi.uses_tmux());
    }

    #[test]
    fn test_build_command_claude() {
        let cmd = LauncherKind::Claude.build_command(
            "opus-4", &PathBuf::from("/run"), &PathBuf::from("/prompt.md"),
        );
        assert!(cmd.contains("claude -p"));
        assert!(cmd.contains("--model \"opus-4\""));
        assert!(cmd.contains("--dangerously-skip-permissions"));
        assert!(cmd.contains("< \"/prompt.md\""));
    }

    #[test]
    fn test_build_command_opencode() {
        let cmd = LauncherKind::OpenCode.build_command(
            "glm-5-turbo", &PathBuf::from("/run"), &PathBuf::from("/prompt.md"),
        );
        assert!(cmd.contains("opencode run --thinking"));
        assert!(cmd.contains("--model \"glm-5-turbo\""));
        assert!(cmd.contains("--dir \"/run\""));
    }

    #[test]
    fn test_build_command_kimi() {
        let cmd = LauncherKind::Kimi.build_command(
            "kimi", &PathBuf::from("/run"), &PathBuf::from("/prompt.md"),
        );
        assert!(cmd.contains("kimi --work-dir"));
        assert!(cmd.contains("--yolo --thinking"));
        assert!(cmd.contains("$(cat \"/prompt.md\")"));
    }

    #[test]
    fn test_build_command_codex() {
        let cmd = LauncherKind::Codex.build_command(
            "gpt-5.4", &PathBuf::from("/run"), &PathBuf::from("/prompt.md"),
        );
        assert!(cmd.contains("codex exec"));
        assert!(cmd.contains("--dangerously-bypass-approvals-and-sandbox"));
        assert!(cmd.contains("-C \"/run\""));
    }
}
