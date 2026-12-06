# NGUQT

## Reproducible Quantitative Research, Market Data, and Execution Platform

NGUQT is an end-to-end Python and C# platform for turning trading ideas into **causal,
falsifiable, testable software experiments** on NQ/MNQ index futures and, since November
2026, on ten other futures markets. It covers the full
research lifecycle: auditing and canonicalizing market data, building multi-timeframe
feature and context engines, freezing hypotheses before results are inspected, simulating
them under explicit cost and latency assumptions, validating them out-of-sample, and
recording every outcome — including failures — in a permanent registry. A purpose-built
NinjaTrader 8 recorder captures live Level II market depth, time-and-sales and BBO data.
The platform's defining property is not any single strategy; it is the **discipline that
makes each result trustworthy**, including the many that came back negative.

---

## Important research status

**This repository contains research infrastructure, not a validated or profitable trading
system.** Of 99 registered hypotheses, **67 are recorded as `DEAD_FROZEN`** (tested and
rejected), 13 as descriptive-only, 14 reserved and untouched, 2 as insufficient-data, and
3 as passing historical-exploratory screens only — none is promoted to live trading. The
Level II order-flow program read its held-out sessions in November 2026 and passed none of
its 67 tests. **No strategy in this repository is approved for unattended live
deployment**, and nothing here should be read as evidence of profitability.

Since 24 November 2026 the work runs as registered waves on NinjaTrader's one-minute
exports (see the architecture below). Of the rules screened that way, one is tracked
forward on sessions nothing has read, with no orders; a forecast of the size of the day
held on markets it had not seen. Five earlier architectures, and how each ended, are set
out in [`docs/MROF_ARCHITECTURE_HISTORY.md`](docs/MROF_ARCHITECTURE_HISTORY.md).

---

## System scale at a glance

Recalculated from Git-tracked files at the current commit:

| Dimension | Measured |
|---|---|
| Tracked files | **999** |
| Python / C# / Markdown files | 334 / 52 / 241 |
| Python / C# lines | 131,978 / 28,863 (**160,841** combined) |
| Analysis module directories | **39** |
| Dedicated test files | **90** (82 Python suites, 8 C# suites) |
| Findings reports | **52** |
| Protocol, preregistration, registration and freeze documents | **98** |
| Data and provenance audits | 17 |
| Registered hypotheses / distinct mechanism classes (the registry) | **99 / 30** |
| Registered waves on the Level II and minute-bar tracks | **44** |
| Canonical 1-minute records | **2,503,622** |
| Exchange trading days covered | **2,218** (2019-07-04 → 2026-08-17 ET) |
| Markets exported as one-minute bars for the wave tools | 11 (the exports are never committed) |

The canonical dataset's complete audit is documented in
[`analysis/mgsd/MGSD_V1_DATA_AUDIT.md`](analysis/mgsd/MGSD_V1_DATA_AUDIT.md). Related
ES/NQ and IFVG reports —
[`docs/ES_NQ_DATA_V1_AUDIT.md`](docs/ES_NQ_DATA_V1_AUDIT.md) and
[`docs/MEMORY_MATH_IFVG_V1_FINDINGS.md`](docs/MEMORY_MATH_IFVG_V1_FINDINGS.md) —
independently cross-check portions of the same canonical source.

The MGSD audit specifically records **0 duplicates, 0 OHLC violations and 0 non-positive
prices**, alongside 6,059 zero-volume bars retained and flagged rather than silently
dropped, and 1,241,630 missing minutes attributed to weekends, holidays, maintenance and
halts.

---

## Architecture

### How the work is done now (since 24 November 2026)

```mermaid
flowchart TD
    subgraph SRC["1. Ideas, each with a reason and with odds written down first"]
        R1["Outside research<br/>two research references"]
        R2["The project's own sketches"]
    end
    SRC --> REG["2. Registration, committed first<br/>the exact rule, windows, costs, verdict rule"]
    REG --> TOOL["3. Tool and test suite, written after<br/>checked on synthetic data only"]
    TOOL --> PKG["4. Hash-pinned package<br/>the whole battery passes from inside it"]
    subgraph PC["The operator's PC"]
        NT["NinjaTrader 8: MrofBarExport<br/>one-minute bars, every contract, eleven markets"] --> CHK["Export check"]
        CHK --> RD["Minute reader<br/>refuses months not yet released"]
        PUB["Public series<br/>volatility indices, Fed, CPI and payroll dates"] --> RUN
        REC["Level II recordings<br/>read by the tape study;<br/>trade-cost check not yet run"] --> RUN
        RD --> RUN["5. One read per market and window<br/>gates stop a read before it is used up"]
        RUN --> LED[("Exposure ledgers<br/>written before anything is shown")]
        RUN --> REP[("Reports<br/>stay with the operator")]
    end
    PKG --> RUN
    REP --> VER["6. Verdict in words<br/>one amendment in the review manifest"]
    VER --> S1{"7. The ladder"}
    S1 -->|"passes the screen on ten years of NQ"| S2["The same rule, unchanged,<br/>on other markets and on later months"]
    S2 -->|"passes"| S3["Forward record<br/>unread sessions, fixed read dates, no orders"]
    S1 -->|"fails"| DROP["Dropped: no variant is tried<br/>on the data that judged it"]
    S2 -->|"fails"| DROP
    classDef ended fill:#fde8e8,stroke:#b42318,color:#7a271a
    classDef kept fill:#e6f4ea,stroke:#1e7b34,color:#14532d
    class DROP ended
    class S3 kept
```

What defines it:

- **A reason first.** An idea enters with its source and with what is expected of it,
  written down before anything is computed (since wave twenty-six); the outcome is set
  beside that afterwards, misses included.
- **Frozen first.** A registration is committed before its tool is written (since wave
  twenty-nine) and before a bar is read for it; nothing above its implementation record
  changes afterwards.
- **Other markets and unseen months are the judge.** A pass on NQ's own ten years earns
  nothing by itself; the same rule has to repeat, unchanged, where it has not been tried.
- **Reads are counted.** A market and a window are read once by a wave, and the read is
  written to a ledger before a number is shown. A read stopped by a gate uses nothing up.
- **How far, beside which way.** A forecast of the size of the day is built and judged
  apart from any rule that picks a direction.
- **Results stay out of this repository.** It holds the rules, the tools, the tests and
  the verdicts in words; the reports stay with the operator.
- **What came through is left alone.** A, B and E stay as frozen: not changed, not tuned,
  not tested again on data that judged them, and no variant made. The forward record goes
  on as registered.

| Tool | Asks | Where it stands (verdicts; manifest Amendments 52 to 101) |
|---|---|---|
| The forecast | how far will the market move today | held on markets it had not seen; on months no range tool had read, the longer version was not better than the plain one (the three past ranges), so the describing tool starts from the plain one |
| The rules | which way | of fifteen screened, one (weakness at the close) is tracked forward with no orders; the noise-area rule continues only as a narrower claim under the same forward test; the opening-range rule is dropped; twenty-five new rules of the project's own for NQ are fixed exactly and judged (wave forty-two): none passes, and all are dropped; nineteen more (batch two, wave forty-three) are fixed exactly and judged: none passes, and all are dropped; a million rules from one fixed menu, with the luck of a million tries measured and taken out (wave forty-four), are frozen and built, and every market of it has been read once; its decision is still to be made; five rules that did not pass it are watched forward, as an observation that can qualify nothing (wave forty-five) |
| Other markets | do the rules travel | the two intraday rules do not hold outside stock indices; ten published ideas and ten of the project's own sketches a market are written down, and a first batch of them is frozen and built (waves forty and forty-one) and judged: no fixed-hour line passes, and E does not hold outside stock indices |

### Earlier architectures, and how each ended

Five ways of working came before this one. Each looked harder at one market's own past;
none found anything that survived data it had not searched. The full account, with what
each left behind, is in
[`docs/MROF_ARCHITECTURE_HISTORY.md`](docs/MROF_ARCHITECTURE_HISTORY.md).

| # | Architecture | In use | What it was | How it ended |
|---|---|---|---|---|
| 1 | The rule-built strategy | before 19 August 2026 | a chart method coded as a NinjaTrader strategy with order entry, audited for obeying its specification (102 checks) | proved to obey its rules, never shown to earn; the research that followed found no edge in its building blocks; not approved for live use |
| 2 | Record in NinjaTrader, mine afterwards | August 2026 | research hosts recorded structure, vector-candle, volume-profile and bar-level order-flow features; preregistered families on development, validation and out-of-sample splits | three programme verdicts of no robust edge (none of 8; none of 10 after 8,329 combinations; none of 8); twelve order-flow hypotheses, none proven; nothing promoted |
| 3 | The statistics laboratory | August to September 2026 | an audited seven-year one-minute dataset, hypothesis families behind numbered gates, permutation tests, a registry that blocks retests | 99 hypotheses: 67 dead, 13 descriptive only, 3 past an exploratory screen only; none promoted |
| 4 | The Level II order-flow program | September to November 2026 | a purpose-built recorder of depth, trades and quotes, an outcome-blind runner, fifteen development sessions and forty held out, more than twenty waves of level and order-flow rules | the held-out read passed none of its 67 tests; a later study of the tape from ten seconds to ten minutes found nothing that pays its costs |
| 5 | Chart levels on years of minute bars | November 2026 | the levels traders watch and every way of trading them, on ten years of minute bars | no test passed; of 877 strategies counted as 181 hypotheses none went forward |

Each one as it ran, with where it ended:

**1. The rule-built strategy** (before 19 August 2026)

```mermaid
flowchart LR
    A["A chart method,<br/>written as a specification"] --> B["NinjaTrader strategy<br/>with order entry"]
    B --> C["102 checks:<br/>does the code obey the rules?"]
    C --> X["ENDED<br/>obeys its rules;<br/>never shown to earn"]
    classDef ended fill:#fde8e8,stroke:#b42318,color:#7a271a
    class X ended
```

**2. Record in NinjaTrader, mine afterwards** (August 2026)

```mermaid
flowchart LR
    A["NinjaTrader research hosts<br/>record features on every bar"] --> B["Preregistered families:<br/>development, validation,<br/>out-of-sample"]
    B --> C["Bootstrap and<br/>shuffle tests"]
    C --> X["ENDED<br/>none of 8, none of 10, none of 8;<br/>twelve order-flow ideas, none proven"]
    classDef ended fill:#fde8e8,stroke:#b42318,color:#7a271a
    class X ended
```

**3. The statistics laboratory** (August to September 2026)

```mermaid
flowchart LR
    A["Seven years of<br/>one-minute bars, audited"] --> B["A frozen protocol per family:<br/>gates, base and stressed costs"]
    B --> C["Permutation tests,<br/>multiple-comparison control"]
    C --> D[("Spent-hypothesis registry:<br/>no retest under a new name")]
    D --> X["ENDED<br/>99 hypotheses, 67 dead;<br/>none promoted"]
    classDef ended fill:#fde8e8,stroke:#b42318,color:#7a271a
    class X ended
```

**4. The Level II order-flow program** (September to November 2026)

```mermaid
flowchart LR
    A["Purpose-built recorder:<br/>depth, trades, quotes"] --> B["Auditor, recovery tool,<br/>outcome-blind runner"]
    B --> C["15 development sessions;<br/>more than twenty<br/>registered waves"]
    C --> D["One read of the<br/>40 held-out sessions"]
    D --> X["ENDED<br/>none of 67 tests passed;<br/>the tape study: nothing qualifies"]
    classDef ended fill:#fde8e8,stroke:#b42318,color:#7a271a
    class X ended
```

**5. Chart levels on years of minute bars** (November 2026)

```mermaid
flowchart LR
    A["Ten years of NQ<br/>minute exports"] --> B["Every level traders watch<br/>and every way of trading it"]
    B --> C["877 strategies counted<br/>as 181 hypotheses;<br/>half of the weeks locked away"]
    C --> X["ENDED<br/>no test passed;<br/>none went forward"]
    classDef ended fill:#fde8e8,stroke:#b42318,color:#7a271a
    class X ended
```

### The Level II capture and the God's Eye View (architecture 4)

As a search for rules the Level II order-flow program ended with its held-out read. Its
recorder, auditor, recovery tool and dashboard still run, and the diagram below remains
the description of that pipeline. It is outcome-blind: every arrow into the dashboard is
a read; nothing in it can write to the capture, change a frozen hypothesis, or place an
order.

```mermaid
flowchart TB
    subgraph REC["Recorder laptop - Windows, NinjaTrader 8"]
        R["MlesV12CaptureHost 1.2.2<br/>NQ + MNQ depth, trades, quotes, quality"]
    end
    R -->|"per-run CSVs + hashed manifest"| CF[("Capture folder<br/>external drive")]
    CF --> AU["Auditor<br/>mles_v12_audit"]
    CF --> RC["Recovery tool<br/>mrofyt_recover"]
    RC -->|"reconstructed manifests;<br/>originals never modified"| CF
    CF --> RN["Outcome-blind runner<br/>mrofyt_runner"]
    RN --> PI["Pilot diagnostic<br/>mrofyt_pilot"]
    RN --> W2["Wave-two families<br/>mrofyt_wave2"]
    PI --> W3["Wave three: big-move search<br/>mrofyt_bigmove"]
    W3 --> W4["Wave four: counted search<br/>mrofyt_discover"]
    W4 --> W7["Wave seven: order-flow levels<br/>mrofyt_flowlevels"]
    W3 --> CH["The L2 chain, hooks only, each wave a subclass of the last:<br/>6 level break → 8 variants → 9 targets → 10 candle close →<br/>11 early entry + level groups → 12 day type → 13 value area;<br/>14 first signal, 15 obvious levels, 16A, 16B, 17 confluence,<br/>18 scaled bracket, 19 first signal per side, 20 profile levels on the same runner"]
    CH --> CP["One-read checkpoint<br/>mrofyt_checkpoint: every wave's own report on one read"]
    MB["NQ / ES minute exports"] --> CX["Context, ES confirmation,<br/>16A history, 16C momentum"]
    PI -->|"labels every inspected day"| LG[("Exposure ledger<br/>EXPOSED_PILOT_DEV")]
    CP -->|"every wave's version"| LG
    AU --> RP[("Reports<br/>audit, recovery, ledgers,<br/>pilot, waves two to twenty, checkpoint")]
    RC --> RP
    RN --> RP
    PI --> RP
    W2 --> RP
    CP --> RP
    CX --> RP
    LOCK["Outcome lock<br/>STATE-C file absent"] -.->|"outcomes stay locked"| RN
    subgraph GE["God's Eye View - read-only, 127.0.0.1"]
        EX["Exporter<br/>bounded reads + blind policy"] --> SN[("Snapshot JSON")]
        SN --> SV["Local server"]
        SV --> UI["Browser: recording health, hypothesis readiness,<br/>mechanism theatre, provenance, exposed-data replay"]
    end
    CF -.->|"manifests, file tails,<br/>Windows liveness check"| EX
    RP -.-> EX
    LG -.-> EX
```

**How the God's Eye View is built** ([`analysis/godseye/`](analysis/godseye/GODS_EYE_README.md)):

- **Exporter** (`godseye_export.py`, a separate process every 5 minutes at below-normal
  priority): reads manifests, the last 64 KB of open streams, one `stat()` per file and
  the report files; asks Windows directly whether NinjaTrader still holds a run; writes
  only into its own output folder, never inside the capture folder. A file the drive
  refuses to read is remembered and not re-read.
- **Blind policy** (`godseye_policy.py`): every session is `EXPOSED`, `BLIND` (the
  hold-out from 2026-09-21), `PROTECTED_UNLISTED` or `UNKNOWN`, and it fails closed.
  Event-level fields are stripped from every non-exposed section, and the finished
  snapshot is scanned before it is written; a hit refuses the write.
- **Server** (`godseye_server.py`, stdlib HTTP on 127.0.0.1): serves the snapshot,
  refuses replay or evidence requests for any session the ledger does not label exposed
  (HTTP 403), and re-reads the ledger when it changes.
- **Page** (vanilla JavaScript, no framework): five views. One of them is a mechanism
  theatre, where each frozen hypothesis has a scripted demonstration and a
  counter-example; the tests run each script through the frozen detector code itself.
- **Verified by** `tests_godseye.py` (46 checks): no writes to the capture folder, no
  event-level key outside the exposed section, 403 for blind and unlisted sessions, no
  order API in any dashboard file, demos consistent with the frozen detectors.

---

## What the platform does

**Data auditing and canonicalization.** Raw vendor exports are never trusted. Loaders
verify timestamp monotonicity, duplicate keys, OHLC consistency, session boundaries,
contract-roll windows and volume sanity before any feature is computed; conflicting
duplicates fail closed rather than merging silently.

**Feature and context engines.** Causal multi-timeframe aggregation, key-level hierarchies,
pivots, VWAP state, supply/demand zone context, volatility and volume regime
classification, and order-flow features including order-flow imbalance, book imbalance,
replenishment and depletion ratios, sweep detection and flow persistence.

**Frozen hypotheses.** Under the current governed research workflow, promotional
specifications — features, thresholds, entries, exits, costs, exclusions — are frozen
before outcomes are inspected. Thresholds must come from distributional rules or mechanism
logic; exploratory parameter scans cannot qualify a strategy on their own.

**Cost-aware simulation.** Fills are modeled against the first executable book snapshot
after a modeled latency, with partial fills, cancellation of the remainder, spread,
commissions and slippage. Latency is stress-tested, not assumed.

**Validation.** Day-block bootstrap and permutation testing (44 and 35 modules
respectively), negative controls, confidence intervals, out-of-sample and holdout
partitions, and multiple-comparison corrections across 12 modules.

**Registries.** A cumulative spent-hypothesis registry with mechanism fingerprinting and a
similarity screen blocking re-tests of a dead idea under a new name.

**Live capture.** A NinjaTrader 8 recorder writes Level II depth, time-and-sales and BBO
into hashed, per-run manifested files. It implements session and contract rotation,
disconnect/reconnect handling and restart-safe auditing. Build 1.2.2 records on the
operator's NinjaTrader; its disconnect repair has been exercised on real data (the
auditor reports 32 feed disconnects across 14 repaired-build runs with zero spurious
`BOOK_READY`, against 2 and 14 on the two earlier builds).

**Audit and recovery.** The streaming auditor verifies every manifest's hashes, row
counts, sequence continuity and NQ/MNQ pairing, and tells a run still being recorded apart
from an orphan by asking Windows directly. The recovery tool rebuilds manifests for runs
killed before finalizing (power loss, a dropped drive). It never modifies an original
file, refuses any run the recorder still holds, and refuses a repair that would leave the
recording drive under 40 GB free. A file the drive cannot read is set aside rather than
stopping the pass. A real pass reports each run as it goes, oldest session first. If a
write fails, it asks the drive and the folder separately and says which one stopped
answering, takes back that run's unfinished copies, and stops. A manifest left by an
interrupted pass is checked against its files before it is trusted.

**Outcome-blind ingest.** The ingest runner computes the frozen features and detector
firings without computing any outcome. The outcome stage is locked behind an
authorization file that does not exist. A run with any decode failure or read error is
skipped whole and wound back, so a skipped run leaves no counts behind. A capture that
cannot be read stops the pass with no ledger, rather than reporting a quiet market.

**Monitoring — the God's Eye View.** A local, read-only research dashboard covering
recording health, hypothesis readiness, data provenance and exposed-data replay, with the
validation blind enforced in its backend (see the architecture above).

---

## Research and engineering standards

- **Negative results are kept.** Without the 67 dead hypotheses the multiplicity burden
  cannot be honestly accounted for.
- **Causality enforcement.** Features must be computable at decision time; snapshot
  helpers raise on lookahead rather than warning.
- **Fail closed.** Ambiguous data quarantines a batch instead of being repaired in place.
- **Blinding in code.** Days inspected by the pilot are permanently labelled
  `EXPOSED_PILOT_DEV`; the validation hold-out is withheld by the tools and the dashboard's
  backend, not by convention.
- **Explicit epistemic status.** Documents state what was verified, what was inferred, and
  what was not run.
- **Corrections of record.** A disproven claim is amended into its freeze document rather
  than quietly edited.

---

## Representative evidence — Start Here

| Read this | Why it matters |
|---|---|
| [`docs/MROF_ARCHITECTURE_HISTORY.md`](docs/MROF_ARCHITECTURE_HISTORY.md) | The way the work is done now, and the five earlier architectures with how each ended |
| [`analysis/mofad/MOFAD_V1_SPENT_HYPOTHESIS_REGISTRY.csv`](analysis/mofad/MOFAD_V1_SPENT_HYPOTHESIS_REGISTRY.csv) | 99 hypotheses, dispositions, binding failure reasons |
| [`analysis/mgsd/MGSD_V1_DATA_AUDIT.md`](analysis/mgsd/MGSD_V1_DATA_AUDIT.md) | Dataset audit that disproved a claim in its own task statement |
| [`docs/ES_NQ_DATA_V1_AUDIT.md`](docs/ES_NQ_DATA_V1_AUDIT.md) | A `NOT READY` verdict blocking a program on insufficient coverage |
| [`analysis/rvmr/RVMR_5Y_OUTPUT.txt`](analysis/rvmr/RVMR_5Y_OUTPUT.txt) | 11-test, 5-year regime battery, year-by-year monotonicity |
| [`analysis/mrofyt/MLES_CAPTURE_V12_FREEZE.md`](analysis/mrofyt/MLES_CAPTURE_V12_FREEZE.md) | Recorder freeze including a failed compile and its correction |
| [`analysis/rnvp/RNVP_V1_FINDINGS.md`](analysis/rnvp/RNVP_V1_FINDINGS.md) | A rejection: positive point estimates that failed significance |
| [`analysis/mofad/MOFAD_V1_PROTOCOL_FREEZE.md`](analysis/mofad/MOFAD_V1_PROTOCOL_FREEZE.md) | Full preregistration structure |
| [`analysis/mrofyt/OPERATING_RUNBOOK.md`](analysis/mrofyt/OPERATING_RUNBOOK.md) | Operational capture procedure |
| [`analysis/godseye/GODS_EYE_README.md`](analysis/godseye/GODS_EYE_README.md) | The read-only dashboard: permission model, blind enforcement, verification |
| [`analysis/mrofyt/REVIEW_PACKAGE_MANIFEST_v01_6_7.md`](analysis/mrofyt/REVIEW_PACKAGE_MANIFEST_v01_6_7.md) | Hash-pinned review package and every amendment, including defects found on real data |
| [`analysis/mrofyt/RUNNER_GUIDE.md`](analysis/mrofyt/RUNNER_GUIDE.md) | Running the outcome-blind ingest runner, and what each skip means |
| [`docs/COMPLIANCE_AUDIT_V6.md`](docs/COMPLIANCE_AUDIT_V6.md) | Rule-by-rule audit listing open issues |

---

## Repository structure

```
analysis/   39 research modules — features, protocols, findings, registries, tests
  mrofyt/   Level II order flow and the minute-bar waves: capture audit, recovery, outcome-blind
            runner, pilot, waves two to forty-four, the range forecast
  godseye/  God's Eye View: read-only research dashboard (stdlib Python + vanilla JavaScript)
docs/       105 protocol, preregistration, findings, audit, research and runbook documents
src/        35 C# files — NT8 strategies, research hosts, capture recorders, the bar export
tests/      C# deterministic suites, NT8 API stubs, parity drivers
```

---

## Technology and engineering capabilities

**Python 3:** NumPy- and Pandas-based quantitative research modules, alongside
standard-library streaming pipelines for memory-bounded ingestion, auditing, hashing and
statistical validation. The Level II audit and ingestion path uses heap-merged streaming
and bounded-memory processing for multi-gigabyte event files.

**C# / .NET (NinjaTrader 8):** strategy and indicator hosts, a permanent-worker capture
architecture with atomic sequence assignment under a single lock, atomic file finalization
with per-run hashed manifests, and Mono-compatible engine cores testable without
NinjaTrader.

**Engineering practices:** deterministic tests over synthetic fixtures, adversarial tests
that falsify manifests to prove auditors catch tampering, lifecycle harnesses exercising
real concurrency and rotation, hash-pinned lineage across freezes, and import-graph proofs
that one wired entrypoint is the only executable path.

---

## Running selected tests

Dependencies vary by module: many research modules require NumPy (MGSD among them) and
some require Pandas, while the Level II capture, audit and ingestion path runs on the
standard library alone.

```bash
cd analysis/mrofyt && python3 tests_mrofyt.py          # 59 assertions
cd analysis/mrof   && python3 tests_mrof.py            # 42 assertions
cd analysis/mofad  && python3 tests_closure.py         # registry closure
cd analysis/mgsd   && python3 tests_mgsd.py            # 19 assertions (requires NumPy and the dataset)
```

The Level II order-flow package and the dashboard run on the standard library alone,
from a fresh clone:

```bash
cd analysis/mrofyt  && for f in tests_*.py; do python3 "$f" | tail -1; done   # 71 suites, 1304 checks
cd analysis/godseye && python3 tests_godseye.py                               # 46 checks
```

At the current commit those 1350 checks all pass from the repository. The review package
([`REVIEW_PACKAGE_MANIFEST_v01_6_7.md`](analysis/mrofyt/REVIEW_PACKAGE_MANIFEST_v01_6_7.md)
pins every file by SHA-256) is V65, built before the newest suite: its 1310 checks
pass from inside it, and the next package carries the rest. Four historical suites
(MGSD, MOFAD, MTF, VTBS) need the canonical 1-minute dataset, which is never committed,
so they stop at their first real-data check in a fresh clone. Every other Python suite runs, and all pass except one
known, deliberate check in `tests_nmae_precondition.py` (18/19). That check compares an
immutable 78-row historical ontology snapshot with the current 99-row registry; it
correctly reports the difference and exits nonzero. The last full run with the dataset
present reported 549 passing checks plus that same mismatch.

C# engine suites run under Mono or .NET, no NinjaTrader required:

```bash
cd tests && mcs -out:run_tests.exe \
  ../src/MnqTwoStrategiesShared.cs ../src/FakeBreakoutEngine.cs \
  ../src/VectorBreakRetestEngine.cs MockHost.cs Tests.cs && mono run_tests.exe
```

A separate syntax and binding check against NT8 API stubs is documented in
[`tests/README_NTSTUBS.md`](tests/README_NTSTUBS.md); a clean compile there verifies member
names and overload shapes only, and is **not** evidence of runtime correctness.

**NinjaTrader installation.** Installation differs by component. For the automated
strategy, copy `src/MnqTwoStrategies.cs`, `src/MnqTwoStrategiesShared.cs`,
`src/FakeBreakoutEngine.cs`, and `src/VectorBreakRetestEngine.cs` into
`Documents\NinjaTrader 8\bin\Custom\Strategies\`. For Level II capture, create a
NinjaScript Indicator or place `src/MlesV12CaptureHost.cs` in
`Documents\NinjaTrader 8\bin\Custom\Indicators\`. Compile with **F5**. The automated
strategy must be applied to an MNQ chart and refuses non-MNQ instruments. Read
[`docs/COMPLIANCE_AUDIT_V6.md`](docs/COMPLIANCE_AUDIT_V6.md) and
[`docs/CHANGELOG_V6.md`](docs/CHANGELOG_V6.md) before interpreting a backtest;
[`analysis/mrofyt/OPERATING_RUNBOOK.md`](analysis/mrofyt/OPERATING_RUNBOOK.md) covers
capture installation and operation.

---

## Current status and limitations

- **No validated edge exists.** The great majority of tested hypotheses were rejected.
- The historical dataset is **OHLCV only** — no historical bid/ask, trade prints or depth.
  Depth data cannot be reconstructed retrospectively; it exists only from the moment
  capture begins.
- Order-flow research is at `INSUFFICIENT_DATA` pending a minimum number of recorded
  sessions; the outcome stage is gated behind an authorization file that does not exist,
  and the ingest runner raises rather than computing outcomes. (This is the outcome
  stage of the first registered families; the later waves were read as the checkpoint
  below describes.)
- Three candidates are frozen awaiting prospective validation; none is promoted.
- Recorder build 1.2.2 is compiled in NinjaTrader and recording NQ and MNQ; the auditor
  confirms its disconnect repair on real feed disconnects. Mono stub compiles elsewhere in
  the repository prove syntax only.
- The order-flow program read the fifteen DEV sessions of 2026-09-01 to 09-18 first, then,
  in the one-read checkpoint of 13-17 November 2026, every session through 2026-11-13 (the
  40 from 2026-09-21 were the validation hold-out). All 55 are labelled `EXPOSED_PILOT_DEV`
  for good; sessions from 2026-11-16 on have been read by nothing.
  Two wave-one families are `IMPLEMENTED_NOT_WIRED`. A5 has four of its five frozen
  inputs uncomputed, so it cannot fire on real data. A4 runs with one of its two
  alternative residual inputs uncomputed.
- Twenty-three registered waves sit on the runner through observation hooks (see
  `analysis/mrofyt/REVIEW_PACKAGE_MANIFEST_v01_6_7.md`, Amendments 18–101). On DEV, wave
  six's L2 (fade the failed break of a daily range level when the order flow turns) is
  the one idea with support: 57 trades, +6.15 points a trade net of costs, most of it from
  one session. Wave fourteen fixes the first L2 signal at each level per session as the
  **primary test** of the hold-out, with its verdict rule written in advance (30 or more
  NQ trades, a session-clustered 95% interval above zero, profitable without the best
  day; fewer than 30 trades shows the count only). Wave nineteen tests one first signal
  from each side of a level beside it, wave twenty tests levels like the value area
  (overnight and weekly value areas, yesterday's close and midpoint, untested POC
  targets), and wave twenty-one tests the Traders Reality levels (the weekly Psy high
  and low in two windows, the Tokyo and London highs and lows, the two ADR lines), all
  as secondary tests. **The held-out checkpoint (V47) passed none of its 67 tests:** wave
  fourteen's headline came to 48 trades, +1.02 points a trade, NOT PROVEN, and every L2
  signal lost (379 trades, −0.65). Wave twenty-two (V48) puts the one cut that held on
  both instruments, a failed break faded back toward VWAP from a stretched price, to years
  of NQ minute bars, with its rules frozen first (Amendment 48). Wave twenty-three (V49)
  reads the September order flow as direction apart from activity: the order flow marked
  how much price would move, while VWAP distance (two zones) and the last 30 minutes
  carried the direction. Three rules from that reading (RUBBER, MOMENTUM, ACCEPT) go to
  the same minute export (Amendment 49). None of V49's eight tests passed. Wave
  twenty-four then screened fifteen ideas, written as exact rules first, on the same ten
  years (Amendment 52); wave twenty-five takes the three that passed the screen,
  unchanged, to other index futures and to NQ's later months, with the verdicts fixed
  in advance (Amendment 53), and measures on the recordings what such a trade really
  costs (Amendment 54). Wave twenty-six fixes three changes to A and a prop-account plan
  for A and B before those data are read (Amendment 55). Wave twenty-seven runs every
  key level and every way of trading it, 877 strategies counted as 181 hypotheses, with
  half of the weeks locked away for a one-time confirmation (Amendment 56). Its first
  stage forwarded nothing, so the locked weeks were not read (Amendment 57).
  `src/MrofBarExport.cs` exports every contract of a market from NinjaTrader in one go
  and `mrofyt_exportcheck.py` checks an export bar for bar against manual files
  (Amendment 58; the script is not compiled here, the F5 compile is the operator's).
  Wave twenty-eight takes A and B, unchanged, to crude oil, natural gas, gold, silver,
  copper, the euro, the yen and bitcoin, frozen before any of their bars was read
  (Amendment 59). Wave twenty-nine asks how fast a retail account can trade and still
  win: whether anything on the recorded tape forecasts NQ between ten seconds and ten
  minutes well enough to pay its costs and delay, with three ways to trade it, the bar
  and a one-time confirmation on unread sessions fixed before the tool was written
  (Amendment 60); it was read once on 2026-12-01 and nothing qualifies (Amendment 71).
  Wave thirty fixes three
  changes to B that make it act more often (other clocks, a ten-minute clock, fills
  timed by the five-minute give-back), judged against B itself on ES and RTY, before
  those are read (Amendment 61). Wave thirty-one asks whether a forecast of how far the
  market will move, the frozen RVMR regime or a plain ATR, makes A and B steadier when it
  halves a position decided in a wild state (Amendment 62). Wave thirty-two asks when in
  the day B earns: its twelve half-hour legs by time of day and by age, and B's rule from
  14:00 only against B (Amendment 63). Wave thirty-three reads the option dealers' side
  from price alone, a fall over five days and whether the morning's moves continue or
  give back, and judges B on those days against B (Amendment 64). Wave thirty-four sets
  the options market's own forecast of the day's range (VXN, VIX, RVX) against HAR and a
  plain average range, each year fitted on the years before (Amendment 65). Wave
  thirty-five resamples the account plan on NQ's ten years to say how often a year of
  such days loses the account at three sizes; it judges nothing (Amendment 66). Wave
  thirty-six asks what the gap, yesterday's move, event days, a smoother model, pooled
  slopes and the first five and thirty minutes add to wave thirty-four's forecast, each
  judged by what it adds to the forecast before it, and whether the forecast's odds
  come true as often as they say (Amendment 68). Wave thirty-seven puts that forecast
  to use, frozen before any forecast existed: A on the days the 09:35 forecast calls
  bigger than usual, B on the days the 10:00 forecast does, and B sized by it, each
  judged against its own rule (Amendment 69). On
  2026-12-02 RTY was read by nine of the waves from twenty-five to thirty-seven and
  seven other markets by wave twenty-eight; every read of NQ and of ES stopped before
  a bar was read (a zipped copy of a contract file sat beside the file) and is to be
  run again. On RTY, A and B fail wave twenty-five's bar and E passes it, so by the
  frozen rule A and B do not go on, whatever ES shows; outside stock indices neither A
  nor B holds; no change to A or B can go on (Amendment 72). ES and NQ were then read:
  E passes on ES and RTY and goes on to the third step (tracked on unread sessions, no
  orders); A and B are dropped; the range forecast keeps five of its eight changes and
  its odds came true as often as they said (Amendment 74). Wave thirty-eight sets the
  next forecast, fitted once, to the months no range tool has read (Amendment 75). Wave
  thirty-nine is the third step: E tracked on sessions nothing has read, at four read
  dates fixed beforehand, and B on NQ and ES as a new and narrower claim; no verdict of
  it authorizes an order (Amendment 76). The
  outside research behind these and the roadmap of the describing and forecasting tools
  are in `docs/MROF_RESEARCH_REFERENCE_AND_ROADMAP.md`, without any result of ours.
  The outside research on crude oil, natural gas, gold, silver, copper, the euro, the
  yen and bitcoin, with ten sketches a market, their odds given beforehand and nothing
  registered, is in `docs/MROF_OTHER_MARKETS_RESEARCH_AND_CANDIDATES.md` (Amendments 77
  to 79: thirteen of its papers were read in full, the rest in summaries and marked so).
  Ninety untested sketches of this project's own, ten for NQ and ten for each of those
  eight markets, are in `docs/MROF_OWN_SKETCHES_NINE_MARKETS.md` (Amendment 80).
  Fifty untested strategies of this project's own for NQ, in two batches of 25 with
  their odds given beforehand, are in `docs/MROF_NQ_FIFTY_OWN_STRATEGIES.md`
  (Amendment 85).
  The architecture as it is now, and the five before it with how each ended, are in
  `docs/MROF_ARCHITECTURE_HISTORY.md` (Amendment 81). Wave forty fixes thirteen
  fixed-hour lines on gold, silver, natural gas, the euro, the yen and bitcoin, eleven
  with their hours and side from published studies and two of this project's own,
  judged together and over holding that side anyway, before any return between two
  clock times was computed on those markets (Amendment 82). Wave forty-one takes E,
  unchanged, to eight markets that are not stock indices, under a pooled test and four
  class tests (Amendment 83). Before packaging, each of the
  two suites was run against deliberate breaks of its tool; the two the second suite
  missed are covered now (Amendment 84). Package V61 was then run by the operator:
  wave thirty-eight is AGAINST the next forecast (on ES and on RTY it was not better
  than the three past ranges), so the describing tool starts from the three past
  ranges; B on ES's later months is WEAK and not COLLAPSED, so wave thirty-nine's
  claim stands and nothing is proved; every market of waves forty and forty-one was
  read once, and the decision of each is still to be made (Amendment 86). Wave
  forty-two fixes the first twenty-five of the fifty strategies exactly and runs them
  unchanged on NQ, ES and RTY: twenty-five judged together, each half, costs doubled,
  each market alone, every trade over holding it anyway at the same risk; the facts
  written from memory were taken from their sources first (Amendment 87). It has read
  no bar. Its suite was run against deliberate breaks of the tool and the whole was
  rehearsed on made-up exports before it was packaged (Amendment 88). The operator
  then made the decisions of waves forty and forty-one: no fixed-hour line passes,
  and E does not hold outside stock indices; every market of wave forty-two was read
  once, and its decision is still to be made (Amendment 89). Wave forty-three fixes
  nineteen lines of batch two the same way, six left out before anything was computed
  because their data cannot be had, and reads FRED's ten-year yield beside the events
  file; its suite was run against deliberate breaks of the tool and the whole was
  rehearsed on made-up exports (Amendment 90). The operator then made wave
  forty-two's decision: none of the twenty-five passes (Amendment 92); and read every
  market of wave forty-three once, its decision still to be made (Amendment 93). Wave
  forty-four takes a million rules from one fixed menu (67 quantities, each used only
  from the time it is known, 92 stretches of holding, two sides), finds them on NQ and
  confirms on ES and RTY. It measures what luck alone does with a million tries by
  rotating NQ's results against its conditions 300 times, and a rule must stand above
  that before the operator's own two conditions count: 1,000 trades and eight good
  years of nine. Its suite was run against deliberate breaks of the tool and the whole
  was rehearsed on made-up exports of ten years (Amendment 94). The operator then made
  wave forty-three's decision: none of the nineteen passes; and read every market of
  wave forty-four once, its decision still to be made (Amendment 96). At the operator's
  request a describing tool then puts the rules that wave's NQ report names into plain
  words and, by year, into trades, winners and points; it describes and judges
  nothing, and runs only after the wave's decision (Amendment 97). At the operator's
  instruction A, B and E are protected: their registrations stay as frozen, no variant of
  them is made, and what the reports hold about them is collected in one record kept with
  the operator, not here (Amendment 99). At the operator's request wave forty-four was
  then audited from its source and its records, with no bar read and nothing changed; the
  audit is with the operator, and a property of the registered score that it found is
  written down (Amendment 100). At the operator's instruction five rules that did not pass
  wave forty-four are then watched on NQ's sessions from 2026-12-08, which did not exist
  when the watching was frozen: named in a registry kept with the operator and held here
  by its sha256, read at eight fixed dates, judged once at the last, and able to qualify
  nothing; A stays archived and B and E stay under their own record (wave forty-five,
  Amendment 101).
  `mrofyt_checkpoint.py` (V40, extended through V47) runs every recordings test on one
  read, each wave's report byte-identical to its own command; `--nq-only` reads NQ
  alone, about half the work. Package V65: 1264/1264 research checks and 46/46
  dashboard checks from inside the zip.
- The capture drive recorded file-system damage in two depth files after a disconnect on
  2026-09-22. The audit and recovery tools set those runs aside rather than reading
  guessed data. The first full repair pass, on 2026-09-26, stopped partway when Windows
  refused to create a file on that drive and the folder stopped listing; recovery 1.5
  reports which part failed and checks the folder takes a new file before it starts.
  On 2026-10-02 a third file, the depth stream of an MNQ run from the week of
  2026-09-28, came back with the same error, this time before Windows would return the
  file's date. Recovery 1.6 sets such a file aside instead of stopping, so the dry run
  lists every other run.
- A genuine MNQ run recorded a 259 ms median receive-minus-exchange timestamp difference.
  Clock-synchronization confounding remains unresolved, so this is recorded but not
  interpreted as pure feed or network latency — see
  [`analysis/mrofyt/MLES_CAPTURE_V12_FREEZE.md`](analysis/mrofyt/MLES_CAPTURE_V12_FREEZE.md).

---

## My role and use of AI assistance

I defined the research questions, trading constraints, acceptance gates, validation
standards and deployment requirements; directed iterative AI-assisted implementation;
reviewed results; maintained the experiment and exposure registries; and managed the
NinjaTrader data-capture and verification workflow.

AI coding assistants were used extensively for implementation, code review and
documentation throughout.

**To be unambiguous:** NGUQT demonstrates **AI-assisted software engineering**. It does
**not** contain, implement or depend on an LLM, RAG pipeline or agent framework at runtime.
No model is invoked by any code in this repository. Every runtime component is
deterministic Python or C#.

---

## Research and risk disclaimer

This repository is research infrastructure published for engineering and methodological
review. It is **not** investment advice and **not** an offer of any financial product.

The Level II capture components and the God's Eye View are read-only and contain no
order-submission APIs (the dashboard's suite scans every one of its files for one).
Separate NinjaTrader strategy code contains order-entry methods, but it is not presented as
validated or approved for live use.

Futures trading carries substantial risk of loss. Historical or simulated results —
particularly the rejected hypotheses documented here — do not indicate future performance.
