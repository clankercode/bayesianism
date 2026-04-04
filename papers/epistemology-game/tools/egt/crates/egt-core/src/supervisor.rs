use crate::types::TurnMeta;

/// Determine which role should write the next turn.
///
/// Returns `None` when the run is already over (`ended` or `recorded`).
pub fn expected_next_role(first_role: &str, turns: &[TurnMeta]) -> Option<String> {
    if turns.is_empty() {
        return Some(first_role.to_string());
    }

    let last = turns.last()?;

    if matches!(
        last.result_status.as_deref(),
        Some("ended") | Some("recorded")
    ) {
        return None;
    }

    if let Some(next_role) = last.next_role.as_deref() {
        if next_role != "none" {
            return Some(next_role.to_string());
        }
    }

    if last.control.as_deref() == Some("referee")
        || matches!(
            last.type_.as_deref(),
            Some("call-referee") | Some("accept-end")
        )
    {
        return Some("referee".to_string());
    }

    let last_agent_role = turns
        .iter()
        .rev()
        .filter_map(|turn| turn.role.as_deref())
        .find(|role| matches!(*role, "defender" | "challenger"));

    match last_agent_role {
        Some("defender") => Some("challenger".to_string()),
        Some("challenger") => Some("defender".to_string()),
        _ => Some(first_role.to_string()),
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn turn(role: &str, type_: &str, next_role: Option<&str>, control: Option<&str>, result: Option<&str>) -> TurnMeta {
        TurnMeta {
            seq: 1,
            role: Some(role.to_string()),
            type_: Some(type_.to_string()),
            next_role: next_role.map(str::to_string),
            control: control.map(str::to_string),
            result_status: result.map(str::to_string),
            referee_requested: None,
        }
    }

    #[test]
    fn test_empty_run_uses_first_role() {
        assert_eq!(expected_next_role("defender", &[]), Some("defender".to_string()));
    }

    #[test]
    fn test_respects_explicit_next_role() {
        let turns = vec![turn("defender", "opening", Some("challenger"), Some("agents"), Some("running"))];
        assert_eq!(expected_next_role("defender", &turns), Some("challenger".to_string()));
    }

    #[test]
    fn test_referee_control_forces_referee() {
        let turns = vec![turn("challenger", "call-referee", Some("none"), Some("referee"), Some("disputed"))];
        assert_eq!(expected_next_role("defender", &turns), Some("referee".to_string()));
    }

    #[test]
    fn test_accept_end_defaults_to_referee() {
        let turns = vec![turn("challenger", "accept-end", Some("none"), Some("agents"), Some("ended"))];
        assert_eq!(expected_next_role("defender", &turns), None);

        let turns = vec![turn("challenger", "accept-end", Some("none"), Some("agents"), Some("running"))];
        assert_eq!(expected_next_role("defender", &turns), Some("referee".to_string()));
    }

    #[test]
    fn test_alternates_non_referee_roles() {
        let turns = vec![turn("defender", "reply", Some("none"), Some("agents"), Some("running"))];
        assert_eq!(expected_next_role("defender", &turns), Some("challenger".to_string()));
    }

    #[test]
    fn test_referee_turn_falls_back_to_last_non_referee() {
        let turns = vec![
            turn("challenger", "reply", Some("referee"), Some("referee"), Some("disputed")),
            turn("referee", "referee-ruling", Some("none"), Some("agents"), Some("running")),
        ];
        assert_eq!(expected_next_role("defender", &turns), Some("defender".to_string()));
    }

    #[test]
    fn test_ended_run_returns_none() {
        let turns = vec![turn("defender", "accept-end", Some("none"), Some("agents"), Some("ended"))];
        assert_eq!(expected_next_role("defender", &turns), None);
    }
}
