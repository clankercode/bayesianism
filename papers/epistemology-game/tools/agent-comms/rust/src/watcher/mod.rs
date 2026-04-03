use anyhow::{Context, Result};
use notify::{Config, Event, RecommendedWatcher, RecursiveMode, Watcher};
use std::path::Path;
use std::sync::mpsc::{channel, Receiver};
use std::time::{Duration, Instant};

/// File watcher that combines event-driven watching with polling fallback
pub struct FileWatcher {
    watcher: Option<RecommendedWatcher>,
    rx: Receiver<notify::Result<Event>>,
    poll_interval: Duration,
    last_scan: Instant,
}

impl FileWatcher {
    /// Create a new file watcher for the given directory
    pub fn new(dir: &Path, poll_interval_ms: u64) -> Result<Self> {
        let (tx, rx) = channel();

        // Try to create an event-driven watcher
        let watcher = RecommendedWatcher::new(
            move |res| {
                let _ = tx.send(res);
            },
            Config::default(),
        );

        let watcher = match watcher {
            Ok(mut w) => {
                // Try to watch the directory
                match w.watch(dir, RecursiveMode::NonRecursive) {
                    Ok(()) => Some(w),
                    Err(_) => None, // Fall back to polling
                }
            }
            Err(_) => None, // Fall back to polling
        };

        Ok(FileWatcher {
            watcher,
            rx,
            poll_interval: Duration::from_millis(poll_interval_ms),
            last_scan: Instant::now(),
        })
    }

    /// Wait for the next file event or poll timeout
    /// Returns true if we should check for files, false if timed out
    pub fn wait(&mut self, timeout: Duration) -> Result<bool> {
        let start = Instant::now();

        // If we have an event watcher, use it
        if self.watcher.is_some() {
            loop {
                let elapsed = start.elapsed();
                if elapsed >= timeout {
                    return Ok(false); // Timeout
                }

                let remaining = timeout - elapsed;

                match self.rx.recv_timeout(remaining.min(self.poll_interval)) {
                    Ok(Ok(event)) => {
                        // Check if this is a relevant event (create, modify)
                        if matches!(
                            event.kind,
                            notify::EventKind::Create(_) | notify::EventKind::Modify(_)
                        ) {
                            return Ok(true);
                        }
                    }
                    Ok(Err(_)) => {
                        // Event error, fall through to polling
                    }
                    Err(_) => {
                        // Timeout or disconnect - poll anyway
                        return Ok(true);
                    }
                }
            }
        } else {
            // Pure polling mode
            std::thread::sleep(timeout.min(self.poll_interval));
            Ok(!start.elapsed().ge(&timeout))
        }
    }

    /// Check if we're using event-driven watching or polling
    pub fn is_event_driven(&self) -> bool {
        self.watcher.is_some()
    }
}
