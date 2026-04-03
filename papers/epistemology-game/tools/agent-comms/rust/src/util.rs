use std::collections::HashMap;
use std::fs;
use std::path::Path;

/// Simple glob-like pattern matching (supports * and ? wildcards)
pub fn glob_match(pattern: &str, text: &str) -> bool {
    let mut chars = pattern.chars().peekable();
    let mut text_chars = text.chars();
    
    while let Some(p) = chars.next() {
        match p {
            '*' => {
                // Match zero or more characters
                if chars.peek().is_none() {
                    return true; // * at end matches everything
                }
                let next = chars.peek().copied().unwrap();
                while let Some(t) = text_chars.next() {
                    if t == next && glob_match(&chars.clone().collect::<String>(), &text_chars.clone().collect::<String>()) {
                        return true;
                    }
                }
                return false;
            }
            '?' => {
                // Match any single character
                if text_chars.next().is_none() {
                    return false;
                }
            }
            c => {
                if text_chars.next() != Some(c) {
                    return false;
                }
            }
        }
    }
    
    text_chars.next().is_none()
}

/// Extract 3-digit sequence from filename (e.g., "001-file.md" -> 1)
pub fn extract_seq(filename: &str) -> Option<u32> {
    if filename.len() < 3 {
        return None;
    }
    let prefix = &filename[..3];
    prefix.parse::<u32>().ok()
}

/// Read RUN-CONFIG.env and parse into key-value pairs
pub fn read_run_config(run_dir: &Path) -> Option<HashMap<String, String>> {
    let config_path = run_dir.join("RUN-CONFIG.env");
    let content = fs::read_to_string(&config_path).ok()?;

    let mut config = HashMap::new();
    for line in content.lines() {
        let line = line.trim();
        if line.is_empty() || line.starts_with('#') {
            continue;
        }
        if let Some(eq_pos) = line.find('=') {
            let key = line[..eq_pos].trim().to_string();
            let value = line[eq_pos + 1..].trim().trim_matches('"').trim_matches('\'').to_string();
            config.insert(key, value);
        }
    }

    Some(config)
}

/// Get school slug from RUN-CONFIG.env
pub fn get_school(run_dir: &Path) -> Option<String> {
    let config = read_run_config(run_dir)?;
    config.get("SCHOOL").cloned()
}

/// Custom error type
#[derive(Debug)]
pub struct AppError(pub String);

impl std::fmt::Display for AppError {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        write!(f, "{}", self.0)
    }
}

impl std::error::Error for AppError {}

pub type Result<T> = std::result::Result<T, AppError>;

pub fn err<T>(msg: impl Into<String>) -> Result<T> {
    Err(AppError(msg.into()))
}
