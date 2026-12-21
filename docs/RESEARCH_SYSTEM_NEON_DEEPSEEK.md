# Research System Architecture: 1 × Gemini 4 Neon Orchestrator + 8 × DeepSeek Workers

Tailored to **`pi200-s3`** — computing/bounding $X = \pi_{200}(S^3)_{(2)} \cong C_2^a \oplus C_4^b$ with explicit hypotheses, dual LP/ILP certificates, exact GF(2) / C++ computations, and replayable proofs.

---

## 1. System Topology

```mermaid
flowchart TD
    User["Researcher (Goals & Budgets)"] --> Neon["Gemini 4 Neon Orchestrator\n(High / xhigh thinking)"]
    Neon -->|"Typed JSON task packets\n(hypothesis scope + target)"| Dispatch["Async Dispatcher"]

    subgraph Workers["8 Specialized DeepSeek Workers (Parallel Fan-Out)"]
        W1["W1: Adams / EHP Analyst"]
        W2["W2: Bockstein & Order-4 Analyst"]
        W3["W3: Comparison / Naturality\n(J, N, S³ → S⁵)"]
        W4["W4: LP / ILP Dual Solver"]
        W5["W5: Compute & Kernel Engineer\n(C++ / Python / HF Jobs)"]
        W6["W6: Witness & Counterexample\nHunter"]
        W7["W7: Adversarial Proof Referee"]
        W8["W8: Provenance & Formalizer\n(SHA256 / Lean / Logs)"]
    end

    Dispatch --> W1 & W2 & W3 & W4 & W5 & W6 & W7 & W8
    W1 & W2 & W3 & W4 & W5 & W6 & W7 & W8 --> Gate["Deterministic Verification Gate\n(Python/C++ replay, LP dual check,\nSHA-256 manifest, git diff)"]
    Gate -->|"PASS: certified artifacts\nFAIL: error trace + counterexample"| Neon
    Neon --> Repo[("pi200-s3 Repo\n(work log, CSVs, certificates,\nreplay bundles)")]
```

> [!IMPORTANT]
> **Core invariant:** No worker or orchestrator prose can tighten a bound or exclude an `(a, b)` pair. Every numerical or structural claim must pass the **Deterministic Verification Gate** (reproducible script, exact integer dual certificate, or machine-checked proof) **and** survive `W7` (Adversarial Referee).

---

## 2. Why This Split (Neon vs. DeepSeek)

| Layer | Model | Strength Used | What It Never Does |
| :--- | :--- | :--- | :--- |
| **Orchestrator (1)** | **Gemini 4 Neon** (`High` / `xhigh`) | Global strategy across filtrations, decomposing structural theorems into independent sub-lemmas, reconciling contradictory worker outputs, enforcing explicit hypotheses, deciding when to pivot or stop. | Never runs brute-force sweeps or rubber-stamps an unverified proof step. |
| **Workers (8)** | **DeepSeek** (parallel) | Deep, cheap, focused execution: algebraic calculations, reading specific slices of `plane16.py` / `wide_affine.json.gz` / `joint.cpp`, writing C++/Python verifiers, finding dual multipliers, red-teaming individual inequalities. | Never modifies the global bound table or commits directly to `main` without Neon + Gate approval. |

---

## 3. The 8 DeepSeek Worker Roles

| ID | Role | Primary Inputs in `pi200-s3` | Concrete Deliverable | Gate Check |
| :--- | :--- | :--- | :--- | :--- |
| **W1** | **Adams / EHP Differential Analyst** | `lower_20261215/`, `lower_20261217/LOWER_AUDIT.md`, `bockstein_20261214/` | Candidate differentials, permanent cycles, or survival obstructions across filtrations `12..26` with explicit filtration shifts. | Matches exact chart dimensions / bitmasks in `wide_affine.json.gz` or `cert3/`. |
| **W2** | **Bockstein & Order-4 Lift Analyst** | `work/lower_orderfour/criterion.md`, `work/exponent/README.md`, `lower_20261215/bockstein/` | Arguments bounding `b` (or `3b - a`, `a + 2b`) across multiple filtrations simultaneously; explicit map/extension criteria. | Every claimed `h_0`/double/Bockstein relation checked against `bshort.md` and `verify_matrices.py`. |
| **W3** | **Comparison & Naturality Auditor** | `jobs/pi200-hf/src/joint.cpp`, `batch_20261215/transfer/`, `handoff/THEORY-LEADS.md` | Verification of chain equations and geometric interpretation for left maps `J` and `N` (`S³ → S⁵` comparison). | Overlap checks with primary differentials + explicit list of unproven assumptions. |
| **W4** | **LP / ILP Dual Solver** | `batch_20261215/transfer/plane16.py`, `lower_20261217/verify_lower.py` | Exact integer dual certificates (like `G + I >= 12`), sensitivity tables (which new inequalities shrink the 948/846 pairs most). | Independent Python script recomputes dual sum = claimed RHS with zero floating-point error. |
| **W5** | **Compute & Kernel Engineer** | `prod_W.cpp`, `allres.cpp`, `order61.cpp`, `jobs/pi200-hf/`, `jobs/pi200-gpu/` | Fast local C++/Python scripts, regression tests, and staged dry-run configs for remote CPU/GPU jobs (no auto-launch of paid jobs). | Compiles cleanly, reproduces reference digests on startup test vectors. |
| **W6** | **Witness & Counterexample Hunter** | `witnesses.json`, `outputs/Pi200-plane16-allowed.csv` | Explicit nonnegative integer witnesses satisfying *all* current constraints, or toy models refuting an over-strong candidate lemma. | Script verifies every single constraint holds for the proposed witness. |
| **W7** | **Adversarial Proof Referee** | Any candidate proof/lemma from `W1`–`W4` | Line-by-line audit flagging hidden hypotheses, unproved convergence/survival steps, off-by-one filtration shifts, or circular citations. | Outputs structured `PASS` / `CONDITIONAL` / `REJECT` verdict with exact failing line. |
| **W8** | **Provenance & Formalizer** | All passing outputs, `outputs/Pi200-work-log.md`, `SHA256SUMS` | Clean markdown proof write-up, updated CSVs, SHA-256 checksums, Lean 4 skeletons where applicable, git diff ready for Neon review. | Replay command succeeds from scratch; no secrets or large binaries staged. |

---

## 4. Execution Loop (Per Research Round)

Each round runs **5 bounded phases**:

1. **Plan (Neon — 1 turn):**
   - Read only the compact state summary (`handoff/START-HERE.md`, top of `outputs/Pi200-work-log.md`, latest `verification_ledger.json`, open failures).
   - Pick **one high-leverage objective** (e.g., *global bound on `b` across filtrations 15–19*, not a single endpoint).
   - Emit up to 8 independent typed task packets (JSON).

2. **Fan-Out (8 DeepSeek workers — parallel):**
   - Workers execute in isolated scratch directories (`runs/<round>/<worker_id>/`).
   - Each worker returns a strict JSON envelope:
     ```json
     {
       "worker_id": "W4",
       "round": 3,
       "status": "PROPOSED | BLOCKED | REFUTED",
       "claim": "exact mathematical statement",
       "hypotheses": ["explicit assumption IDs"],
       "artifacts": ["relative/paths/to/script_and_data"],
       "replay_cmd": "python3 verify.py",
       "numerical_impact": { "pairs_before": 948, "pairs_after": 948, "inequality_delta": "..." }
     }
     ```

3. **Deterministic Verification Gate (no LLM):**
   - Run every worker's `replay_cmd` in a sandboxed subprocess with timeout.
   - Verify SHA-256 hashes of any input files referenced.
   - Classify each result as `VERIFIED`, `FAILED_REPLAY`, or `UNPROVEN_PROSE`.

4. **Cross-Examination (Neon triggers `W7` + `W6`):**
   - Any `VERIFIED` candidate lemma that claims to exclude `(a, b)` pairs is handed to:
     - `W7` (Adversarial Referee) to search for hidden assumptions or chart gaps.
     - `W6` (Witness Hunter) to try constructing a counter-witness.
   - Only if **both** fail to break it does Neon promote the lemma.

5. **Synthesis & Checkpoint (Neon + `W8`):**
   - `W8` writes the updated proof doc, CSVs, `SHA256SUMS`, and concise log entry.
   - Neon updates `state/ledger.json` (which hypotheses are active, what was ruled out, what dead ends not to retry) and decides the next round.

---

## 5. Safeguards & Cost Controls

- **Hard separation of proven vs. conditional:** Every claim carries a tag: `UNCONDITIONAL` (under repo base axioms), `CONDITIONAL(H_id)`, or `EXPLORATORY`.
- **Anti-looping dead-end registry:** `state/dead_ends.json` records refuted routes (e.g., `U(61, *)` vanishing under `Sq^8`, `U(131, 10)[2..12]` giving `0` in `U(200, *)`) so workers don't waste rounds rediscovering them.
- **No paid cloud launches by agents:** `W5` may prepare HF/GPU bundles and run local preflights, but launching paid compute always requires explicit human sign-off.
- **Context budget:** Neon never ingests raw megabyte logs or full JSON dumps; it only reads JSON envelopes, compact diffs, and `W7`/`W8` summaries.
- **Concurrency & retry limits:** 8 parallel DeepSeek calls per round, max 2 retries per failed JSON parse/script error, hard timeout per replay command (e.g., 120s local).

---

## 6. Minimal Implementation Sketch

You can run this directly as a small Python coordinator (`orchestrator.py`) using `asyncio`:

```python
# Conceptual skeleton — plug in your Gemini Neon and DeepSeek API clients
async def run_round(round_id: int, state: dict):
    tasks = await neon_plan(state)                    # returns <= 8 TaskPackets
    results = await asyncio.gather(
        *(run_deepseek_worker(t) for t in tasks),
        return_exceptions=True,
    )
    checked = [run_deterministic_gate(r) for r in results]
    candidates = [c for c in checked if c.gate == "VERIFIED" and c.changes_bounds]
    if candidates:
        audits = await asyncio.gather(
            run_deepseek_worker(make_referee_task(candidates)),   # W7
            run_deepseek_worker(make_witness_task(candidates)),   # W6
        )
    else:
        audits = []
    return await neon_synthesize(round_id, state, checked, audits)
```

For quick interactive runs inside Antigravity, the same topology maps cleanly onto `run_workflow` (using `parallel(...)` for the 8 workers and a shell verification phase between fan-out and synthesis).
