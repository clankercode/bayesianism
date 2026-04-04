use anyhow::Result;
use clap::Args;

/// Advance a run by one step (write the next turn file).
#[derive(Debug, Args)]
pub struct StepArgs {}

pub fn run(_args: &StepArgs) -> Result<()> {
    eprintln!("egt step: not yet implemented");
    std::process::exit(1);
}
