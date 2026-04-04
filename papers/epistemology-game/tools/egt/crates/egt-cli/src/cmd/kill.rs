use anyhow::Result;
use clap::Args;

/// Kill a running agent process.
#[derive(Debug, Args)]
pub struct KillArgs {}

pub fn run(_args: &KillArgs) -> Result<()> {
    eprintln!("egt kill: not yet implemented");
    std::process::exit(1);
}
