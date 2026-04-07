# Task: TP-003 — Dog Rain Counter

**Created:** 2026-04-07
**Size:** M

## Review Level: 2 (Plan + Code)

**Assessment:** This task integrates two upstream modules and adds interactive
behaviour (clicker). Plan review validates the integration contract; code review
checks the counter logic and UX.
**Score:** 4/8 — Blast radius: 2, Pattern novelty: 2, Security: 0, Reversibility: 0

## Canonical Task Folder

```
taskplane-tasks/TP-003-dog-rain-counter/
├── PROMPT.md   ← This file (immutable above --- divider)
├── STATUS.md   ← Execution state (worker updates this)
├── .reviews/   ← Reviewer output (task-runner creates this)
└── .DONE       ← Created when complete
```

## Mission

Create `dog_rain_counter.py` — an interactive clicker that lets the operator
count dogs in the rain. It must:

1. Check whether it is raining (via `rain_detection.is_raining()`)
2. Check whether dogs are present in the street (via `dog_detection.dogs_in_street()`)
3. Only start the counting session if both conditions are true (raining AND dogs present)
4. Present an interactive clicker loop: press Enter to increment the count,
   type `q` + Enter (or Ctrl-C) to finish and display the final tally

## Expected Output

`dog_rain_counter.py` in the project root, containing:

- Imports of `rain_detection` and `dog_detection` (both created in Wave 1)
- A `run_counter()` function that:
  - Calls `is_raining()` — if `False`, prints `"☀️  It is not raining. No counting today."` and exits
  - Calls `dogs_in_street()` — if `0`, prints `"🚫  No dogs in the street. Nothing to count."` and exits
  - If both conditions pass: prints a welcome banner showing the rain/dog status,
    then enters an interactive loop where each Enter press increments a counter
    and prints the running total (e.g. `"🐕  Count: 3"`), until the user quits
  - On quit: prints a summary `"✅  Session complete. You counted N dog(s) in the rain."`
- A `__main__` block that calls `run_counter()`
- A brief module docstring

## Dependencies

- **TP-001** (`rain_detection.py` must exist and be importable)
- **TP-002** (`dog_detection.py` must exist and be importable)

## Context to Read First

- `taskplane-tasks/CONTEXT.md`
- `rain_detection.py` — understand the `is_raining()` interface
- `dog_detection.py` — understand the `dogs_in_street()` interface

## Environment

- **Workspace:** Project root
- **Language:** Python 3 (no external dependencies)
- **Services required:** None

## File Scope

- `dog_rain_counter.py` ← create this
- Do NOT modify `rain_detection.py` or `dog_detection.py`

## Steps

### Step 0: Preflight

- [ ] Verify this PROMPT.md is readable
- [ ] Verify STATUS.md exists in the same folder
- [ ] Verify `rain_detection.py` exists in the project root
- [ ] Verify `dog_detection.py` exists in the project root
- [ ] Confirm both modules are importable

### Step 1: Create Dog Rain Counter Module

- [ ] Create `dog_rain_counter.py` in the project root
- [ ] Add module docstring
- [ ] Import `is_raining` from `rain_detection`
- [ ] Import `dogs_in_street` from `dog_detection`
- [ ] Implement `run_counter()` with rain check, dog check, and interactive clicker loop
- [ ] Add `if __name__ == "__main__"` block

### Step 2: Verification

- [ ] Run `python3 -c "import dog_rain_counter"` — confirms importable without error
- [ ] Manually trace the logic: confirm early exits work for no-rain and no-dogs cases
- [ ] Confirm the counter increments and prints correctly in the happy path

### Step 3: Delivery

- [ ] Confirm `dog_rain_counter.py` exists in project root
- [ ] Confirm `rain_detection.py` and `dog_detection.py` are unmodified
- [ ] Running `python3 dog_rain_counter.py` starts the program without import errors

## Documentation Requirements

**Must Update:** None
**Check If Affected:** `taskplane-tasks/CONTEXT.md` (add to Key Files table)

## Completion Criteria

- [ ] `dog_rain_counter.py` exists in the project root
- [ ] `run_counter()` is importable and callable
- [ ] Rain check gate works: no counting when `is_raining()` is `False`
- [ ] Dog check gate works: no counting when `dogs_in_street()` returns `0`
- [ ] Interactive clicker loop increments count on Enter and exits on `q`/Ctrl-C
- [ ] Final summary is printed on exit

## Git Commit Convention

- **Implementation:** `feat(TP-003): description`
- **Checkpoints:** `checkpoint: TP-003 description`

## Do NOT

- Modify `rain_detection.py` or `dog_detection.py`
- Add external library dependencies
- Create files outside the project root
- Hard-code the rain/dog state — always call the imported functions

---

## Amendments (Added During Execution)

<!-- Workers add amendments here if issues discovered during execution. -->
