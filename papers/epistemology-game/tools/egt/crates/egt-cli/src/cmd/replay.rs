use std::sync::Arc;

use anyhow::{Context, Result};
use clap::Args;

use egt_core::config::read_run_config;
use egt_core::paths::resolve_run_dir;

/// View a completed run in the web monitor.
#[derive(Debug, Args)]
pub struct ReplayArgs {
    /// Run directory or shortcode.
    pub run: String,

    /// Port for the web server (0 = pick a free port).
    #[arg(long, default_value_t = 0)]
    pub port: u16,
}

pub fn run(args: &ReplayArgs) -> Result<()> {
    let rt = tokio::runtime::Runtime::new()?;
    rt.block_on(async_run(args))
}

async fn async_run(args: &ReplayArgs) -> Result<()> {
    let run_dir = resolve_run_dir(&args.run)?;
    let config = read_run_config(&run_dir).context("Cannot read RUN-CONFIG.env")?;
    let shortcode = config
        .get("SHORTCODE")
        .context("no SHORTCODE")?
        .to_string();
    let school = config.school().context("no SCHOOL")?.to_string();

    let snapshot = egt_web::build_snapshot(
        &run_dir,
        &shortcode,
        &school,
        egt_web::ServerMode::Replay,
    );

    let (broadcast_tx, _) = tokio::sync::broadcast::channel(256);
    let (kill_tx, _) = tokio::sync::watch::channel(None);

    let state = Arc::new(egt_web::AppState {
        run_dir,
        shortcode: shortcode.clone(),
        school,
        mode: egt_web::ServerMode::Replay,
        broadcast: broadcast_tx,
        event_logger: None,
        kill_requested: kill_tx,
        snapshot: tokio::sync::RwLock::new(snapshot),
        supervisor_events: tokio::sync::RwLock::new(Vec::new()),
    });

    let port = egt_web::start_server_with_state(state, args.port).await?;
    eprintln!(
        "egt replay: serving {} at http://localhost:{}",
        shortcode, port
    );
    eprintln!("Press Ctrl+C to stop.");

    // Wait forever
    tokio::signal::ctrl_c().await?;
    Ok(())
}
