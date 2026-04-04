# Deprecated Scripts

These scripts are superseded by `egt` CLI commands. They are preserved
for reference and for any existing runs whose LAUNCH-PROMPT.md files
may still reference them.

| Script | Replaced By |
|--------|------------|
| create_run.sh | `egt create` |
| launch_run.sh | `egt launch` |
| init_run.sh | `egt create` (was already obsolete) |
| record_result.sh | `egt record` |
| launch_glm_selfplay_batch.sh | `egt batch` |
| wait_for_new_turn.sh | `egt wait-turn` |
| watch_run.sh | `egt supervise` |
| test_watch_run.sh | (test for watch_run.sh) |
| render_runs_index.sh | `egt status --write-index` |
| watch_referee.sh | `egt watch-referee` |
