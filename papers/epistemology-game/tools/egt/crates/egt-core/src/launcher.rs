use std::path::Path;

/// The different CLI tools / modes that can run agents.
#[derive(Debug, Clone, PartialEq, Eq, Hash)]
pub enum LauncherKind {
    Claude,
    Codex,
    OpenCode,
    Kimi,
    /// Built-in harness using rig-core. The provider field maps to a
    /// harness provider preset (e.g., "zai-anthropic", "kimi-coding").
    Builtin { provider: String },
}

impl LauncherKind {
    /// Parse from string (case-insensitive).
    ///
    /// Accepts CLI launcher names (claude, codex, opencode, kimi) and
    /// "builtin" or "builtin:<provider>" for the built-in harness.
    pub fn from_str_loose(s: &str) -> Option<Self> {
        let lower = s.to_ascii_lowercase();
        match lower.as_str() {
            "claude" => Some(Self::Claude),
            "codex" => Some(Self::Codex),
            "opencode" => Some(Self::OpenCode),
            "kimi" => Some(Self::Kimi),
            "builtin" => Some(Self::Builtin {
                provider: "zai-anthropic".to_string(),
            }),
            _ if lower.starts_with("builtin:") => {
                let provider = lower.strip_prefix("builtin:").unwrap().to_string();
                Some(Self::Builtin { provider })
            }
            _ => None,
        }
    }

    /// Single-char tag used in shortcode signatures.
    ///
    /// Uppercase = harness mode, lowercase = CLI mode.
    /// Z=zai-anthropic, K=kimi-coding, M=moonshot, A=anthropic, G=groq, O=openai.
    pub fn tag(&self) -> char {
        match self {
            Self::Claude => 'c',
            Self::Codex => 'x',
            Self::OpenCode => 'z',
            Self::Kimi => 'k',
            Self::Builtin { provider } => match provider.as_str() {
                "zai-anthropic" | "zai" | "zai-coding" => 'Z',
                "kimi-coding" | "kimi" => 'K',
                "moonshot" => 'M',
                "anthropic" => 'A',
                "groq" => 'G',
                "openai" => 'O',
                _ => 'H', // fallback for unknown providers
            },
        }
    }

    /// Whether this launcher uses tmux sessions.
    pub fn uses_tmux(&self) -> bool {
        true
    }

    /// Whether this is the built-in harness.
    pub fn is_builtin(&self) -> bool {
        matches!(self, Self::Builtin { .. })
    }

    /// Build the shell command string to invoke this agent.
    ///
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
            Self::Builtin { provider } => {
                // Extract role from prompt_path parent dir name
                let role = prompt_path
                    .parent()
                    .and_then(|p| p.file_name())
                    .map(|n| n.to_string_lossy().to_string())
                    .unwrap_or_else(|| "defender".to_string());
                // Loop: wait for our turn, write one turn via harness, repeat.
                // Non-defender roles wait for the first turn before starting.
                // `egt wait-turn` blocks until a new transcript appears.
                // The harness writes exactly one turn per invocation.
                // Exit code 0 = turn written, nonzero = error/game over.
                let wait_before = if role == "defender" {
                    String::new()
                } else {
                    // Wait for at least one turn before starting
                    format!(
                        r#"echo "[harness:{role}] waiting for first turn..."; egt wait-turn "{rd}" --timeout 300 || true; "#
                    )
                };
                format!(
                    r#"cd "{rd}" && {wait_before}while true; do \
  echo "[harness:{role}] writing next turn..."; \
  if ! egt harness "{rd}" "{role}" -p "{provider}" -m "{model}"; then \
    echo "[harness:{role}] harness exited with error, retrying in 10s..."; sleep 10; \
  else \
    echo "[harness:{role}] turn written, waiting for next turn..."; \
    egt wait-turn "{rd}" --after "$(ls -1 ???-epistgame-*.md 2>/dev/null | tail -1 | cut -c1-3 | sed 's/^0*//' || echo 0)" --timeout 300 || true; \
  fi; \
done"#
                )
            }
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
        assert!(matches!(
            LauncherKind::from_str_loose("builtin"),
            Some(LauncherKind::Builtin { .. })
        ));
        assert!(matches!(
            LauncherKind::from_str_loose("builtin:groq"),
            Some(LauncherKind::Builtin { provider }) if provider == "groq"
        ));
    }

    #[test]
    fn test_tag() {
        assert_eq!(LauncherKind::Claude.tag(), 'c');
        assert_eq!(LauncherKind::Codex.tag(), 'x');
        assert_eq!(LauncherKind::OpenCode.tag(), 'z');
        assert_eq!(LauncherKind::Kimi.tag(), 'k');
        assert_eq!(
            LauncherKind::Builtin { provider: "zai-anthropic".into() }.tag(),
            'Z'
        );
        assert_eq!(
            LauncherKind::Builtin { provider: "kimi-coding".into() }.tag(),
            'K'
        );
        assert_eq!(
            LauncherKind::Builtin { provider: "anthropic".into() }.tag(),
            'A'
        );
        assert_eq!(
            LauncherKind::Builtin { provider: "moonshot".into() }.tag(),
            'M'
        );
        assert_eq!(
            LauncherKind::Builtin { provider: "groq".into() }.tag(),
            'G'
        );
    }

    #[test]
    fn test_uses_tmux() {
        assert!(LauncherKind::Claude.uses_tmux());
        assert!(LauncherKind::OpenCode.uses_tmux());
        assert!(LauncherKind::Kimi.uses_tmux());
        assert!(LauncherKind::Builtin { provider: "zai-anthropic".into() }.uses_tmux());
    }

    #[test]
    fn test_build_command_claude() {
        let cmd = LauncherKind::Claude.build_command(
            "opus-4", &PathBuf::from("/run"), &PathBuf::from("/prompt.md"),
        );
        assert!(cmd.contains("claude -p"));
        assert!(cmd.contains("--model \"opus-4\""));
    }

    #[test]
    fn test_build_command_opencode() {
        let cmd = LauncherKind::OpenCode.build_command(
            "glm-5-turbo", &PathBuf::from("/run"), &PathBuf::from("/prompt.md"),
        );
        assert!(cmd.contains("opencode run --thinking"));
        assert!(cmd.contains("--model \"glm-5-turbo\""));
    }

    #[test]
    fn test_build_command_kimi() {
        let cmd = LauncherKind::Kimi.build_command(
            "kimi", &PathBuf::from("/run"), &PathBuf::from("/prompt.md"),
        );
        assert!(cmd.contains("kimi --work-dir"));
    }

    #[test]
    fn test_build_command_codex() {
        let cmd = LauncherKind::Codex.build_command(
            "gpt-5.4", &PathBuf::from("/run"), &PathBuf::from("/prompt.md"),
        );
        assert!(cmd.contains("codex exec"));
    }

    #[test]
    fn test_build_command_builtin() {
        let launcher = LauncherKind::Builtin { provider: "zai-anthropic".into() };
        let cmd = launcher.build_command(
            "glm-4.7",
            &PathBuf::from("/run"),
            &PathBuf::from("/run/defender/LAUNCH-PROMPT.md"),
        );
        assert!(cmd.contains("egt harness"));
        assert!(cmd.contains("zai-anthropic"));
        assert!(cmd.contains("glm-4.7"));
        assert!(cmd.contains("defender"));
        assert!(cmd.contains("while"));
        assert!(cmd.contains("egt wait-turn"));
    }
}
