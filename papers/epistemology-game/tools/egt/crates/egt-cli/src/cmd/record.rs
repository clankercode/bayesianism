use anyhow::Result;
use clap::Args;

/// Record the result of a completed run.
#[derive(Debug, Args)]
pub struct RecordArgs {}

pub fn run(_args: &RecordArgs) -> Result<()> {
    eprintln!("egt record: not yet implemented");
    std::process::exit(1);
}
