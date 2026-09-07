# ENDEMPTS PRIVATE BRIDGE — Phase 1 Complete
## nat, whorl, three-voice execution — extracted from Whorl and NatHub

**Sources**:
- BleakNarratives/Whorl (public, Python)
- BleakNarratives/NatHub (public, Python)
- BleakNarratives/mrs-higgins (public, Python)

---

## PART I: WHORL — The Mirror + Mouth Architecture

**File**: BleakNarratives/Whorl/README.md  
**Type**: Agentic programming language project

### Module: hotseat (Three-Voice Stress Test)

**Whorl/README.md lines 16-16**:

    | `hotseat` | Three-voice idea stress-test (Audrey, Claib, Vertical AI). |

**Implementation**: BleakNarratives/Whorl/whorl/hotseat/ (module structure present)

### The Bearing System (Vector/Trajectory)

**Whorl/README.md lines 88-98**:

    Agents carry a capability vector instead of boolean permissions:

    x   — lateral scope   (0=local → 3=global)
    y   — depth           (0=surface → 3=strategy)
    z   — execution power (0=read-only → 3=deploy)
    cw  — can escalate    (hand off to higher agent)
    ccw — can delegate    (spawn sub-agents)

**Key finding**: This is the "vector bearing" and "rotational direction".
- `x, y, z` = 3D capability vector (spatial/power coordinates)
- `cw, ccw` = escalation/delegation (rotational symmetry: clockwise/counterclockwise)

### Intent Parsing: MindaIntent → Signal Loom

**File**: BleakNarratives/Whorl/demo_intent_compare.py

**Lines 221-248** (run_whorl function):

    def run_whorl(dump: str) -> Dict:
        """Whorl pipeline: parse -> IR -> signals -> bounded plan."""
        intent = parse_intent(dump)          # ← MindaIntent parsing
        signals = _intent_to_signals(intent) # ← Signal Loom signals
        plan = _plan_from_signals(signals)   # ← bounded intervention plan
        return {
            "side": "whorl",
            "intent": intent,
            "signals": signals,
            "plan": plan,
        }

**Mechanism**:
1. `parse_intent(dump)` — chaotic text → structured IR (MindaIntent)
2. `_intent_to_signals(intent)` — deterministic mapping to Signal Loom
3. `_plan_from_signals(signals)` — rank by severity, bound to top 5

### Nostr as Nervous System

**Whorl/README.md lines 100-106**:

    Scouts publish intel to a relay.
    Hotseat subscribes and reacts.
    Forge listens for validated signals.
    The deployer watches for commands.
    No central server. Swarm reroutes on relay failure.

---

## PART II: NATHUB — Natural Language Hub (Execution Orchestrator)

**File**: BleakNarratives/NatHub/nathub.py (28,786 bytes)

### Purpose

**README.md lines 1-3**:

    Canonical conversational shell. The nerve system. Ground upward.

### Four Execution Modes

**nathub.py lines 339-391**:

1. **molt_spawn** — Spawn agent cycle, query, return result
2. **firefly_scout** — Dispatch aFirefly scout, capture output  
3. **cron_add/sync** — Wire jobs to system crontab
4. **query** — Model invocation (OpenRouter → Groq → Ollama)

### Engine Room Bus Integration

**nathub.py lines 448-471**:

    def handle_bus_message(msg: dict) -> None:
        mtype = msg.get("type", "")
        if mtype in JANE_TYPES and BUS_AVAILABLE:
            prompt = _extract_prompt(msg.get("payload", {}))
            reply = query(prompt)
            BUS.send(sender, {"reply": reply}, message_type="jane_reply")

**Pattern**: Intent on bus → NatHub.query() → reply back on bus (state via messaging)

---

## PART III: nat — Version/State Tracking

**File**: BleakNarratives/NatHub/nathub_core.txt (10,893 bytes)

### Component 1: Scout (Intel Ingestion)

**Lines 1-93**:

    def scrape_ui(target):
        return {
            "colors": {"primary": "#0051A8", "secondary": "#F7F7F7"},
            "fonts": {"primary": "Roboto, sans-serif"},
            "layout": {"grid": "12-col"},
            "buttons": 5
        }
    # Returns encrypted JSON to {target}_scout.json.enc

**State is**: structured (JSON), protected (Fernet encryption), versioned (DB timestamp)

### Component 2: FireWarden (State Persistence)

**Lines 95-197**:

    def run_scout(target, simulate=False):
        cmd = ['python', 'scout.py', '--target=' + target]
        subprocess.run(cmd)
        
        # FireWarden decrypts and stores to modmind.db
        encrypted_data = read_file(f'{target}_scout.json.enc')
        scout_data = cipher.decrypt(encrypted_data)
        
        conn = sqlite3.connect('modmind.db')
        c.execute("INSERT INTO scouts (target, data) VALUES (?, ?)", 
                  (target, json.dumps(scout_data)))
        conn.commit()

**nat mechanism**:
1. Encrypted state snapshots (scout output)
2. Structured DB persistence (modmind.db)
3. Versioning via timestamps (CURRENT_TIMESTAMP)

### nat as Semantic Version (DNA_TAG)

**nathub.py lines 1-7**:

    [DNA_TAG]
    ORIGIN: Moto4_A9 → Crostini-Chromebook
    PILLAR: valet_concierge → rootbase-engine-room
    PATH: nathub.py
    LAST_SYNC: 2026-08-23T00:00:00Z
    [/DNA_TAG]

**Implication**: nat tracks lineage (origin, pillar, sync-time), not just state snapshots.

---

## PART IV: Three-Voice Execution (hotseat)

**File**: BleakNarratives/Whorl/README.md line 16

### Three Personas

1. **Audrey** — (role/function unknown)
2. **Claib** — (role/function unknown)
3. **Vertical AI** — decision/arbitration

### Mechanism: Intent → Three Perspectives → Unified Plan

**demo_intent_compare.py lines 200-218**:

    def _plan_from_signals(signals: List[Dict]) -> List[Dict]:
        sev_rank = {
            s: i for i, s in enumerate(
                ["informational", "low", "moderate", "high", "critical"]
            )
        }
        ranked = sorted(signals, 
                       key=lambda s: -sev_rank.get(s.get("severity", "low"), 0))
        plan = []
        for i, s in enumerate(ranked[:5], 1):
            plan.append({
                "order": i,
                "category": s.get("category", "workflow"),
                "severity": s.get("severity", "low"),
                "action": s.get("detail", ""),
                "bounded": True,
            })
        return plan

**Pattern**: 
- Input (dump) → parsed
- Three-voice analysis (hotseat: Audrey, Claib, Vertical AI)
- Bounded plan (top 5 by severity)
- Single output (no trace of intermediate voices)

---

## PART V: Cross-System Integration

### State Flow

    User intent (natural language)
        ↓
    NatHub.query()
        ↓
    Whorl.parse_intent() (MindaIntent IR)
        ↓
    hotseat (3-voice: Audrey, Claib, Vertical AI)
        ↓
    Signal Loom (urgency, constraints, paths)
        ↓
    Bounded plan (top 5 by severity)
        ↓
    FireWarden (encrypt, store to nat DB)
        ↓
    modmind.db (version via CURRENT_TIMESTAMP + DNA_TAG)

### nat Schema

```sql
CREATE TABLE scouts (
    id INTEGER PRIMARY KEY,
    target TEXT,
    data TEXT,  -- JSON string
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE deploys (
    id INTEGER PRIMARY KEY,
    target TEXT,
    status TEXT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

### Bearing System (Vector Trajectory)

**Whorl/README.md lines 88-98** (restatement):

    x   — lateral scope   (0=local → 3=global)
    y   — depth           (0=surface → 3=strategy)
    z   — execution power (0=read-only → 3=deploy)
    cw  — can escalate    (hand off to higher agent)
    ccw — can delegate    (spawn sub-agents)

**Matches**: "vector bearing" + "rotational direction" (documented independently)

---

## PART VI: EXACT EXTRACTION TABLE

| Concept | File | Symbol | Lines |
|---------|------|--------|-------|
| whorl bearing | Whorl/README.md | Bearing system | 88-98 |
| hotseat | Whorl/README.md | Three-voice module | 16 |
| parse_intent | Whorl/demo_intent_compare.py | parse_intent() call | 225 |
| _intent_to_signals | Whorl/demo_intent_compare.py | function def | 158-197 |
| _plan_from_signals | Whorl/demo_intent_compare.py | function def | 200-218 |
| nat encryption | NatHub/nathub_core.txt | Fernet cipher | 106-110 |
| FireWarden | NatHub/nathub_core.txt | run_scout() | 121-151 |
| DNA_TAG | NatHub/nathub.py | tag block | 1-7 |
| molt_spawn | NatHub/nathub.py | function def | 339-351 |
| handle_bus_message | NatHub/nathub.py | function def | 448-471 |

---

## SUMMARY: The Endempts Stack

**Layer 1: Intent Input**
- NatHub conversational shell
- Natural language or bus message

**Layer 2: Intent Parsing**
- Whorl.tailor (MindaIntent parser)
- Chaotic text → structured IR

**Layer 3: Three-Voice Analysis**
- Whorl.hotseat (Audrey, Claib, Vertical AI)
- Stress-test from three perspectives
- Output: unified plan (no intermediate trace)

**Layer 4: Signal Correlation**
- Whorl.signal_loom (categorize/rank)
- Severity-based ordering

**Layer 5: Execution**
- NatHub.molt_spawn (agent cycle)
- NatHub.firefly_scout (intel)
- NatHub.cron_add (schedule)

**Layer 6: State Persistence (nat)**
- FireWarden (encrypt snapshots)
- modmind.db (SQLite, timestamp-versioned)
- DNA_TAG (lineage tracking)

**Layer 7: Distributed Coordination**
- Whorl.nostr (Nostr relays)
- integration_bus (RootBase router)

---

*Phase 1 complete: nat, whorl, hotseat, bearing system extracted with exact line numbers.*
