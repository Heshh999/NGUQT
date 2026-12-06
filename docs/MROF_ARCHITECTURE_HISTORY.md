# MROF — the architecture now, and the five that came before it

Written 2026-12-03. "Architecture" here means the way an idea gets from
a thought to a verdict: where ideas come from, which data they may see,
who tests them and when, what counts as passing, and what happens next.
This file describes the way the work is done now and the five earlier
ways, each with how it ended. **Outcomes are given as verdicts, taken
from this repository's own records** (the spent-hypothesis registry, the
findings documents and the review manifest); the reports of the later
waves stay with the operator. **THIS PROJECT DOES NOT AUTHORIZE LIVE
TRADING.**

---

## 1. The architecture now (since 2026-11-24)

It was not adopted in one day. The funnel was set on 2026-11-24
(manifest Amendment 52). Its second step became "other markets and
later months" the next day (Amendment 53). What is expected has been
written into each registration since wave twenty-six, and since wave
twenty-nine a registration is committed before its tool is written.

```
 1. IDEAS            outside research, read in full where it can be
                     (two research references)
                     + the project's own sketches, each with a reason
                     and with odds written down beforehand
                            |
 2. REGISTRATION     the exact rule, its windows, its costs, the
                     verdict rule and what is expected: committed
                     BEFORE the tool exists and before a bar is read
                            |
 3. TOOL + SUITE     written after the registration; checked on
                     hand-built and synthetic data, never on the market
                            |
 4. PACKAGE          hash-pinned zip; the whole battery passes from
                     inside it before it is sent
                            |
 ------------------- the operator's PC -----------------------------
 5. ONE READ         NinjaTrader's own one-minute exports, every
                     contract of eleven markets, plus public series
                     (volatility indices, Fed, CPI and payroll dates);
                     the Level II recordings, for the tape study.
                     The reader refuses months not yet released;
                     gates stop a read BEFORE it is used up;
                     every read is written to a ledger before
                     anything is shown. Reports stay on the PC.
 -------------------------------------------------------------------
                            |
 6. VERDICT          in words only, one amendment in the manifest,
                     set beside what was expected beforehand
                            |
 7. THE LADDER       screen on ten years of NQ
                       -> the same rule, unchanged, on other markets
                          and on later months
                       -> the forward record: sessions nothing has
                          read, read at dates fixed beforehand,
                          with no orders
                     A rule that fails a step is dropped. No variant
                     of it is tried on the data that judged it.
```

**The rules that define it**

- **A reason first.** An idea enters with where it comes from and with
  what is expected of it, written down before anything is computed.
  The outcome is set beside that afterwards, and the misses are
  recorded.
- **Frozen first.** The registration is committed before its tool is
  written and before a bar is read for it. Nothing above its
  implementation record changes afterwards.
- **Other markets and unseen months are the judge.** A pass on NQ's own
  ten years earns nothing by itself: that history has been searched
  from too many sides.
- **Reads are counted.** Each market and each window is read once by a
  wave, and the read is recorded before a number is shown. A read that
  stops at a gate uses nothing up.
- **Only a failure counts on a small sample.** A hundred sessions can
  show a rule breaking; they cannot prove one.
- **How far, beside which way.** A forecast of the size of the day is
  built and judged apart from any rule that picks a direction.
- **Results stay out of the repository.** It is public. It holds the
  rules, the tools, the tests and the verdicts in words.
- **What came through is left alone.** A, B and E stay as frozen: not
  changed, not tuned, not tested again on data that judged them, and
  no variant made. The forward record goes on as registered.
- **No order is authorized by any verdict.**

**What it has produced so far** (verdicts; manifest Amendments 52 to 101)

| Question | Verdict |
| --- | --- |
| Fifteen ideas screened on NQ's ten years (wave 24) | three passed the screen: A (opening range), B (noise area), E (weakness at the close) |
| The three on ES, RTY and NQ's later months (wave 25) | E goes on to the forward record; A and B are dropped by the frozen rule |
| A and B on eight markets outside stock indices (wave 28) | neither holds; the yen left out by the cost gate, bitcoin stopped at the history gate |
| Changes to A and to B, filters, sizes (waves 26, 30 to 33, 37) | none goes on |
| The tape between ten seconds and ten minutes (wave 29) | nothing qualifies |
| The forecast of the day's range (waves 34 and 36) | held: five of eight additions kept, and its odds came true as often as they said; the options index's level alone added nothing |
| The next forecast on months no range tool has read (wave 38) | against it: on ES and on RTY it was not better than the three past ranges, so the describing tool starts from those and shows no update; the two updates, each set against the next forecast's own inputs, held up |
| The forward record (wave 39): E on three markets; B on NQ and ES as a new, narrower claim | part one read: B on ES's later months is WEAK, not COLLAPSED, so the claim stands and nothing is proved; four read dates through 2027-11-12 |
| Eight other markets: outside research and the project's own sketches | written down with their odds; a first batch is registered (the two rows below) |
| Thirteen fixed-hour lines on six of those markets, eleven from published studies and two of the project's own (wave 40) | none passes; the thirteen are dropped |
| E, unchanged, on the eight markets (wave 41) | it does not hold outside stock indices, and no class of them is kept; E stays a rule for the index futures |
| Fifty strategies of the project's own for NQ; the first twenty-five fixed exactly, to run unchanged on NQ, ES and RTY (wave 42) | none of the twenty-five passes; all are dropped |
| The fifty's second batch: nineteen lines fixed exactly, to run unchanged on NQ, ES and RTY; six left out for want of their data (wave 43) | none of the nineteen passes; all are dropped |
| A million rules from one fixed menu, found on NQ and confirmed on ES and RTY, with the luck of a million tries measured by 300 rotations and taken out (wave 44) | frozen, built, and every market read once; the decision is still to be made |
| Five rules that did not pass that wave, watched on NQ's sessions from 2026-12-08, which did not exist when the watching was fixed (wave 45) | an observation and no test: frozen and built; eight read dates through 2028-11-10, judged once, at the last; nothing it shows can qualify a rule |

## 2. Why it changed

Each of the five earlier architectures looked harder at one market's own
past: more rules, then more recorded features, then more statistics,
then finer data, then more levels. Where one of them found a candidate,
it was on the data it had searched. None found anything that survived
data it had not searched.

| What kept going wrong | What the present architecture does about it |
| --- | --- |
| A rule was tested for obeying its specification, not for earning | every rule is judged on costs-in results under a verdict rule fixed beforehand |
| The same years of one market were searched again and again | a pass has to repeat on other markets and on unseen months, unchanged |
| A family that failed came back in a nearby form | a failed rule is dropped; no variant is tried on the data that judged it |
| A few good sessions raised a hope that more sessions took away | on a small sample only a failure counts |
| Direction was asked of data that describes size | the size of the day is forecast and judged as its own tool |
| Filters chosen after a look "improved" a rule | a condition is written before the read, or not used |

## 3. The five earlier architectures

### Architecture 1 — the rule-built strategy (before 2026-08-19)

```
 a chart method, written as a specification (V4 -> V5 -> V6)
            |
 NinjaTrader strategy with order entry
 (fake breakout; vector break and retest; Traders Reality levels)
            |
 102 deterministic checks: does the code obey the specification?
```

- **What it was.** A discretionary chart method turned into an
  automated NinjaTrader strategy for MNQ, corrected through three
  versions of its specification and audited rule by rule.
- **How it ended.** It was proved to obey its rules; it was never
  shown that the rules earn. The research that followed measured the
  method's building blocks (structure breaks, vector candles, the
  Traders Reality levels) and found no edge in them. The strategy is
  not approved for live use.
- **Why, as read now.** Compliance is not evidence. The question "does
  it do what the method says" was answered; the question "does the
  method pay" had not been asked.
- **Kept.** The engine code and its deterministic suites
  (`docs/COMPLIANCE_AUDIT_V6.md`, `docs/CHANGELOG_V6.md`).

### Architecture 2 — record in NinjaTrader, mine afterwards (August 2026)

```
 NinjaTrader research hosts record features on every bar
 (structure, vector candles, volume profile, bar-level order flow)
            |   seven years of structure; about ten months of order flow
 Python: preregistered families, development / validation /
 out-of-sample splits, bootstrap and permutation tests
            |
 a verdict of record -> a few frozen candidates -> forward registry
```

- **What it was.** The first governed research loop: features captured
  in the platform, hypotheses preregistered, outcomes examined only
  after the freeze.
- **How it ended.** Three programme verdicts of no robust edge: V4,
  none of 8 ("there was no edge"); V5, none of 10 after a search of
  8,329 combinations; V4.1, none of 8. Twelve directional order-flow
  hypotheses, none proven. Two follow-up families: nine of ten failed,
  then none of fifteen survived. Changing stops and exits rescued
  nothing; holding longer helped, but not enough to make a strategy of
  any of them. Three candidates were frozen for forward scoring; none
  is promoted.
- **Why, as read now.** One market, seven years, hundreds of looks.
  The order-flow history was ten months long, and its findings say
  themselves that its hold-out was spent, so a pass there could only
  be a replication. One thing did hold, and it was about size: the
  order flow told how far price would move, not which way.
- **Kept.** Preregistration, the splits, and the forward registry
  (`docs/V4_FINDINGS.md`, `docs/V5_FINDINGS.md`,
  `docs/V41_FINDINGS.md`, `docs/OFH_FINDINGS.md`,
  `docs/PROSPECTIVE_REGISTRY.md`).

### Architecture 3 — the statistics laboratory (August to September 2026)

```
 seven years of one-minute bars -> audit -> canonical dataset
 (2,503,622 bars, 2,218 trading days)
            |
 a protocol frozen per family: numbered gates, base and stressed costs
            |
 permutation tests, multiple-comparison control, negative controls
            |
 spent-hypothesis registry: mechanism fingerprints,
 and a similarity screen that blocks a retest under a new name
```

- **What it was.** A laboratory for families of hypotheses on seven
  years of audited one-minute data: order-flow anomalies, session
  anchors, momentum and reversion at many time scales, volume-time
  bars, round numbers, price memory, regime maps.
- **How it ended.** Of 99 registered hypotheses, 67 are dead, 13 are
  descriptive only, 14 were reserved and never opened, 2 lacked data,
  and 3 passed an exploratory historical screen only. None is
  promoted.
- **Why, as read now.** The statistics were sound and the answer was
  no: after costs, one-minute NQ bars held no directional rule that
  survived the gates. What did hold was descriptive: how much the
  market is likely to move, not which way.
- **Kept.** The registry and its similarity screen; the audit
  standards; RVMR, a description of how much movement to expect, which
  the range forecast was later set against
  (`analysis/mofad/MOFAD_V1_SPENT_HYPOTHESIS_REGISTRY.csv`,
  `analysis/mgsd/MGSD_V1_DATA_AUDIT.md`, `docs/RVMR_V1_SPEC.md`).

### Architecture 4 — the Level II order-flow programme (September to November 2026)

```
 a purpose-built NinjaTrader recorder: depth, trades and quotes
 for NQ and MNQ, in hashed per-run files
            |
 auditor and recovery tool (originals never modified)
            |
 outcome-blind runner -> pilot on 15 development sessions
            |
 more than twenty registered waves: searches for order-flow events,
 then rules at chart levels with the order flow as trigger, filter
 or target
            |
 one read of the 40 held-out sessions (13 to 17 November 2026)
            |
 God's Eye View: a read-only dashboard
```

- **What it was.** The belief that the edge was in data the earlier
  architectures did not have: the order book itself. A recorder was
  built, its recordings audited, and every rule registered before the
  held-out sessions were read.
- **How it ended.** The held-out read passed none of its 67 tests. A
  later study of the same tape, from ten seconds to ten minutes, found
  no way of trading it that pays its costs and delay.
- **Why, as read now.** Fifty-five sessions cannot prove an edge of
  this size, and September's best result did not repeat. Read
  afterwards, the order flow marked how much price would move rather
  than which way.
- **Kept, and still running.** The recorder, the auditor, the recovery
  tool and the dashboard; the exposure ledger that labels every
  session a tool has read; and the recordings as the measure of what a
  trade costs. The tool for that is built and has not been run yet
  (`analysis/mrofyt/`, manifest Amendments 18 to 48, 54, 60 and 71).

### Architecture 5 — chart levels on years of minute bars (November 2026)

```
 NinjaTrader minute exports of NQ, ten years -> the minute reader
            |
 the levels traders watch (daily ranges, value areas, VWAP zones,
 the initial balance, round numbers, the Traders Reality levels)
   x  every way of trading them (fade, break, reclaim, limit, targets)
            |
 877 strategies counted as 181 hypotheses;
 half of the weeks locked away for one confirmation
```

- **What it was.** The level rules of architecture 4 without the order
  flow, on a history long enough to judge them. Its widest search, the
  877, was frozen and run on 2026-11-26, two days after the present
  architecture's first screen. It is counted here because it was the
  same kind of search: more looks at one market's own bars.
- **How it ended.** No test passed. Of the 877 strategies none went
  forward from the first stage, so the locked weeks were never read.
- **Why, as read now.** With every level and every way of trading it
  counted honestly, nothing stood out from what chance gives.
- **Kept.** The minute reader, its refusal gate for unread months and
  its exposure ledger, which the present architecture runs on
  (manifest Amendments 39, 48, 49, 52, 56 and 57).

## 4. What each one left behind

| In use today | Came from |
| --- | --- |
| Preregistration before outcomes | architecture 2 |
| Forward scoring of frozen candidates | architecture 2 |
| The spent-hypothesis registry and its similarity screen | architecture 3 |
| Data audits that fail closed | architecture 3 |
| The recorder, auditor, recovery tool and dashboard | architecture 4 |
| Exposure ledgers: a session read is a session spent | architecture 4 |
| The recordings as the measure of what a trade costs (tool built, not yet run) | architecture 4 |
| The minute reader and its gates | architecture 5 |
| The export script and the export check | the present one |
| The ladder: screen, other markets and later months, forward record | the present one |
| The range forecast and its test of honest odds | the present one |

## 5. What would end the present one

It can fail like the others, and the registrations say how: E
collapsing in the forward record; the next forecast coming out against
on the unread months; the frozen tests of the sketches passing nothing.
None of those would be rescued by a variant on the same data. A later
file, frozen first, would have to say what comes next.
