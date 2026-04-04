use anyhow::Result;
use clap::Args;

/// Run a batch of epistemology game dialogues.
#[derive(Debug, Args)]
pub struct BatchArgs {}

pub fn run(_args: &BatchArgs) -> Result<()> {
    eprintln!("egt batch: not yet implemented");
    std::process::exit(1);
}
