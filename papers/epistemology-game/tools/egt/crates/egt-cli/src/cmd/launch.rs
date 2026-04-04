use anyhow::Result;
use clap::Args;

/// Launch a new epistemology game run.
#[derive(Debug, Args)]
pub struct LaunchArgs {}

pub fn run(_args: &LaunchArgs) -> Result<()> {
    eprintln!("egt launch: not yet implemented");
    std::process::exit(1);
}
