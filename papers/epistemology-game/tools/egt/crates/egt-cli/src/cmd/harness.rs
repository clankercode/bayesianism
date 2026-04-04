use std::path::PathBuf;

use anyhow::{Context, Result};
use clap::Args;

use egt_core::config::read_run_config;

/// Run the built-in LLM agent to execute one game turn.
///
/// Reads existing transcripts, builds a prompt, calls the LLM via rig-core,
/// and writes a new transcript file atomically.
#[derive(Debug, Args)]
pub struct HarnessArgs {
    /// Path to the run directory.
    pub run_dir: PathBuf,

    /// Role to play (defender, challenger, referee).
    pub role: String,

    /// Provider preset (openai, groq, zai-coding, kimi-coding, or a URL).
    #[arg(short = 'p', long = "provider")]
    pub provider: String,

    /// Model identifier (e.g., gpt-4o, gpt-oss-120b, glm-5-turbo).
    #[arg(short = 'm', long = "model")]
    pub model: String,

    /// API key (otherwise read from environment).
    #[arg(long = "api-key", env)]
    pub api_key: Option<String>,

    /// Maximum tool-call rounds before giving up.
    #[arg(long = "max-rounds", default_value = "60")]
    pub max_rounds: usize,

    /// Enable MCP servers (web search + web reader via ZAI).
    #[arg(long)]
    pub mcp: bool,
}

pub fn run(args: &HarnessArgs) -> Result<()> {
    let run_dir = args.run_dir.canonicalize().with_context(|| {
        format!("Run directory does not exist: {}", args.run_dir.display())
    })?;

    let cfg = read_run_config(&run_dir)
        .with_context(|| format!("Cannot read RUN-CONFIG.env in {}", run_dir.display()))?;

    let shortcode = cfg
        .get("SHORTCODE")
        .context("SHORTCODE not set in RUN-CONFIG.env")?
        .to_string();

    let school = cfg
        .school()
        .context("SCHOOL not set in RUN-CONFIG.env")?
        .to_string();

    let turn_config = egt_harness::agent_loop::TurnConfig {
        run_dir,
        role: args.role.to_ascii_lowercase(),
        school,
        shortcode,
        provider: args.provider.clone(),
        model: args.model.clone(),
        api_key: args.api_key.clone(),
        max_rounds: args.max_rounds,
    };

    // Run the async agent loop
    let rt = tokio::runtime::Runtime::new().context("Failed to create tokio runtime")?;
    let result_path = rt.block_on(async {
        // Optionally connect MCP servers
        let mut extra_tools: Vec<Box<dyn egt_harness::ToolDyn>> = Vec::new();
        if args.mcp {
            match egt_harness::mcp::connect_zai_mcp().await {
                Ok(mcp_tools) => {
                    eprintln!("egt harness: {} MCP tools available", mcp_tools.len());
                    for t in mcp_tools {
                        extra_tools.push(Box::new(t));
                    }
                }
                Err(e) => {
                    eprintln!("egt harness: warning: MCP connection failed: {}", e);
                }
            }
        }

        egt_harness::agent_loop::execute_turn(&turn_config, extra_tools).await
    })?;

    println!("{}", result_path.display());
    Ok(())
}
