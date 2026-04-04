use anyhow::Result;
use clap::Args;

/// Show status of all active runs.
#[derive(Debug, Args)]
pub struct StatusArgs {}

pub fn run(_args: &StatusArgs) -> Result<()> {
    eprintln!("egt status: not yet implemented");
    std::process::exit(1);
}
