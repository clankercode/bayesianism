use std::io;

use anyhow::Result;
use clap::{Command, Args};
use clap_complete::{generate, Shell};

/// Generate shell completions for egt.
#[derive(Debug, Args)]
pub struct CompletionsArgs {
    /// Shell to generate completions for (bash, zsh, fish, elvish, powershell).
    pub shell: Shell,
}

/// Generate completions and write them to stdout.
pub fn run(args: &CompletionsArgs, cmd: &mut Command) -> Result<()> {
    generate(args.shell, cmd, "egt", &mut io::stdout());
    Ok(())
}
