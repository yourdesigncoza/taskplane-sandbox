# Task: TP-001 — Rain Detection

**Created:** 2026-04-07
**Size:** S

## Review Level: 1 (Plan)

**Assessment:** Small new module with a clear interface. Plan review ensures the
detection contract is correct before TP-003 builds on top of it.
**Score:** 2/8 — Blast radius: 1, Pattern novelty: 1, Security: 0, Reversibility: 0

## Canonical Task Folder

```
taskplane-tasks/TP-001-rain-detection/
├── PROMPT.md   ← This file (immutable above --- divider)
├── STATUS.md   ← Execution state (worker updates this)
├── .reviews/   ← Reviewer output (task-runner creates this)
└── .DONE       ← Created when complete
```

## Mission

Create a `rain_detection.py` module in the project root that determines whether
it is currently raining. This is the first prerequisite for the dog-rain counter
feature (TP-003). The module must expose a clean, testable interface that TP-003
can import.

## Expected Output

`rain_detection.py` in the project root, containing:

- A `is_raining() -> bool` function that returns `True` if it is raining,
  `False` otherwise. For this sandbox, a stub implementation is fine (e.g.
  hardcoded, env-var driven, or random) — the interface is what matters.
- A brief module docstring explaining its role in the dog-rain counter system.
- A `__main__` block that prints a human-readable status when run directly:
  e.g. `"🌧  It is raining."` or `"☀️  It is not raining."`

## Dependencies

- **None** — this task can run immediately.

## Context to Read First

- `taskplane-tasks/CONTEXT.md`

## Environment

- **Workspace:** Project root
- **Language:** Python 3 (no external dependencies)
- **Services required:** None

## File Scope

- `rain_detection.py` ← create this

## Steps

### Step 0: Preflight

- [ ] Verify this PROMPT.md is readable
- [ ] Verify STATUS.md exists in the same folder

### Step 1: Create Rain Detection Module

- [ ] Create `rain_detection.py` in the project root
- [ ] Add module docstring describing its role
- [ ] Implement `is_raining() -> bool` with a stub body
- [ ] Add `if __name__ == "__main__"` block with human-readable output

### Step 2: Verification

- [ ] Run `python3 rain_detection.py` and confirm it prints without errors
- [ ] Confirm `is_raining()` returns a `bool`

### Step 3: Delivery

- [ ] Confirm `rain_detection.py` is in the project root
- [ ] Confirm the module can be imported: `python3 -c "from rain_detection import is_raining; print(is_raining())"`

## Documentation Requirements

**Must Update:** None
**Check If Affected:** `taskplane-tasks/CONTEXT.md` (add to Key Files table)

## Completion Criteria

- [ ] `rain_detection.py` exists in the project root
- [ ] `is_raining() -> bool` is importable and returns a bool
- [ ] Running the module directly prints a weather status message

## Git Commit Convention

- **Implementation:** `feat(TP-001): description`
- **Checkpoints:** `checkpoint: TP-001 description`

## Do NOT

- Add external library dependencies (no `requests`, no weather APIs)
- Create files outside the project root
- Modify any existing files

---

## Amendments (Added During Execution)

<!-- Workers add amendments here if issues discovered during execution. -->
