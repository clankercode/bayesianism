use std::process::Command;

use anyhow::{bail, Context, Result};
use clap::Args;

/// Create and launch multiple runs for a school in one command.
///
/// For each run, calls `egt create` followed by `egt launch`, printing
/// each created run directory as it goes.
#[derive(Debug, Args)]
pub struct BatchArgs {
    /// School slug (must match epistemology-index.csv).
    #[arg(short = 'S', long)]
    pub school: String,

    /// Number of runs to create and launch.
    #[arg(short = 'N', long = "count", default_value = "1")]
    pub count: u32,

    /// Default launcher/provider for all roles.
    #[arg(short = 'p', long = "provider", default_value = "opencode")]
    pub provider: String,

    /// Default model for all roles.
    #[arg(short = 'm', long)]
    pub model: Option<String>,

    /// Referee provider (enables referee).
    #[arg(long = "rp")]
    pub referee_provider: Option<String>,

    /// Referee model.
    #[arg(long = "rm")]
    pub referee_model: Option<String>,

    /// Also start the supervisor watchdog for each run.
    #[arg(short = 'w', long)]
    pub watchdog: bool,

    /// Notes prefix for all runs.
    #[arg(short = 'n', long)]
    pub notes: Option<String>,
}

pub fn run(args: &BatchArgs) -> Result<()> {
    if args.count == 0 {
        bail!("--count must be at least 1");
    }
    if args.provider.starts_with("builtin") {
        bail!(
            "`egt batch` does not support builtin launchers yet. Use `egt create` plus `egt supervise`."
        );
    }
    if args
        .referee_provider
        .as_deref()
        .map(|provider| provider.starts_with("builtin"))
        .unwrap_or(false)
    {
        bail!(
            "`egt batch` does not support builtin referee launchers yet. Use `egt create` plus `egt supervise`."
        );
    }

    let self_bin = std::env::current_exe().context("cannot determine own binary path")?;

    let mut created_dirs = Vec::new();

    for i in 1..=args.count {
        // ── Build `egt create` command ──────────────────────────────────
        let mut create_cmd = Command::new(&self_bin);
        create_cmd.arg("create");
        create_cmd.args(["-S", &args.school]);
        create_cmd.args(["-p", &args.provider]);

        if let Some(ref model) = args.model {
            create_cmd.args(["-m", model]);
        }

        if let Some(ref rp) = args.referee_provider {
            create_cmd.args(["--rp", rp]);
        }

        if let Some(ref rm) = args.referee_model {
            create_cmd.args(["--rm", rm]);
        }

        // Build notes: "<prefix> #i" or "batch #i"
        let note_text = match &args.notes {
            Some(prefix) => format!("{} #{}", prefix, i),
            None => format!("batch #{}", i),
        };
        create_cmd.args(["-n", &note_text]);

        // Run create, capture stdout (the run directory path)
        let create_output = create_cmd
            .output()
            .with_context(|| format!("Failed to execute `egt create` for run #{}", i))?;

        if !create_output.status.success() {
            let stderr = String::from_utf8_lossy(&create_output.stderr);
            bail!(
                "egt create failed for run #{} (exit {}): {}",
                i,
                create_output.status,
                stderr.trim()
            );
        }

        let run_dir = String::from_utf8(create_output.stdout)
            .context("egt create produced non-UTF8 output")?
            .trim()
            .to_string();

        if run_dir.is_empty() {
            bail!("egt create returned an empty run directory for run #{}", i);
        }

        // ── Build `egt launch` command ─────────────────────────────────
        let mut launch_cmd = Command::new(&self_bin);
        launch_cmd.arg("launch");
        launch_cmd.arg(&run_dir);

        if args.watchdog {
            launch_cmd.arg("--watchdog");
        }

        let launch_output = launch_cmd
            .output()
            .with_context(|| format!("Failed to execute `egt launch` for run #{}", i))?;

        if !launch_output.status.success() {
            let stderr = String::from_utf8_lossy(&launch_output.stderr);
            bail!(
                "egt launch failed for run #{} ({}): {}",
                i,
                run_dir,
                stderr.trim()
            );
        }

        // Print the created run directory
        println!("{}", run_dir);
        created_dirs.push(run_dir);
    }

    eprintln!(
        "Created and launched {} runs for {}",
        created_dirs.len(),
        args.school
    );

    Ok(())
}
