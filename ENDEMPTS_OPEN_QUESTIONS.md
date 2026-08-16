# ENDEMPTS OPEN QUESTIONS — PHASE 0
## Critical Unknowns That Block Further Excavation

---

## QUESTION 1: What is "nat"?

**Status**: Not found in accessible code  
**References**: 
- claude_does_socrates.txt: "Treat nat as the project's semantic version/state mechanism."
- "Do NOT assume Git is the source of truth. Discover how nat actually works from the repository."

**Possible Interpretations**:
- A versioning system that exists parallel to Git commits
- A state-tracking mechanism (not just code versioning)
- A semantic snapshot identifier (capturing intent, not just files)
- Stored in mrs-higgins (private, inaccessible)

**Why It Matters**:
- If nat tracks semantic state, it may be THE invariant mechanism
- Without understanding nat, the "truth" of the system is ambiguous
- Git history alone may be insufficient to reconstruct intent

**Must Determine**:
- Where is nat stored/defined?
- How does it differ from Git commit hashes?
- Is it incremental or snapshot-based?
- Who/what updates it?

---

## QUESTION 2: What does "whorl" actually implement?

**Status**: Conceptually described but not found in code  
**References**:
- claude_does_socrates.txt: "mirror + table with a hole"
- "Mirror — the identity surface. The hole is the Kirby mouth."
- "One you look into. One you pass through."

**Literal Evidence**:
- `endempts/` directory exists but is empty
- No Python module named `whorl` visible
- No architecture matching "mirror/mouth" description found

**Possible Interpretations**:
1. **Whorl as introspection mechanism**
   - Mirror = system inspecting its own invariant core
   - Mouth = bidirectional interface for ingestion/output
   - Would explain: "identity surface" + "threshold"

2. **Whorl as runtime protocol**
   - Could be the execution model that hasn't been implemented yet
   - Could be present in mrs-higgins (private)

3. **Whorl as metaphor, not code**
   - Describes how Endempts should operate, not a concrete component
   - Implementation details TBD

**Must Determine**:
- Is whorl an implemented component or a design target?
- Where is whorl code (if it exists)?
- Does whorl explain the "helical runtime" mentioned in the briefing?
- How does whorl relate to the three personas in hotseat?

---

## QUESTION 3: How do the three personas in hotseat manifest?

**Status**: Described but unexplained  
**Reference**: hotseat repo description: "3 personas. 1 idea. No survivors."

**What We Know**:
- Exactly three (not N, not 1)
- Convergent outcome (1 idea)
- No lingering state (No survivors)

**Possible Interpretations**:
1. **Three execution roles**
   - Persona A = receiver/listener
   - Persona B = processor/transformer
   - Persona C = sender/output
   - Outcome: merged state/action

2. **Three temporal modes**
   - Persona A = plan/intent phase
   - Persona B = execution phase
   - Persona C = observation/snapshot phase
   - Outcome: single snapshot state

3. **Three authority layers**
   - Persona A = user intent
   - Persona B = gatekeeper (mrs-higgins) validation
   - Persona C = system state
   - Outcome: blessed_state

4. **Three semantic interpretations**
   - Different ways of reading the same data
   - All collapse to one canonical view
   - No trace of intermediate interpretations

**Why It Matters**:
- If personas are execution modes, this explains the "separated intent/mechanism" invariant
- If personas represent phases, this may explain the discrete state transitions
- This could be the core architectural pattern

**Must Determine**:
- What are the three personas, exactly?
- How do they interact?
- Why does only one outcome survive?
- Is this pattern present in other repos (OpenClaw, Automation-DNA)?

---

## QUESTION 4: Why is mrs-higgins private and what does it contain?

**Status**: Access denied  
**Evidence**:
- 143 KB of Python code
- Most active repo (updated 8 days ago)
- Only private repo in ecosystem
- Described as: "She doesn't take shit. None..."

**Possible Functions**:
1. **Central validation layer**
   - Filters all state before it becomes real
   - Implements gatekeeper pattern
   - Explains why it must be isolated

2. **Implementation of nat**
   - Tracking semantic state/versioning
   - Maintaining source-of-truth separate from Git

3. **Implementation of whorl**
   - The mirror/mouth mechanism
   - The reflection/introspection system

4. **The three-persona orchestrator**
   - Manages how hotseat personas interact
   - Merges outputs into single outcome

5. **All of the above**
   - Central hub for all core mechanisms

**Why It Matters**:
- Access to mrs-higgins would answer at least 3 other questions
- Currently a black box
- Could contain contradictions with observed patterns

**Must Determine**:
- Who has access and why?
- What is the privacy boundary protecting?
- Can/should access be granted for this excavation?
- Does the architecture depend on mrs-higgins being private?

---

## QUESTION 5: What fills the empty containers?

**Status**: Structural vessels exist, content does not  
**Evidence**:
- Automation-DNA: named (2026-04-28), never populated
- endempts/: seeded (2026-08-10), never populated

**Possible Interpretations**:
1. **Still under construction**
   - Waiting for implementation phase
   - Schema declared, code TBD

2. **Designed to be populated by runtime behavior**
   - Don't fill these by hand
   - System generates content
   - Content = captured state/snapshots

3. **Semantic containers for intent**
   - Names are the specification
   - Contents would be the execution trace
   - Not meant to be pre-populated

4. **Evidence of failed experiments**
   - Declared then abandoned
   - Should be treated as obsolete

**Why It Matters**:
- Determines whether endempts/ is a design target or archive
- If still active, this is where implementation should go
- If obsolete, may indicate architectural pivots

**Must Determine**:
- Are Automation-DNA and endempts/ active or dormant?
- What was intended to populate them?
- Should Phase 1 fill these, or create new structures?
- Do they represent the final form or abandoned attempts?

---

## QUESTION 6: What is the relationship between intent and mechanism?

**Status**: Observed as separated, but connection unclear  
**Evidence**:
- Dashboard buttons say "View Cases" but don't route anywhere
- Nav links drive state changes, not action buttons
- Button intent is orphaned from execution path

**Possible Interpretations**:
1. **Two-layer architecture**
   - Layer 1: Intent declaration (what user wants to do)
   - Layer 2: Mechanism routing (how it actually happens)
   - Layers can be independently updated

2. **Three-persona reflection of this split**
   - Persona A: intent
   - Persona B: mechanism
   - Persona C: outcome
   - They never directly touch

3. **Whorl mechanism**
   - Intent goes through mirror (reflection)
   - Reflected intent passes through mouth
   - Mechanism consumes reflected intent, produces action

**Why It Matters**:
- If this separation is fundamental, architecture must preserve it
- Explains why buttons don't work (intent/mechanism not yet connected)
- May explain why implementation is deferred (template exists, binding doesn't)

**Must Determine**:
- Is this separation intentional or incomplete?
- How should intent bind to mechanism?
- Is this where the three personas become relevant?
- Does nat track the mapping between intent and mechanism?

---

## QUESTION 7: How does "vector bearing" and "rotational direction" manifest?

**Status**: Mentioned but not observed  
**Reference**: claude_does_socrates.txt: "intent and execution may be represented through rotational direction, speed, vector bearing, state transition"

**Possible Interpretations**:
1. **Metaphorical (not literal code)**
   - "Direction" = state transition path
   - "Speed" = frequency/rate of state changes
   - "Vector bearing" = which persona handles which transition

2. **Data structure**
   - State transitions encoded with direction/speed/bearing
   - System navigates state space as helical path
   - Not yet implemented

3. **Visual representation**
   - Dashboard should show directional flow
   - Not yet rendered
   - Only placeholder text in openclaw_dashboard.html

**Why It Matters**:
- If literal, this changes how state is modeled
- If metaphorical, helps interpret the separation of intent/mechanism
- May be key to understanding "agentic helical runtime"

**Must Determine**:
- Is this implemented anywhere?
- Is it a target for future implementation?
- How does it relate to persona transitions?
- Should Phase 1 include this or defer it?

---

## QUESTION 8: What is the relationship between OpenClaw and Endempts?

**Status**: OpenClaw appears to be a vessel/demo, Endempts purpose unclear  
**Evidence**:
- OpenClaw repo created first (2026-04-19)
- Dashboard is a complete, functioning UI
- endempts/ directory added 3+ months later (2026-08-10)
- endempts description: "context seed"

**Possible Interpretations**:
1. **OpenClaw is the demo, endempts is the real system**
   - Dashboard = what users see
   - endempts/ = what actually runs
   - Decoupled for clarity/testing

2. **endempts is a module that should live elsewhere**
   - Currently in wrong repo by mistake
   - Should migrate to mrs-higgins or separate repo

3. **OpenClaw is the interface, endempts is the runtime**
   - OpenClaw: state representation (UI)
   - endempts: state execution (engine)
   - bidirectional flow through whorl

4. **They're unrelated artifacts**
   - OpenClaw abandoned in favor of Endempts
   - Kept for historical reference

**Why It Matters**:
- Determines where Phase 1 implementation should go
- Clarifies whether "OpenClaw" and "Endempts" are same project or different

**Must Determine**:
- Should endempts/ remain in OpenClaw-CLI-But-Better?
- Or should it move to its own repo?
- Is OpenClaw dashboard the frontend for endempts runtime?
- Or are they separate experiments?

---

## QUESTION 9: What does "Kirby mouth" and "Endempt" mean?

**Status**: Terminology defined but not grounded  
**References**:
- "Kirby mouth" = ingestion mechanism
- "Endempt" = not defined in any document
- "endempts" (plural) used in directory name

**Possible Interpretations**:

*Kirby*:
- Reference to Kirby (Nintendo character) who inhales/consumes
- System that consumes intent and produces state
- Relates to ingestion vs. output through whorl

*Endempt*:
- "Indentation" + "attempt"? (unlikely)
- "End" + "empt" = terminal/final container? (unlikely)
- "Endem-" = internal/within? + "pts" = points/snapshots? (guess)
- Acronym not yet decoded
- Possibly: "Execution-Network-Detailed-Emulation-Map-Points"? (pure speculation)

**Why It Matters**:
- If undefined, we're working blind
- Terminology shape the architecture (if Endempt means something specific, it affects design)

**Must Determine**:
- What does Endempt literally/originally mean?
- Why is it chosen over "Agent", "Engine", "Runtime", etc.?
- Is it an acronym or neologism?
- Does the definition constrain the architecture?

---

## QUESTION 10: Is this system constructible without access to mrs-higgins?

**Status**: Unknown  
**Implication**: May be a blocker for Phase 1

**Factors**:
- mrs-higgins is 143 KB (substantial)
- mrs-higgins is actively maintained (recent changes)
- mrs-higgins is intentionally private (deliberate isolation)
- All core unknowns may be answered by mrs-higgins

**If NO (can't build without it)**:
- Phase 1 must wait for access
- Or Phase 1 must be staged to avoid dependency

**If YES (can build in parallel)**:
- Phase 1 can proceed with observable patterns only
- Mrs-higgins can be integrated later
- Risk: architectural mismatch when integrated

**Must Determine**:
- Grant access to mrs-higgins?
- Proceed with Phase 1 assuming answers?
- Create Phase 1 as stand-alone experiment?
- Document all assumptions for later validation?

---

## CRITICAL PATH FOR PHASE 1

To proceed from Phase 0 to Phase 1, answers needed for:

**Blocking Issues**:
1. What is nat? (affects how state is tracked)
2. What does whorl implement? (affects core architecture)
3. Access to mrs-higgins? (affects completeness)

**High Priority**:
4. What are the three personas? (affects execution model)
5. What fills endempts/? (affects where code goes)

**Medium Priority**:
6. Intent/mechanism relationship (affects design philosophy)
7. Vector bearing model (affects state representation)

**Low Priority** (can work around):
8. OpenClaw/Endempts relationship (affects project layout)
9. Terminology definitions (affects naming conventions)
10. Constructibility assumptions (affects implementation order)

---

*End of Open Questions*
