use std::fs::{File, OpenOptions};
use std::io::{BufWriter, Write};
use std::path::PathBuf;
use std::sync::Mutex;

use chrono::Utc;

/// Append-only event logger for WS events.
pub struct EventLogger {
    writer: Mutex<BufWriter<File>>,
}

impl EventLogger {
    pub fn new(path: PathBuf) -> anyhow::Result<Self> {
        let file = OpenOptions::new()
            .create(true)
            .append(true)
            .open(&path)?;
        Ok(Self {
            writer: Mutex::new(BufWriter::new(file)),
        })
    }

    pub fn log(&self, json_msg: &str) {
        if let Ok(mut w) = self.writer.lock() {
            // Add timestamp to the message
            if let Ok(mut val) = serde_json::from_str::<serde_json::Value>(json_msg) {
                if let Some(obj) = val.as_object_mut() {
                    obj.insert(
                        "_ts".to_string(),
                        serde_json::Value::String(Utc::now().to_rfc3339()),
                    );
                    if let Ok(line) = serde_json::to_string(&val) {
                        let _ = writeln!(w, "{}", line);
                        let _ = w.flush();
                    }
                }
            }
        }
    }
}
