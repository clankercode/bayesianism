use std::path::PathBuf;

use anyhow::{Context, Result};
use clap::Args;

use egt_core::config::read_run_config;
use egt_core::transcript::{agent_name_for_role, finalize_turn_file, FinalizeTurnRequest};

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

    /// Provider preset (openai, groq, zai-coding, zai-anthropic, kimi-coding, moonshot, or URL).
    /// Auto-detected when using model shorthands (e.g., glm5t, opus, kimi).
    #[arg(short = 'p', long = "provider")]
    pub provider: Option<String>,

    /// Model shorthand or full identifier.
    /// Shorthands: glm5t, glm51, glm5, glm47, kimi, moonshot, k2, k2t, opus, sonnet, haiku, gpt54, groq120.
    /// Or use full model IDs (e.g., glm-5-turbo, claude-opus-4-6).
    #[arg(short = 'm', long = "model")]
    pub model: String,

    /// API key (otherwise read from environment).
    #[arg(long = "api-key", env)]
    pub api_key: Option<String>,

    /// Maximum tool-call rounds before giving up.
    #[arg(long = "max-rounds", default_value = "24")]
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
    let expected_seq = egt_core::transcript::scan_turns(&run_dir, &school)
        .last()
        .map(|(seq, _)| *seq + 1)
        .unwrap_or(1);

    // Resolve model shorthands (e.g., "glm5t" -> provider="zai-anthropic", model="glm-5-turbo")
    let (provider, model) = if let Some(resolved) = egt_harness::models::resolve_model(&args.model)
    {
        let (auto_provider, auto_model) = resolved;
        let provider = args
            .provider
            .clone()
            .unwrap_or_else(|| auto_provider.to_string());
        eprintln!(
            "egt harness: resolved shorthand '{}' -> {} / {}",
            args.model, provider, auto_model
        );
        (provider, auto_model.to_string())
    } else if let Some(ref p) = args.provider {
        (p.clone(), args.model.clone())
    } else if args.model.contains('/') {
        // Format: "provider/model"
        let (p, m) = args.model.split_once('/').unwrap();
        (p.to_string(), m.to_string())
    } else {
        anyhow::bail!(
            "Unknown model shorthand '{}' and no --provider specified.\n\
             Known shorthands: glm5t, glm51, glm47, kimi, moonshot, k2, k2t, opus, sonnet, haiku, gpt54, groq120.\n\
             Or pass --provider explicitly with a full model name.",
            args.model
        );
    };

    let turn_config = egt_harness::agent_loop::TurnConfig {
        run_dir,
        role: args.role.to_ascii_lowercase(),
        school: school.clone(),
        shortcode,
        provider,
        model: model.clone(),
        api_key: args.api_key.clone(),
        max_rounds: args.max_rounds,
        error_context: None,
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

    let agent = agent_name_for_role(&cfg, &args.role.to_ascii_lowercase())
        .with_context(|| format!("No configured agent name for role '{}'", args.role))?;
    let request = FinalizeTurnRequest {
        run_dir: &turn_config.run_dir,
        school: &school,
        expected_seq,
        role: &turn_config.role,
        agent: &agent,
        speaker_launcher: "builtin",
        speaker_model: &model,
        candidate_path: &result_path,
    };
    let finalized = finalize_turn_file(&request, &cfg)?;

    println!("{}", finalized.display());
    Ok(())
}
