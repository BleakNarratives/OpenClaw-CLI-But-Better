# PROJECT ENDEMPTS — ROLE RECONSTRUCTION
**Purpose:** Reconstruct historical architecture from actual code.  
**Not a refactor.** Not a replacement. An archaeology pass.  
**Status:** Framework generated 2026-08-09. File inventory requires A9 + Moto + CB access.  
**Method:** Read what exists. Map what it touches. Mark drift. Do not delete anything.

---

## The Problem Statement

The CLI introduction caused responsibility boundaries between Mrs. Higgins (orchestration) and Front Desk Lady (billing/delivery) to become crossed. The current implementations may have billing state living inside orchestration loops and orchestration logic living inside commercial handlers. Before any refactor can happen safely, the actual dependency map must be recovered from the code that exists — not the code that was intended.

**Primary crossing point to find:** Where does billing state (payment hashes, invoice tracking, subscription activation) first appear inside a Higgins-layer loop or CLI handler?

---

## Archaeology Checklist

### Step 1 — Locate Every Mrs. Higgins Implementation

| File | Path | Device | Status |
|---|---|---|---|
| `FILL_ON_A9` | | A9 | ⬜ Not yet mapped |
| `FILL_ON_MOTO` | | Moto | ⬜ Not yet mapped |
| `FILL_ON_CB` | | CB (Crostini) | ⬜ Not yet mapped |

**What to look for:**
- Files with "higgins" in the name (case-insensitive)
- Orchestration loop files that match the SHIP/HOLD/KILL pattern
- CLI entry points that delegate to multiple specialist components
- Config files that reference a "higgins" role, persona, or class

```bash
# Run on each device:
grep -rli "higgins" ~/RootBase/ /storage/emulated/0/RootBase/ 2>/dev/null
grep -rli "ship.*hold\|hold.*kill\|ship.*kill" ~/RootBase/ 2>/dev/null
```

---

### Step 2 — Locate Every Front Desk Lady Implementation

| File | Path | Device | Status |
|---|---|---|---|
| `FILL_ON_A9` | | A9 | ⬜ Not yet mapped |
| `FILL_ON_MOTO` | | Moto | ⬜ Not yet mapped |
| `FILL_ON_CB` | | CB (Crostini) | ⬜ Not yet mapped |

**Likely candidates (from memory — confirm against disk):**
- `onboarding_agent.py` — LNbits payment hash watcher, delivery trigger
- `the_ledger.py` — primary billing record (in progress)
- Ko-fi → SQLite subscription activation path (OutClaw)
- Any file handling `payment_hash`, `subscription_status`, `delivery_trigger`

```bash
grep -rli "front.desk\|frontdesk\|lnbits\|payment_hash\|ko.fi\|subscription" \
  ~/RootBase/ /storage/emulated/0/RootBase/ 2>/dev/null
```

---

### Step 3 — Locate Every CLI Introduced Around These Components

| CLI File | Path | Device | Introduced | Status |
|---|---|---|---|---|
| `FILL` | | | | ⬜ |

**What to look for:**
- CLI entry points (`argparse`, `click`, `sys.argv`) that call both orchestration AND billing functions
- Shell scripts that pipe Higgins output directly into billing handlers
- Any `main()` or `__main__` block that imports from both a Higgins-layer module and a billing-layer module

```bash
grep -rli "argparse\|click\|sys.argv" ~/RootBase/ 2>/dev/null | \
  xargs grep -l "invoice\|payment\|lnbits\|billing" 2>/dev/null
```

---

### Step 4 — Map Imports, Subprocess Calls, Config References, JSON Schemas, Handoff Files

For each file found in Steps 1–3, record:

#### Import Map (fill per file)

| Source File | Imports From | What It Uses |
|---|---|---|
| `FILL` | `FILL` | `FILL` |

#### Subprocess / Shell Call Map

| Caller | Calls | Via |
|---|---|---|
| `FILL` | `FILL` | subprocess / os.system / shell |

#### Handoff Files (JSON schemas, log files, state files that cross the boundary)

| File | Written By | Read By | Contains |
|---|---|---|---|
| `FILL` | `FILL` | `FILL` | `FILL` |

---

### Step 5 — Dependency / Ownership Graph

*(To be generated from Step 4 data)*

```
# Placeholder — populate after Steps 1-4 complete

MRS_HIGGINS_FILES
    ↓ imports
    ↓ calls
SPECIALIST_FILES (Anchor / NAT / Whorl / Ship-or-Skip)
    ↓ returns to
MRS_HIGGINS_FILES
    ↓ should hand off to, but may instead call:
[BILLING_CODE_IN_WRONG_PLACE]  ← this is what we're finding
    ↓ should be in:
FRONT_DESK_LADY_FILES
```

---

### Step 6 — Identify Where Billing Responsibility Crossed Into Higgins

**What "crossing" looks like in code:**

```python
# RED FLAG — billing logic inside orchestration loop
def higgins_evaluate(project):
    score = ship_or_skip.score(project)
    if score == "SHIP":
        # ← billing code should NOT be here
        payment_hash = lnbits.create_invoice(project.price)
        db.activate_subscription(payment_hash)
        deliver(project)
```

```python
# CORRECT separation
def higgins_evaluate(project):
    score = ship_or_skip.score(project)
    if score == "SHIP":
        front_desk_lady.handoff(project)  # ← Higgins stops here

# front_desk_lady.py handles the rest
def handoff(project):
    payment_hash = lnbits.create_invoice(project.price)
    db.activate_subscription(payment_hash)
    deliver(project)
```

| Location Found | Line(s) | What Crossed | Severity |
|---|---|---|---|
| `FILL` | `FILL` | `FILL` | ⬜ Minor / ⬜ Moderate / ⬜ Full inversion |

---

### Step 7 — Identify Where Orchestration Responsibility Crossed Out of Higgins

**What "exodus" looks like:**

```python
# RED FLAG — Front Desk Lady making operational decisions
def front_desk_receive(project):
    if not project.has_docs:          # ← this is Higgins territory
        request_docs(project)         # ← this is Higgins territory
    elif project.scope_too_large:     # ← this is Higgins territory
        kill_scope(project)           # ← this is Higgins territory
    else:
        process_payment(project)      # ← this belongs here
```

| Location Found | Line(s) | What Crossed | Severity |
|---|---|---|---|
| `FILL` | `FILL` | `FILL` | ⬜ Minor / ⬜ Moderate / ⬜ Full inversion |

---

### Step 8 — Mark Duplicate / Obsolete Implementations

**DO NOT DELETE.** Tag only. Suggested tagging method: add `# ENDEMPTS_DRIFT: [description]` comment on the offending line. Do not remove the line. Do not refactor yet.

| File | Line | Tag | Notes |
|---|---|---|---|
| `FILL` | `FILL` | `# ENDEMPTS_DRIFT: billing in orchestration layer` | |
| `FILL` | `FILL` | `# ENDEMPTS_DRIFT: orchestration in billing layer` | |

---

### Step 9 — Preserve All Working Behavior

Before any line is changed after the archaeology pass:

- [ ] All working billing flows confirmed still working
- [ ] All working SHIP/HOLD/KILL decision flows confirmed still working
- [ ] All Anchor inference routes confirmed still working
- [ ] `the_ledger.py` current state snapped in NAT
- [ ] `onboarding_agent.py` current state snapped in NAT
- [ ] Full device sync confirmed (A9 ↔ Moto ↔ CB)

---

## Summary Output Format

When Steps 1–9 are complete, populate this summary:

```
ENDEMPTS ROLE RECONSTRUCTION — SUMMARY
Generated: [DATE]

MRS. HIGGINS canonical files:
  - [file] at [path] on [device]

FRONT DESK LADY canonical files:
  - [file] at [path] on [device]

CLI files causing drift:
  - [file] — crossed [billing/orchestration] into [Higgins/FDL] at line [N]

Drift severity: [Minor / Moderate / Full inversion]

Recommended separation point:
  - [file:line] — move [function/class] from [Higgins] to [FDL]
  - Preserve original until NAT snap confirmed

Working behavior at risk during separation:
  - [describe]

Safe to refactor: [YES / NOT YET — reason]
```

---

## Canonical Architecture (Reference — Do Not Modify)

```
INTENT
  │
  ▼
MRS. HIGGINS  (orchestrate / delegate / decide)
  │
  ├──► Anchor       (Puter inference — zero billing)
  ├──► NAT          (intent-driven version control)
  ├──► Whorl        (.whr encoding)
  └──► Ship-or-Skip (SHIP / SKIP scoring)
            │
            ▼
        EVIDENCE
            │
            ▼
    MRS. HIGGINS DECISION
      ├── HOLD  → specialist continues
      ├── KILL  → scope removed
      └── SHIP  → FRONT DESK LADY
                      │
                      ▼
              host / bill / deliver
                      │
                      ▼
                    PAID
```

**This diagram is the target state. The archaeology pass recovers the current state. The delta between them is the refactor plan.**

---

*This document is version-controlled via NAT. Do not rename it. Do not refactor until Steps 1–9 are complete and the summary is populated.*  
*Last updated: 2026-08-09 · Claude Sonnet 4.6*
