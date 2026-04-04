use anyhow::Result;
use clap::Args;

/// Create a new run directory with initial configuration.
#[derive(Debug, Args)]
pub struct CreateArgs {}

pub fn run(_args: &CreateArgs) -> Result<()> {
    eprintln!("egt create: not yet implemented");
    std::process::exit(1);
}
