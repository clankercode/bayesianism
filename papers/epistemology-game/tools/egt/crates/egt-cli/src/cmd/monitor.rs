use std::path::PathBuf;

use anyhow::{Context, Result};
use clap::Args;

use egt_core::paths::find_runs_dir;

/// Multi-run monitoring dashboard.
#[derive(Debug, Args)]
pub struct MonitorArgs {
    /// Port for the web server (0 = pick a free port).
    #[arg(long, default_value_t = 0)]
    pub port: u16,

    /// Override runs directory.
    #[arg(long)]
    pub runs_dir: Option<PathBuf>,
}

pub fn run(args: &MonitorArgs) -> Result<()> {
    let rt = tokio::runtime::Runtime::new()?;
    rt.block_on(async_run(args))
}

async fn async_run(args: &MonitorArgs) -> Result<()> {
    let runs_dir = args
        .runs_dir
        .clone()
        .or_else(find_runs_dir)
        .context("Cannot find runs directory")?;

    use axum::{routing::get, Json, Router};

    let runs_dir_clone = runs_dir.clone();

    let app = Router::new()
        .route(
            "/",
            get(|| async { axum::response::Html(MONITOR_HTML) }),
        )
        .route(
            "/api/runs",
            get(move || {
                let rd = runs_dir_clone.clone();
                async move {
                    let runs = list_runs(&rd);
                    Json(runs)
                }
            }),
        );

    let listener = tokio::net::TcpListener::bind(format!("0.0.0.0:{}", args.port)).await?;
    let port = listener.local_addr()?.port();
    eprintln!("egt monitor: dashboard at http://localhost:{}", port);
    eprintln!("Runs directory: {}", runs_dir.display());
    eprintln!("Press Ctrl+C to stop.");

    axum::serve(listener, app).await?;
    Ok(())
}

fn list_runs(runs_dir: &std::path::Path) -> serde_json::Value {
    let dirs = egt_core::paths::collect_run_dirs(runs_dir);
    let mut runs = Vec::new();

    for dir in &dirs {
        if let Some(config) = egt_core::config::read_run_config(dir) {
            let shortcode = config.get("SHORTCODE").unwrap_or("?").to_string();
            let school = config.school().unwrap_or("?").to_string();

            // Check for RESULT.json
            let result = std::fs::read_to_string(dir.join("RESULT.json"))
                .ok()
                .and_then(|s| serde_json::from_str::<serde_json::Value>(&s).ok());

            // Count turns
            let turns = egt_core::transcript::scan_turns(dir, &school);

            // Check for live supervisor (http.port file)
            let http_port = std::fs::read_to_string(dir.join("logs/http.port"))
                .ok()
                .and_then(|s| s.trim().parse::<u16>().ok());

            runs.push(serde_json::json!({
                "shortcode": shortcode,
                "school": school,
                "turn_count": turns.len(),
                "result": result,
                "http_port": http_port,
                "dir": dir.display().to_string(),
            }));
        }
    }

    serde_json::json!({ "runs": runs })
}

const MONITOR_HTML: &str = r#"<!DOCTYPE html>
<html>
<head>
    <title>EGT Monitor</title>
    <style>
        body { font-family: system-ui; background: #1a1a2e; color: #e0e0e0; margin: 2rem; }
        h1 { color: #7fdbca; }
        table { border-collapse: collapse; width: 100%; }
        th, td { padding: 0.5rem 1rem; text-align: left; border-bottom: 1px solid #333; }
        th { color: #7fdbca; }
        a { color: #82aaff; }
        .badge { padding: 2px 8px; border-radius: 4px; font-size: 0.85em; }
        .badge-live { background: #2d5016; color: #7fdb7f; }
        .badge-ended { background: #1a3a5c; color: #82aaff; }
    </style>
</head>
<body>
    <h1>EGT Monitor</h1>
    <table id="runs">
        <thead>
            <tr><th>Shortcode</th><th>School</th><th>Turns</th><th>Status</th><th>Actions</th></tr>
        </thead>
        <tbody></tbody>
    </table>
    <script>
        async function refresh() {
            const resp = await fetch('/api/runs');
            const data = await resp.json();
            const tbody = document.querySelector('#runs tbody');
            tbody.innerHTML = '';
            for (const run of data.runs) {
                const tr = document.createElement('tr');
                const status = run.result ? 'ended' : (run.http_port ? 'live' : 'unknown');
                const badge = status === 'live' ? 'badge-live' : 'badge-ended';
                const action = run.http_port
                    ? `<a href="http://localhost:${run.http_port}">Live Monitor</a>`
                    : '';
                tr.innerHTML = `
                    <td>${run.shortcode}</td>
                    <td>${run.school}</td>
                    <td>${run.turn_count}</td>
                    <td><span class="badge ${badge}">${status}</span></td>
                    <td>${action}</td>
                `;
                tbody.appendChild(tr);
            }
        }
        refresh();
        setInterval(refresh, 5000);
    </script>
</body>
</html>"#;
