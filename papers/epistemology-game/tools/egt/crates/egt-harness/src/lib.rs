//! Built-in LLM agent harness for the epistemology game tool.
//!
//! Provides a lightweight agent that can play epistemology game turns
//! using any rig-core-supported LLM provider. Supports custom
//! OpenAI-compatible endpoints (ZAI Coding Plan, Kimi Coding Plan)
//! and MCP-based tool servers.

pub mod agent_loop;
pub mod provider;
pub mod tools;
