# ENDEMPTS EVIDENCE MAP — PHASE 0
## Existing Machinery That May Perform Intent/Execution/Observation Functions

**Status**: Partial excavation (mrs-higgins access denied, many repos empty or private)  
**Token Budget**: ~115K remaining  
**Constraint**: Preserving crime scene — no refactoring, no cleanup

---

## SURVEY SCOPE

Examined:
- OpenClaw-CLI-But-Better (primary site)
- hotseat (dormant)
- Automation-DNA (empty)
- motherbrain (skeleton)
- Concierge (CLI framework)
- bleak-core-toolbox (access denied)
- modmind-shell (access denied)
- askhole-cli (access denied)
- claude-live-wrapper (access denied)

Not examined (blocked by access):
- mrs-higgins (private, 143 KB) — DEVICE-BLOCKED
- Multiple CLI wrappers and integrations

---

## PART I: INTENT REPRESENTATION

### Evidence 1: Data Attributes as Intent Specification
**File**: openclaw_dashboard.html (lines 215-218)  
**Mechanism**:

    <a href="#" class="active" data-section="overview">Overview</a>
    <a href="#" data-section="analytics">Analytics</a>
    <a href="#" data-section="reports">Reports</a>
    <a href="#" data-section="settings">Settings</a>

**Function**: Intent is encoded as a semantic label in DOM attributes  
**Key**: `data-section` = target state name  
**Pattern**: Intent is declarative, not imperative

**Assessment**: 
- ✅ Intent representation exists
- ✅ Intent is semantic (named, not indexed)
- ⚠️ Intent has no preconditions/guards
- ⚠️ Intent has no routing metadata

---

### Evidence 2: Named State Slots
**File**: openclaw_dashboard.html (lines 233, 239, 245, 251)  
**Mechanism**:

    <p class="data-display" id="activeCases">Loading...</p>
    <p class="data-display" id="flaggedDocs">Loading...</p>
    <p class="data-display" id="processingQueue">Loading...</p>
    <p class="data-display" id="userActivity">Loading...</p>

**Function**: Intent targets are defined as empty state slots  
**Key**: Each slot waits for a value  
**Pattern**: State shape is pre-declared; content is populated later

**Assessment**:
- ✅ State slots are named and semantic
- ✅ Slots are initialized in a known state ("Loading...")
- ⚠️ No versioning of state values
- ⚠️ No history/trace of state transitions

---

### Evidence 3: Command Dispatcher
**File**: Concierge/concierge (lines 16-26)  
**Mechanism**:

    case "$1" in
      "email") email_setter "${@:2}" ;;
      "apikey") api_key_grabber "${@:2}" ;;
      "account") echo "[Concierge] Account module not yet implemented." ;;
      "config") config_fixer "${@:2}" ;;
      "hook") ai_tool_hook "${@:2}" ;;
      *)
        echo "$(date): Unknown command '$1'" >> "$CONFIG_DIR/unknowns.log"
        ;;
    esac

**Function**: Intent is a command string dispatched to handlers  
**Key**: Each command routes to a module  
**Pattern**: Semantic routing based on command name

**Assessment**:
- ✅ Intent dispatch mechanism exists
- ✅ Unknown intents are logged (observation)
- ✅ Modular handlers (email_setter, config_fixer, etc.)
- ⚠️ No feedback from handlers to dispatcher
- ⚠️ No transaction/state tracking

---

## PART II: SEMANTIC ROUTING

### Evidence 1: Section Routing in Dashboard
**File**: openclaw_dashboard.html (lines 326-348)  
**Mechanism**:

    navLinks.forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const targetSectionId = e.target.dataset.section;

            navLinks.forEach(nav => nav.classList.remove('active'));
            e.target.classList.add('active');

            sections.forEach(section => {
                if (section.id === targetSectionId) {
                    section.style.display = 'block';
                } else {
                    section.style.display = 'none';
                }
            });

**Function**: Routes user intent (click on nav link) to correct section display  
**Key**: Matching `data-section` value to section `id`  
**Pattern**: Semantic matching (name-based routing)

**Assessment**:
- ✅ Semantic routing (not index-based)
- ✅ Routing is bidirectional (link updates, section visibility updates)
- ✅ State is synchronized across UI
- ⚠️ Routing has no error handling
- ⚠️ No routing audit trail

---

### Evidence 2: Command Routing in Concierge
**File**: Concierge/concierge (line 16)  
**Mechanism**:

    case "$1" in
      "email") ... ;;
      "apikey") ... ;;
      "config") ... ;;
      "hook") ... ;;
    esac

**Function**: Routes command string to correct module  
**Key**: Exact string matching  
**Pattern**: Semantic dispatch

**Assessment**:
- ✅ Semantic command routing
- ✅ Unknown commands logged
- ⚠️ No wildcards or pattern matching
- ⚠️ Case expression is static (not dynamic)

---

### Evidence 3: Module Structure
**File**: Concierge/concierge (lines 6-8, 11-13)  
**Mechanism**:

    source "$CONFIG_DIR/modules/email_setter.sh" 2>/dev/null || true
    source "$CONFIG_DIR/modules/ai_tool_hook.sh" 2>/dev/null || true
    source "$CONFIG_DIR/modules/config_fixer.sh" 2>/dev/null || true

    api_key_grabber() {
      python3 "$CONFIG_DIR/modules/api_key_grabber.py" "$@"
    }

**Function**: Modular routing to polyglot handlers (bash + Python)  
**Key**: Modules can be swapped by replacing files  
**Pattern**: Plugin architecture via file sourcing

**Assessment**:
- ✅ Polyglot execution (bash + Python)
- ✅ Modules are swappable
- ✅ Silent failure mode (|| true)
- ⚠️ No metadata about module capabilities
- ⚠️ No module versioning

---

## PART III: AGENT DELEGATION / EXECUTION

### Evidence 1: Asynchronous State Initialization
**File**: openclaw_dashboard.html (lines 351-357)  
**Mechanism**:

    setTimeout(() => {
        document.getElementById('activeCases').textContent = '12';
        document.getElementById('flaggedDocs').textContent = '5';
        document.getElementById('processingQueue').textContent = '27';
        document.getElementById('userActivity').textContent = 'High';
    }, 1500);

**Function**: Delegate initial state population to async handler  
**Key**: State update happens after 1.5s delay  
**Pattern**: Fire-and-forget population

**Assessment**:
- ✅ Asynchronous execution exists
- ✅ State is populated independently
- ⚠️ No error handling if population fails
- ⚠️ No feedback to user that population is complete
- ⚠️ Hardcoded values (not fetched)

---

### Evidence 2: Handler Delegation
**File**: Concierge/concierge (line 12)  
**Mechanism**:

    api_key_grabber() {
      python3 "$CONFIG_DIR/modules/api_key_grabber.py" "$@"
    }

**Function**: Delegate command to external Python process  
**Key**: Subprocess invocation with passthrough arguments  
**Pattern**: Handler delegation

**Assessment**:
- ✅ Process delegation exists
- ✅ Arguments passed through
- ⚠️ No return value capture
- ⚠️ No error/exit code handling
- ⚠️ No stdout/stderr routing

---

### Evidence 3: Module Loading
**File**: Concierge/concierge (lines 6-8)  
**Mechanism**:

    source "$CONFIG_DIR/modules/email_setter.sh" 2>/dev/null || true
    source "$CONFIG_DIR/modules/ai_tool_hook.sh" 2>/dev/null || true
    source "$CONFIG_DIR/modules/config_fixer.sh" 2>/dev/null || true

**Function**: Load handlers at startup (shell sourcing)  
**Key**: Handlers are bash functions after sourcing  
**Pattern**: Dynamic handler registration

**Assessment**:
- ✅ Dynamic module loading exists
- ✅ Graceful failure (2>/dev/null)
- ⚠️ Modules are loaded every invocation (not cached)
- ⚠️ No dependency resolution
- ⚠️ No conflict detection

---

## PART IV: OBSERVATION / EVIDENCE

### Evidence 1: Rendering as Observation
**File**: openclaw_dashboard.html (lines 334-340)  
**Mechanism**:

    sections.forEach(section => {
        if (section.id === targetSectionId) {
            section.style.display = 'block';
        } else {
            section.style.display = 'none';
        }
    });

**Function**: System observes state by rendering visible content  
**Key**: Display visibility = state existence  
**Pattern**: Observation through rendering

**Assessment**:
- ✅ Observation mechanism exists
- ✅ Reality = what is rendered
- ✅ DOM reflects current state
- ⚠️ State is ephemeral (reset on page reload)
- ⚠️ No state snapshot/persistence

---

### Evidence 2: Logging as Observation
**File**: Concierge/concierge (line 23)  
**Mechanism**:

    echo "$(date): Unknown command '$1'" >> "$CONFIG_DIR/unknowns.log"

**Function**: Observe unknown intents by logging  
**Key**: Failures are recorded  
**Pattern**: Negative evidence collection

**Assessment**:
- ✅ Observation of unhandled cases exists
- ✅ Timestamp recorded
- ✅ Centralized log file
- ⚠️ Only logs unknowns, not successes
- ⚠️ No log rotation/retention policy
- ⚠️ No structured format (plain text)

---

### Evidence 3: Active Class Tracking
**File**: openclaw_dashboard.html (lines 331-332)  
**Mechanism**:

    navLinks.forEach(nav => nav.classList.remove('active'));
    e.target.classList.add('active');

**Function**: Observe which section is "current" via active class  
**Key**: Class membership = state marker  
**Pattern**: State observation through DOM class

**Assessment**:
- ✅ State is observable through DOM
- ✅ Single active state maintained
- ⚠️ State is UI-only (not persisted)
- ⚠️ No audit trail of state changes

---

## PART V: STATE / HISTORY

### Evidence 1: Implicit State Machine
**File**: openclaw_dashboard.html (lines 334-340)  
**Mechanism**:

    Possible states:
    - displaySection("overview") → section#overview visible, others hidden
    - displaySection("analytics") → section#analytics visible, others hidden
    - displaySection("reports") → section#reports visible, others hidden
    - displaySection("settings") → section#settings visible, others hidden

**Function**: State machine with 4 possible states  
**Key**: Discrete, non-overlapping states  
**Pattern**: Simple state machine (no compound states)

**Assessment**:
- ✅ State machine exists (implicit)
- ✅ States are mutually exclusive
- ✅ Transitions are well-defined
- ⚠️ No state history
- ⚠️ No ability to revert state
- ⚠️ No state validation

---

### Evidence 2: Loading State
**File**: openclaw_dashboard.html (lines 233, 239, 245, 251)  
**Mechanism**:

    <p class="data-display" id="activeCases">Loading...</p>

**Function**: Initial state represents "awaiting data"  
**Key**: "Loading..." is a transient state  
**Pattern**: Progress indication

**Assessment**:
- ✅ Intermediate states exist
- ✅ User sees loading state
- ⚠️ No way to detect load failure
- ⚠️ No timeout/abort mechanism
- ⚠️ No retry logic

---

### Evidence 3: Sidebar State
**File**: openclaw_dashboard.html (lines 309-318, 320-324)  
**Mechanism**:

    if (window.innerWidth > 768) {
        sidebar.classList.remove('hidden');
    } else {
        sidebar.classList.add('hidden');
    }

    sidebarToggle.addEventListener('click', () => {
        sidebar.classList.toggle('hidden');
    });

**Function**: Sidebar has state (hidden/shown) that persists across interactions  
**Key**: State depends on screen size AND user toggle  
**Pattern**: Compound state (automatic + manual)

**Assessment**:
- ✅ Compound state exists
- ✅ State depends on multiple inputs
- ⚠️ State is not persisted across page reloads
- ⚠️ No state versioning
- ⚠️ No conflict resolution between automatic/manual

---

## PART VI: DECOMPILATION / PARSING

### DEVICE-BLOCKED
No evidence of parsing/decompilation in accessible repositories.

**Likely locations** (unverified):
- mrs-higgins (private, access denied)
- bleak-core-toolbox (access denied)
- askhole-cli (access denied)

**Hypothesis**: Parsing machinery exists in private repos

---

## PART VII: RECOMPILATION / CODE GENERATION

### Evidence 1: Dynamic Module Loading
**File**: Concierge/concierge (lines 6-8)  
**Mechanism**:

    source "$CONFIG_DIR/modules/email_setter.sh" 2>/dev/null || true

**Function**: Modules can be replaced without recompiling main script  
**Key**: Runtime behavior changes via file replacement  
**Pattern**: Soft code generation

**Assessment**:
- ✅ Runtime code swapping exists
- ✅ No rebuild required
- ⚠️ No validation of module format
- ⚠️ No versioning of modules

---

### DEVICE-BLOCKED
No evidence of AST manipulation or actual code generation.

**Hypothesis**: Code generation exists in mrs-higgins or bleak-core-toolbox (private)

---

## PART VIII: CROSS-LANGUAGE TRANSLATION

### Evidence 1: Polyglot Handler System
**File**: Concierge/concierge (lines 6-8, 11-13)  
**Mechanism**:

    # Bash handlers
    source "$CONFIG_DIR/modules/email_setter.sh" 2>/dev/null || true

    # Python handlers
    api_key_grabber() {
      python3 "$CONFIG_DIR/modules/api_key_grabber.py" "$@"
    }

**Function**: Single CLI interface wraps both Bash and Python implementations  
**Key**: Command routing is language-agnostic  
**Pattern**: Polyglot façade

**Assessment**:
- ✅ Cross-language abstraction exists
- ✅ Handlers are swappable by language
- ⚠️ No semantic bridge between languages
- ⚠️ Return values not normalized
- ⚠️ Error formats may differ between languages

---

### DEVICE-BLOCKED
No evidence of actual translation between languages (AST → AST).

**Hypothesis**: Translation machinery in mrs-higgins (private)

---

## PART IX: VECTOR / TRAJECTORY / FEEDBACK CONCEPTS

### Evidence 1: Section Navigation as Path
**File**: openclaw_dashboard.html (lines 215-218)  
**Mechanism**:

    Overview → Analytics → Reports → Settings

**Function**: Navigation is sequential (sidebar list order)  
**Key**: Implied trajectory through sections  
**Pattern**: Path-like state traversal

**Assessment**:
- ✅ Sequential navigation exists
- ⚠️ No non-linear paths allowed
- ⚠️ No state return (can't undo)
- ⚠️ No trajectory history

---

### Evidence 2: Time-Based State Transition
**File**: openclaw_dashboard.html (lines 351-357)  
**Mechanism**:

    setTimeout(() => { ... }, 1500);

**Function**: State changes after fixed time delay  
**Key**: Trajectory has temporal dimension  
**Pattern**: Time-driven transition

**Assessment**:
- ✅ Temporal progression exists
- ⚠️ Fixed delay (not adaptive)
- ⚠️ No feedback during transition
- ⚠️ No cancellation mechanism

---

### DEVICE-BLOCKED
No evidence of vector fields, rotation, or bearing concepts.

**Hypothesis**: These concepts (from claude_does_socrates.txt) may exist in:
- nat version tracking (unknown location)
- whorl mechanism (unknown location)
- mrs-higgins (private, access denied)

---

## PART X: GATEKEEPER / AUTHORITY PATTERNS

### Evidence 1: Silent Failure Mode
**File**: Concierge/concierge (line 6)  
**Mechanism**:

    source "$CONFIG_DIR/modules/email_setter.sh" 2>/dev/null || true

**Function**: Missing modules don't crash system  
**Key**: Failure is absorbed silently  
**Pattern**: Gatekeeper that allows degradation

**Assessment**:
- ✅ Resilience pattern exists
- ✅ System continues on missing modules
- ⚠️ User is not informed of degradation
- ⚠️ No fallback offered

---

### Evidence 2: Unknown Command Logging
**File**: Concierge/concierge (line 23)  
**Mechanism**:

    echo "$(date): Unknown command '$1'" >> "$CONFIG_DIR/unknowns.log"

**Function**: Unauthorized/unknown commands are recorded  
**Key**: Authority boundary is enforced (unknown = rejected)  
**Pattern**: Audit of rejected commands

**Assessment**:
- ✅ Authority enforcement exists
- ✅ Boundary is clear (known vs. unknown)
- ⚠️ Rejection is silent (user gets no feedback)
- ⚠️ Log is not real-time (batch write)

---

## PART XI: MISSING EVIDENCE

### Not Found (but Expected)

1. **nat version tracking**
   - Not visible in accessible repos
   - DEVICE-BLOCKED (likely in mrs-higgins)

2. **whorl mechanism** (mirror + mouth)
   - No code implementing identity reflection
   - No bidirectional traversal mechanism
   - DEVICE-BLOCKED (likely in mrs-higgins)

3. **Three-persona orchestration**
   - hotseat repo exists but only contains LICENSE
   - Implementation not visible
   - DEVICE-BLOCKED

4. **Intent → Mechanism binding**
   - Intent is declared (data-section attributes)
   - Mechanism exists (navLinks click handler)
   - **Bridge is missing** — buttons have intent but no mechanism
   - openclaw_dashboard.html line 235: "View Cases" button has no onclick/handler

5. **State persistence**
   - State is ephemeral (DOM-only)
   - No localStorage or database backing
   - Reloading page resets everything

6. **Asynchronous error handling**
   - setTimeout (line 351) has no error callback
   - No way to detect if state population fails
   - No retry mechanism

---

## SUMMARY: WHAT HAS BEEN ACCIDENTALLY BUILT

The following machinery exists and performs partial functions:

| Function | Evidence | File | Status |
|----------|----------|------|--------|
| Intent representation | Semantic data attributes | openclaw_dashboard.html:215-218 | ✅ Working |
| Semantic routing | Section dispatch via data-section | openclaw_dashboard.html:326-348 | ✅ Working |
| Command dispatch | Case statement router | Concierge/concierge:16-26 | ✅ Working |
| Module delegation | Handler invocation | Concierge/concierge:11-13 | ✅ Working |
| Polyglot execution | Bash + Python mix | Concierge/concierge:6-13 | ✅ Working |
| Observation via rendering | DOM visibility = state | openclaw_dashboard.html:334-340 | ✅ Working |
| Observation via logging | Unknown commands logged | Concierge/concierge:23 | ✅ Working |
| State machine (implicit) | 4-state section navigation | openclaw_dashboard.html:334-340 | ✅ Working |
| Async state population | setTimeout state injection | openclaw_dashboard.html:351-357 | ⚠️ Incomplete |
| Gatekeeper pattern | Silent failure + logging | Concierge/concierge:6-8, 23 | ⚠️ Minimal |
| Cross-language abstraction | Bash/Python wrapper | Concierge/concierge | ⚠️ Minimal |
| Intent→Mechanism binding | **MISSING** | openclaw_dashboard.html | ❌ Not built |
| State persistence | **MISSING** | — | ❌ Not built |
| Error handling | **MISSING** | — | ❌ Not built |
| Vector/bearing concepts | **MISSING** | — | ❌ Not built |

---

## REMAINING QUESTIONS

To complete the Evidence Map, answers needed for:

1. **What fills mrs-higgins (143 KB)?**
   - Likely contains: nat, whorl, parsing, code generation
   - Status: DEVICE-BLOCKED (private repo)

2. **What is in hotseat beyond LICENSE?**
   - Likely contains: three-persona implementation
   - Status: DEVICE-BLOCKED (dormant repo with empty commits?)

3. **What is nat mechanism?**
   - Referenced in briefing as version/state tracker
   - Status: DEVICE-BLOCKED (not found)

4. **What is whorl mechanism?**
   - Referenced as mirror + mouth architecture
   - Status: DEVICE-BLOCKED (not found)

5. **How does intent bind to mechanism?**
   - Dashboard declares intent but buttons are orphaned
   - Status: PARTIAL (infrastructure exists but not wired)

---

*End of Evidence Map*
