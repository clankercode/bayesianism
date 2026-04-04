use anyhow::Result;
use clap::{CommandFactory, Parser, Subcommand};

mod cmd;

/// Fast CLI for epistemology game orchestration.
#[derive(Debug, Parser)]
#[command(name = "egt", version, about)]
struct Cli {
    #[command(subcommand)]
    command: Commands,
}

#[derive(Debug, Subcommand)]
enum Commands {
    /// Wait for the next numbered turn file in a run.
    WaitTurn(cmd::wait_turn::WaitTurnArgs),

    /// Wait for a file matching a glob pattern.
    WaitFile(cmd::wait_file::WaitFileArgs),

    /// Check the current state of a run without waiting.
    Check(cmd::check::CheckArgs),

    /// Generate shell completions.
    Completions(cmd::completions::CompletionsArgs),

    /// Supervise a running dialogue (not yet implemented).
    Supervise(cmd::supervise::SuperviseArgs),

    /// Launch a new run (not yet implemented).
    Launch(cmd::launch::LaunchArgs),

    /// Create a new run directory with initial configuration.
    Create(cmd::create::CreateArgs),

    /// Kill all agents in a run and write a force-end transcript.
    Kill(cmd::kill::KillArgs),

    /// Show status of runs (single run or all runs).
    Status(cmd::status::StatusArgs),

    /// Create and launch multiple runs for a school.
    Batch(cmd::batch::BatchArgs),

    /// Record the result of a completed run.
    Record(cmd::record::RecordArgs),

    /// Advance a run by one step (not yet implemented).
    Step(cmd::step::StepArgs),

    /// Run the built-in LLM agent for one turn (requires --features harness).
    #[cfg(feature = "harness")]
    Harness(cmd::harness::HarnessArgs),
}

fn main() -> Result<()> {
    let cli = Cli::parse();

    match cli.command {
        Commands::WaitTurn(args) => cmd::wait_turn::run(&args),
        Commands::WaitFile(args) => cmd::wait_file::run(&args),
        Commands::Check(args) => cmd::check::run(&args),
        Commands::Completions(args) => {
            let mut cmd = Cli::command();
            cmd::completions::run(&args, &mut cmd)
        }
        Commands::Supervise(args) => cmd::supervise::run(&args),
        Commands::Launch(args) => cmd::launch::run(&args),
        Commands::Create(args) => cmd::create::run(&args),
        Commands::Kill(args) => cmd::kill::run(&args),
        Commands::Status(args) => cmd::status::run(&args),
        Commands::Batch(args) => cmd::batch::run(&args),
        Commands::Record(args) => cmd::record::run(&args),
        Commands::Step(args) => cmd::step::run(&args),
        #[cfg(feature = "harness")]
        Commands::Harness(args) => cmd::harness::run(&args),
    }
}
