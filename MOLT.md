# Molt — Recursive Improvement Engine
**Layer:** ShipWrekD OS / RootBase  
**Status:** Active component  
**Inspiration:** ZeroClaw architecture  
**Last confirmed:** 2026-08-09

---

## What Molt Is

Molt is the recursive self-improvement engine inside RootBase. The name is biological: molting is the shedding of an outer layer so something can emerge larger and structurally improved. Molt does this to code, agents, and pipelines — not as a one-time refactor, but as a continuous recursive loop.

It is ZeroClaw-inspired. ZeroClaw is the zero-tolerance audit and extraction layer in the OutClaw ecosystem. Molt takes the recursive examination pattern from that lineage and turns it inward — instead of auditing external citations and claims for fraud, Molt audits and improves the system's own components.

---

## What Molt Does

```
COMPONENT (current state)
        │
        ▼
MOLT EXAMINES (what is this, what does it do, is it optimal)
        │
        ▼
IMPROVEMENT VECTOR (what should it become)
        │
        ▼
RECURSIVE APPLICATION (apply improvement, then examine the result)
        │
        ▼
COMPONENT (next generation)
        │
        └──────────────────► MOLT (loop)
```

The key property is **recursion** — Molt applies improvement passes and then examines those results for the next pass. It does not terminate on a fixed schedule. It terminates when the system decides the component has reached the target state, or when Mrs. Higgins issues a SHIP signal.

---

## What Molt Is Not

- Molt is **not a test runner**. It does not assert pass/fail against a spec.
- Molt is **not a build system**. It does not compile or package.
- Molt is **not a code review tool**. It does not produce comments for humans.
- Molt is **not Ship-or-Skip**. Ship-or-Skip scores a project and issues a SHIP/SKIP verdict. Molt improves a component before it ever reaches Ship-or-Skip.

---

## Relationship to Other Components

| Component | Relationship |
|---|---|
| ZeroClaw | Inspiration architecture — Molt inherits the recursive examination pattern |
| Ship-or-Skip | Downstream — Molt prepares a component; Ship-or-Skip scores it |
| Mrs. Higgins | Molt reports to Higgins; SHIP/HOLD/KILL decisions are Higgins's, not Molt's |
| NAT | Molt's improvement passes should be NAT-snapped — each pass is a semantic state transition |
| Anchor (Puter) | Molt may use Puter inference as part of improvement reasoning |

---

## For Copilot

**Do not conflate Molt with Ship-or-Skip.** They operate at different stages and on different objects. Molt improves; Ship-or-Skip evaluates. A component goes through Molt before it faces Ship-or-Skip. If you find code that does both in one loop, that is a boundary violation and should be flagged, not reproduced.

**Do not implement a fixed improvement rubric for Molt.** The improvement vector is contextual. Molt examines what a component is and what it should be in context — it does not apply a generic "clean code" checklist.

*Last updated: 2026-08-09 · Claude Sonnet 4.6*
