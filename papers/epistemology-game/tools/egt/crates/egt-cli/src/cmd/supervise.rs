use anyhow::Result;
use clap::Args;

/// Supervise a running epistemology game dialogue.
#[derive(Debug, Args)]
pub struct SuperviseArgs {}

pub fn run(_args: &SuperviseArgs) -> Result<()> {
    eprintln!("egt supervise: not yet implemented");
    std::process::exit(1);
}
