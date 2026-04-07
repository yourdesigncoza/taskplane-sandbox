# General — Context

**Last Updated:** 2026-04-07
**Status:** Active
**Next Task ID:** TP-004

---

## Current State

This is the default task area for taskplane-sandbox. Tasks that don't belong
to a specific domain area are created here.

Taskplane is configured and ready for task execution. Use `/task` for single
tasks or `/orch all` for parallel batch execution.

---

## Key Files

| Category | Path |
|----------|------|
| Tasks | `taskplane-tasks/` |
| Config | `.pi/task-runner.yaml` |
| Config | `.pi/task-orchestrator.yaml` |
| Rain detection | `rain_detection.py` (created by TP-001) |
| Dog detection | `dog_detection.py` (created by TP-002) |
| Dog rain counter | `dog_rain_counter.py` (created by TP-003) |

---

## Technical Debt / Future Work

_Items discovered during task execution are logged here by agents._
