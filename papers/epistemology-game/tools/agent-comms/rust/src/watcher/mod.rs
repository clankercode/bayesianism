use std::path::Path;
use std::sync::mpsc::{channel, RecvTimeoutError};
use std::time::Duration;

use notify::{Config, Event, RecommendedWatcher, RecursiveMode, Watcher};

use crate::util::Result;

pub struct FileWatcher {
    _watcher: Option<RecommendedWatcher>,
    rx: std::sync::mpsc::Receiver<notify::Result<Event>>,
    poll_interval_ms: u64,
}

impl FileWatcher {
    pub fn new(dir: &Path, poll_interval_ms: u64) -> Result<Self> {
        let (tx, rx) = channel();

        let watcher = RecommendedWatcher::new(
            move |res| {
                let _ = tx.send(res);
            },
            Config::default().with_poll_interval(Duration::from_millis(poll_interval_ms)),
        );

        let watcher = match watcher {
            Ok(mut w) => {
                match w.watch(dir, RecursiveMode::NonRecursive) {
                    Ok(()) => Some(w),
                    Err(_) => None,
                }
            }
            Err(_) => None,
        };

        Ok(FileWatcher {
            _watcher: watcher,
            rx,
            poll_interval_ms,
        })
    }

    pub fn wait(&mut self, timeout: Duration) -> Result<bool> {
        if self._watcher.is_some() {
            match self.rx.recv_timeout(timeout) {
                Ok(Ok(_event)) => Ok(true),
                Ok(Err(_)) => Ok(true), // Event error, still check files
                Err(RecvTimeoutError::Timeout) => Ok(true), // Timeout - poll anyway
                Err(RecvTimeoutError::Disconnected) => Ok(true),
            }
        } else {
            std::thread::sleep(timeout.min(Duration::from_millis(self.poll_interval_ms)));
            Ok(timeout.as_millis() > 0)
        }
    }
}
