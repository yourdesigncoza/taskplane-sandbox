# Task: TP-002 — Dog Street Detection

**Created:** 2026-04-07
**Size:** S

## Review Level: 1 (Plan)

**Assessment:** Small new module with a clear interface. Plan review ensures the
detection contract (return type, zero-dog case) is correct before TP-003 depends on it.
**Score:** 2/8 — Blast radius: 1, Pattern novelty: 1, Security: 0, Reversibility: 0

## Canonical Task Folder

```
taskplane-tasks/TP-002-dog-street-detection/
├── PROMPT.md   ← This file (immutable above --- divider)
├── STATUS.md   ← Execution state (worker updates this)
├── .reviews/   ← Reviewer output (task-runner creates this)
└── .DONE       ← Created when complete
```

## Mission

Create a `dog_detection.py` module in the project root that detects whether
there are dogs present in the street. This is the second prerequisite for the
dog-rain counter feature (TP-003). The module must expose a clean, testable
interface that TP-003 can import.

## Expected Output

`dog_detection.py` in the project root, containing:

- A `dogs_in_street() -> int` function that returns the number of dogs currently
  visible in the street. For this sandbox, a stub implementation is fine (e.g.
  hardcoded, env-var driven, or random) — the interface is what matters.
- A brief module docstring explaining its role in the dog-rain counter system.
- A `__main__` block that prints a human-readable status when run directly:
  e.g. `"🐕  3 dog(s) in the street."` or `"🚫  No dogs in the street."`

## Dependencies

- **None** — this task can run in parallel with TP-001.

## Context to Read First

- `taskplane-tasks/CONTEXT.md`

## Environment

- **Workspace:** Project root
- **Language:** Python 3 (no external dependencies)
- **Services required:** None

## File Scope

- `dog_detection.py` ← create this

## Steps

### Step 0: Preflight

- [ ] Verify this PROMPT.md is readable
- [ ] Verify STATUS.md exists in the same folder

### Step 1: Create Dog Detection Module

- [ ] Create `dog_detection.py` in the project root
- [ ] Add module docstring describing its role
- [ ] Implement `dogs_in_street() -> int` with a stub body (must return 0 or more)
- [ ] Add `if __name__ == "__main__"` block with human-readable output
  (handle both zero and non-zero counts)

### Step 2: Verification

- [ ] Run `python3 dog_detection.py` and confirm it prints without errors
- [ ] Confirm `dogs_in_street()` returns an `int` >= 0

### Step 3: Delivery

- [ ] Confirm `dog_detection.py` is in the project root
- [ ] Confirm the module can be imported: `python3 -c "from dog_detection import dogs_in_street; print(dogs_in_street())"`

## Documentation Requirements

**Must Update:** None
**Check If Affected:** `taskplane-tasks/CONTEXT.md` (add to Key Files table)

## Completion Criteria

- [ ] `dog_detection.py` exists in the project root
- [ ] `dogs_in_street() -> int` is importable and returns a non-negative int
- [ ] Running the module directly prints a dog-count status message

## Git Commit Convention

- **Implementation:** `feat(TP-002): description`
- **Checkpoints:** `checkpoint: TP-002 description`

## Do NOT

- Add external library dependencies (no computer vision, no camera APIs)
- Create files outside the project root
- Modify any existing files

---

## Amendments (Added During Execution)

<!-- Workers add amendments here if issues discovered during execution. -->
