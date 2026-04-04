use std::collections::HashMap;

use crate::types::TurnMeta;

/// What the supervisor observes about a role each poll cycle.
#[derive(Debug, Clone)]
pub struct RoleObservation {
    pub alive: bool,
    pub log_size: u64,
}

/// What the supervisor observes about the whole run each poll cycle.
#[derive(Debug, Clone)]
pub struct RunObservation {
    pub game_over: bool,
    pub referee_needed: bool,
    pub referee_alive: bool,
    pub roles: Vec<(String, RoleObservation)>,
}

/// Per-role state tracked across poll cycles.
#[derive(Debug, Clone)]
pub struct RoleState {
    pub restart_count: u32,
    pub gave_up: bool,
    pub last_log_size: u64,
    pub last_output_at_secs: u64,
}

/// Supervisor configuration.
#[derive(Debug, Clone)]
pub struct SupervisorConfig {
    pub stall_timeout_secs: u64,
    pub turn_timeout_secs: u64,
    pub max_restarts: u32,
}

impl Default for SupervisorConfig {
    fn default() -> Self {
        Self {
            stall_timeout_secs: 240,
            turn_timeout_secs: 1800,
            max_restarts: 5,
        }
    }
}

/// Actions the supervisor wants the executor to perform.
#[derive(Debug, Clone, PartialEq, Eq)]
pub enum Action {
    ExitClean,
    KillAndRelaunch { role: String },
    Relaunch { role: String },
    LaunchReferee,
    Log { message: String },
    GiveUp { role: String },
}

/// Given current observations and state, decide what actions to take.
/// Pure function — no I/O, fully deterministic.
pub fn decide(
    config: &SupervisorConfig,
    states: &mut HashMap<String, RoleState>,
    obs: &RunObservation,
    now_secs: u64,
) -> Vec<Action> {
    let mut actions = Vec::new();

    if obs.game_over {
        actions.push(Action::ExitClean);
        return actions;
    }

    if obs.referee_needed && !obs.referee_alive {
        actions.push(Action::LaunchReferee);
    }

    for (role, role_obs) in &obs.roles {
        let state = states.entry(role.clone()).or_insert_with(|| RoleState {
            restart_count: 0,
            gave_up: false,
            last_log_size: role_obs.log_size,
            last_output_at_secs: now_secs,
        });

        if state.gave_up {
            continue;
        }

        if role_obs.alive {
            if role_obs.log_size > state.last_log_size {
                state.last_log_size = role_obs.log_size;
                state.last_output_at_secs = now_secs;
            } else {
                let stall_duration = now_secs.saturating_sub(state.last_output_at_secs);
                if stall_duration >= config.stall_timeout_secs {
                    if state.restart_count >= config.max_restarts {
                        actions.push(Action::GiveUp { role: role.clone() });
                        state.gave_up = true;
                    } else {
                        actions.push(Action::Log {
                            message: format!(
                                "{} stalled for {}s, killing + relaunching",
                                role, stall_duration
                            ),
                        });
                        actions.push(Action::KillAndRelaunch { role: role.clone() });
                        state.restart_count += 1;
                        state.last_log_size = 0;
                        state.last_output_at_secs = now_secs;
                    }
                }
            }
        } else {
            if state.restart_count >= config.max_restarts {
                actions.push(Action::GiveUp { role: role.clone() });
                state.gave_up = true;
            } else {
                actions.push(Action::Log {
                    message: format!("{} crashed (session dead), relaunching", role),
                });
                actions.push(Action::Relaunch { role: role.clone() });
                state.restart_count += 1;
                state.last_log_size = 0;
                state.last_output_at_secs = now_secs;
            }
        }
    }

    actions
}

/// Check if a TurnMeta indicates the referee is needed.
pub fn referee_needed(meta: &TurnMeta) -> bool {
    let check = |field: &Option<String>, value: &str| {
        field.as_deref().map(|s| s == value).unwrap_or(false)
    };
    check(&meta.type_, "call-referee")
        || check(&meta.type_, "accept-end")
        || check(&meta.next_role, "referee")
        || check(&meta.control, "referee")
}

#[cfg(test)]
mod tests {
    use super::*;

    fn default_config() -> SupervisorConfig {
        SupervisorConfig {
            stall_timeout_secs: 60,
            turn_timeout_secs: 300,
            max_restarts: 3,
        }
    }

    fn obs(game_over: bool, referee_needed: bool, referee_alive: bool, roles: Vec<(&str, bool, u64)>) -> RunObservation {
        RunObservation {
            game_over,
            referee_needed,
            referee_alive,
            roles: roles.into_iter().map(|(r, a, s)| (r.to_string(), RoleObservation { alive: a, log_size: s })).collect(),
        }
    }

    #[test]
    fn test_game_over() {
        let cfg = default_config();
        let mut states = HashMap::new();
        let o = obs(true, false, false, vec![("defender", true, 100)]);
        let actions = decide(&cfg, &mut states, &o, 1000);
        assert_eq!(actions, vec![Action::ExitClean]);
    }

    #[test]
    fn test_healthy_agent() {
        let cfg = default_config();
        let mut states = HashMap::new();
        states.insert("defender".into(), RoleState {
            restart_count: 0, gave_up: false, last_log_size: 50, last_output_at_secs: 990,
        });
        let o = obs(false, false, false, vec![("defender", true, 100)]);
        let actions = decide(&cfg, &mut states, &o, 1000);
        // Log grew from 50 to 100 — healthy
        assert!(actions.is_empty());
        assert_eq!(states["defender"].last_log_size, 100);
        assert_eq!(states["defender"].last_output_at_secs, 1000);
    }

    #[test]
    fn test_stall_detected() {
        let cfg = default_config();
        let mut states = HashMap::new();
        states.insert("defender".into(), RoleState {
            restart_count: 0, gave_up: false, last_log_size: 100, last_output_at_secs: 900,
        });
        // Same log size (100), 100s since last output, threshold is 60
        let o = obs(false, false, false, vec![("defender", true, 100)]);
        let actions = decide(&cfg, &mut states, &o, 1000);
        assert!(actions.iter().any(|a| matches!(a, Action::KillAndRelaunch { role } if role == "defender")));
        assert_eq!(states["defender"].restart_count, 1);
    }

    #[test]
    fn test_stall_not_yet() {
        let cfg = default_config();
        let mut states = HashMap::new();
        states.insert("defender".into(), RoleState {
            restart_count: 0, gave_up: false, last_log_size: 100, last_output_at_secs: 970,
        });
        // 30s stall, threshold is 60
        let o = obs(false, false, false, vec![("defender", true, 100)]);
        let actions = decide(&cfg, &mut states, &o, 1000);
        assert!(actions.is_empty());
    }

    #[test]
    fn test_crash_detected() {
        let cfg = default_config();
        let mut states = HashMap::new();
        let o = obs(false, false, false, vec![("defender", false, 100)]);
        let actions = decide(&cfg, &mut states, &o, 1000);
        assert!(actions.iter().any(|a| matches!(a, Action::Relaunch { role } if role == "defender")));
    }

    #[test]
    fn test_max_restarts_stall() {
        let cfg = default_config();
        let mut states = HashMap::new();
        states.insert("defender".into(), RoleState {
            restart_count: 3, gave_up: false, last_log_size: 100, last_output_at_secs: 900,
        });
        let o = obs(false, false, false, vec![("defender", true, 100)]);
        let actions = decide(&cfg, &mut states, &o, 1000);
        assert!(actions.iter().any(|a| matches!(a, Action::GiveUp { role } if role == "defender")));
        assert!(states["defender"].gave_up);
    }

    #[test]
    fn test_max_restarts_crash() {
        let cfg = default_config();
        let mut states = HashMap::new();
        states.insert("defender".into(), RoleState {
            restart_count: 3, gave_up: false, last_log_size: 100, last_output_at_secs: 900,
        });
        let o = obs(false, false, false, vec![("defender", false, 100)]);
        let actions = decide(&cfg, &mut states, &o, 1000);
        assert!(actions.iter().any(|a| matches!(a, Action::GiveUp { role } if role == "defender")));
    }

    #[test]
    fn test_referee_trigger() {
        let cfg = default_config();
        let mut states = HashMap::new();
        let o = obs(false, true, false, vec![("defender", true, 100)]);
        let actions = decide(&cfg, &mut states, &o, 1000);
        assert!(actions.contains(&Action::LaunchReferee));
    }

    #[test]
    fn test_referee_already_alive() {
        let cfg = default_config();
        let mut states = HashMap::new();
        let o = obs(false, true, true, vec![("defender", true, 100)]);
        let actions = decide(&cfg, &mut states, &o, 1000);
        assert!(!actions.contains(&Action::LaunchReferee));
    }

    #[test]
    fn test_log_growth_resets_stall() {
        let cfg = default_config();
        let mut states = HashMap::new();
        states.insert("defender".into(), RoleState {
            restart_count: 0, gave_up: false, last_log_size: 100, last_output_at_secs: 930,
        });
        // Log grew from 100 to 101 — resets stall timer even though 70s since last
        let o = obs(false, false, false, vec![("defender", true, 101)]);
        let actions = decide(&cfg, &mut states, &o, 1000);
        assert!(actions.is_empty());
        assert_eq!(states["defender"].last_output_at_secs, 1000);
    }

    #[test]
    fn test_multiple_roles() {
        let cfg = default_config();
        let mut states = HashMap::new();
        states.insert("defender".into(), RoleState {
            restart_count: 0, gave_up: false, last_log_size: 100, last_output_at_secs: 900,
        });
        states.insert("challenger".into(), RoleState {
            restart_count: 0, gave_up: false, last_log_size: 50, last_output_at_secs: 990,
        });
        let o = obs(false, false, false, vec![
            ("defender", true, 100),    // stalled (100s, threshold 60)
            ("challenger", true, 80),   // healthy (log grew 50->80)
        ]);
        let actions = decide(&cfg, &mut states, &o, 1000);
        // Only defender should be restarted
        assert!(actions.iter().any(|a| matches!(a, Action::KillAndRelaunch { role } if role == "defender")));
        assert!(!actions.iter().any(|a| matches!(a, Action::KillAndRelaunch { role } if role == "challenger")));
    }

    #[test]
    fn test_referee_needed_fn() {
        let mut meta = TurnMeta { seq: 1, ..Default::default() };
        assert!(!referee_needed(&meta));

        meta.type_ = Some("call-referee".into());
        assert!(referee_needed(&meta));

        meta.type_ = Some("reply".into());
        meta.next_role = Some("referee".into());
        assert!(referee_needed(&meta));

        meta.next_role = None;
        meta.control = Some("referee".into());
        assert!(referee_needed(&meta));

        meta.control = Some("agents".into());
        assert!(!referee_needed(&meta));

        meta.type_ = Some("accept-end".into());
        assert!(referee_needed(&meta));
    }
}
