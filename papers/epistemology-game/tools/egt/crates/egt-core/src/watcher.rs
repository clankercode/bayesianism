//! File system watcher for waiting on new turn files.
//!
//! Uses the [`notify`] crate for OS-level file events, with
//! a polling fallback if native watching is unavailable.

use std::path::Path;
use std::sync::mpsc::{channel, RecvTimeoutError};
use std::time::Duration;

use anyhow::Result;
use notify::{Config, Event, RecommendedWatcher, RecursiveMode, Watcher};

/// Watches a directory for file system changes.
///
/// Wraps [`notify::RecommendedWatcher`] with a channel-based interface
/// and automatic fallback to polling if native watching fails.
pub struct FileWatcher {
    _watcher: Option<RecommendedWatcher>,
    rx: std::sync::mpsc::Receiver<notify::Result<Event>>,
    poll_interval_ms: u64,
}

impl FileWatcher {
    /// Create a new watcher on the given directory.
    ///
    /// If native file watching is unavailable, the watcher falls back
    /// to polling at `poll_interval_ms` intervals.
    pub fn new(dir: &Path, poll_interval_ms: u64) -> Result<Self> {
        let (tx, rx) = channel();

        let watcher = RecommendedWatcher::new(
            move |res| {
                let _ = tx.send(res);
            },
            Config::default().with_poll_interval(Duration::from_millis(poll_interval_ms)),
        );

        let watcher = match watcher {
            Ok(mut w) => match w.watch(dir, RecursiveMode::NonRecursive) {
                Ok(()) => Some(w),
                Err(_) => None,
            },
            Err(_) => None,
        };

        Ok(FileWatcher {
            _watcher: watcher,
            rx,
            poll_interval_ms,
        })
    }

    /// Block until a file event occurs or the timeout expires.
    ///
    /// Returns `true` if the caller should check for new files
    /// (either an event was received or the poll interval elapsed).
    /// Always returns `true` in practice — the caller is expected
    /// to check timeout conditions separately.
    pub fn wait(&mut self, timeout: Duration) -> Result<bool> {
        if self._watcher.is_some() {
            match self.rx.recv_timeout(timeout) {
                Ok(Ok(_event)) => Ok(true),
                Ok(Err(_)) => Ok(true),
                Err(RecvTimeoutError::Timeout) => Ok(true),
                Err(RecvTimeoutError::Disconnected) => Ok(true),
            }
        } else {
            std::thread::sleep(timeout.min(Duration::from_millis(self.poll_interval_ms)));
            Ok(timeout.as_millis() > 0)
        }
    }
}
