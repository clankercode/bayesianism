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

    /// Supervise a running dialogue.
    Supervise(cmd::supervise::SuperviseArgs),

    /// Launch a new run using legacy long-lived sessions.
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

    /// Advance a run by one turn.
    Step(cmd::step::StepArgs),

    /// Show aggregate statistics across all runs.
    Summary(cmd::summary::SummaryArgs),

    /// Deep analysis of a single run.
    Analyze(cmd::analyze::AnalyzeArgs),

    /// Export run data in various formats.
    Export(cmd::export::ExportArgs),

    /// Compare runs, schools, or models.
    Compare(cmd::compare::CompareArgs),

    /// Watch for referee triggers and invoke the referee automatically.
    WatchReferee(cmd::watch_referee::WatchRefereeArgs),

    /// Clean up stale or hung runs.
    Clean(cmd::clean::CleanArgs),

    /// Run the built-in LLM agent for one turn (requires --features harness).
    #[cfg(feature = "harness")]
    Harness(cmd::harness::HarnessArgs),

    /// View a completed run in the web monitor.
    #[cfg(feature = "web")]
    Replay(cmd::replay::ReplayArgs),

    /// Multi-run monitoring dashboard.
    #[cfg(feature = "web")]
    Monitor(cmd::monitor::MonitorArgs),
}

/// Load .env file from the repo root if it exists.
/// Sets env vars only if not already set (doesn't override).
fn load_dotenv() {
    // Walk up from cwd to find .env in the repo root
    let mut dir = std::env::current_dir().ok();
    while let Some(d) = dir {
        let env_path = d.join(".env");
        if env_path.exists() {
            if let Ok(contents) = std::fs::read_to_string(&env_path) {
                for line in contents.lines() {
                    let line = line.trim();
                    if line.is_empty() || line.starts_with('#') {
                        continue;
                    }
                    if let Some((key, value)) = line.split_once('=') {
                        let key = key.trim();
                        let value = value.trim();
                        // Only set if not already in environment
                        if std::env::var(key).is_err() {
                            std::env::set_var(key, value);
                        }
                    }
                }
            }
            break;
        }
        dir = d.parent().map(|p| p.to_path_buf());
    }
}

fn main() -> Result<()> {
    load_dotenv();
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
        Commands::Summary(args) => cmd::summary::run(&args),
        Commands::Analyze(args) => cmd::analyze::run(&args),
        Commands::Export(args) => cmd::export::run(&args),
        Commands::Compare(args) => cmd::compare::run(&args),
        Commands::WatchReferee(args) => cmd::watch_referee::run(&args),
        Commands::Clean(args) => cmd::clean::run(&args),
        #[cfg(feature = "harness")]
        Commands::Harness(args) => cmd::harness::run(&args),
        #[cfg(feature = "web")]
        Commands::Replay(args) => cmd::replay::run(&args),
        #[cfg(feature = "web")]
        Commands::Monitor(args) => cmd::monitor::run(&args),
    }
}
