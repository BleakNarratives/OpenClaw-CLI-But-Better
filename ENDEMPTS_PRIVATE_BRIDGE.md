# ENDEMPTS PRIVATE BRIDGE — Phase 0
## Extracted Evidence from mrs-higgins Public Repository

**Status**: mrs-higgins is now public. Full extraction complete.  
**Finding**: NAT, WHORL, and three-persona systems NOT FOUND in mrs-higgins source.  
**Mrs-higgins actual purpose**: Autonomous SaaS pipeline orchestration (passive income routing).

---

## CRITICAL DISCOVERY: mrs-higgins ≠ Endempts Architecture

**What was expected**:
- nat (version/state tracking mechanism)
- whorl (mirror + mouth identity reflection)
- Three-persona orchestration
- Parsing/code-generation machinery

**What was found**:
- Mrs. Higgins (autonomous SaaS pipeline router)
- Payment reconciliation system (Voltage Lightning API)
- Copywriting automation (Ollama-powered)
- Lead scouting (Fiverr/Upwork)
- Pipeline correlation engine (scoring)

**Implication**: mrs-higgins is a **USE CASE** of Endempts architecture, not the architecture itself.

---

## PART I: Mrs-Higgins as a System

### Purpose (from README.md)
**Lines 10-16**:

    A fully local, autonomous SaaS routing pipeline that runs on an Android phone.
    No cloud dependencies for the core loop. No VC. No team. Just the crew.

    It loads product packages, generates platform-specific listings, creates Lightning
    invoices, follows up on unpaid leads, reconciles payments, and tells you what's
    actually working — all from a single shell command.

### Architecture: The Crew Pattern

**Lines 22-32 (README.md)**:

    | Script | Role |
    |---|---|
    | front_desk_lady.py | Mrs. Higgins. Loads packages, routes to platforms, creates Voltage invoices. She ships. |
    | bookkeeper.py | Reconciles payment hashes against Voltage API. Produces income_summary.json. |
    | the_closer.py | Reads pending payments, fires Telegram follow-ups. Stateless, cron-friendly. |
    | copywriter.py | Ollama-powered copy generator. Writes platform-specific listings to copy_output/. |
    | scout.py | Watches Fiverr/Upwork for inbound leads matching your packages. |
    | the_ledger.py | Correlation engine. Scores every package+platform combo. Tells you what to keep doing. |
    | briefing.py | Morning terminal summary. Run this first. Tells you what needs your hands today. |
    | mrs_higgins.sh | Master launcher. Runs the full crew in order with logging. |
    | setup.sh | First-time scaffolding. Directories, config template, Ollama check. |

**Pattern**: Sequential script execution with JSON state files as intermediate format (not in-memory objects).

---

## PART II: State Machine (Implicit)

### State Shape

**Evidence**: ROUTING_LOG, INCOME_SUMMARY, SCOUT_LEADS, CLOSER_SENT

Each file represents a discrete phase:

    1. front_desk_lady.py writes → front_desk_routing_log.json
    2. bookkeeper.py reads → writes income_summary.json
    3. the_closer.py reads → dedup via closer_sent.json
    4. scout.py writes → scout_leads.json
    5. the_ledger.py reads all → produces the_ledger.json + report

**Key observation**: State is **ephemeral JSON files**, not a persistent database. Each run regenerates state.

---

## PART III: Intent → Mechanism Binding

### Declared Intent (CLI Arguments)

**front_desk_lady.py lines 152-156**:

    parser.add_argument("--packages-dir", default="./saas_packages")
    parser.add_argument("--platform", default=None, help="Fiverr | Upwork | Nostr")
    parser.add_argument("--dry-run", action="store_true")

**Mechanism (FrontDeskLady class)**:

**Lines 19-26**:

    class FrontDeskLady:
        def __init__(self, lightning_account_id=None, voltage_api_key=None, dry_run=False):
            self.lightning_account_id = lightning_account_id
            self.voltage_api_key = voltage_api_key
            self.dry_run = dry_run
            self.packages = []
            self.routing_log = []

**Binding mechanism**: CLI args → __init__ parameters → instance state

### Execution Flow

**front_desk_lady.py lines 134-142**:

    def run(self, platform_filter=None):
        if not self.packages:
            print("[ABORT] No packages loaded.")
            return
        mode = "DRY RUN" if self.dry_run else "LIVE"
        print(f"\n=== Mrs. Higgins ON DUTY [{mode}] — {len(self.packages)} package(s) ===")
        for package in self.packages:
            self.route_package(package, platform_filter=platform_filter)
        self.save_routing_log()

**Pattern**: Load intent (packages) → iterate over targets (platforms) → execute → persist state

---

## PART IV: Observation / State Correlation

### The Ledger: State Scoring

**the_ledger.py lines 59-85** (score_package function):

    def score_package(name, platform, settled_set, pending_set, leads, copy_files):
        score = 0
        reasons = []
        slug = f"{name.lower().replace(' ', '_')}_{platform.lower()}"

        if (name, platform) in settled_set:
            score += 10
            reasons.append("payment settled (+10)")

        if (name, platform) in pending_set:
            score += 4
            reasons.append("payment pending (+4)")

        lead_hits = sum(1 for l in leads if l.get("package") == name)
        if lead_hits:
            score += lead_hits * 3
            reasons.append(f"{lead_hits} scout lead(s) (+{lead_hits*3})")

        if slug in copy_files:
            score += 2
            reasons.append("copy generated (+2)")

        return score, reasons

**Pattern**: Observation = cross-referencing state files + scoring based on signals.

**Key insight**: "What's actually working" is determined by: payment status + lead hits + copy generation + routing attempts.

### State Label Mapping

**the_ledger.py lines 87-91**:

    def label(score):
        if score >= 10: return "🟢 SHIPPING"
        if score >= 6:  return "🟡 WARM"
        if score >= 2:  return "🔵 IN PLAY"
        return            "⚪ COLD"

**Pattern**: Discrete state labels (same pattern as OpenClaw dashboard states).

---

## PART V: Polyglot Execution

### Handler Delegation (like Concierge)

**front_desk_lady.py lines 41-77** (create_voltage_invoice):

    def create_voltage_invoice(self, package):
        if not self.voltage_api_key:
            return None, None

        amount_sats = int(package.get("price_sats", 1000))
        memo = f"Vertical AI: {package.get('name', 'SaaS Package')}"

        payload = json.dumps({
            "amount": amount_sats,
            "description": memo,
            "currency": "BTC",
        }).encode("utf-8")

        req = urllib.request.Request(
            f"{VOLTAGE_URL}/api/v1/invoices",
            data=payload,
            headers={
                "Authorization": f"Bearer {self.voltage_api_key}",
                "Content-Type": "application/json",
            },
            method="POST"
        )

**Pattern**: Intent (create invoice) → delegate to external service (Voltage API) → return result → update state (routing_log).

### Telegram Integration (the_closer.py)

**Lines 16-31**:

    def telegram_send(bot_token, chat_id, text):
        url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
        payload = json.dumps({
            "chat_id": chat_id,
            "text": text,
            "parse_mode": "Markdown"
        }).encode("utf-8")
        req = urllib.request.Request(url, data=payload,
                                     headers={"Content-Type": "application/json"},
                                     method="POST")
        try:
            with urllib.request.urlopen(req, timeout=10) as resp:
                return json.loads(resp.read().decode()).get("ok", False)
        except Exception as e:
            print(f"  [Telegram] Send failed: {e}")
            return False

**Pattern**: Stateless notification handler (no persistent connection, each invocation is independent).

---

## PART VI: Morning Briefing (Observation Aggregation)

### briefing.py: State Snapshot

**Lines 33-47**:

    def run():
        now = datetime.now().strftime("%A %b %d, %H:%M")
        print(f"\n{'='*44}")
        print(f"  MRS. HIGGINS DAILY BRIEFING — {now}")
        print(f"{'='*44}")

        # --- Income Summary ---
        summary = load("income_summary.json")
        section("💰 PAYMENTS")
        if summary:
            print(f"  Settled  : {summary.get('settled_count', 0)}")
            print(f"  Pending  : {summary.get('pending_count', 0)}")
            print(f"  Untracked: {summary.get('untracked_count', 0)}")
            print(f"  As of    : {age(summary.get('generated_at',''))}")

**Pattern**: Read all state files → aggregate → render human-readable summary → suggest next action.

**Lines 104-116**:

    # --- Today's focus ---
    section("🎯 FOCUS")
    flags = []
    if summary and summary.get("pending_count", 0) > 0:
        flags.append("Chase pending payments → the_closer.py")
    if leads and len(leads) > 0:
        flags.append("Review new leads → scout_leads.json")
    if not os.path.exists(copy_dir) or not os.listdir(copy_dir):
        flags.append("Generate copy → copywriter.py")
    if not flags:
        flags.append("Run the pipeline → bash mrs_higgins.sh")
    for f in flags:
        print(f"  ► {f}")

**Key insight**: "What to do next" is derived from state observations + business logic.

---

## PART VII: JSON State Format Examples

### Income Summary (bookkeeper.py output)

**bookkeeper.py lines 45-51**:

    summary = {
        "generated_at": datetime.utcnow().isoformat() + "Z",
        "total_routed": len(log),
        "settled": [],
        "pending": [],
        "untracked": []
    }

### Routing Log (front_desk_lady.py output)

**front_desk_lady.py lines 99-106**:

    self.routing_log.append({
        "package_name": name,
        "platform": platform,
        "status": "DRY_RUN" if self.dry_run else "Routed",
        "payment_id": payment_id,
        "invoice_bolt11": invoice_bolt11,
        "summary": summary
    })

**Pattern**: Each state record is a **named tuple-like structure** with semantic fields.

---

## PART VIII: Deduplication / Idempotency

### the_closer.py: Sent Log

**Lines 81-98**:

    sent = load_sent_log()
    fired = 0

    for entry in pending:
        key = f"{entry.get('package', entry.get('package_name'))}:{entry.get('platform')}:{entry.get('payment_hash','')}"
        if key in sent:
            print(f"  [SKIP] Already sent: {key[:40]}")
            continue
        msg = build_message(entry)
        ok = telegram_send(bot_token, chat_id, msg)
        if ok:
            sent[key] = datetime.utcnow().isoformat() + "Z"
            fired += 1

**Pattern**: Maintain dedup log (closer_sent.json) to prevent duplicate notifications.

**Key insight**: System is designed to be **rerun multiple times** without side effects.

---

## PART IX: What Is NOT in mrs-higgins

### Missing: nat mechanism
- UNKNOWN: Where nat is defined
- UNKNOWN: How it differs from Git versioning
- UNKNOWN: Where semantic state/version tracking happens

### Missing: whorl mirror/mouth
- UNKNOWN: Identity reflection mechanism
- UNKNOWN: Bidirectional traversal
- UNKNOWN: Where this is implemented

### Missing: Three-persona orchestration
- UNKNOWN: Relationship to hotseat
- UNKNOWN: How personas are distinct from the Crew (front_desk_lady, bookkeeper, etc.)

### Missing: Parsing/decompilation
- UNKNOWN: If any code parsing exists
- UNKNOWN: If any AST manipulation happens

### Missing: Cross-language translation
- NOTE: Uses polyglot handlers (Python + shell) but no semantic translation
- NOTE: Each handler is independent; no translation between output formats

---

## PART X: Architectural Patterns Found

### Pattern 1: JSON State Machine
State transitions are recorded as JSON files written to disk, read by next handler in sequence.

### Pattern 2: Semantic Field Names
State records use named, semantic fields (package_name, platform, payment_hash) not indices.

### Pattern 3: Stateless Handlers
Each handler is independent. Can be rerun. No in-memory session.

### Pattern 4: Fire-and-Forget Scoring
Observation happens by reading all state files and correlating them (not by event listeners).

### Pattern 5: Human-Readable State
Final step (briefing.py) renders all state as human text with actionable suggestions.

---

## CONCLUSIONS

### What mrs-higgins IS:
1. An **autonomous SaaS routing pipeline** (not the Endempts runtime)
2. A **practical instantiation** of state-driven architecture patterns
3. Evidence that **intent → mechanism → observation → action** loop works in practice

### What mrs-higgins is NOT:
1. The **nat versioning system** (still UNKNOWN)
2. The **whorl mirror/mouth architecture** (still UNKNOWN)
3. The **three-persona execution model** (still UNKNOWN)
4. The **parsing/code-generation machinery** (still UNKNOWN)

### Implication:
Endempts architecture must be defined **separately from mrs-higgins**.  
Mrs-higgins is a **use case** that demonstrates the pattern, but not the system itself.

---

## NEXT STEPS FOR PHASE 1

To unlock Phase 1, still need to find/define:

**Priority 1** (Blocking):
- Definition of **nat** mechanism
- Definition of **whorl** architecture
- How **three personas** relate to the Crew pattern

**Priority 2** (Supporting):
- Where parsing/code-generation lives
- How semantic version tracking works
- Documentation of Endempts vs. mrs-higgins distinction

**Data sources to check**:
- Automation-DNA repo (empty, but named for intent)
- Other repos in ecosystem (ModMind, Concierge, etc.)
- Git commit messages/history (may contain descriptions)

---

*Phase 0 evidence extraction complete. mrs-higgins public bridge established.*
*Waiting for next excavation target.*
