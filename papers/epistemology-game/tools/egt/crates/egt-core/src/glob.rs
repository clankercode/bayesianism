//! Simple glob-style pattern matching.
//!
//! Supports `*` (match zero or more characters) and `?` (match exactly one character).

/// Match a simple glob pattern against a string.
///
/// Only `*` and `?` wildcards are supported (no character classes, no `**`).
///
/// # Examples
///
/// ```
/// use egt_core::glob::glob_match;
///
/// assert!(glob_match("*.md", "001-turn.md"));
/// assert!(glob_match("???-*", "001-turn.md"));
/// assert!(!glob_match("*.rs", "001-turn.md"));
/// ```
pub fn glob_match(pattern: &str, text: &str) -> bool {
    glob_match_inner(pattern.as_bytes(), text.as_bytes())
}

fn glob_match_inner(pattern: &[u8], text: &[u8]) -> bool {
    let mut pi = 0;
    let mut ti = 0;
    let mut star_pi = usize::MAX;
    let mut star_ti = 0;

    while ti < text.len() {
        if pi < pattern.len() && pattern[pi] == b'?' {
            // ? matches any single character
            pi += 1;
            ti += 1;
        } else if pi < pattern.len() && pattern[pi] == b'*' {
            // * — record position, try matching zero chars first
            star_pi = pi;
            star_ti = ti;
            pi += 1;
        } else if pi < pattern.len() && pattern[pi] == text[ti] {
            // Exact character match
            pi += 1;
            ti += 1;
        } else if star_pi != usize::MAX {
            // Mismatch, but we have a previous * — backtrack
            pi = star_pi + 1;
            star_ti += 1;
            ti = star_ti;
        } else {
            return false;
        }
    }

    // Consume trailing *'s in pattern
    while pi < pattern.len() && pattern[pi] == b'*' {
        pi += 1;
    }

    pi == pattern.len()
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_exact_match() {
        assert!(glob_match("hello", "hello"));
        assert!(!glob_match("hello", "world"));
    }

    #[test]
    fn test_star_wildcard() {
        assert!(glob_match("*", "anything"));
        assert!(glob_match("*.md", "file.md"));
        assert!(!glob_match("*.md", "file.rs"));
        assert!(glob_match("hello*", "helloworld"));
        assert!(glob_match("*world", "helloworld"));
    }

    #[test]
    fn test_question_wildcard() {
        assert!(glob_match("?", "a"));
        assert!(!glob_match("?", ""));
        assert!(glob_match("???-*", "001-file.md"));
        assert!(!glob_match("???-*", "01-file.md"));
    }

    #[test]
    fn test_combined() {
        assert!(glob_match("???-epistgame-*.md", "001-epistgame-biss.md"));
        assert!(!glob_match("???-epistgame-*.md", "001-epistgame-biss.txt"));
    }
}
