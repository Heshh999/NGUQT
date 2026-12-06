# REVIEW_PACKAGE_MANIFEST_v01_6_7.md — independent-verification package

Additive. `REVIEW_PACKAGE_MANIFEST.md` (v01.4),
`REVIEW_PACKAGE_MANIFEST_v01_5.md` and `REVIEW_PACKAGE_MANIFEST_v12.md`
stay unchanged and hash-pinned. Every claim below is independently
re-runnable. **THIS PROJECT DOES NOT AUTHORIZE LIVE TRADING.**

## New in this delivery

```
cb1ac7fa10b59955a467d140e7c17b9318eea525adb29b42c07cb15f64de1057  mrofyt_swings_v016.py
001d80630f0561749899f2ea46707bc339dd91435e082bad6da963c394d8b9de  mrofyt_engine_v016.py
84a0ca89b93eea041a82da37e5afb87c91072d3c8ed75ff77ced17706126b963  tests_mrofyt_v01_6.py
2b1f9f9159fcda2b76d5f9ac16e53771f473278bf7009b98de51cec37c95e17b  MROF_YT_OF01_6_SUCCESSOR_FREEZE.md
b6bd0b05f48a6e26871df69c97fde97112a19d3f4b17da7edf280caa5bdc354d  mrofyt_exits_v017.py
0df5357cce0d0c77c6f38759c757086a067ea90aef8efc1d373a766bbc8fe7f9  tests_mrofyt_v01_7.py
cbd25e6df806db216cf480a3445f1628fc56dff95ea0d903dc197b91ac7b4791  MROF_YT_OF01_7_EXIT_FREEZE.md
51c2996ffcd15faeca7670864cecb51de26d9741c2903abcd2fe572af43ade80  mrofyt_pilot.py (MROF-YT-PILOT-1.2; supersedes b955ea9d… — an unreadable or empty capture STOPS the pilot before anything is written, so no report and no exposure label from a pass that did not complete; io-error skip reason reported; Amendment 11. Earlier 3bd2b115…: validation blind (BLIND_FROM=20260921, markouts withheld, monotone exposure ledger), seeded bootstrap 95% intervals, skip reasons + book-integrity counters; 1.1 a6504d0f…: event de-duplication and the 300/600/1800 s horizons)
3f118e151d4634a177a148df9f26dc45dc5e94037bbe9f39b0796d205a1d4d9e  tests_mrofyt_pilot.py (45 tests; supersedes d174d26a… — P13 the level snapshot is kept only for non-blind windows; earlier a9bacd64… → P12: a stopped pass leaves the exposure ledger byte-identical)
6af137d68f1feb4f39206056534952712fe9468cc4818f0a409a26cb726692fa  MROF_YT_WAVE2_REGISTRATION.md (DRAFT — pending operator sign-off; supersedes 4e398285… — §11 implementation record and two implementation-precision notes in §4.1/§4.2, no hypothesis parameter changed; earlier: §8.1 interim-monitoring rule; re-hash on sign-off)
ada1320a067c3fad9582f6f216b5ecc4a2d352b69dc5bcdf3f99e4b0ae9cc04a  mrofyt_wave2.py (MROF-YT-WAVE2-1.1; supersedes 24103422… — a run the runner abandons mid-stream is wound back whole in wave two too (fires, counters, per-instrument state incl. the residual history); 53 fires from the two 20260917 runs skipped as corrupt had stayed in the 2026-10-10 report, Amendment 21; earlier MROF-YT-WAVE2-1.0; supersedes 18ba3b83… — an unreadable or empty capture folder STOPS the pass with no report instead of printing zero fires on zero sessions, Amendment 11. The registration as running code: W2-A1, W2-A4r, W2-A4f, W2-A4-OPEN, W2-A4r-z15, W2-A4r-HC, arm B, arm C placebo; subclass of the pilot runner via the runner's observation hooks; wave one untouched; §4.3 CAUSAL_SWING declared not-in-this-version)
2a88d57eedc0ae3219c199cdc38c83509bd640e865fc93ec45bda98d57c352d8  tests_mrofyt_wave2.py (30 tests; supersedes 50158d03… — W9 the abandoned-run wind-back, with a control showing the 1.0 behaviour leaked; earlier 29 tests; supersedes fbeb2623… — W8)
c162abe1587a67a99e64795766cefda28d7198640e0123a6f68ad2de53dc6fa6  MROF_YT_WAVE3_BIGMOVE_REGISTRATION.md (supersedes ea3ec303… — §3 and §10: baseline cells by (instrument, ET hour, direction), a pre-run correction made before any recorded session was read, Amendment 20; earlier FROZEN 2026-10-03 before any run, committed at 85084ff5… and then completed with its §10 implementation record: eight big-move patterns on the frozen grid and approach windows, a 100-tick target with 40/60/80-tick stops and an 1800 s limit, hour-matched baseline, the wave-two placebo arm, 24 tests under Holm, DEV sessions <= 20260918 only; Amendment 18)
ac7b874886f0b672383fea24e32caf154904d0ca08022aefbdda0471e777569c  mrofyt_bigmove.py (supersedes 88499404… — the abandoned-run wind-back also restores wave three's pattern state and counters, Amendment 21; earlier supersedes 1059327c… — direction-matched baseline cells; report_from_runner split out so wave four gets wave three's report from the same read, Amendment 20; earlier MROF-YT-W3-BIGMOVE-1.0: the registration as code on the pilot runner's hooks only; refuses every session after 20260918 unless --unblind, which announces itself and exposes permanently; the path score by a Fenwick first-touch sweep checked against a plain scan; no fill, slippage, commission or order; Amendment 18)
d5dd23f6d1edafeae27b2d437d765a3fe99b1eaa17619d579b851d72822ca2de  tests_mrofyt_bigmove.py (28 tests; supersedes 4f4a173d… — B12 the abandoned-run wind-back; earlier 27 tests; supersedes cf2cef7f… — B5e recomputes the lift from direction-matched cells; earlier 27 tests, B1–B11: the score against a forward scan on 8 904 random-walk checks, hand paths, every pattern condition load-bearing, Holm, the refusal gate, the hour-matched lift recomputed from the report, placebo offsets identical to wave two, the unblind ledger, wave-one ledger identity, frozen-hash pins, the census)
853d80e2a9baaa0b627a2fe0a9f27390d7bbf30945543721b558acd19dc5f9ed  MROF_YT_WAVE4_DISCOVERY_REGISTRATION.md (FROZEN 2026-10-09 before any run, committed at 9d35c018… and then completed with its §10 implementation record and one pre-run correction (direction-matched baseline cells): fourteen causal grid features, 736 rules, 2 208 tests, session-clustered t, Benjamini–Hochberg over all 2 208, both DEV halves, at most five nominated rules frozen with numeric cut-points and judged once on the validation sessions; Amendment 20)
3500fcc3ce7255331602a8d284c813a7d9edd8344d57f3cdc251579c6ddca175  mrofyt_discover.py (supersedes b4a54b4b… — the abandoned-run wind-back restores the wave-four feature history, Amendment 21; earlier MROF-YT-W4-DISCOVER-1.0: the counted search and the checkpoint evaluator on wave three's runner, hooks only; one read of DEV yields wave four's report and wave three's real-level report; --unblind only with --evaluate; no fill, slippage, commission or order; Amendment 20)
5a90b1794603789322fe3ad4525e5564e03166addb91c93c619b67e7c1943709  tests_mrofyt_discover.py (17 tests; supersedes b1eb6395… — F14 the abandoned-run wind-back; earlier 16 tests, F1–F13: Student t, BH and the clustered SE against references, the 736-rule grammar, the anchored cooldown, a planted effect found and pure noise rejected, degenerate tails counted, nominee overlap, frozen cut-points reproduce the search, the unblind refusal, one read for two waves, the features causal under a cut tape, evaluate's two modes and the ledger, wave-one ledger identity and frozen hashes)
6b0eb7ea4a9bc5deb48eec7e461b03c36d509defeb9a28023b104b489f929538  MROF_YT_PILOT_DIAGNOSTIC_FINDINGS.md (supersedes 4624b199… — Amendment 2: the validation blind; Amendment 1 supersedes 8ab588fa…)
aaf1f1f91e33ecd14b81b3b5d58f750acd0800fc57059b1a861b2c950e73edda  mrofyt_recover.py (MROF-YT-RECOVER-1.6; supersedes 962f7319… — a file whose date Windows will not return (error 1392 on a damaged directory entry) is set aside as SKIPPED_UNREADABLE_FILE inside the live-run check instead of stopping the whole dry run before any run is listed, Amendment 17. 1.5 (962f7319…) supersedes 3bed26e0… — a real pass prints each run as it starts, its phases and its outcome, oldest session first; after a failed read or write it asks the drive root and the folder separately and names which stopped answering (DRIVE_GONE, FOLDER_UNREADABLE, WRITE_REFUSED, READ_REFUSED) instead of guessing "disconnected"; a refused write stops the pass after taking back that run's unfinished copies; the folder must take a small check file before anything is read in bulk; an earlier pass's manifest whose files are missing or not the size it records marks the run for redoing; a run the probe found unreadable is not read again; declared fields are borrowed from recorder-written manifests only; Amendment 16. 1.4 (3bed26e0…) supersedes bc2d60d5… — every read is memory-bounded (a zero-filled file with no line break, what a drive drop leaves, no longer pulls its whole size into memory: MAX_LINE_BYTES), and one unreadable file (the first real 1.3 dry run died on OSError 22) is named with its Windows error and set aside as SKIPPED_UNREADABLE_FILE, never repaired, and the pass carries on; 1.3 (bc2d60d5…) supersedes dcd01f4a… — a repair must not fill the drive the recorder writes to: the dry run states what --repair would write against the free space, a pass that would leave under 40 GB free is refused before writing anything, and each run is re-checked; Amendment 14. 1.2 (dcd01f4a…) supersedes 0e73abfb… — asks Windows directly whether the recorder still holds a run (file-sharing check), the only sign that holds over a weekend; anything held or unanswerable is refused; Amendment 11. 1.1 (0e73abfb…): indirect live-run signs; 1.0 (a8b637a5…): manifest reconstruction, instant --dry-run)
1143117b906ace167869d2cf336add6ffb1f21048a9132ec672f6298f422cf2e  tests_mrofyt_recover.py (51 tests; supersedes d65c1740… — V17 a .partial file whose date Windows refuses; earlier d65c1740… supersedes 1a91fed7… — V13–V13b progress lines, oldest-first order, the earlier-pass count; V14–V14d a refused write, an unlistable folder, a vanished drive (each named, the stopped run's copies taken back where the drive answers, the re-run finishing); V15–V15b the check file before any bulk read; V16–V16d the earlier-pass manifest check, recorder-only declarations, no second read of an unreadable file; earlier 1a91fed7… → V11–V12b; earlier 7960bb10… → V11 the unreadable file, V12–V12b bounded reads of zero-filled files (peak memory asserted); earlier 04f7d842… → V10–V10c the free-space guard, each test stating the drive it simulates; earlier ed72a3fd… → V9–V9g: the direct check with an injected answer, the closing-window veto, the recorder-source premise, the atomic manifest write)
f61a1f23fe31a479d04d4fd98cd59c66a9b018e0ef6c5f52459e2bea4094f84c  MROF_ACTUAL_STATE_INVENTORY.md (supersedes 50d0ddc7… — row 7 records the W2-A4f wiring, row 20 the wave-two module)
```

God's Eye View — the read-only dashboard (`analysis/godseye/`, Amendment 12):

```
e79dd336adfea628846db28c3d4019ea0b4f2fad72aa00d6fac5cc1e3da78bf0  ../godseye/godseye_registry.py (MROF-GODSEYE-REGISTRY-1.0; supersedes f7c4d222… — resolve() judges each wave-two family exactly as mrofyt_wave2 does (G11d), and DEMOS: one scripted mechanism scenario per hypothesis with a counter-example, every one run through the frozen detector by G11–G11c; Amendment 13. Earlier: hypotheses, levels, context and the discrepancy record as the frozen code has them; G1b reproduces every frozen detector from its written conditions)
71126ff55621e752576179e7e6f937b0410dc76eedb5bde56a4487507ca82aaf  ../godseye/godseye_policy.py (MROF-GODSEYE-POLICY-1.0: EXPOSED / BLIND / PROTECTED_UNLISTED / UNKNOWN, fail closed; event-level field list; strip-and-scan boundary; outcome lock read only)
bb5ce978700145faebd3d211ebbe4232c55e5081661363eaf9255b9827a3a328  ../godseye/godseye_replay.py (bounded raw reads: byte-offset search, 250,000-row cap that says truncated, book rebuilt with the runner's frozen KLevelBook, depth never invented)
b88ac63e1a71741587956e4f5b21c81145975a3dd78e222cae49c2fa9b4ab040  ../godseye/godseye_export.py (MROF-GODSEYE-EXPORT-1.0; supersedes dc4d9793… — a file found unreadable is remembered in out_dir and not opened again until its size or time changes; earlier 7fb480f5… — a run set aside by recover 1.4 as SKIPPED_UNREADABLE_FILE carries the file name and the Windows error into the health and session sections; earlier 60e463e3… → the replay windows file is split once per pilot run into one piece per (session, instrument) of inspectable sessions, so a routine export reads a small index instead of ~100 MB; a session whose only audit flag is RECONSTRUCTED_RUN_NOT_SELF_VERIFYING counts as complete, labelled; Amendment 14. Earlier 16aa4c57… → progress section (complete-session rule, runbook milestones, checkpoint clock, accrual counts), disk runway, next scheduled market change, resolved conditions for wave-two families; Amendment 13. Earlier: reports + bounded capture tail -> one sanitized snapshot, atomic, refuses to write on any event-level key outside the exposed section, refuses an out_dir inside the capture folder)
8b61f9abbf5b7db3aae302f086038f02d8b57713822d4341a86993a4824ffa9c  ../godseye/godseye_server.py (the evidence endpoint matches the approach id as well as the time (two levels approached at one instant no longer swap evidence); MROF-GODSEYE-SERVER-1.0; supersedes 775e412f… — serves replay windows one (session, instrument) piece at a time, at most four held; re-reads the exposure ledger when it changes; --open opens the browser once listening; --refresh N re-runs the export every N s as a separate below-normal-priority process (the launchers use 300); Amendment 14. Earlier: stdlib HTTP on 127.0.0.1; policy re-checked on every replay request; stale after 15 min; last good snapshot kept)
b0aaf0743b2f87c3661bfeaa9fc02caeb24b6c81da6dafd650e97147f9588de1  ../godseye/godseye_demo.py (MROF-GODSEYE-DEMO-1.0: labelled synthetic capture + reports through library entry points only; its own ledger, inside the demo folder)
f3752ad75562bfc4a46f60da9e8e05c9c7c314cd9167e7bfce57a58a0604205a  ../godseye/tests_godseye.py (46 tests, G1–G14c + G8f; supersedes 041eaffd… — G14c no re-read of a known-unreadable file; earlier a264c7de… — G14 the unreadable-file verdict reaches the page, alerted, capture untouched; G14b shared-gap alerts capped; earlier edc2d6bf… → G12e reconstructed-only sessions complete and labelled, G13–G13d the replay split, the server's bounded pieces and ledger re-read, the launcher, the refresher; earlier 3d2d5111… → G11–G11d theatre scripts vs the frozen code, G12–G12d study progress, clock, runway; Amendment 50, supersedes 3791e3ad…: reads the dashboard's own files (app.js, the launcher, the server source) as UTF-8, so it passes on Windows as well)
23517ae39a7fbb6a7cb4a271c858057e2c02033105fefaa9f9beb870179ee39a  ../godseye/static/app.js (supersedes a19771cc… — alerts name a run the drive cannot read and cap shared-gap warnings at the five largest plus one summary line; the orphan table shows the unreadable file; replay level labels drawn over the candles on a dark box; earlier a19771cc… → the page sends the approach id with every evidence request; earlier 44bfe9ea… → the progress rail names sessions relying on reconstructed manifests; earlier 0fd3a368… → progress rail, schedule-aware alerts, runway, watchdog notifications, funnel bars)
c0d29207c0b283751bd38e5b4c614b3f4e86025c4b0c09ae3e9f40ac8a0a27e3  ../godseye/static/theatre.js (the Mechanism theatre view and keyboard shortcuts; Amendment 13)
b65447cb56b2ef6e8067095adf094413f4ffc5094c450771b530577021fd7c69  ../godseye/static/index.html
c3dd56058931c0f773d15648e5de1ce659c722d390d81a99ff6c87063c3e44a3  ../godseye/static/style.css
ea11ca5285b42825ad3f272b38a3903274849d3713aefa3a1fe5e7a4752c8762  ../godseye/GODS_EYE_README.md (architecture, permission model, setup, the four views, blind enforcement, discrepancy record, adapters, verification, blockers, user guide)
8169159cbf3444a82bc59538d6053fc4c693606c7d4c6f7f73e811f42fb635f6  ../godseye/launch_godseye.bat (supersedes a3cf2105… — the server opens the browser once listening instead of racing it; reviewed, not executed: no Windows here)
6d52566b3cd6dcc310517733fc94b4cdc355beecd10fe3ff7260082040420b36  ../godseye/export_godseye.bat
8799ff3dc698a7f2a186be1dc18c3c35e1697bce554f350b9f77f74ca17fd21e  ../godseye/godseye.config.example.json
ec8366a0e493efe33963a227bda8084e9f5a1e7123de66687b6881387d511c00  ../godseye/pinokio/pinokio.js (optional Pinokio launcher, dashboard only; NOT exercised here — no Pinokio)
31526b3cee7dfe325758e4eb321134897a1f52232cd4094d73581e58df480b3f  ../godseye/pinokio/install.js
e89a18767df0469c2c15262f90937e19a9577f453b9070cfc63064829fa118c1  ../godseye/pinokio/start.js
451a3544e1a854195bdb62b247186cfc15eaf70aedc49a9d0b270f63f537eb83  ../godseye/pinokio/stop.js
8d1b123206885250b9a9b21951b58e37ed318fd0d2f93656c91926135b097e16  ../godseye/pinokio/export.js
```

Modified (one file, additively — a skip path, observation hooks and a
run-id field):

```
280ad72892ec992a36cf6762d45580a3608095bc9914ee6b301452cc540710af  mrofyt_runner.py (MROF-YT-RUNNER-1.2.2; supersedes 86180aec… — reads a capture spanning two folders as one study in session order (a run present in both is read once and named), Amendment 23; earlier MROF-YT-RUNNER-1.2.2; supersedes 228d48c6… — a stat() refused in the size pre-flight is that run's IO_ERROR skip (or a STOP when the folder is gone), not a TypeError: the call lacked its wind-back argument since the 9/19 merge, Amendment 22; earlier MROF-YT-RUNNER-1.2.2; supersedes a382df95… — the quote fields are assigned in their own order (st.ask held the bid size and st.bsz the ask price; nothing read either, so no result changed), Amendment 20; earlier MROF-YT-RUNNER-1.2.2; supersedes a4a518b7… — a folder with manifest files that gives no plan stops with a count and the reasons (unreadable, other instrument, other schema) instead of "wrong folder", Amendment 19; earlier MROF-YT-RUNNER-1.2.2; supersedes 10485b66… — every row-decoding failure is CORRUPT_STREAM, and an abandoned run -- corrupt row or device error -- is wound back whole, Amendment 15; earlier supersedes c48dfe9e… — a capture folder that cannot be read, or stops answering mid-pass, STOPS the pass with no ledger; a read error on one run while the folder answers is that run's IO_ERROR skip; a run carrying both the recorder's manifest and a reconstructed one is ingested once; Amendment 11. Earlier c48dfe9e…: two no-op observation hooks for wave two; 99c9b277…: truncated/corrupt streams skipped whole; earlier: retroactive disconnect-gap correction. See REVIEW_PACKAGE_MANIFEST_v12.md)
eeb866c96f064519c34c35ef68981a2effd7db9cf4406800ae4b92e83fc04bdb  tests_mrofyt_runner.py (39 tests; supersedes 5b81b237… — R19 two folders read as one; earlier 38 tests; supersedes e01bf9b1… — R18–R18b the refused size check; earlier 36 tests; supersedes 0eb00b3b… — R17 the quote fields; earlier 35 tests; supersedes a8737602… — R16–R16b the stated no-plan reason; earlier 33 tests; supersedes 8ea5c6be… — R13f–R13j merged, R15e, R15b/R15c inject at the row-reading boundary; earlier supersedes 51e08e10… — R15–R15d)
f21c6f66a0f07e58b8e71af173e6acd6c43b1ef74e66343314739cc0ace43dff  tests_mrofyt_ingest.py (69 tests; merged from the 9/19 parallel session: adapter parse, merge and pairing paths; G6 ages its partial, Amendment 15)
146802326c487518dafab38dd8395fd51dad2bd674115ccba7b1a460d68706ba  RUNNER_GUIDE.md (merged from the 9/19 parallel session: how to run the outcome-blind ingest runner; brought up to runner 1.2.2 on merge -- IO_ERROR, STOPPED on an unreadable capture, the wider CORRUPT_STREAM catch and the wind-back)
a0db13fcd5b083706fb74d7ead792674949c895accafc7ad3a8a20f1fe5d965d  mles_v12_audit.py (supersedes 1159f125… — one capture may span two folders ("D:\\MLES_Capture;E:\\MLES_Capture"): audited as one, a run present in both audited once and reported, one folder gone is the capture gone, Amendment 23; earlier supersedes 6b522644… — discover_manifests enumerates with os.listdir and raises CaptureUnavailable with the Windows error when the listing fails, never an empty list (glob swallowed a cut-short listing on 2026-10-03 and three tools read it as the wrong folder), Amendment 19; earlier supersedes 003f03b8… — `--out FILE` writes the audit report as JSON for the dashboard, Amendment 12; no rule changed. 003f03b8…: a run still being recorded is OPEN, not failed; damaged originals kept beside recovered copies are KEPT, not failed; unreadable capture stops the audit; per-build disconnect evidence says whether the 1.2.2 repair was exercised or merely not contradicted; Amendment 11. See REVIEW_PACKAGE_MANIFEST_v12.md)
2cbb2a07ea1809f895c8ed96fb942c4bd481bdcbd4f72b299bf6d4a8add920f0  tests_mles_v12.py (56 tests; supersedes c50f7573… — T37 two folders audit as one; earlier 55 tests; supersedes 1c9b8973… — T36 the cut-short listing; earlier 54 tests; supersedes 665b0a06… — T30c, T34–T34c, T35–T35b; T30's orphan fixture is now aged, because a file written a second ago is what a live run looks like)
cdf6d14cfd324225340795932eac96c830e4eb936a3d7dee686141fd9e6fd534  NT8_RECORDING_RUNBOOK.md (supersedes 1c47b9c9… — §8 names the dashboard and the `--out` files it reads; earlier: §8 lists the wave-two command)
```

The pilot line above (51c2996f…) is superseded in Amendment 12 by:

```
b598a10e9b7790c46462f85c8a3f5114c4d913b21100b0e4bc10ed9444204381  mrofyt_pilot.py (MROF-YT-PILOT-1.2; supersedes 2b6efce2… — merged 9/19 work: PilotRunner winds its own observation buffers back with an abandoned run, Amendment 15; earlier supersedes f81c6b14… — a window keeps the level snapshot only when its session is not blind (the validation sessions grow weekly and are never written); Amendment 14. f81c6b14… supersedes 51c2996f… — `--windows-out FILE` writes the decision windows of EXPOSED sessions only (MROF-PILOT-WINDOWS-1) for the dashboard's replay, and each window record carries the approach id, side and the runner's levels; no detector, threshold, level, window, baseline or feature definition touched — P10d re-pins the frozen signal hash; Amendment 12)
eee416353fd6b94f932fee21f5d0368f186e4ede75a1e15bcb8b4fd625113e44  mrofyt_costs.py (MROF-YT-COSTS-1.0: what a mid-to-mid path result keeps after commission, spread and stop slippage, every event and one position at a time, with a spread x slippage sensitivity grid; accounting, never a rule; Amendment 25)
fd1755fb3607509b0d3e06dc8c6d6dc4e3712d7b23c74801567efde10bd6d192  mrofyt_risk.py (MROF-YT-RISK-1.0: drawdowns, losing streaks, bad days and contracts for a risk budget, resampled from the trades one account could take, in three scenarios -- as sampled, half the edge, no edge -- and sized on the half-edge one; a sample with under 20 trading sessions is flagged; Amendment 25)
8799e95096901f05d71b6e3cb86a2c4ad392465419b1e39eb7a7a3baea43b1b8  tests_mrofyt_costs_risk.py (15 tests: the cost and path arithmetic, the daily stop, the scenarios, the seed, streaks beyond the recorded days, sizing, and the frozen DEV report reproduced; Amendment 25)
43513abb03041ca34b426ad82fc434ed49997cef2dfb26b3e2765b1ee8180426  mrofyt_exitstudy.py (MROF-YT-W5-EXIT-1.0: wave five, when a winning run is ending -- eight tape signs against a plain 10-point trail on every 20-point run of the DEV tape, Holm over eight, at most three nominated; and the half-life curves 5 s .. 3 h of every wave-one and wave-three family; DEV only unless --evaluate --unblind; wave four's runner, hooks only; Amendment 25)
755d5e9c574a661cc7da557f24db7810db5c3bcbf5762539e68f1457ae9ea460  tests_mrofyt_exitstudy.py (19 tests: the trail against a re-implementation, the run state, each sign, a planted exit edge found and noise rejected, the cooldown, the unblind refusal, causality under a cut tape, the abandoned-run wind-back, evaluate's two modes and the ledger, the half-life curve by hand, wave-one ledger identity and the frozen hash; Amendment 25)
3bcd8c642dc8cf478d81cdd611bc594245dc489e95d8923696c2c3d1be6299b8  MROF_YT_WAVE5_EXIT_REGISTRATION.md (FROZEN 2026-10-26 before any recorded session was read by it; Amendment 25)
01e8c8878cb12b94f7bfee7f289ef840f28dca6000ca5fb80d74da930f14f230  mrofyt_context.py (MROF-YT-CTX-1.1, the version string unchanged because the ledgers record reads by it; supersedes f4c13bfc… — the stamp check leaves the minutes of the cash close, 15:50 to 16:14 ET, out of the peak and of the ranking: on the real ES export the closing minute carried several times the open's volume with a sharper jump, and a correctly stamped file was refused; misstamped files are still refused; nothing else changed, Amendment 67; earlier MROF-YT-CTX-1.1; supersedes 708c38ef… — the export's file name may give the contract as NinjaTrader's newer "NQ SEP16" as well as "NQ 09-16", both read as NQ 09-16; two files of one contract (the same contract under both names, or two series without a month) stop the read before anything is computed instead of one overwriting the other's sessions; nothing else changed, Amendment 51; earlier 708c38ef… supersedes 09bf75a6… — the stamp check ranks only minutes at or above half the peak average volume, so a thin minute with a sharp jump cannot outrank the cash open; BOM-tolerant reading; one parsing loop shared with mrofyt_smt; a Tick export stops with that reason, Amendment 27; earlier MROF-YT-CTX-1.0: long, short or neither by 10:30 ET from NinjaTrader minute exports -- 13 features, 676 rules, month-clustered t, Benjamini-Hochberg; searched on 2019-06-01 .. 2026-06-30, judged on every session before 2019-06-01, which no study in this repository has read; each mode drops the other's bars unread; nothing from 2026-07-01; Amendment 25)
739a46727f63ff76b9bd9a43f69760fae872f02a697cf1a73f51c58720db946b  tests_mrofyt_context.py (23 tests; supersedes 51c0778a… — X6e ES's shape, the closing minute outweighing the open, names 09:30, and the same day five hours late is still refused, Amendment 67; earlier 22 tests; supersedes 7fbdefcc… — X14 the newer contract names read identically to the numbered ones, and a folder with one contract twice or two month-less series stops, Amendment 51; earlier 21 tests, 7fbdefcc… supersedes fc334024… — X6a the peak filter of the stamp check, Amendment 27; earlier 20 tests: both DST regimes, end-of-bar UTC stamps, contract names, the value area, a day's statistics, the stamp check and its two refusals, the front contract and the same-contract gap across a roll, a planted context edge found and the noise rate bounded over 40 datasets, the split never crossed, the July 2026 refusal, evaluate's two modes, causality; Amendment 25)
55539749c0d916c6035b443c125fb5e41a4e445bc1235f837c3334486372aed5  MROF_YT_CONTEXT_REGISTRATION.md (supersedes 2a62f740… — §1 and §10 state the stamp check's peak filter, a precision of the implementation made before any real bar was read, Amendment 27; FROZEN 2026-10-26; Amendment 25)
9a2aca7a98aa2237dafc1520e51a993bcb48be872ec8954bc32f5d177adefb2e  mrofyt_levelbreak.py (MROF-YT-W6-LEVELBREAK-1.0: wave six part A -- L2 with a fixed, a STRUCTURAL and a FLOW-INVALIDATION stop, L4, and L2 filtered by TRAPPED volume, net of costs, Holm over five; DEV describes, a replay holdout folder (sessions before 2026-09-01 only) or the --unblind checkpoint judges; wave three's runner, hooks only; Amendment 26)
1e2a0b8a6696c4b5be78dd5a16e9ffe61d2022755e1133972e6b45f9f22a4737  tests_mrofyt_levelbreak.py (11 tests: the path exit against wave three's reference scan, the structural stop, the flow invalidation, the trapped-volume hook, end to end with a suite-only plumbing detector, the trapped filter, evaluate's modes, the holdout folder rule, wave three unchanged, the wind-back; Amendment 26)
24ce2cc539a662ce34fdf8ede80e718b2b548144ebf3fe2e3cf0e7ff8ee7c212  mrofyt_smt.py (supersedes d518956b… — reads through mrofyt_context's parsing loop (an aggregator class, no second copy of the loop), Amendment 27; earlier MROF-YT-W6B-SMT-1.0: wave six part B -- NQ failed and held breaks of yesterday's high and low on minute bars, ES confirming or not, four fixed tests, month-clustered, Holm; read on 2019-06 .. 2026-06, judged on the years before 2019-06-01; Amendment 26)
d1d50f8506448287dada036d413f60ab162bf25fe12f2740752d548b2714cd64  tests_mrofyt_smt.py (6 tests: events, ES timing, the outcome, the clustered difference by hand, a planted edge found and the noise rate bounded, the split end to end; Amendment 26)
bfb34438a90a5335df8a2265bced46d51ff40acf8bf560b7f16595249a69993b  MROF_YT_WAVE6_LEVELBREAK_REGISTRATION.md (FROZEN 2026-10-26 before either tool read real data; Amendment 26)
759f808b16eec78bc3edf15fa8cce7f72e3e049c6303762816629089069d5063  mrofyt_flowlevels.py (supersedes d25b41dd… — yesterday's POC / VAH / VAL count in every recording run of the session from the run's first mid (they had never been reachable after the session's first run), and a HELD entry must still be beyond the level at its entry tick; the ledgers through mrofyt_ledgers; Amendment 36; earlier MROF-YT-W7-FLOWLEVELS-1.0: wave seven -- failed and held breaks of the levels the order flow builds every day (one-minute swing highs and lows, absorption prices, yesterday's value area), graded A+ / A / B / skip on five order-flow points, with a structural stop and four exits: the next level ahead, a tape exit with no target, half and half, and the original 25 / 15; nine tests, net R after costs, one position at a time, Holm over nine; DEV describes and freezes two cuts, a replay holdout folder (sessions before 2026-09-01 only) or the --unblind checkpoint judges; wave four's runner, hooks only; Amendment 28)
02e2922721070580af1e51d4ce53ac606c5b19b092c509cf454d11f543eb9e01  tests_mrofyt_flowlevels.py (20 tests: the search tree against a brute-force scan, swing / absorption / value-area levels and merging, FAILED and HELD by hand with their stops and trapped volume, which way a level breaks, fresh and absorption, the grade and confluence, E1's target rule, the bracket, the tape exit sign by sign, E2 / E3 / E4, costs and the hybrid's halves, one position at a time, the grade slope on planted and flat data, end to end, evaluate's modes, the holdout folder rule, wave four unchanged, the wind-back; Amendment 28)
c59c4a02e5d8e1124ab7ae7276ba362f8e4243b963f3f6cc29d4f2da7c99f63f  MROF_YT_WAVE7_FLOWLEVELS_REGISTRATION.md (FROZEN 2026-10-30 before the tool read real data; Amendment 28)
1d60048710432ba4302b6c8c85bf4c333bb1b3b4ad264c72a319ffc9408168e7  mrofyt_l2variants.py (supersedes 7773c52c… — compressed_paths: one set of compressed mid paths per read, shared by every wave that scores it; the wind-back logs only the run's own test-number writes instead of copying the whole dict; the ledgers through mrofyt_ledgers; no result changed; Amendment 36; earlier MROF-YT-W8-L2VARIANTS-1.0: wave eight -- wave six's L2 trades restricted to the first test of the level that session (V1), the 09:30-11:30 ET window (V2), both (V3, the operator's pick), or held at most 5 minutes (V4); every L2 (wave six's T1) beside as the reference; net of costs, session-clustered, Holm over four; nothing frozen from DEV; a replay holdout folder or the --unblind checkpoint judges; wave six's runner, hooks only; Amendment 30)
abe5ff5ad97b576671a727431142480bf85f376353fae4149ddc00c919e3d3c4  tests_mrofyt_l2variants.py (7 tests: the per-level test count, the variant rules and window edges, the 5-minute exit, end to end with wave six's suite-only plumbing detector, the holdout folder rule, wave six unchanged, the wind-back and the registration; Amendment 30; Amendment 50, supersedes 657cac97…: reads its registration as UTF-8, so it passes on Windows as well)
dd79fdbb059236200a87088d178c606c9b01baa3a83ec20f2d2a88d3fde85ec3  MROF_YT_WAVE8_L2VARIANTS_REGISTRATION.md (FROZEN 2026-10-31 before any held-out session was read; Amendment 30)
202ba97eaa51b597558ded7181d9b46b41df32816dab2686fddef805372a9ed9  mrofyt_l2targets.py (supersedes e05963e7… — the shared compressed paths and ledgers; no result changed; Amendment 36; earlier MROF-YT-W9-L2TARGETS-1.0: wave nine -- wave eight's L2 trades, same 15-point stop and 30 minutes, with three targets on the same trades: FIXED 25 points, NEXT LEVEL (the nearest of the six daily range levels and the session VWAP at least 10 points ahead, 2 ticks short), SCALED (25 points x the recent average daily range over its DEV median, 10-75 points); four paired tests against FIXED on every L2 and on the first test, session-clustered, Holm over four; the uncapped excursion described; DEV describes and freezes the median range, a replay holdout folder or the --unblind checkpoint judges; wave eight's runner, hooks only; Amendment 31)
a592203137036470b93cb70807ebee55aada24bfd847f64922ab988e1748fe68  tests_mrofyt_l2targets.py (10 tests: the two targets and their fallbacks, the uncapped excursion, the recent range, the paired test on planted and null records, end to end with wave six's suite-only plumbing detector, evaluate's modes, the holdout folder rule, wave eight unchanged, the wind-back and the registration; Amendment 31; Amendment 50, supersedes 47c8833f…: reads its registration as UTF-8, so it passes on Windows as well)
e1f651a02feb7fdb80de6ecaed00b55f69f5477911a379ac8bcb395380bde683  MROF_YT_WAVE9_L2TARGETS_REGISTRATION.md (FROZEN 2026-10-31 before any held-out session was read; Amendment 31)
205aaeedb5eca77b530c873546dd48e02675ba403c6ed3f878cf9094065aec61  mrofyt_closereclaim.py (supersedes a73c599d… — the shared compressed paths and ledgers; no result changed; Amendment 36; earlier MROF-YT-W10-CLOSERECLAIM-1.0: wave ten -- break and reclaim on one-minute candle closes at the six daily range levels: a close a tick or more through, a close back within 5 candles, the order flow confirming the reclaim (the candle's net aggression and the last 10 s, z >= 1.0); faded at the reclaim close with wave six's T1 exit; every filtered reclaim and the first test, Holm over two; the unfiltered reclaims and L2 (wave eight V0 / V1) beside from the same read; nothing frozen from DEV; wave nine's runner, hooks only; Amendment 32)
40f149d5d8126c42b1079839912973ffb03686a73cd3af84997352ad367d46b8  tests_mrofyt_closereclaim.py (8 tests: sides and minute closes, the episode by hand (reclaim, held break, the break the other way, numbering), the order-flow filter, clock-minute counting across skipped minutes, end to end, the holdout folder rule, wave nine unchanged, the wind-back and the registration; Amendment 32)
3a79729e9dddee1dd341187c6182fef39c093ba684781a3abfa4834f6f05cd64  MROF_YT_WAVE10_CLOSERECLAIM_REGISTRATION.md (FROZEN 2026-10-31 before any held-out session was read; Amendment 32)
b7d56c9108472df1c1df199a14ee7d923d16e66a89341a48fcc0f65f71659a10  mrofyt_earlylevels.py (supersedes 17b13bc9… — a WICK window that runs out on the far side of the level starts the next break at that tick, as EARLY and CLOSE do; the hourly Eastern offset is public (et_offset_hourly); the shared compressed paths and ledgers; Amendment 36; earlier MROF-YT-W11-EARLYLEVELS-1.0: wave eleven -- an EARLY entry after a one-minute close through a level (the first 10 s tick back through with aggression against the break, z >= 1.0, within 5 candles) on the six daily range levels, E1 / E2 under Holm over two with L2, wave ten and a 10 s WICK analogue beside; and four more level groups judged apart, each with WICK, EARLY and CLOSE entries: A confirmed 1-hour and 4-hour swings (with first tests), B the opens, C VWAP and its bands, D PP / R1 / S1 / M2 / M3, Holm within each group; fixed 25 / 15 tested, wave nine's scaled target beside; nothing frozen from DEV; wave ten's runner, hooks only; Amendment 33)
bf60724e3d51adb5d973915ce8498f079d12448394d7db12bd9403d8a7390a9e  tests_mrofyt_earlylevels.py (10 tests: candle buckets in Eastern time, confirmed swings and their expiry, the swing session limit, the three entries by hand, CLOSE on the MAIN levels equal to wave ten, end to end with the scaled column, unblind, the holdout folder and A_ref refusals, wave ten unchanged, the wind-back and the registration; Amendment 33)
a00d0f9d6accf7fb6d220093a9a824d442c3bd463cba79f9b8959eeed9925063  MROF_YT_WAVE11_EARLY_LEVELS_REGISTRATION.md (FROZEN 2026-11-01 before any held-out session was read; Amendment 33)
ae021dd8fdf07ef955345df002c0c7d1fff580270c9812a1a9cb34204d4ca0b8  mrofyt_l2context.py (supersedes cc648ca1… — the shared compressed paths and ledgers; no result changed; Amendment 36; earlier MROF-YT-W12-L2CONTEXT-1.0: wave twelve -- two day-context filters on L2 fixed in advance and known at each trade, any hour: TREND removes a fade against a strong day trend (price at least 0.25 x the recent average daily range from the session VWAP, the trade against that side), BIG DAY removes trades once the session range so far reaches 1.0 x that range; kept minus removed on every L2 and the first test, session-clustered, Holm over four; an event-calendar split described when given; nothing frozen from DEV; wave eleven's runner, hooks only; Amendment 34)
42d75d9f283fd9fd80cb1d6a8f0223313f2809b4b135863237efea8a75c1ff63  tests_mrofyt_l2context.py (7 tests: both filters and their boundaries, the kept-minus-removed test on planted, null and thin records, the calendar file, end to end with the calendar split, the holdout folder and calendar refusals, wave eleven unchanged, the wind-back and the registration; Amendment 34; Amendment 50, supersedes 0aaa060d…: reads its registration as UTF-8, so it passes on Windows as well)
7c1c23907426610b2e2b9d6315961e6ec988ba82780cda30493272fbd441265a  MROF_YT_WAVE12_L2CONTEXT_REGISTRATION.md (FROZEN 2026-11-01 before any held-out session was read; Amendment 34)
907340ac90c1d3bef162d5149d82da5e5985c9b2965cdbacf13addc35d3ba95a  calendar_2026_events.csv (FOMC, CPI and jobs-report days July-December 2026 for wave twelve's described event split; taken from several published calendars that agree, the official Fed and BLS pages being unreachable from the build environment, so to be checked against them; Amendment 34)
1b547f5622603f4bec4ebb4f43959e9aa6ea081fce58cd738a0fe26e5131e349  mrofyt_valuearea.py (supersedes 771a4458… — yesterday's value area looked up once per run and session instead of on every 10 s tick; the Eastern offset from wave eleven's public helper; the shared compressed paths and ledgers; no result changed; Amendment 36; earlier MROF-YT-W13-VALUEAREA-1.0: wave thirteen -- back into yesterday's value area with speed: the cash-session volume profile from real trades (1-point bins, 70 %), out 2 points beyond VAH or VAL, back in by a tick after a 4-point move in 30 s with aggression into value at z >= 2.0, faded into value 09:30-15:30 ET; VA1 the fixed 25 / 15, VA2 the POC, VA3 the far edge and VA4 wave nine's scaled target each against the fixed 25 on the same trades, Holm over four; nothing frozen from DEV; wave twelve's runner, hooks only; Amendment 35)
e4664eb89151a6a7487d579f5d5f00e2b27820abde8916b7cfbed12a78686296  tests_mrofyt_valuearea.py (8 tests: the cash profile and value area with the completeness rule, yesterday's value area, the re-entry by hand (fast, slow, weak, late, none), the targets, end to end with suite-only plumbing (completeness, speed and flow relaxed and restored), the holdout folder and A_ref refusals, wave twelve unchanged, the wind-back of the profile and the registration; Amendment 35; Amendment 50, supersedes 5a041781…: reads its registration as UTF-8, so it passes on Windows as well)
a9ec51fe4a27cf49c78093f84788ef749d96bd1e8c1e89999beceb95812ea0a0  MROF_YT_WAVE13_VALUEAREA_REGISTRATION.md (FROZEN 2026-11-01 before any held-out session was read; Amendment 35)
a9b761f0bee073d9ecf6a1a827a2ed74667922a60ca6414e305b21e00bc881bd  mrofyt_ledgers.py (supersedes b4aa4bc9… — every ledger is written and closed before the call returns, and read back through a closed file: the checkpoint records the exposure ledger once per wave, each call reading the one before, which under a Python without reference counting (PyPy) read an unwritten file and lost the ledger; the bytes written are the same; Amendment 44; earlier supersedes bd8b8e7c… — adds record_history_read for the one-time reads of the minute-export years before 2019-06-01 (MROF_MINUTE_HISTORY_EXPOSURE.json); the two existing functions unchanged; Amendment 39; earlier the replay-holdout and EXPOSED_PILOT_DEV ledgers that waves seven to thirteen write, one copy keyed by the wave's version string; byte-for-byte the records the seven copies wrote; Amendment 36)
6ff7f5f868a703599368f023b31478bd1adba5e5e6c08c53e8f895d7b7d06c55  tests_mrofyt_shared.py (8 tests, SH1–SH8, one per code-review finding: the shared ledgers, yesterday's value levels in a later run, HELD still beyond at its entry, the WICK window that runs out on the far side, one value-area lookup per session, the public Eastern offset across both clock changes, the shared compressed paths, the wind-back log with a reused approach number; SH3 and SH4 fail on the code before the fix; Amendment 36)
18785d76963af6ce89225931def167a4a7dff2a83c08425d4821fe4c8b8c202d  mrofyt_l2firstsignal.py (MROF-YT-W14-L2FIRSTSIGNAL-1.0: wave fourteen -- the primary test on the unseen days: wave six's L2, only the first L2 signal at each level per CME session, any hour, target 25 / stop 15 / 30 min, one position at a time, net of costs; NQ PASS = 30+ trades, the session-clustered 95 % interval of net a trade above 0 and still > 0 without the best day, else NOT PROVEN with the reason; a held-out read under 30 trades shows the count only and withholds every result; MNQ described; wave eight's runner, hooks only; Amendment 37)
275ebce5362f64ff996ef540ff2134c6047770d270631cc820b4491fc61e31d8  tests_mrofyt_l2firstsignal.py (6 tests: the first-signal rule by hand (shared levels, used-up levels, no level, sessions and instruments apart), the verdict by hand (too few, PASS, one big day, a loss, MNQ), the registration's DEV row from the saved DEV report (12 / 7 / +9.44, and 13 by the earlier set-of-levels key), end to end with wave six's suite-only plumbing detector, the withheld held-out report (nothing but the count on screen or in the file) and the shown verdict, wave eight's runner unchanged, the refusals, the exposure ledger and the registration; Amendment 37; Amendment 50, supersedes ab77fef3…: reads its registration as UTF-8, so it passes on Windows as well)
ee8b0729b8f25ff269cb4278d63f08522363135a99f1cc32522aa6c1fc0bb8ce  MROF_YT_WAVE14_L2FIRSTSIGNAL_REGISTRATION.md (FROZEN 2026-11-01 before any validation or replay holdout session was read by any tool; Amendment 37)
fdc359e0cea63fc5c591619b1ac001fcb23f660cb55beb5a7e2f4c9125dae2cf  mrofyt_obviouslevels.py (MROF-YT-W15-OBVIOUSLEVELS-1.0: wave fifteen -- L2's 10-second analogue (wave eleven's WICK entry) at three more obvious level groups, each judged alone: IB the 09:30-10:30 ET high and low (known 10:30-17:00, the window covered or none), ROUND every 100 points, EQUAL two 15-minute swing highs (lows) within 4 ticks; the first signal at each level per session, 25 / 15 / 30 min, one position at a time per group, net of costs; NQ PASS = 30+ trades, Holm over the three, the 95 % interval above 0 and a profit without the best day; a held-out read withholds a group under 30 trades; secondary to wave fourteen on sessions >= 20260921; wave fourteen's runner, no new hooks; Amendment 38)
bcc69ea3457c3bc8e89a09cddc32cc8fba275c958fc5ad1824ea31555ecc05c3  tests_mrofyt_obviouslevels.py (7 tests: the IB in summer and winter time with its coverage rule, round numbers per session, equal highs and lows from 15-minute candles (tolerance, merge, the 5-session limit), the WICK entry at these levels only and the first signal, the verdicts with Holm over the three (a group that passes alone fails after Holm), end to end on synthetic tape poking through 15,000, the withheld held-out report, wave fourteen's runner unchanged, the refusals, the ledger and the registration; Amendment 38; Amendment 50, supersedes e37724ce…: reads its registration as UTF-8, so it passes on Windows as well)
e1b25326b08db205d03c7096099736e221356684ff67b182931fa6e56ee06f5e  MROF_YT_WAVE15_OBVIOUSLEVELS_REGISTRATION.md (FROZEN 2026-11-01 before any validation or replay holdout session was read by any tool and before these levels were computed on any recorded session; Amendment 38)
3cd96ddf4c48e8cdfeab672394865c26dff6ee0f5c86a8296b61d21d169f0efb  MROF_YT_WAVE16_REGISTRATION.md (FROZEN 2026-11-02 before any part was computed on any data: 16A L2's six levels without order flow on NQ minute bars (history, month-clustered, judged once before 2019-06-01) and on the recordings beside wave fourteen; 16B a limit entry 2 / 4 ticks better for 60 s against the market entry; 16C intraday momentum (Gao, Han, Li and Zhou 2018) on NQ minute bars; Amendment 39)
2e3bf5111d2e5be37448be9f5f4d5a4fa22e088a317acdcefb1f5c16d128e01e  mrofyt_minutelevels.py (MROF-YT-W16A-MINUTELEVELS-1.0: a bar 2 ticks through one of the six levels closed back within 5 bars, first per level per session, 25 / 15 / 30 min, one at a time, net of costs; --history reads NQ minute exports with the context study's reader keeping every bar (yesterday's full-session range, last ISO week, the overnight from 09:30), month-clustered, PASS at 100+ trades with the 95 % interval above 0 and a profit without the best month; on recordings, minute bars of the mid beside wave fourteen's first L2 signals, the difference session-clustered, withheld under 30; wave ten's runner, no new hooks; Amendment 39)
d4986ef5b7e7228c028775d69839549e41897ac69c144018779a9e967e59793a  tests_mrofyt_minutelevels.py (7 tests: the minute-bar signal (wick, late close back, held and flipped, a 1-tick poke, first per level), the trade on bars (a bar touching both is a stop, the 30-minute close, a session that ends first), the month-clustered verdict, the history reader across the 2019-06-01 split with its levels checked against the written bars, the history read and its ledger, minute bars of the mid and the recordings comparison end to end with wave ten's runner unchanged, the withheld report and the registration; Amendment 39)
d7e43d4b1c44bcf76b8fb3b2222d8ffa90ffc9aa09005a192955c0363991fa8b  mrofyt_limitentry.py (MROF-YT-W16B-LIMITENTRY-1.0: on wave fourteen's signals, a limit 2 / 4 ticks better than the signal mid for 60 s, filled only when the mid trades a full tick through it, then 25 / 15 / 30 min from the limit price, missed = 0, no spread saving credited; each signal's limit minus market result, session-clustered, Holm over the two, 30+ signals; fill rate and missed winners beside; withheld under 30; wave fourteen's runner; Amendment 39)
573bf262eddbe5ded45f6fc34d899617ef7d59e37a1e44ffd2ae8517a56557de  tests_mrofyt_limitentry.py (4 tests: the fill only through the limit, the bracket from the limit price, unresolved paths; the comparison with Holm on hand-built records (a steady gain passes, missed winners do not); end to end with wave six's suite-only plumbing detector, wave fourteen's runner unchanged; the withheld report, the refusal and the registration; Amendment 39)
2921692eda2053a004de7593d020c385047047049da4e40567675c40feb470ce  mrofyt_intradaymom.py (MROF-YT-W16C-INTRADAYMOM-1.0: the side from yesterday's cash close to the 10:00 price, in at 15:30, out at 16:00, no stop or target, net of 0.50 points; month-clustered, PASS at 250+ days with the 95 % interval above 0 and a profit without the best month; described on 2019-06 .. 2026-06, judged once before 2019-06-01; the context study's reader; Amendment 39)
d1fd66618d7dc5aba9e30240fdbb63a5b5c160fb1f3971cf3043a12166293cd8  tests_mrofyt_intradaymom.py (3 tests: the side, the trade and the costs against hand-set prices, early-close and no-move days, the years never mixing; a planted effect in the judged years passes while the DEV years only describe; the missing-folder stop and the registration; Amendment 39)
4da7a9c6f65e8402e0186cf48fda81eb7a53065fc1bf08a81c6b1f6c548273de  mrofyt_checkpoint.py (MROF-YT-CHECKPOINT-1.3; supersedes 2676f61a… — wave twenty-one joins the one read, which is now made by wave twenty-one's runner (wave twenty's plus hooks); every earlier wave's report still byte-identical to its own command (CP1, CP2); Amendment 47; earlier MROF-YT-CHECKPOINT-1.2; supersedes 676af266… — wave twenty joins the one read, which is now made by wave twenty's runner (wave thirteen's plus hooks); every earlier wave's report still byte-identical to its own command (CP1, CP2); Amendment 46; earlier MROF-YT-CHECKPOINT-1.1; supersedes ca0a03fa… — --nq-only reads NQ's recordings only (the runner's instruments), every test being judged on NQ and each instrument's state kept apart; the report names the instruments read; the report file written and closed at once; Amendment 44; earlier supersedes dae80758… — wave nineteen joins the one read; Amendment 43; earlier supersedes 3c0d3373… — wave eighteen joins the one read when --a-ref is given; Amendment 42; earlier supersedes b11cc1c6… — wave seventeen joins the one read; Amendment 41; earlier MROF-YT-CHECKPOINT-1.0: every registered recordings test in one read -- waves 6, 8-15, 16A and 16B; the recordings are read once by wave thirteen's runner (every wave's hooks) and each wave's own, unchanged report code runs on that read, so every report is the one its own command gives; a headline (wave fourteen), a scorecard of every NQ row and the count of tests; wave seven and the minute-export parts named as not in the read; on --unblind every wave's version is written to the exposure ledger; no registration of its own, no rule added or changed; Amendment 40)
a6f2e87b6a66018cbf11c8ac5ae4c3330755ef904532847f64391957001e75c5  tests_mrofyt_checkpoint.py (supersedes cc11365c… — CP1 and CP2 also compare wave twenty-one; the header names CHECKPOINT-1.3; Amendment 47; earlier supersedes 60534dfd… — CP1 and CP2 also compare wave twenty; the header names CHECKPOINT-1.2; Amendment 46; earlier supersedes cb2c089d… — its header names CHECKPOINT-1.1; no test changed; Amendment 44; earlier supersedes 55ef3651… — CP1 and CP2 also compare wave nineteen; Amendment 43; earlier supersedes 7ec0df2a… — CP1 and CP2 also compare wave eighteen; Amendment 42; earlier supersedes 5cd55ce3… — CP1 and CP2 also compare wave seventeen; Amendment 41; earlier 4 tests: every wave's report from the one read byte-identical to its own command on DEV and on an unblind read, the runner classes and the frozen detector restored; the headline, scorecard, test count and the not-in-this-read list; the refusals and the frozen-file checks; Amendment 40)
b5429658b5b7660faf32b324dfbe7849afefeeb14ee87ca344e6a93e5d86696a  MROF_YT_WAVE17_CONFLUENCE_REGISTRATION.md (FROZEN 2026-11-03 before any validation or replay holdout session was read by any tool and before confluence was computed on any recorded session; Amendment 41)
1a7344acaac7fb1fd332a5a1ed8aa550211b95ac1d7e97588e46a718730a01f7  mrofyt_confluence.py (MROF-YT-W17-CONFLUENCE-1.0: wave eleven's WICK entry at every level of every family (yesterday, overnight, last week, the two opens, VWAP and bands, pivots, 1-hour and 4-hour swings, yesterday's value area, initial balance, round 100s, equal highs and lows); first signal per level per session, signals within 60 s one event; graded by the distinct families within 2 points: A+ 3 or more, A 2, B 1; FIXED 25 / 15 and WIDE 40 / 15, one at a time; C1 confluence minus none, C2 A+ minus A, C3 WIDE minus FIXED, C4 confluence makes money, Holm over four on NQ; the 1 / 2 / 3 contract ladder described, adoptable only after C1 passes; withheld under 30; wave thirteen's runner, hooks unchanged; Amendment 41)
bf663b027226849402ac411b01316fd73ba9af6a16a0943026f6be36ecfc61a0  tests_mrofyt_confluence.py (7 tests: the families, the zone and grade (two families from one price, a pivot inside 2 points, VWAP outside, a level not yet known), one event per zone, the four tests with Holm on hand-built trades, the ladder's totals and drawdown, end to end with wave thirteen's runner unchanged, the withheld report and the registration; Amendment 41)
b1b22c3207292f5dee117de243e1b778c0feb33f0bdeb7c767209c3532159dd7  MROF_YT_WAVE18_SCALEDBRACKET_REGISTRATION.md (FROZEN 2026-11-03 before any validation or replay holdout session was read by any tool; Amendment 42)
4efadd2e711e0790fe4543278a10af27c968910ba4af97c882f036ff4dae31ec  mrofyt_scaledbracket.py (MROF-YT-W18-SCALEDBRACKET-1.0: on wave fourteen's trades, stop 15 x k and target 25 x k with k = wave nine's recent 14-session range over its frozen A_ref, clamped 0.4 .. 3.0, against the fixed 25 / 15 on the same trades; B1 points a contract, B2 net in units of each trade's own stop (equal dollar risk); session-clustered, Holm over two, profitable without the best day; withheld under 30; the headline stays on the fixed bracket; wave nine's runner; Amendment 42)
30e3265bdb07a89c63dac366892d1017dc5090da05b5067141981406b1c5b542  tests_mrofyt_scaledbracket.py (5 tests: the scale and its clamp, both brackets on one hand path (the fixed stopped, the scaled at its target, in points and R), the two tests on hand-built records, end to end with wave nine's runner unchanged, the withheld report, the refusals and the registration; Amendment 42; Amendment 50, supersedes 69120db8…: reads its registration as UTF-8, so it passes on Windows as well)
0e68c099188dd60012c3399ae61154b46207a78880c2a17ccb94d606db087be6  MROF_YT_WAVE19_L2FIRSTSIDE_REGISTRATION.md (FROZEN 2026-11-05 before any validation or replay holdout session was read by any tool; Amendment 43)
f91da5a303ec706e6a5d7cf929ad1a1946bfcdc3d911bb0eb94c430a605c5275  mrofyt_l2firstside.py (MROF-YT-W19-L2FIRSTSIDE-1.0: wave fourteen's trades taken at the first L2 signal from EACH SIDE of each level per CME session -- the side is the trade's direction, so at most one short and one long per level; any hour, target 25 / stop 15 / 30 min, one position at a time, net of costs; wave fourteen's verdict (30+ trades, session-clustered interval above 0, profitable without the best day), withheld under 30; wave fourteen's per-level trades and the trades only this rule takes beside; a secondary test, wave fourteen stays the headline; wave fourteen's runner, hooks only; Amendment 43)
1eba597604bf731debd972a59d688c880a0822e76be6214c1fad233056f9c7ba  tests_mrofyt_l2firstside.py (supersedes f1a589e1… — collects garbage after writing the synthetic runs, so the suite also runs under PyPy (mles_v12_synth leaves its manifests to be closed when collected); no test changed; Amendment 44; earlier 4 tests: the per-side rule on hand-built events with wave fourteen's picks among it, the registration's DEV rows reproduced from the saved DEV report (16 trades, 11 won, +13.20; 5 extra at +16.45; 10 at +10.45 without 16 September), end to end with wave fourteen's runner unchanged, the withheld report, the refusal and the registration; Amendment 43; Amendment 50, supersedes e2268705…: reads its registration as UTF-8, so it passes on Windows as well)
647f1896c2f25661032cb6efbbe9d761edbd8b83f284cc4fe7f23d83dd8aa2c6  mrofyt_cpcompare.py (supersedes 7025e135… — a wave only one of the two reports holds (a later package adds one) is named in a note and the waves both hold are compared, with the headline; the counts summed over every wave are then left out; Amendment 46; earlier MROF-YT-CPCOMPARE-1.0: compares the NQ results of two checkpoint reports value by value -- every wave's report, the scorecard and the headline -- leaving out everything MNQ's and the bookkeeping that counts both instruments together (the runner's ledger, the session lists, wave eighteen's count of trades without a recent range, the checkpoint version and the instruments read), a last-digit float difference counted as the same value; MATCH exit 0, DIFFERENT exit 1 with each differing value named, a different kind of read or an unreadable file exit 2; reads two report files only; Amendment 44)
005f175ed266484d472eba8fd1cc6ce010b691303fe67f188082a9188ae27a05  tests_mrofyt_nqonly.py (supersedes 29e46f38… — NQ3 also compares a report from before the last wave was added: MATCH on the waves both hold, the missing wave named, a changed number still found; Amendment 46; earlier 5 tests: on a two-instrument synthetic capture with a session MNQ alone recorded, the NQ-only read gives every NQ value of the full read on DEV and on an unblind read (MATCH, the same scorecard, headline and withholding, MNQ not read); the comparison names a changed NQ value, ignores MNQ's and last-digit float noise and refuses a DEV report against an unblind one; the two commands and their exit codes; sixteen exposure records in a row keep every earlier day; runs under CPython and PyPy; Amendment 44)
439b0aa173a761a5a7b1e5e039f0ce1538490a1bd33112c9884394e61cd25d5d  mrofyt_psycheck.py (MROF-YT-PSYCHECK-1.0: the Traders Reality weekly Psy-Hi / Psy-Lo, forex calc (Traders_Reality_Lib calcPsyLevels: time('240', '0000-0800:2', "GMT"), the highest high and lowest low while in it), rebuilt from the NQ trades of each Monday session for three candidate windows -- TR_CLOCK Monday 00:00-08:00 GMT on the chart's candles, TR_4H the CME 4-hour candles opening in it (22:00-06:00 New York), FIRST_8H the project's 18:00-02:00 adaptation -- and compared with the operator's chart numbers (--expect WEEK:HI:LO), naming the window that gives every week exactly; reads trades of DEV or EXPOSED sessions only, a held-out session listed and never opened; flagged trades left out; a window with a late first trade or a 10-minute hole marked INCOMPLETE; no outcome computed, no ledger written; Amendment 45)
2903c4769d0aa127a764ed6d0de13632357de94f983f821357059b77b48af709  tests_mrofyt_psycheck.py (6 tests: the three windows in New York summer and winter time; planted extremes each window alone contains, counted by hand from the trades file; the gate and the untouched ledger; the chart match, a quarter point off and a week not recorded; flagged trades and a 20-minute hole; the command; runs under CPython and PyPy; Amendment 45)
1b5905150a9d4bfa274858bdf13bbfabb6845eae88f075472e32c514dfbc6a81  MROF_YT_WAVE20_PROFILELEVELS_REGISTRATION.md (FROZEN 2026-11-10 before any result from a validation or replay holdout session existed; discloses the two interrupted held-out reads of 7-8 November, which wrote nothing, and the chart seen while matching the Psy levels; Amendment 46)
ba35747273d2594014fe37b583fbb64670ec434c50941bd4f5fb3b5f03d97a84  mrofyt_profilelevels.py (MROF-YT-W20-PROFILELEVELS-1.0: levels of the same kind as yesterday's value area -- ONVA the overnight (18:00-09:29:59 ET) value area known from 09:30, WKVA last ISO week's summed cash profiles (3+ complete sessions), CLOSE yesterday's last cash trade at or after 15:59, MID halfway between the runner's YDAY_HIGH and YDAY_LOW; four tests of the first WICK signal at each level per session (wave fifteen's code, 25 / 15 / 1 800 s, one at a time, Holm over four); two of wave thirteen's back-into-value event against the overnight and weekly value areas (Holm over two); two of an untested POC of the last 5 sessions, 10+ points ahead, as the target of an L2 trade against the fixed 25 on the same trades (every L2, wave fourteen's first signals; Holm over two); wave fourteen's verdict, withheld under 30; secondary tests, wave fourteen stays the headline; wave thirteen's runner plus the overnight profile, the complete cash bins and the 16:00 close, hooks only; Amendment 46)
379008bde47144fc81e894235ee9dccd84739d2e4d104edadf8fede50321dcc3  tests_mrofyt_profilelevels.py (12 tests: the hooks by hand; the weekly value area and yesterday's close; the four groups' levels and the times each is known; wave thirteen's event reproduced tick for tick when handed yesterday's value, and a value area known late; untested POCs at, through and across a gap; the target rule; both versions on one path; the paired verdict and Holm; the runner leaving wave thirteen's fires, grid, value areas, ranges and ledger identical; end to end on two-run synthetic sessions with every target re-derived; the withheld report, the refusal and the registration; an abandoned run unwound; runs under CPython and PyPy; Amendment 46; Amendment 50, supersedes e0f9107c…: reads its registration as UTF-8, so it passes on Windows as well)
91123ee6d0c405a5a871af5f7962c69d6ab733ed4004c1cf472884653048b408  MROF_YT_WAVE21_SESSIONLEVELS_REGISTRATION.md (FROZEN 2026-11-13 before any result from a validation or replay holdout session existed; discloses the two interrupted held-out reads of 7-8 November, which wrote nothing, and the chart and the four Psy prices seen while matching the Psy levels; Amendment 47)
b6b51e63a5ea3cbecad52b2ba7019ea40d663c93b7ada3d9871ee3ecac94d4dd  mrofyt_sessionlevels.py (MROF-YT-W21-SESSIONLEVELS-1.0: three level kinds of the Traders Reality indicator -- PSYC the weekly Psy high and low of Monday 00:00-07:59:59 GMT and PSYH the same from the 4-hour candles, Sunday 22:00 - Monday 05:59:59 ET, both known from the window's end to Friday 17:00 ET (mrofyt_psycheck.py names the chart's one); ASIA the Tokyo session (00:00-05:59:59 GMT) high and low; LONDON the high and low from 08:00 London time to 09:29:59 ET, known from 09:30; ADR the session's lowest mid so far plus wave nine's recent range and its highest so far minus it, read on each grid record as wave eleven reads VWAP; window highs and lows from trades, a window complete with its first and last trade within 120 s of its edges and no gap over 600 s; five tests of the first WICK signal at each level per session (wave fifteen's code, 25 / 15 / 1 800 s, one at a time, Holm over five); wave fourteen's verdict, withheld under 30; secondary tests, wave fourteen stays the headline; wave twenty's runner plus the windows' trade extremes, hooks only; Amendment 47)
72c5bcc64359b427907deefab3e631b74cba6c98c371bf8b951fe79aa5478b39  tests_mrofyt_sessionlevels.py (11 tests: the window clocks in summer, in the week London is on GMT before New York, and in winter; the hooks by hand; completeness and the times each level is known; a Psy level traded all week, once a session, and not the week after; the ADR lines on each grid record and the signals at them, equal to a listed level where the line does not move; Holm over the five; the runner leaving wave twenty's fires, grid, profiles, value areas, ranges and ledger identical; end to end on three-run synthetic sessions with every window high and low re-read from the files, both Psy pairs equal to mrofyt_psycheck's and every ADR line re-derived; the withheld report, the refusal and the registration; an abandoned run unwound; runs under CPython and PyPy; Amendment 47; Amendment 50, supersedes 4c900aea…: reads its registration as UTF-8, so it passes on Windows as well)
b6fd5cede4b02adca0e9381f5fc46b68a964160169779a841fe9bb2bb8392bd4  MROF_EXPOSED_PILOT_DEV_DAYS.json (the operator's exposure ledger as the one-read checkpoint of 13-17 November wrote it: 55 sessions, 20260901-20261113, every one EXPOSED_PILOT_DEV for good; replaces the pilot's 5-day copy so that installing a package no longer rolls the ledger back; Amendment 48)
fe5fa0da48f92d2a8f49c47f05479037ca2a12501b3f517fe57118d74522755d  MROF_YT_WAVE22_STRETCHFADE_REGISTRATION.md (FROZEN 2026-11-17 before any minute export was read for this question; shows the cut it comes from and discloses the earlier minute-bar results that lower its prior; Amendment 48)
a7977d4c75a6fe1b392efc643f143350a16378cf693b505dce0ae3e78c42b6fc  mrofyt_stretchfade.py (MROF-YT-W22-STRETCHFADE-1.0: part 16A's one-minute failed break of yesterday's, last week's and the overnight high and low, every signal, split by wave twelve's rule unchanged -- STRETCHED when the close is 0.25 x A or more from the session VWAP and the fade trades back toward it, A the mean range of the last 14 sessions (5 at least), REST otherwise; 25 / 15 / 30 min on the next bars, one at a time within each group, net of costs; ST1 the stretched fade makes money and ST2 it beats the rest, month-clustered, 100+ trades, Holm over two; judged in each era, 2019-06 to 2026-06 without a flag and before 2019-06-01 once with --unblind (recorded in the minute-history ledger); beside: by year, direction and level, the first signal per level, the unsplit result; Amendment 48)
94903dcab2d7fdfe0bf126fcdfcec55296a6d3b11c2910c7c39f0d7aa48dd15d  tests_mrofyt_stretchfade.py (7 tests: the bar VWAP; the split equal to wave twelve's classify; one session by hand; the reader equal to part 16A's on one contract and across a roll, the unsplit trades part 16A's "every" trade for trade, A re-derived; the two verdicts and Holm; end to end on a planted export across 2019-06-01 with every count re-derived from the plan, the older era read only with --unblind and recorded; the command's stops and the registration; runs under CPython and PyPy; Amendment 48; Amendment 50, supersedes bce75cd7…: reads its registration as UTF-8, so it passes on Windows as well)
8e6a60210d84c69fa62cec784ac0fe5ba68b4f231e5267ce2a91f4d42e3a1950  MROF_YT_WAVE23_VWAPVALUE_REGISTRATION.md (FROZEN 2026-11-17 before any minute export was read for these questions; shows the reading of wave four's order-flow anatomy and the checkpoint results the three rules come from; Amendment 49)
5e9687c368d26734d81c9ddabd3118a00a2e594968d88e16bc09d2b5e39f08cb  mrofyt_vwapvalue.py (MROF-YT-W23-VWAPVALUE-1.0: three rules on NQ one-minute bars, with wave twenty-two's reader, VWAP and A -- RUBBER, a close 0.15 x A or more from the session VWAP with the last 30 minutes moving back toward it by 0.08 x A or more, traded toward VWAP, 25 / 15; MOMENTUM, a close 0.03 to 0.13 x A away with the 30 minutes moving further away by 0.03 x A or more, traded with it, 25 / 15; ACCEPT, part 16A's failed break of the overnight POC, VAH or VAL (the bars of 18:00-09:29, volume spread over each bar's range, 70 %) traded with the break, 15 / 25; first per direction (per level for ACCEPT) per session, 30 min, one at a time within each rule, net of costs; each rule month-clustered, 100+ trades, Holm over the three, judged in each era (2019-06 to 2026-06 without a flag, before 2019-06-01 once with --unblind); Amendment 49)
24468af3160cea65806fa6bdd50ba446349e3e938eac9f2a38bca5c1d9fdac78  tests_mrofyt_vwapvalue.py (8 tests: the overnight value area; the 30-minute move; the two zones and their edges; the brackets and costs; the accepted break against part 16A's fade; the verdicts and Holm; end to end on a synthetic export across 2019-06-01 with every trade re-derived without the module's helpers, the older era read only with --unblind and recorded, a read repeatable; the command's stops and the registration; runs under CPython and PyPy; Amendment 49; Amendment 50, supersedes 8e5f7f74…: reads its registration as UTF-8, so it passes on Windows as well)
37e99dd6765f229e9389052f7b05b07ded795c9cabc25cede81e546f90496a49  MROF_YT_WAVE24_SCREEN15_REGISTRATION.md (FROZEN 2026-11-24 before any of its fifteen rules was computed; a screen on the ten years of NQ minute bars, already read, not a test; Amendment 52)
bcf93be3e2d0371c2a3ce20fd1bafbb4a934c4514ac94ed29362f5080b2af091  mrofyt_screen15.py (MROF-YT-W24-SCREEN15-1.0: thirteen judged rules, the O2 benchmark and the pass bar -- a profit after costs in each half (to 2020-12-31, from 2021-01-01), also without the month of the largest total, 30 trades or days at least in each; long-only rules judged over the half's average holding; "yesterday" is the previous trading day, so Mondays are kept; in the package from V50; Amendment 52)
9b10e242797685cdc18d1f8ed59b2f67a46522aa3946c3f1b33046fdc6ca83bf  tests_mrofyt_screen15.py (11 tests: the minute grid; each judged rule on hand-built sessions; the pass bar; the benchmark; end to end on a synthetic export with a stray bar every weekend and one planted effect; runs with cp1252 as the default encoding as well; Amendment 52)
09061cdeae16a40fdeaf92a48a53f53232c5dd44e9c035d2edeba6b316009668  MROF_YT_WAVE25_CONFIRM_REGISTRATION.md (supersedes cec855d2… — the implementation record of section 2c added with its tool, and two operating notes; nothing above them changed, Amendment 54; FROZEN 2026-11-25 before any of its bars or recordings was read; the three rules that passed the screen, unchanged, on other markets over the same ten years (2a), on NQ's months after the screen, read once (2b), and against the measured cost of a trade on the recordings (2c); the implementation record was added with the tool; Amendment 53)
3ca08accbe85f8ecbcdc541fe727574a1ed7a0c5e5cc84a981b3233439ebefb0  mrofyt_confirm25.py (supersedes 5bc4c211… — the report file is tried before any read, so the once-only read cannot be used up by a report that cannot be written; no rule, verdict or number changed, Amendment 54; MROF-YT-W25-CONFIRM-1.0: sections 2a and 2b with wave twenty-four's own rule functions -- the market's tick and costs set around them (NQ 0.50/0.75, ES 0.35/0.60, RTY 0.20/0.30, YM 2.00/3.00) and put back; 2b's gate at 2026-11-14 for the one read, which is recorded before it is shown and refused a second time; a run stops before any rule is computed when a contract was not exported; in the package from V50; Amendment 53)
18b94b6b140ba0a20c8eb03dcbb4a1837ded4a85daef01fc5a7d7b15bb9d20be  tests_mrofyt_confirm25.py (9 tests; supersedes 9ee5428c… — C9 also the report that cannot be written, Amendment 54; earlier 9 tests: the cost table against the registration; the tick and the costs reaching A, B and E; wave twenty-four trade for trade under NQ's costs; 2a through the command on another market; the missing-contract stop and --gaps-ok; 2b's gate, window, bench, ledger and second-read refusal; a collapse named and the three half-export stops; the four verdicts; the command's stops and the frozen constants; runs with cp1252 as the default encoding as well; Amendment 53)
316eada7788a78644d6e0e8e3fd8289ec65b2a50faa8a2fccdcb11f6a8cb3353  mrofyt_tradecost.py (MROF-YT-W25C-TRADECOST-1.0: section 2c -- one-minute bars of the recorded NQ trades, wave twenty-four's own functions deciding every A and B trade on them, and at each entry and exit the spread, the contracts shown on the side taken and, for A's stops, the slip; the measured average round trip against the assumed one, at most twice it; reads NQ's quote, trade and quality files only, and only sessions from 2026-09-01 to 2026-11-13 marked EXPOSED_PILOT_DEV in the ledger, any other listed and never opened; with --out the read is saved before anything is computed from it, and --from-raw makes the report again without the recordings; Amendment 54)
d4d10ce3a21c9ab48408e1923d67ea64fa421105f67f754699c6b54135fbd183  tests_mrofyt_tradecost.py (10 tests: the clock in both seasons and the bars; the quote in force, the new lows and highs and the first touch; B's position changes and A's stop and target against wave twenty-four's functions; thirty recorder-format sessions across a contract roll and the November clock change with every measured number checked against a hand count, A and B; sessions that stay unopened, a missing depth file and a damaged run; a run that breaks mid-read leaving nothing behind; the bar; the command and the registration; the saved read giving the same report, and a report that cannot be written stopping the run before the read; runs with cp1252 as the default encoding as well; Amendment 54)
d259f7f02ad1384d317ca9024b005cc06c07b753ce615aa9850bf512513c3e7a  MROF_YT_WAVE26_IMPROVE_REGISTRATION.md (FROZEN 2026-11-26 before any of its rules was computed and before any ES or RTY bar, or NQ bar after 2026-06-11, was read: A1 busy opens only, A2 a stop from the normal day, A3 out when B is against it, judged against A itself; A and B in micros on a $150,000 prop account; the implementation record and the expectations written before anything was computed; not in V50; Amendment 55)
a0a73ff51a9ed6e1a9dba51dc3498a288025abecbc92500ae4cca24281f0b5eb  mrofyt_improve26.py (MROF-YT-W26-IMPROVE-1.0: the three changes to A through wave twenty-four's functions and wave twenty-five's costs and reader; the verdict from the NQ, ES and RTY reports; the prop account with and without the daily stop; each read once, recorded before it is shown; not in V50; Amendment 55)
1f66cf43e9d938ef46f26042755549e2d6750be855e8bfcb703acc7b428eaa2b  tests_mrofyt_improve26.py (10 tests: A against trade_a trade for trade; A1, A2, A3 on hand-built sessions; B's inputs against rule_b; the sizing; a day's dollars with and without the daily stop; the account's failures; the reads, verdict and ledger end to end; the decision rule and the registration; runs with cp1252 as the default encoding as well; Amendment 55)
a7405809f82697e8c9e03b6c8cebbd9c229c9ac25c14938dd5371ed5ff40c8ea  MROF_YT_WAVE27_LEVELS_REGISTRATION.md (FROZEN 2026-11-26 before any of its 877 strategies was computed: fourteen level groups, four events, the entry windows and five holds, both directions, counted as 181 hypotheses; half of the ISO weeks locked away by a hash of their label; stage 1 on the discovery weeks with A and B taken out, stage 2 once on the lockbox by Benjamini-Hochberg; the rules already judged on these bars listed and left out; the public ideas collected and where each went; the implementation record and the expectations written before anything was computed; not in V50; Amendment 56)
c828e3c779c278094ea996aa29e7a2c8cc4f3518bcd165cfa9e34c909c050cc5  mrofyt_levels27.py (MROF-YT-W27-LEVELS-1.0: the session grid from 18:00, the levels, the level machine (break, rejection, retest, failed breakout), the squeeze, the overnight ranges, EPROP, results in R, the week-clustered t with A and B regressed out, the two stages; stage 1 computes nothing on a lockbox session; the lockbox read once, recorded before it is shown; not in V50; Amendment 56)
0722d8a073793bfaa3a18922f308993bdaebe84fe837eaa584ed437b090017ab  tests_mrofyt_levels27.py (14 tests: the registry against the registration; the week split; the level machine; each group's levels; swings; the trades; the squeeze; the overnight ranges; EPROP; the statistics; the two stages on built data; the grid against wave twenty-four's sessions on an export; no signal changing when later bars do; a planted effect forwarded on the discovery weeks and confirmed on the lockbox, read once; runs with cp1252 as the default encoding as well; Amendment 56)
9028a8986999015cbb6ad34d1b307ff472b7160657245a38fb1486194f0ec32f  ../../src/MrofBarExport.cs (MROF-BAR-EXPORT-1.0: a NinjaTrader indicator that writes the one-minute bars of every contract of the chart's market, each contract asked for on its own, one file a contract in the format of the Historical Data window's export (UTC, bar end), with a summary written last; no order or account API; NOT compiled against NinjaTrader here, the F5 compile and the first real run are the operator's; Amendment 58)
ea29d5a588fd24f6c8a01cfd40828a09a050c79a105a92bdb2bfe5f36d7412fd  nt8_stubs_export.cs (a stand-in for the NinjaTrader members the export script uses, written from the public help pages and NOT NinjaTrader; with a fake feed for the suite; Amendment 58)
f4d93d7029299fe277e434f4c5dd60f4172720cd0aa2276b5471b9245d109155  mrof_export_harness.cs (attaches the export script to the stand-in as a chart would and reports what it asked for, printed and wrote; Amendment 58)
16004ec4ca47abe2ed35c4e38eb3bf581b24bbae4652111983df8d8b19ee848a  tests_mrof_barexport.py (12 tests, with mcs and mono: the compile on the stand-in, also as C# 5 and with one form of GetInstrument; which contracts are asked for and how; the request windows; the UTC stamps on both sides of both clock changes and the values written; the summary; what is printed; the export check on its files; NinjaTrader's time zone against the computer's; a contract that cannot be created; a chart closed in mid-run; nothing to export; a platform without one of the two request policies; Amendment 58)
13e3788da52aef576d0e05495a582133a5c1124094bb12f61cc9dd049573d21b  mrofyt_exportcheck.py (MROF-YT-EXPORTCHECK-1.0: a check of an export folder before any rule is run on it: the contracts, the trading days and their holes, what the export script said of each contract, and against a folder of manual exports every bar before the minute reader's gate; no price is printed and nothing from the gate on is compared; Amendment 58)
e35d930d58643c8bf02013d77bed9f4429e3ea3801d74829ab77e0c609af0c93  tests_mrofyt_exportcheck.py (8 tests: a clean export; a hole, an unfinished or foreign summary, an error, a bar count that is not the file's, bars that end long before the export, a contract without bars between two with bars; files that are not clean; the same, more and less than a reference; stamps an hour or a minute off, one price offset, single bars; the gate; the command and its stops; the sessions against the minute reader's across both clock changes; Amendment 58)
13f3a2858cb94f785bb7ccfad258c0ab62a1b9baa3cdc7dd068f537536ef042a  MROF_YT_WAVE28_MARKETS_REGISTRATION.md (FROZEN 2026-11-26 before any bar of its markets was read: A and B, unchanged, on crude oil, natural gas, gold, silver, copper, the euro, the yen and bitcoin, each on its own day session and costs; four data gates before any result; one number per session in units of its own risk; a pooled test per rule and class tests under Benjamini and Hochberg at 10 %; what goes on in each case; one read a market and one decision; the implementation record was added with the tool; Amendment 59)
6c0bbb7d04a5be425dd1aa8ea1402144e2c42b3ba76ecd9fbad9cf03eca7fb2c  mrofyt_markets28.py (MROF-YT-W28-MARKETS-1.0: wave twenty-four's own reader and rule functions with the market's day session, tick and costs set around them and put back; the tick seen in the files; the four gates; the per-session numbers; the decision; each market read once and the decision made once, both recorded before anything is shown; Amendment 59)
c7ae17e9880ac0602f22e8edabb1069410ebc66c70ef8859b735e57496821dd1  tests_mrofyt_markets28.py (17 tests: the table against the registration; the session and costs set and put back, after a failure too; the rules on gold's 310 minutes; the per-session numbers and the weekly statistic; the tick seen; gold from a synthetic export; the stock session against wave twenty-four's untouched path; the four gates; the reader's gate; the pooled and class verdicts on fabricated series; the once-only reads and decision through the command; the real ledger untouched; Amendment 59)
3c516d228c73fe7c98c092dcf8ba151c079504301febd9254b4baf6b87c5573d  MROF_YT_WAVE29_SPEED_REGISTRATION.md (FROZEN 2026-11-26 before the tool was written and before anything of it was computed on any recording: the fastest trade a retail account can win. NQ and MNQ quotes and trades of the 55 exposed sessions as one row every 5 seconds; a linear forecast from 48 inputs walked forward by session, for 10 seconds to 10 minutes; three ways to trade it (take, join the best price, rest deep), each paying commission, spread and a delay of 0.5 s, 1.0 s as the stress, the passive orders filled less easily than in a real book; a way qualifies at 60 seconds or more, 200 trades, a session t of 3.0, both halves and the stress; the best of each kind is frozen and confirmed once on the sessions from 2026-11-16; the implementation record was added with the tool and names the one place the code differs from the text, in the map that is never judged; Amendment 60)
f84c5291b2d2ab28d000603d55fe22b14ea60cccad0b6c5181693ad5b22d21fb  mrofyt_speed29.py (MROF-YT-W29-SPEED-1.0: the runner's discovery and checks with its own reader of the quote, trade and quality files inside 08:00 to 16:15 New York, the depth file never opened; one book per contract and session into the 5-second panel with the two passive orders; the panel saved before anything is computed and the study always made from the file as read back; the 48 inputs, the ridge forecast from sums of products, T, M and D, the map with what the best of 48 inputs reaches by chance, the verdict, the sealed frozen file, the one-time confirmation tied to the study on record; Amendment 60)
5dad88bca39c2541377cde83a622df8808de65a6e2481c3b9ff4c280544bce82  tests_mrofyt_speed29.py (29 tests: the clock; one row and the two passive orders worked out by hand; stale quotes, interruptions, what does not fill; the reader against the adapter, on stamps of another shape too; which sessions may be read; a break between runs and a damaged run; the panel file and its exact round trip; every column of every row against a slow second implementation on random tapes; the 48 inputs by hand and nothing from later, and against a slow second implementation on random sessions with holes; the forecast's algebra against the rows; every trade of T, M and D by hand; the statistics and the bar; the chance level of the best input against all 64 ways to sign six sessions; the whole study on simulated panels with nothing, with a planted forecast and with planted spikes; the confirmation and its stops; the command end to end on recorder-format runs, once-only, the real ledger untouched; the constants against the registration; Amendment 60)
c85a358f83f6561addb8eda22a9f8302c1d89273b89935b1466f648fc7f3a5b0  MROF_YT_WAVE30_CLOCKS_REGISTRATION.md (FROZEN 2026-11-27 before the tool was written and before any ES or RTY bar was read by anything: B several times a day. Three changes to B, each fixed beforehand: the same rule on two other clocks, a check that B does not hang on the minute it looks at; B's rule every ten minutes; and B's fills moved five minutes when the last three five-minute changes ran in the order's direction. The two changes are judged against B itself, session by session, on ES and RTY with a weekly t of 2.5; the five-minute give-back is measured and never judged; the implementation record was added with the tool; Amendment 61)
03c16f6d68a3211b1b79c2c05c22490f7f3af2b98c7a8b4437c1993fbb1b5bea  mrofyt_clocks30.py (MROF-YT-W30-CLOCKS-1.0: B's rule at any clock with or without timed fills, on its own minutes wave twenty-four's day_b step for step; the give-back after two, three and four five-minute changes; each rule's orders a day; the paired difference against B and its weekly statistic; the three market reads and the later months, each once and recorded before anything is shown; the verdicts from the reports; Amendment 61)
6ae7af57a330ed82be021d9a56e44a3c96aa12cdb72729a5b0a31a8f766edaf6  tests_mrofyt_clocks30.py (12 tests: B on its own clock against wave twenty-four's day_b and rule_b to the last digit; one day worked out by hand on all four clocks and with timed fills; the timed fill's edges; the give-back by hand; a session's result, the paired difference and the pooled weekly statistic by hand; a market's report against its pieces; every rule against a slow second implementation that holds the position minute by minute; the once-only reads, the later months and the ledger through the command; the verdicts on fabricated reports; the constants against the registration; Amendment 61)
7ab8199687e1bb0281226a9cfeb3f16ae58a43852c396e9afd8e17023b9733a6  MROF_YT_WAVE31_SIZING_REGISTRATION.md (FROZEN 2026-11-27 before the tool was written, before RVMR's or ATR's state was computed on any trade of A or B, and before any ES or RTY bar was read by anything: how far the market will move, used only for size. Under each of two measures, the frozen RVMR range regime and a plain 20-minute ATR against its usual level, a position of A or B decided in a HIGH state is taken at half size; a measure goes on for a rule when its Sharpe is at least 5 % higher and its fall ratio lower on both ES and RTY, and RVMR only when it also beats the plain ATR; NQ reported, never judged; the implementation record was added with the tool; Amendment 62)
0574928fc65bab5d31efed818a276794b4236b7876aa90777ef205d24011b406  mrofyt_sizing31.py (MROF-YT-W31-SIZING-1.0: the frozen analysis/rvmr/rvmr_spec.py imported and checked by its hash; the front contracts' bars in time order, overnight included; RVMR's and ATR's states at A's and B's decisions; A and B with each position halved in a HIGH state, unchanged otherwise, on their own as wave twenty-four's functions; the Sharpe, the fall and its ratio; each market read once and recorded before anything is shown; the verdict from the reports; Amendment 62)
4d6bf2d630d313d54e7386b7e65fa3e853e6b3291204b866a446abac9b4ca1a8  tests_mrofyt_sizing31.py (10 tests: the frozen RVMR file used unchanged and a changed one refused; the bar each decision reads; RVMR's and ATR's states worked out by hand on sixteen sessions; B scaled against wave twenty-four's day_b on every session and by hand on a long and a reversal; A halved; the Sharpe and the fall by hand; a market's report against wave twenty-four's own A and B; the verdict on fabricated reports; the once-only reads and the ledger through the command; the constants against the registration; Amendment 62)
03e69e320d02a35229be5ee1d938d74c686b225ac5f13bdd8671e75fc87122aa  MROF_YT_WAVE32_LATEDAY_REGISTRATION.md (FROZEN 2026-11-27 before the tool was written, before B's result was split by time of day or by the age of its position on any bar, and before any ES or RTY bar was read by anything: when in the day B earns, and for how long. B's twelve half-hour legs are reported by time of day and by age; two statements are written down beforehand, that the four legs from 14:00 earn more than half of B's result and that they earn more on NQ than on ES and RTY; BL, B's rule from 14:00 only, is better than B when it passes wave twenty-four's bar on NQ, ES and RTY and, on both ES and RTY, its Sharpe is at least 5 % higher and its fall ratio lower, and it is not collapsed in NQ's later months; the implementation record was added with the tool; Amendment 63)
b5f80f51ac4ea43c38a6bf848da3ad3327e44ef67f1059a674e323824215d9f1  mrofyt_lateday32.py (MROF-YT-W32-LATEDAY-1.0: B's twelve legs with each order's cost split between the leg it ends and the leg it starts, adding up to wave twenty-four's day_b; the tables by time of day, by group and by age with wave twenty-eight's weekly t; BL by wave thirty's rule on 14:00 to 15:30; the Sharpe, the fall and its ratio; each market and NQ's later months read once and recorded before anything is shown; the two statements and BL's verdict from the reports; Amendment 63)
9d1b7f507a376b54131a3ef2e67696e429c7b881dbffbdeb3c8a5a11365ae4f7  tests_mrofyt_lateday32.py (10 tests: the legs by hand on a long and on a reversal; the legs against wave twenty-four's day_b and against B's own result on every session; BL against B's four late legs on every session; the tables by hand on four sessions; the Sharpe and the fall against wave thirty-one's; a market's report against wave twenty-four's own B; the verdict on fabricated reports; the once-only reads, the later months and the ledger through the command; what is printed; the constants against the registration; Amendment 63)
05eecfbcd5e8d1b18ae02b4831197a4e0cec2dcfd17cfb8b45317fc75c9c4af5  MROF_YT_WAVE33_DEALER_REGISTRATION.md (FROZEN 2026-11-28 before the tool was written, before either reading was computed on any bar, and before any ES or RTY bar was read by anything: when B works, with the dealers' side read from price. FALL: the five trading days before the session fell; MODE: TREND when the autocorrelation of the morning's thirty five-minute changes is above 0, else FIGHT. BFALL, B on FALL sessions only, and BMODE, B flat from 12:00 after a FIGHT morning, are each better than B when they pass wave twenty-four's bar on NQ, ES and RTY and, on both ES and RTY, have a Sharpe at least 5 % higher and a lower fall ratio, and are not collapsed in NQ's later months; three statements are written down beforehand; the implementation record was added with the tool; Amendment 64)
ca3ffe658d4ae399c31b7939e35e7f70910030ca669eeb7c083e6ac00e2070dd  mrofyt_dealer33.py (MROF-YT-W33-DEALER-1.0: the fall over the five rows of the daily chain before the session; the autocorrelation of the five-minute changes, morning and afternoon; B flat from 12:00 after a FIGHT morning; the three statements with their Welch t, the four cells, the years and B's own last 30 sessions; B, BFALL and BMODE by wave twenty-four's bar and wave thirty-two's Sharpe and fall ratio; each market and NQ's later months read once and recorded before anything is shown; Amendment 64)
9750e2e064805f5464b65b74157dcb95c0be24df4529edb1b7fcdf379d673706  tests_mrofyt_dealer33.py (10 tests: FALL by hand; the autocorrelation by hand on a climb, a zigzag and a still morning; BMODE by hand; BMODE against wave twenty-four's day_b and against B's legs before 12:00 on every session; the three rules against wave twenty-four's own B; the comparisons and B's last month by hand; a market's report against independent sums; the verdict on fabricated reports; the once-only reads, the later months and the ledger through the command; what is printed and the constants against the registration; Amendment 64)
ceb9dd0878d22834bb1494e794b5dcfa6f90518b15477f6c71fa2aaabf8c36c3  MROF_YT_WAVE34_RANGE_REGISTRATION.md (FROZEN 2026-11-28 before the tool was written, before any forecast was computed on any bar, and before any ES or RTY bar was read by anything: how far, forecast before the open. The log of the cash range from four linear forecasts, each year fitted on the sessions before it: a 14-session average range, HAR, the options market's index at the last close (VXN, VIX, RVX from FRED), and HAR with the index. IMPLIED ADDS when HAR with the index has the smaller squared error on ES and on RTY and, over both, with a weekly t of 2.5 or more; NQ is reported; downside volatility, RVMR at 09:35, expiry days and event days are reported beside; the implementation record was added with the tool; Amendment 65)
74acdc8c89f34de6acd30641df20443528161c25a62392349c447e928f35373a  mrofyt_range34.py (MROF-YT-W34-RANGE-1.0: FRED's file checked against the market's series and read with no value from the session's own day or older than 5 calendar days; the inputs from the sessions before only; least squares in plain Python; the walk forward from the third calendar year; the losses, R2, d with wave twenty-eight's weekly t; the calendar and an optional events file of official dates; the frozen RVMR file checked by its hash; each market read once and recorded before anything is shown; the verdict from the three reports; Amendment 65)
5cb9ef3ca0b089af4be13a006cc59fcc0ad27060de7bbe79d63a87eb0d9fac79  tests_mrofyt_range34.py (10 tests: the index file and the value a session may use; the range and every input by hand; least squares on exact data and a slope by hand; the walk forward against a rule that changes in the forecast year, so that a look ahead would show; a market's numbers against independent sums on a tape whose range follows the index; the calendar and the events by hand; the verdict on fabricated reports; the once-only reads and the ledger through the command, with the wrong index file refused; what is printed; the constants against the registration; Amendment 65)
32878933b74f57aafb6fb6b06683202ddf560b5f1eb3e54be2b9094a8574aaba  MROF_YT_WAVE35_STRESS_REGISTRATION.md (FROZEN 2026-11-28 before the tool was written: planning only, it judges nothing. Wave twenty-six's account plan on NQ's ten years in another order: years of 252 sessions from blocks of 20 consecutive sessions, 5,000 years from a fixed seed, at the plan's budgets, a half and a quarter, without and with the day stop; reported: the share of years that lose the account, the year's result and its largest fall; the implementation record was added with the tool; Amendment 66)
f80069c7296a65f5b1d4739d828eb835d368bda9ae99d00a6a6c3c0d093c88e5  mrofyt_stress35.py (MROF-YT-W35-STRESS-1.0: wave twenty-six's plan and account with the budgets scaled; a session's result and lowest value; the account over a sequence; years from blocks; the six lines of sizes; NQ read once and recorded before anything is shown; Amendment 66)
fec0670061c6d773992bc31398d65b09dde4e478fb26d39d81763456b3038772  tests_mrofyt_stress35.py (8 tests: the sizes against wave twenty-six's own; the plan and the account in the history's order against wave twenty-six's account; the account by hand, at the line too; a year from blocks; the resampling where the answer is known; every size; the once-only read and the ledger through the command; what is printed and the constants against the registration; Amendment 66)
46c15c338a23d4ed949fd01d64537114dddf8d7a18b2a8757724a730dcb67d5d  MROF_YT_WAVE36_RANGE2_REGISTRATION.md (FROZEN 2026-11-30 before the tool was written, before any forecast was computed on any bar, and before any report of wave thirty-four or of any wave on ES or RTY was seen: how far, second version. The log of the cash range, of the range after 09:35 and of the range after 10:00, each year fitted on the sessions before it. Eight statements, each a change judged by what it adds to the forecast before it: the index's week and month, yesterday's move, event days, four weighted means in place of HAR, the gap at the open, one set of slopes for the three markets, the first five and the first thirty minutes. HELD when d is above 0 on ES and on RTY and, over both, with a weekly t of 2.5 or more; NQ is reported. ODDS HONEST when the base forecast's 50, 80 and 90 % calls came true within 4 points on ES and on RTY. The combination of what is held is left to a later file on the sessions from 2026-07-01, which this wave never reads; the implementation record was added with the tool; Amendment 68)
171b95cdf84173bb6f6d7f4872e7ce04e82e90197c1df75c4284a79917af7ee8  mrofyt_range36.py (MROF-YT-W36-RANGE2-1.0: wave thirty-four's rows with the new inputs, each from what is known at its hour; least squares with a constant in plain Python, an input that is 0 on every session of a fit given 0; the walk forward for any of the three quantities with the level errors of each year's fit; the odds counted in whole calls; the rank correlation; each market read once and recorded before anything is shown; the pooled fit and the verdicts from the three reports, the bar put to unrounded numbers; Amendment 68)
d5f9c3401757ff7b83167a5bd396d82fb770201697fca25c203ea04fe49542fb  tests_mrofyt_range36.py (12 tests: the three quantities and every input by hand, with a trading day that is not an eligible session; least squares with a constant against wave thirty-four's and with an input of 0; the walk forward against a rule that changes in the forecast year, the level errors and the odds by hand, the 4 points at their edge; a market's numbers against least squares worked out apart on a tape whose range follows the gap and the first minutes; the rank correlation with ties; the events left out and an event kind unseen before a year; the pooled fit against a fit with one column a market, and reports whose rows are not their own refused; the verdicts on fabricated reports, a weekly t just under and just over 2.5; the once-only reads and the ledger through the command; what is printed; the registration's tables and constants; Amendment 68)
3127c6ffa5d804a824843f15a1eb0839f0171751384bf36ea806db3cc41923aa  MROF_YT_WAVE37_USE_REGISTRATION.md (FROZEN 2026-11-30 before its tool was written, before any forecast of waves thirty-four or thirty-six was computed on any bar, and before any report of those waves or of any wave on ES or RTY was seen: A and B with the forecast. BIG5 when wave thirty-six's 09:35 forecast of the rest of the day is above the mean of the 14 sessions before, BIG30 the same at 10:00. ABIG is A on BIG5 sessions, BBIG is B on BIG30 sessions, BSIZE is B with its volatility multiplied by the 10:00 forecast over the usual. Each is BETTER THAN its rule when it passes wave twenty-four's bar on NQ, ES and RTY and, on ES and on RTY, the rule's Sharpe is above 0, the change's is at least 1.05 times it and its fall ratio is lower. Sessions from 2026-07-01 are never read; the implementation record was added with the tool; Amendment 69)
b1cc7d9c8754f55ae432d524651cf32617ae64646a81fb53cf6a66eb0541b653  mrofyt_use37.py (MROF-YT-W37-USE-1.0: wave thirty-six's own table and walk for the three forecasts; the usual of the 14 sessions before; A by wave twenty-six and B by wave thirty over the sessions that have a forecast; the three changes; wave twenty-four's bar and wave thirty-two's Sharpe and fall ratio under wave twenty-five's costs; the big days against the others by wave thirty-three's comparison; each market read once and recorded before anything is shown; the verdict from the three reports; Amendment 69)
ecc60bf52eb8e8b02bae9da0ff01c7a262bd629099ef29a8d8d3ed9163ee6d42  tests_mrofyt_use37.py (8 tests: the usual by hand; the forecasts against wave thirty-six's own walk, BIG strictly above, q by hand; A and B against wave twenty-four's own trades, the three changes and BSIZE's leverage by hand; a market's numbers against independent sums; the verdict on fabricated reports, the 1.05 at its edge; the once-only reads and the ledger through the command under the market's costs; what is printed; the constants against the registration; Amendment 69)
02630aef922e08d9355253d71ade89f9433b593a85e31140541fd77c4e1cdf41  MROF_YT_WAVE38_NEXT_REGISTRATION.md (FROZEN 2026-12-02 before its tool was written and before any session from 2026-07-01 was read by anything that computes a range: the next forecast on sessions it has not seen. Wave thirty-six's next forecast (HAR, the index with its week and month, yesterday's move, the event days; updates at 09:35 and at 10:00), fitted once on every compared session before 2026-07-01 and set against HAR, against wave thirty-four's HAR+IMPLIED and against its own inputs on the sessions of 2026-07-01 to 2026-11-13. HOLDS UP when d is above 0 on ES and on RTY, AGAINST when at or below 0 on both, MIXED otherwise; only AGAINST counts against a forecast; NQ is reported; the odds are reported, not judged. Sessions from 2026-11-16 stay unread; the implementation record was added with the tool; Amendment 75)
eb96e32aadf08b80b374fdae3ab710748966e0cdbc15fbd5932dd640f8ef0d1d  mrofyt_next38.py (MROF-YT-W38-NEXT-1.0: wave thirty-six's own rows and least squares, each forecast fitted once on the sessions before 2026-07-01; the reader's refusal at 2026-11-14 for the read and put back; the losses, the mean error, the rank correlation, the level errors and the calls that came true over the window; the stops before a read is used up; each market read once and recorded before anything is shown; the three verdicts and what the describing tool starts from, out of the three reports; Amendment 75)
795e3061f5bbebb81d0d802c85ab8ab0a18b4f8ab5fc6df83d344acd670bf302  tests_mrofyt_next38.py (10 tests: every number of a market against least squares worked out apart, on a tape whose range follows the index, yesterday's fall, the event days and the first minutes; no session of the window, and none after it, in a fit; too few sessions to compare or to fit; the three verdicts before any rounding and what each leads to; reports that are not the wave's; the events file's reach and the holes; the refusal moved for the read and put back; the once-only reads, the stops and the ledger through the command; what is printed; the registration's tables and rules; Amendment 75)
0073777ecf4109926683d88c36aefa4c2e7be174f1163ad6bbc4226aeea3a8cb  MROF_YT_WAVE39_SHADOW_REGISTRATION.md (FROZEN 2026-12-02 before its tool was written, before any session from 2026-11-16 was read by anything and before any ES session from 2026-07-01 was read by a tool that runs a rule: the third step. E as wave twenty-five decides, tracked on sessions from 2026-11-16 and read at four dates fixed now; B on NQ and ES as a new and narrower claim, ES's later months read once now and the forward sessions at the same dates; A reported beside on NQ. Wave twenty-five's verdicts, with two and a half standard errors for the forward record; only COLLAPSED drops a rule; no verdict authorizes an order; the implementation record was added with the tool; Amendment 76)
a2a2f753070eaa07832e8f7d4ff6bbe4e9bf706a9da867f4f5d5866132fe6f61  mrofyt_shadow39.py (MROF-YT-W39-SHADOW-1.0: wave twenty-four's A, B and E under wave twenty-five's costs over a window, a trade belonging to it by its entry session; the refusal at the day after a read's last session and put back; exports that must go past it; part one before part two, and a read after the verdicts of the one before; E over the three markets as one number a week and B on NQ and ES together, from the reports; every read and every read's verdicts recorded once; a dropped rule tracked no further; Amendment 76)
3214149371fe0ab909d742d510035bae0a8f3b51861e62b08b31c933ab3ddd19  tests_mrofyt_shadow39.py (9 tests: the verdict at its edges, and wave twenty-five's own with two standard errors; the windows, the four dates and what is tracked after a rule is dropped; E as one number a week and B together, by hand; the verdicts of a read on fabricated reports; a window's numbers against wave twenty-five's own later months and wave twenty-four's trades; the stops that use nothing up; the order of the reads and the ledger through the command; what is printed; the registration's tables and rules; Amendment 76)
78a6d940434faa2117a93e26a1be021cff3c160c4c93ba192929b9a7356b533a  MROF_YT_WAVE40_CLOCK_REGISTRATION.md (FROZEN 2026-12-03 before its tool was written and before any return between two clock times was computed on any of its markets: the clock. Thirteen fixed-hour lines on GC, SI, NG, 6E, 6J and BTC, eleven with their hours and side from published studies and two of this project's own; a price is the close of the last bar that starts in the five minutes before the time; one number a day, after costs and over holding that side anyway, over s; the thirteen judged together by Benjamini and Hochberg at 10 %, above 0 in each half and with every cost doubled; a second look on the later months and a forward record for what passes; the implementation record was added with the tool; Amendment 82)
2f25f6d290ae674d3c7f0f9d1ea67a1acbb9c068f4944360f64f3e1b7f004c95  mrofyt_clock40.py (MROF-YT-W40-CLOCK-1.0: the three fixes at their local times and where an instant falls in the reader's sessions; the price at a time and at the reopening; every line on wave twenty-eight's chain, front contract and costs; the gates before a read is used up, a line left out with too few days of its own; each market read once and recorded before anything is shown; the decision once, over thirteen; Amendment 82)
43c33af13608b757d3ce4e9a0d800e64ecc2faa4fe640da6260f8b76ad0a869a  tests_mrofyt_clock40.py (21 tests: the lines and numbers against the registration; the fixes against nine days by hand and the time-zone database; the price rule bar by bar; every line worked out apart on hand-built days, the weeks the clocks differ and the daily break among them; a market from synthetic exports with a planted effect; the gates; the reader's refusal; the three conditions of a pass and the thirteen counted; the once-only reads and decision through the command; what is printed; Amendment 82)
0c9e79814885463cd2d242361fe232be6c78fef87b748541b02c25e532ac853e  MROF_YT_WAVE41_EELSEWHERE_REGISTRATION.md (FROZEN 2026-12-03 before its tool was written and before E was computed on any bar of its markets: E, unchanged, on CL, NG, GC, SI, HG, 6E, 6J and BTC, each on its own day session with wave twenty-eight's costs. One number a trade, over being long anyway and over s; a pooled test (weekly t of 2.5 or more, above 0 in each half) and four class tests under Benjamini and Hochberg at 10 %; what goes on is tracked forward under a later file; sessions from 2026-07-01 stay unread; the implementation record was added with the tool; Amendment 83)
3dbe5c6c3f08247c7ebd6c1b440d0f9454b1eb00e4d1ce2515cc741632f30004  mrofyt_e41.py (MROF-YT-W41-E-1.0: wave twenty-four's own rule_e, nets and bench inside wave twenty-eight's set-up, its settings put back; a trade's x over s of the day it was bought; the gates; each market read once and recorded before anything is shown; the pooled and class verdicts, once, on at least four markets from two classes; Amendment 83)
5b8351727b53a7d806e0fbcead9ac7c5914509a53a640cbc89ce68756132480f  tests_mrofyt_e41.py (13 tests: the markets and numbers against the registration; E on a hand-built chain worked out apart; a market from synthetic exports against wave twenty-four's own functions, with a planted bounce and the costs doubled worked out apart; the gates; the reader's refusal; the pooled test and its halves, the class tests with a class without a market counted, and what goes on in each case; the once-only reads and decision through the command; what is printed; Amendments 83 and 84)
7c65ef45d89d245ae2ea69c39896014e2c880924eeaddf8c9c0050224e1a142e  MROF_YT_WAVE42_FIFTY1_REGISTRATION.md (FROZEN 2026-12-03, commit 13e1d20, sha256 e404ef6f… as frozen, before its tool was written and before any of its lines was computed on a bar: the first twenty-five of the fifty strategies written for NQ, each fixed exactly and run unchanged on NQ, ES and RTY, three of them on fewer; a price is wave forty's; a trade is its pieces, each measured after costs, over the day's own s and over holding that same piece on every day at the same risk; the twenty-five judged together by Benjamini and Hochberg at 10 %, above 0 in each half, with every cost doubled and on each market alone; the facts written from memory taken from their sources first; a second look and a forward record for what passes; the implementation record was added with the tool; Amendment 87; supersedes 11e4f5b1… — in the implementation record, the breaks caught only by the comparison of a number are eight, not four, Amendment 88)
d66f2f4c81be1bc1edf91177f2702a16c7715d9d90293980eea19bcd21891243  mrofyt_fifty42.py (MROF-YT-W42-FIFTY1-1.0: the calendar of holidays, expiries, quiet periods and quarter windows; the forecast walked forward by year; a market's prices on wave forty's rule, a piece from the day before on the contract of the day it ends; the twenty-five lines; pieces joined into trades, the round trip once a trade, the benchmark by kind of piece and half; the prices of seven markets read once each with no line computed; the gates and the holiday check before a read is used up; each market read once and recorded before anything is shown; the decision once, over twenty-five; Amendment 87)
ac19dcf077f028432a021531354d395e48e438a366ae4b3e465b5340119b0fa3  tests_mrofyt_fifty42.py (35 tests: the lines and numbers against the registration; the holidays against six years by hand; sizes, ranks and the index's changes; the forecast against least squares written apart; a piece, its cost and its benchmark by hand; every one of the twenty-five lines on hand-built days, at its thresholds; the decision's four conditions and the twenty-five counted; eight markets from synthetic exports with two planted effects, read through the command; the gates, the files beside, the reader's refusal; the once-only reads and decision; what is printed; Amendment 87; supersedes 2f4854bc… — the cases of four clock times and of the forecast's 200 sessions written with the numbers themselves, Amendment 88)
4b36fa8229caa35b6ec08c62dc5e95a3569b35bc54925c19d7bd5a6fe1ac3f41  MROF_YT_WAVE43_FIFTY2_REGISTRATION.md (FROZEN 2026-12-04, commit e5a5b63, sha256 a771bbc7… as frozen, before its tool was written and before any of its lines was computed on a bar: the second batch of the fifty, nineteen lines fixed exactly and run unchanged on NQ, ES and RTY, four of them on fewer; six left out beforehand because their data cannot be had; wave forty-two's words, measure and test, the nineteen judged together; FRED's ten-year yield beside the events file; the facts taken from their sources first; the implementation record was added with the tool; Amendment 90)
8cc2cb8b44e3b64c612c3c2845e014a108f5907da1ace45da55a00a247901c62  mrofyt_fifty43.py (MROF-YT-W43-FIFTY2-1.0: wave forty-two's tool imported unchanged for the words both share; the nineteen lines; FRED's ten-year yield and its changes; levels and 5-day returns; summer time and London's close; a day's volume and average price; the prices of seven markets read once each with no line computed; the gates before a read is used up; each market read once and recorded before anything is shown; the decision once, over nineteen; Amendment 90)
f90ca69d627c9c5eceb84ef8a16ed535f69308b3d88ba217d9cfafc41b0e8f82  tests_mrofyt_fifty43.py (39 tests: the lines and numbers against the registration; summer time, London's close, the yield's file, levels, 5-day returns and a day's volume by hand; every one of the nineteen lines on hand-built days, at its thresholds; the decision's four conditions and the nineteen counted; eight markets from synthetic exports with a planted effect, read through the command; the gates and the files beside; the once-only reads and decision; what is printed; Amendment 90)
81e0012503373b90ca189b2406013dac77314bbfcd94e440626ca2c7118e96eb  MROF_YT_WAVE44_MILLION_REGISTRATION.md (FROZEN 2026-12-04, commit ee2e069, sha256 8c3694c6… as frozen, before its tool was written and before any rule of its menu was computed on a bar: 1,074,712 rules from one menu of 67 quantities, each with the time it is known, four states against its last 250 values, eight calendar states, 92 stretches and two sides; found on NQ, confirmed on ES and RTY; the luck of the whole menu measured by 300 rotations and a rule required to stand above it, then 1,000 trades, eight of nine years, each half and costs doubled; the decision once; the implementation record was added with the tool; Amendment 94)
66112b940b325b753152be455a9dc29d9ce03a0ddb4d50db0eef0df26657ac01  mrofyt_million44.py (MROF-YT-W44-MILLION-1.0: the tools of waves forty-two and forty-three imported unchanged for the words all three share; the menu enumerated whole; each quantity from what is known by its time; x in 256ths; exact sums by bit planes; the 300 rotations, shared among processes or not, and the level a rule needs; the census and the fifty best; the prices of six markets read once each with no rule computed; the gates before a read is used up; NQ, then ES and RTY on the rules NQ names, each read once and recorded before anything is shown; the decision once; Amendment 94)
6eaf9a1ddcc6c7e1228355f7fa9b813b28d8aa900005ad1d6393c1794374c4f4  tests_mrofyt_million44.py (36 tests: the menu and its numbers against the registration; the menu's structure and a rule's name; the states at their thresholds; every quantity worked out apart on every day of a hand-built world; no quantity changed by what is not yet known at its time; the calendar; x and its rounding; the bit planes against plain sums; a rotation against pairing day by day; the level against luck's bests rule by rule; one process against several; worlds with nothing real in them; a rule's years, halves and costs; the decision's conditions; nine markets from synthetic exports with a planted effect, read through the command; the gates and the files beside; the once-only reads and decision; what is printed; Amendment 94)
e52e1b59e362932e1c34998b94d9b2ca1b46d61160e330f2c5258b19952fd33d  mrofyt_describe44.py (MROF-YT-W44-DESCRIBE-1.0: a description and no test, at the operator's request: the rules wave forty-four's NQ report names, each in one plain sentence and, by calendar year, in trades, winners and points a trade after costs, beside what the same stretch gave on every day; over all years the size of a win and of a loss, the profit factor, the worst trade and the deepest fall; wave forty-four's tool imported unchanged; runs only after the wave's decision is on the ledger and stops if a rule's trades or mean on the bars differ from the wave's report; recorded under its own name; the same numbers written as a page; Amendment 97)
3782ecb72b7a68e2a5935017d3cf77a28a9d4db1865f00e885c53450631a4381  tests_mrofyt_describe44.py (14 tests: a rule in plain words for every quantity, state and calendar state of the menu; trades in points counted by year and over all; a rule's points on a hand-built board, both sides and beside every day; wave forty-four run through its own commands on synthetic exports and then described: only after the decision, only on the bars the wave read, the planted rule's years worked out apart; the ledger entry; the text and the page; Amendment 97)
ae9a93c514d668bd2db14e220ae34ad8a54bed52729763904c09a18dcea04914  MROF_YT_WAVE45_OBSERVE_REGISTRATION.md (FROZEN 2026-12-06, commit 748f064, sha256 b6d72467… as frozen, before its tool was written and before any session it observes existed: at the operator's instruction, five rules of wave forty-four's menu that did not pass, named in a registry kept with the operator and held here by its sha256, watched on NQ's sessions from 2026-12-08 with history read for states only; eight reads at fixed dates, the eighth judging once by each rule's chance against its own luck on the observed sessions and by the five together; nothing it shows can qualify a rule, wave forty-four is not reopened, and A, B and E are untouched; the implementation record was added with the tool; Amendment 101)
984bdab48c7eeaab6754928ab4177fbe575a950c86967bdd8fb80e14f2bbf688  mrofyt_observe45.py (MROF-YT-W45-OBSERVE-1.0: the rules taken from the registry file only by the frozen sha256, each worked out by wave forty-four's own functions imported unchanged; only the files beside that those rules need; the reader's refusal at the day after a read's last session, put back whatever happens; no return asked of a session before 2026-12-08; for each rule its net points and dollars, profit factor, Sharpe ratio, deepest fall, trade frequency, the two questions, holding anyway and the word; the pairs and the groups; the chances by every rotation from 20 to D − 20; the judgment at the eighth read by Holm's steps over the five and together; the stops; each read once, in order, recorded before it is shown; the ending; Amendment 101)
0b862b1cd1f14c3fcee38a3c908fed0772bc06328bf9717700320bb65de4388d  tests_mrofyt_observe45.py (40 tests: the numbers against the registration; what is tracked, on hand-built series; luck against pairing day by day; Holm's steps and the judgment, also from a report built by hand; the registry by its sha256 and what its rules need; then made-up exports read through the command: every rule's trades against wave forty-four's own board on the same bars and its figures worked out apart, nothing asked before the first observed session, the reads once and in order, every stop, the ending and the judgment at the eighth read; the rules it names are made up and none is the registry's; Amendment 101)
```

Frozen DEV results (Amendment 24; shipped in the package from V26 because `tests_mrofyt_costs_risk.py` reproduces them):

```
e881a5bf9f9f72c201f7dd941cf9713713d7033c5452e2fba19e7bccbd72881a  MROF_YT_W3_W4_DEV_FREEZE.md (waves three and four on DEV, committed before any validation read: wave four's hypothesis set and wave three's carried pattern)
88a7caf41cd48e4a5440f3d4c8cd3ffb2ee9f61988b07a3f892015bdd1a92dad  frozen_dev_20261024/w4_nominated.json (the file --evaluate reads at the checkpoint; five LEAD rules with their numeric cut-points)
193ff50f5efc3dc96fac9ca15ee4305d9d84fb215d79a9c9e4913d4131e46252  frozen_dev_20261024/w4.json (the operator's wave-four search report)
18a576a8e787dae311ef0737b56d314e8e0ca57b3bdd9eca102bf75fef6859ac  frozen_dev_20261024/w3.json.gz (gzip -9 -n of the wave-three real-level report d37309f7…, 29 MB uncompressed)
```

Frozen DEV cuts of waves six and seven (Amendment 29; in the repository, read by `--evaluate` on held-out sessions):

```
d09cef66ac9d84a2f3df2713973990a19b6bd0ed8cfa8dd5d1426faee71d5689  frozen_dev_20261031/w6_frozen.json (wave six A4 trapped cut: NQ 0.0, MNQ 0.0)
030ee8bb3f7815ec6bd560a551615298060d812abb33101451eb32685cf798d3  frozen_dev_20261031/w7_frozen.json (wave seven trapped medians and |D| 90th percentiles; computed by the code before Amendment 36, whose two wave-seven fixes change the DEV events the trapped medians come from: to be replaced by a repeated DEV run before any held-out read by wave seven, and not to be used by --evaluate until then)
8acd658e36af878de088dae9aed7f78de9d7389e4b2eb35084a850f6703254a2  MROF_YT_W6_W7_DEV_FREEZE.md (the DEV runs of waves five to seven, the sessions read and refused, the frozen files, committed before any held-out read)
```

Archived source directives:

```
55d598a3c2e5453b9c47675f76932455dca8689084fddfd4535e5b4907def942  ../../docs/prompts/MROF_ONE_COMPLETE_CLAUDE_PROMPT_1.md
b2a0122b40e6ef140a1cb6fe7011068bfa3cc52039a75b19da54c9fc1e7ae389  ../../docs/prompts/MROF_GODS_EYE_VIEW_CLAUDE_PROMPT_PINOKIO.md (the dashboard directive, Amendment 12; archived from the upload as it was read — 166 lines — so the hash is of this archived copy)
6ec91e8954abb4efb2448cdb82f4fe01bd2d167eff335546e82217abce412c0c  ../../docs/MROF_RESEARCH_REFERENCE_AND_ROADMAP.md (outside research, the roadmap; supersedes bc34fe3e… — waves thirty-eight and thirty-nine in the roadmap and the reads of 2026-12-02 named, no result of this project, Amendments 75–76; earlier bc34fe3e… supersedes ed58df81… — wave thirty-seven in the roadmap, Amendment 69; earlier ed58df81… supersedes 4c9b8d11… — four studies of the range forecast read in full (Kambouroudis, McMillan and Tsakou; Bollerslev, Hood, Huss and Pedersen; Engle, Sokalska and Chanda; Astreka) and wave thirty-six in the roadmap, no result of this project, Amendment 68; earlier 4c9b8d11… supersedes 764016b0… — two working papers on Nasdaq-100 dealer gamma read in full (Khan; Cha), no result of this project, Amendment 67; earlier outside research on which way, when, for how long and how far, on market makers and on option data and its listed prices, with the roadmap of the describing and forecasting tools; no result of this project; Amendment 66)
fc567d0e6156a3c9eae78b90dd56a066ce59d40f374fc66c7a7cc3677c4e84a3  ../../docs/MROF_OTHER_MARKETS_RESEARCH_AND_CANDIDATES.md (outside research on crude oil, natural gas, gold, silver, copper, the euro, the yen and bitcoin, and ten sketches a market with their odds given beforehand; nothing registered, no result of this project; supersedes 4b61785c… — the Fed-day paper read in full, Amendment 79; earlier 4b61785c… supersedes 87ff17a5… — five more papers read in full, gold's hours, the month-end fix and bitcoin's trend rule taken from the papers themselves, Amendment 78; first version Amendment 77)
1c455ee85af75fde8a6319ab3375fe59e17c50705d155f5de331b016fb2ce108  ../../docs/MROF_OWN_SKETCHES_NINE_MARKETS.md (this project's own sketches, untested: ten for NQ and ten for each of the eight other markets, five statistical and five free-form, with their odds given beforehand; nothing registered, no result of this project, Amendment 80)
cea3f46adb478e51ba5f34c5be780e5beb94e6794d8a336a67edd7c7434b1788  ../../docs/MROF_NQ_FIFTY_OWN_STRATEGIES.md (fifty strategies of this project's own for NQ, untested, in two batches of 25, each with its reason, what would kill it and its odds given beforehand; written without opening a source; nothing registered, no result of this project, Amendment 85; supersedes 77c8b317… — a note that both batches were judged and none of the forty-four lines passes, Amendment 96; earlier 77c8b317… supersedes 3211dc31… — a note that batch two was frozen as wave forty-three, Amendment 90; earlier 3211dc31… supersedes 6d7c4591… — a note that batch one was then frozen as wave forty-two and that the registration governs where it differs, the lines themselves left as written, Amendment 87)
76e6eab67f6d755e3c42bf8e5169f91ed606801bd6a814ce2af04572a854f4ec  ../../docs/MROF_ARCHITECTURE_HISTORY.md (the architecture as it is now and the five before it, each with what it was, how it ended and what was kept; outcomes as verdicts, quoted from records already in this repository; no number of a later report; supersedes a18680a2… — the amendments it points to now reach 102; earlier a18680a2… supersedes de768786… — a row for wave forty-five, and the amendments it points to now reach 101; earlier de768786… supersedes c60e7c21… — the amendments it points to now reach 100; earlier c60e7c21… supersedes 0ce9b204… — a rule added, that what came through is left alone, and the amendments it points to now reach 99; earlier 0ce9b204… supersedes eea6e4d1… — the amendments it points to now reach 98; earlier eea6e4d1… supersedes b9c4246f… — the amendments it points to now reach 97; earlier b9c4246f… supersedes 4806d168… — wave forty-three's row brought to its verdict and wave forty-four's to its reads, Amendment 96; earlier 4806d168… supersedes ba2891ce… — the amendments it points to now reach 95; earlier ba2891ce… supersedes 757d31ce… — a row for wave forty-four, Amendment 94; earlier 757d31ce… supersedes a860eaef… — wave forty-three's row brought to its reads, Amendment 93; earlier a860eaef… supersedes 3113117d… — wave forty-two's row brought to its verdict, Amendment 92; earlier 3113117d… supersedes 02c2dd45… — the amendments it points to now reach 91; earlier 02c2dd45… supersedes 057d8cac… — a row for wave forty-three, Amendment 90; earlier 057d8cac… supersedes eb8b4435… — the rows of waves forty, forty-one and forty-two brought to their verdicts and reads, Amendment 89; earlier eb8b4435… supersedes 5606baad… — the amendments it points to now reach 88; earlier 5606baad… supersedes ee7b501e… — a row for wave forty-two, Amendment 87; earlier ee7b501e… supersedes 857626d7… — the rows of waves thirty-eight to forty-one say what Package V61's run gave, in words, Amendment 86; earlier 857626d7… supersedes 163a7397… — the battery's count taken out of the picture, so that it does not go stale, Amendment 84; earlier 163a7397… supersedes c1bf7ab7… — waves forty and forty-one added to what the present architecture has produced, Amendments 82 and 83; first version Amendment 81)
```

Delivered package (282 files, repo layout preserved so every suite runs
from inside it unchanged):

```
f5225e074251091074a8b839dea08bb9c378078a94a3af6f94ac1a418b63cc7f  MROF_V1_Engine_v01_6_7.zip (supersedes d62b4c7b… — the registration of wave forty-five, its forward-observation tool and its suite; 282 files, Amendments 101–102; earlier d62b4c7b… supersedes 5719340e… — the describing tool for wave forty-four's rules and its suite; 279 files, Amendments 97–98; earlier 5719340e… supersedes 4181f7ad… — wave forty-four, the million: its registration with the implementation record, its tool and its suite; 277 files, Amendments 94–95; earlier 4181f7ad… supersedes 2e013212… — wave forty-three, the second batch of the fifty: its registration with the implementation record, its tool and its suite; 274 files, Amendments 90–91; earlier 2e013212… supersedes 92e660af… — wave forty-two, the first twenty-five of the fifty: its registration with the implementation record, its tool and its suite, and the sketch of the fifty; 271 files, Amendments 87–88; earlier 92e660af… supersedes ea408a86… — waves forty and forty-one, the clock and E on eight markets: two registrations with their implementation records, two tools and two suites; 267 files, Amendments 82–84; earlier ea408a86… supersedes c24cbbe1… — waves thirty-eight and thirty-nine, the next forecast on unread sessions and the third step: two registrations with their implementation records, two tools and two suites, and the roadmap of the research reference; 261 files, Amendments 75–76; earlier c24cbbe1… supersedes 0cf468ae… — wave thirty-seven, A and B with the forecast: its registration with the implementation record, its tool and its suite; 255 files, Amendment 69; earlier 0cf468ae… supersedes c5c573eb… — wave thirty-six, how far, second version: its registration with the implementation record, its tool and its suite, and four studies read in full in the research reference; 252 files, Amendment 68; earlier c5c573eb… supersedes 87c0b766… — the stamp check leaves the cash close out, so a correctly stamped ES export is not refused, with its test, and the research reference adds two working papers; 249 files, Amendment 67; earlier 87c0b766… supersedes 26fec750… — waves thirty-three to thirty-five, the dealers' side read from price, the range from the options market and the account plan resampled: three registrations with their implementation records, three tools, three suites and the research reference; 249 files, Amendments 64–66; earlier 26fec750… supersedes 12d9769e… — wave thirty-two, when in the day B earns: its registration with the implementation record, its tool and its suite; 239 files, Amendment 63; earlier 12d9769e… supersedes ddcef204… — wave thirty-one, how far, used for size: its registration with the implementation record, its tool and its suite; 236 files, Amendment 62; earlier ddcef204… supersedes eb40bbdd… — wave thirty, B several times a day: its registration with the implementation record, its tool and its suite; 233 files, Amendment 61; earlier eb40bbdd… supersedes dd06c3de… — wave twenty-nine, the fastest trade a retail account can win: its registration with the implementation record, its tool and its suite; 230 files, Amendment 60; earlier dd06c3de… supersedes 24a9d51c… — waves twenty-six to twenty-eight, the export script and the export check: three registrations, four tools, five suites and the script's stand-in; 227 files, Amendment 59; earlier 24a9d51c… supersedes 95d40007… — waves twenty-four and twenty-five: the fifteen-idea screen, the confirmation on other markets and on NQ's later months, and the cost of a trade measured on the recordings, with their two registrations and three suites; 212 files, Amendment 54; earlier 95d40007… supersedes 385139e6… — the minute reader takes NinjaTrader's newer contract names ("NQ SEP16") and refuses two files of one contract, with its test; 204 files, Amendment 51; earlier 385139e6… supersedes b3aa5e1d… — thirteen suites read their registration (the dashboard suite, its own files) as UTF-8 so they pass on Windows, no tool changed; 204 files, Amendment 50; earlier b3aa5e1d… supersedes b829733a… — wave twenty-three: the two VWAP zones and overnight value acceptance on years of NQ minute bars, its registration and 8-test suite; 204 files, Amendment 49; earlier b829733a… supersedes deb0de66… — wave twenty-two: the stretched fade on years of NQ minute bars, its registration and 7-test suite, and the exposure ledger as the held-out checkpoint wrote it (55 days); 201 files, Amendment 48; earlier deb0de66… supersedes 58a9476a… — wave twenty-one: the Traders Reality levels (the weekly Psy high and low in two windows, the Tokyo and London highs and lows, the two ADR lines), its registration and 11-test suite, in the one-read checkpoint; 198 files, Amendment 47; earlier 58a9476a… supersedes b1bad147… — wave twenty: levels like the value area (the overnight and weekly value areas, yesterday's close and midpoint, untested POC targets), its registration and 12-test suite, in the one-read checkpoint; 195 files, Amendment 46; earlier b1bad147… supersedes 13a15dcb… — the Traders Reality Psy check against the operator's chart and its 6-test suite; 192 files, Amendment 45; earlier 13a15dcb… supersedes 0af9f5bc… — the checkpoint's --nq-only read, the comparison of two checkpoint reports, the ledgers written and closed at once (PyPy), and their 5-test suite; 190 files, Amendment 44; earlier 0af9f5bc… supersedes a0bb16ee… — wave nineteen: one first L2 signal from each side of a level, a secondary test beside the headline, its registration and 4-test suite, in the one-read checkpoint; 188 files, Amendment 43; earlier a0bb16ee… supersedes 101c43f4… — wave eighteen: the scaled bracket on the headline's trades, its registration and 5-test suite, in the one-read checkpoint; 185 files, Amendment 42; earlier 101c43f4… supersedes 5e2c3c74… — wave seventeen: confluence grades over every level family and the sizing ladder, its registration and 7-test suite, in the one-read checkpoint; 182 files, Amendment 41; earlier 5e2c3c74… supersedes 4684f71b… — the one-read checkpoint of every recordings test and its suite; 179 files, Amendment 40; earlier 4684f71b… supersedes 9f310251… — wave sixteen: L2's levels on years of minute bars and beside the order flow, a limit entry for L2, intraday momentum, their registration and three suites; 177 files, Amendment 39; earlier 9f310251… supersedes 378f7c15… — wave fifteen: the initial balance, round numbers and equal highs and lows, its registration and 7-test suite; 170 files, Amendment 38; earlier 378f7c15… supersedes 8a9eba41… — wave fourteen: the first L2 signal at each level as the primary test of the unseen days, its registration and 6-test suite; 167 files, Amendment 37; earlier 8a9eba41… supersedes 9b3f0f6a… — the eight code-review fixes to waves seven to thirteen, the shared ledgers module and the 8-test regression suite; 164 files, Amendment 36; earlier 9b3f0f6a… supersedes 551aa3bb… — wave thirteen: back into yesterday's value area with speed, its registration and 8-test suite; 162 files, Amendment 35; earlier 551aa3bb… supersedes 04aa05f0… — wave twelve: the two L2 day-context filters, their registration and 7-test suite, and the 2026 event calendar; 159 files, Amendment 34; earlier 04aa05f0… supersedes 5a9c3c57… — wave eleven: the early order-flow entry and four more level groups judged apart, its registration and 10-test suite; 155 files, Amendment 33; earlier 5a9c3c57… supersedes e21f707b… — wave ten: break and reclaim on candle closes at the big levels, filtered by the order flow, its registration and 8-test suite; 152 files, Amendment 32; earlier e21f707b… supersedes f178b353… — wave nine: L2 with a next-big-level or a volatility-scaled target against the fixed 25, its registration and 10-test suite; 149 files, Amendment 31; earlier f178b353… supersedes edf699bc… — wave eight: L2 on the first test, in the morning, both, or held 5 minutes, its registration and 7-test suite, and the frozen DEV cuts of waves six and seven with their freeze note; 146 files, Amendments 29-30; earlier edf699bc… supersedes fd06d259… — wave seven: order-flow levels graded A+ / A / B / skip with four exits, its registration and 20-test suite; 140 files, Amendment 28; earlier fd06d259… supersedes 3e934e75… — the context stamp check's peak filter and the shared parsing loop, after a review of V26–V27; 137 files, Amendment 27; earlier 3e934e75… supersedes c69b017e… — wave six: the level-break stops, L4 and trapped volume on the recordings, ES confirmation on minute bars, their registration and suites; 137 files, Amendment 26; earlier c69b017e… supersedes 98bc03c1… — context, exit, cost and risk tools with their registrations and suites, and the frozen DEV results their suite reproduces; 132 files, Amendment 25; earlier 98bc03c1… supersedes ae0f7cf3… — one study across two drives; 119 files, Amendment 23; earlier ae0f7cf3… supersedes f4529847… — the runner's refused size check skips or stops instead of crashing; 119 files, Amendment 22; earlier f4529847… supersedes 4f35d37c… — waves two to four wind an abandoned run back whole; wave two 1.1; 119 files, Amendment 21; earlier 4f35d37c… supersedes f466ee1b… — wave four: the counted search, its registration and 16-test suite; direction-matched baselines in waves three and four; the runner's quote fields; 119 files, Amendment 20; earlier f466ee1b… supersedes 64002e08… — a cut-short folder listing is a stop with the Windows error, never "no manifest"; the runner's no-plan stop states its reasons; 116 files, Amendment 19; earlier 64002e08… supersedes 5285925c… — wave three: the big-move registration, mrofyt_bigmove.py and its 27-test suite, 116 files, Amendment 18; earlier 5285925c… supersedes 092a62e0… — recover 1.6: a file Windows will not date is set aside instead of stopping the dry run, 113 files, Amendment 17; earlier 092a62e0… supersedes 14adcbf4… — recover 1.5: progress per run, oldest session first, a stop that names the drive, the folder or the refused step, the check file before any bulk read, earlier-pass manifests checked, recorder-only declarations, 113 files, Amendment 16; earlier 14adcbf4… supersedes 9a8bce6c… — the 9/19 parallel-session work merged: runner 1.2.2 decode-failure catch and wind-back, the ingest suite, the run guide, 113 files, Amendment 15; earlier c5f652c5… — a known-unreadable file is not re-read; earlier 416beef6… — unreadable-file verdict on the page, capped shared-gap alerts, legible replay level labels; earlier 694c6367… — replay evidence matches the approach id; earlier 2fa33aed… — recover 1.4 bounded reads; earlier f930879f… — recover 1.4 unreadable-file guard; earlier f930879f… — Amendment 14: replay split, recover 1.3 free-space guard, reconstructed-session completeness, pilot level trim, launcher open/refresh; earlier 4e67cd09… — God's Eye 1.1: the Mechanism theatre, study progress, runway, Amendment 13; earlier 108325dd…: adds analysis/godseye/ (19 files) and the archived dashboard directive, Amendment 12; earlier 15852c89…: recover 1.2 asks Windows, stop-never-report guards, auditor OPEN/KEPT/repair evidence; earlier 5b8e8ceb…: recover 1.1 refuses live runs; earlier ae256920…: wave two as code (mrofyt_wave2.py + suite), runner hooks, 90 files; earlier 3d34a1cb…: instant --dry-run; earlier: adds mrofyt_recover.py; earlier: pilot 1.2 validation blind + bootstrap intervals, auditor churn-after-BOOK_READY rule; earlier: truncated/corrupt-stream guard and the wave-two registration; earlier: pilot 1.1, recorder BOOK_READY repair, depth-completeness guard, retroactive runner correction. This file ships inside the zip it names, so the in-zip copy records the preceding zip hash by construction; hash the delivered artifact against the value here, not against its own embedded copy.)
```

```
cd analysis/mrofyt && for f in tests_*.py; do python3 "$f" | tail -1; done
cd ../godseye && python3 tests_godseye.py | tail -1
# run from inside the unzipped package: 1304/1304 + 46/46, identical to the repo
```

## Predecessors — reverified unmodified

```
74ff9a99e468e22326dad9e01e4ee4dc7ab90c8da7e330a6b5f9e70e9eecb91b  MROF_YT_OF01_FINAL_SOURCE_PROMPT.md
b753a09cc077267a935df37f9b531f2179d920b8f76dc6ee5788628c264f7194  MROF_YT_OF01_5_SUCCESSOR_FREEZE.md
e3da36cd63a18a22935124e852ce8f8b785e96df136d98944f7e88654b1c6847  mrofyt_engine_v015.py
```

Reverified in-suite by `tests_mrofyt_v01_6.py::B19` and
`tests_mrofyt_v01_7.py::C12`, so a predecessor edit breaks the build.

## Reproduce everything

```
cd analysis/mrofyt
for f in tests_*.py; do python3 "$f" | tail -1; done
```

| suite | result |
| --- | --- |
| `tests_mles_v11.py` | 29/29 |
| `tests_mles_v12.py` | 56/56 |
| `tests_mrofyt.py` | 59/59 |
| `tests_mrofyt_pilot.py` | 45/45 |
| `tests_mrofyt_runner.py` | 39/39 |
| `tests_mrofyt_ingest.py` | 69/69 |
| `tests_mrofyt_v01_1.py` | 56/56 |
| `tests_mrofyt_v01_2.py` | 31/31 |
| `tests_mrofyt_v01_3.py` | 32/32 |
| `tests_mrofyt_v01_4.py` | 25/25 |
| `tests_mrofyt_v01_5.py` | 36/36 |
| `tests_mrofyt_v01_6.py` | 21/21 |
| `tests_mrofyt_v01_7.py` | 15/15 |
| `tests_mrofyt_recover.py` | 51/51 |
| `tests_mrofyt_wave2.py` | 30/30 |
| `tests_mrofyt_bigmove.py` | 28/28 |
| `tests_mrofyt_discover.py` | 17/17 |
| `tests_mrofyt_exitstudy.py` | 19/19 |
| `tests_mrofyt_costs_risk.py` | 15/15 |
| `tests_mrofyt_context.py` | 23/23 |
| `tests_mrofyt_levelbreak.py` | 11/11 |
| `tests_mrofyt_smt.py` | 6/6 |
| `tests_mrofyt_flowlevels.py` | 20/20 |
| `tests_mrofyt_l2variants.py` | 7/7 |
| `tests_mrofyt_l2targets.py` | 10/10 |
| `tests_mrofyt_closereclaim.py` | 8/8 |
| `tests_mrofyt_earlylevels.py` | 10/10 |
| `tests_mrofyt_l2context.py` | 7/7 |
| `tests_mrofyt_valuearea.py` | 8/8 |
| `tests_mrofyt_shared.py` | 8/8 |
| `tests_mrofyt_l2firstsignal.py` | 6/6 |
| `tests_mrofyt_obviouslevels.py` | 7/7 |
| `tests_mrofyt_minutelevels.py` | 7/7 |
| `tests_mrofyt_limitentry.py` | 4/4 |
| `tests_mrofyt_intradaymom.py` | 3/3 |
| `tests_mrofyt_checkpoint.py` | 4/4 |
| `tests_mrofyt_confluence.py` | 7/7 |
| `tests_mrofyt_scaledbracket.py` | 5/5 |
| `tests_mrofyt_l2firstside.py` | 4/4 |
| `tests_mrofyt_nqonly.py` | 5/5 |
| `tests_mrofyt_psycheck.py` | 6/6 |
| `tests_mrofyt_profilelevels.py` | 12/12 |
| `tests_mrofyt_sessionlevels.py` | 11/11 |
| `tests_mrofyt_stretchfade.py` | 7/7 |
| `tests_mrofyt_vwapvalue.py` | 8/8 |
| `tests_mrofyt_screen15.py` | 11/11 |
| `tests_mrofyt_confirm25.py` | 9/9 |
| `tests_mrofyt_tradecost.py` | 10/10 |
| `tests_mrofyt_improve26.py` | 10/10 |
| `tests_mrofyt_levels27.py` | 14/14 |
| `tests_mrof_barexport.py` | 12/12 |
| `tests_mrofyt_exportcheck.py` | 8/8 |
| `tests_mrofyt_markets28.py` | 17/17 |
| `tests_mrofyt_speed29.py` | 29/29 |
| `tests_mrofyt_clocks30.py` | 12/12 |
| `tests_mrofyt_sizing31.py` | 10/10 |
| `tests_mrofyt_lateday32.py` | 10/10 |
| `tests_mrofyt_dealer33.py` | 10/10 |
| `tests_mrofyt_range34.py` | 10/10 |
| `tests_mrofyt_stress35.py` | 8/8 |
| `tests_mrofyt_range36.py` | 12/12 |
| `tests_mrofyt_use37.py` | 8/8 |
| `tests_mrofyt_next38.py` | 10/10 |
| `tests_mrofyt_shadow39.py` | 9/9 |
| **wave-one to thirty-nine, tools total** | **1106/1106** |
| `../godseye/tests_godseye.py` | 46/46 |
| **package total** | **1152/1152** |

## Runnable research commands

```
python3 mles_v12_audit.py  "<capture folder>"                      # integrity
python3 mrofyt_runner.py   "<capture folder>" --out ledger.json     # outcome-blind
python3 mrofyt_pilot.py    "<capture folder>" --out pilot.json      # §8A diagnostic
python3 mrofyt_recover.py  "<capture folder>" --dry-run             # orphaned runs (instant); runs the recorder holds listed apart
python3 mrofyt_recover.py  "<capture folder>" --repair              # rebuild manifests — safe with NinjaTrader running; do it on a weekend anyway (I/O)
python3 mrofyt_wave2.py    "<capture folder>" --both --out wave2.json  # wave two, real + placebo, blind
python3 mrofyt_bigmove.py  "<capture folder>" --both --out w3.json     # wave three big-move search, DEV sessions only, real + placebo
python3 mrofyt_discover.py "<capture folder>" --out w4.json --nominated-out w4_nominated.json --w3-out w3.json  # wave four counted search + wave three real, one read of DEV
python3 mrofyt_exitstudy.py "<capture folder>" --out w5.json --nominated-out w5_nominated.json  # wave five exit study + half-life curves, DEV only
python3 mrofyt_costs.py    w3.json                                   # costs charged to the Holm survivor(s), one position at a time
python3 mrofyt_risk.py     w3.json --daily-stop 40 --account 50000   # drawdowns and sizing in three scenarios
python3 mrofyt_context.py  "<folder of NQ minute exports>" --out ctx.json --nominated-out ctx_nominated.json  # context search, 2019-06 .. 2026-06 only
python3 mrofyt_levelbreak.py "<capture folder>" --out w6.json --frozen-out w6_frozen.json  # wave six A on DEV: describes, freezes the trapped cut
python3 mrofyt_smt.py      "<folder of NQ and ES minute exports>" --out smt_dev.json       # wave six B, 2019-06 .. 2026-06 first look
python3 mrofyt_flowlevels.py "<capture folder>" --out w7.json --frozen-out w7_frozen.json  # wave seven on DEV: describes, freezes the two cuts
python3 mrofyt_l2variants.py "<replay folder>" --holdout --out w8_replay.json  # wave eight on the replay holdout (nothing to freeze first)
python3 mrofyt_l2targets.py "<capture folder>" --out w9.json --frozen-out w9_frozen.json  # wave nine on DEV: describes, freezes the median range
python3 mrofyt_closereclaim.py "<capture folder>" --out w10.json  # wave ten on DEV: describes (nothing to freeze)
python3 mrofyt_earlylevels.py "<capture folder>" --a-ref w9_frozen.json --out w11.json  # wave eleven on DEV: describes
python3 mrofyt_l2context.py "<capture folder>" --out w12.json  # wave twelve on DEV: describes (optional --calendar events.csv)
python3 mrofyt_valuearea.py "<capture folder>" --a-ref w9_frozen.json --out w13.json  # wave thirteen on DEV: describes
python3 mrofyt_l2firstsignal.py "<capture folder>" --out w14.json  # wave fourteen on DEV: describes (expect NQ 12 trades, 7 won, +9.44)
python3 mrofyt_l2firstsignal.py "<capture folder>" --unblind --out w14_eval.json  # THE TEST on sessions >= 20260921; exposes them for good
python3 mrofyt_obviouslevels.py "<capture folder>" --out w15.json  # wave fifteen on DEV: describes, counts each group's trades
python3 mrofyt_obviouslevels.py "<capture folder>" --unblind --out w15_eval.json  # secondary test, sessions >= 20260921
python3 mrofyt_minutelevels.py --history "<NQ minute exports>" --out m16a.json  # 16A on 2019-06 .. 2026-06: describes
python3 mrofyt_minutelevels.py --history "<NQ minute exports>" --unblind --out m16a_val.json  # 16A judged on the years before 2019-06-01, once
python3 mrofyt_minutelevels.py "<capture folder>" --out w16a.json  # 16A on recordings, DEV: does order flow add?
python3 mrofyt_limitentry.py "<capture folder>" --out w16b.json  # 16B on recordings, DEV: limit vs market entry
python3 mrofyt_intradaymom.py "<NQ minute exports>" --out m16c.json  # 16C on 2019-06 .. 2026-06: describes
python3 mrofyt_intradaymom.py "<NQ minute exports>" --unblind --out m16c_val.json  # 16C judged on the years before 2019-06-01, once
python3 mrofyt_checkpoint.py "<capture folder>" --a-ref w9_frozen.json --out cp_dev.json  # every recordings test in one read, DEV
python3 mrofyt_checkpoint.py "<old>;<new>" --unblind --a-ref w9_frozen.json --out cp_eval.json  # THE CHECKPOINT: every recordings test, once
python3 mrofyt_confluence.py "<capture folder>" --out w17.json  # wave seventeen alone, DEV: confluence grades and the ladder
python3 mrofyt_scaledbracket.py "<capture folder>" --a-ref w9_frozen.json --out w18.json  # wave eighteen alone, DEV: the scaled bracket
python3 mrofyt_l2firstside.py "<capture folder>" --out w19.json  # wave nineteen alone, DEV: first signal per side (expect NQ 16 trades, 11 won, +13.20)
python3 mrofyt_checkpoint.py "<capture folder>" --nq-only --a-ref w9_frozen.json --out cp_dev_nq.json  # the DEV checkpoint reading NQ only, about half the work
python3 mrofyt_cpcompare.py cp_dev.json cp_dev_nq.json  # must say MATCH before --nq-only is used on held-out sessions
pypy mrofyt_checkpoint.py ...  # PyPy runs the checkpoint and the comparison unchanged and faster; use it for those two only
python3 mrofyt_psycheck.py "<capture folder>" --expect 20261102:28834.50:28666.25  # which window gives the chart's weekly Psy-Hi / Psy-Lo (DEV or EXPOSED weeks only)
python3 mrofyt_profilelevels.py "<capture folder>" --out w20.json  # wave twenty alone, DEV: the overnight and weekly value areas, yesterday's close and midpoint, untested POC targets
python3 mrofyt_sessionlevels.py "<capture folder>" --out w21.json  # wave twenty-one alone, DEV: the Psy, Tokyo, London and ADR levels
python3 mrofyt_stretchfade.py "<NQ minute exports>" --out w22_new.json  # wave twenty-two on the newer years (2019-06 to 2026-06)
python3 mrofyt_stretchfade.py "<NQ minute exports>" --unblind --out w22_old.json  # the older years (before 2019-06-01), once
python3 mrofyt_vwapvalue.py "<NQ minute exports>" --out w23_new.json  # wave twenty-three on the newer years: RUBBER, MOMENTUM, ACCEPT
python3 mrofyt_vwapvalue.py "<NQ minute exports>" --unblind --out w23_old.json  # the older years, once
python3 mrofyt_screen15.py "<NQ minute exports>" --out w24.json  # wave twenty-four: the fifteen-idea screen on the ten years, bars already read
python3 mrofyt_confirm25.py "<ES minute exports>" --market ES --out w25_es.json  # wave twenty-five, 2a: A, B and E on another market (ES, RTY, YM)
python3 mrofyt_confirm25.py "<every NQ minute export>" --later-months --out w25_later.json  # 2b: NQ 2026-07-01 to 2026-11-13, once
python3 mrofyt_tradecost.py "<capture folder>" --out w25c.json  # 2c: what an A or B trade costs on the recorded quotes; NQ quotes and trades only
```

All of them stream at flat memory. `mrofyt_runner.py --outcomes` and
`mrofyt_exits_v017.research_driver()` both raise `STATE-C LOCKED`.

## Read-only no-order proof

```
grep -nE "SubmitOrder|ChangeOrder|CancelOrder|EnterLong|EnterShort|ExitLong|ExitShort" \
     mrofyt_swings_v016.py mrofyt_engine_v016.py mrofyt_exits_v017.py \
     mrofyt_pilot.py mrofyt_recover.py mrofyt_wave2.py \
     mrofyt_exitstudy.py mrofyt_costs.py mrofyt_risk.py mrofyt_context.py \
     mrofyt_levelbreak.py mrofyt_smt.py mrofyt_flowlevels.py \
     mrofyt_l2variants.py mrofyt_l2targets.py mrofyt_closereclaim.py \
     mrofyt_earlylevels.py mrofyt_l2context.py mrofyt_valuearea.py \
     mrofyt_ledgers.py mrofyt_l2firstsignal.py mrofyt_obviouslevels.py \
     mrofyt_minutelevels.py mrofyt_limitentry.py mrofyt_intradaymom.py \
     mrofyt_checkpoint.py mrofyt_confluence.py mrofyt_scaledbracket.py \
     mrofyt_l2firstside.py mrofyt_cpcompare.py mrofyt_psycheck.py \
     mrofyt_profilelevels.py mrofyt_sessionlevels.py mrofyt_stretchfade.py \
     mrofyt_vwapvalue.py mrofyt_screen15.py mrofyt_confirm25.py \
     mrofyt_tradecost.py
# -> no matches outside header comments documenting the prohibition
```

Enforced in-suite by `B18` and `C12`, which strip comments before
scanning, and by `W7` for the wave-two module (which additionally
forbids any fill / stop / target / simulate / P&L call).

## NOT performed here

Real NinjaTrader F5 compilation; Market Replay or live smoke testing;
any market-outcome study. This environment has no NT8, Windows or live
feed. **A stub compile is not an API validation.**

Classification: **`IMPLEMENTATION_COMPLETE` / `INSUFFICIENT_DATA` /
`MARKET_RESEARCH_NOT_RUN` / `PROSPECTIVE_VALIDATION_NOT_STARTED`.**

## Amendment: two integrity repairs (2026-09-13)

Recorded in full in `REVIEW_PACKAGE_MANIFEST_v12.md`; summarised here
because both change files this package ships.

```
ce1e475a37bcad14e4e7ea10228feaea9a561c6ea4d0181e54077774fdebc060  ../../src/MlesV12CaptureHost.cs (build 1.2.2)
1f264e3b54646c5d474107ed38c25072bed7fd95865bad2a669c00a8dfdb9a6f  mles_v12_audit.py
3d8812b9d286b754bdd01050f4714c3dea1de13c5d59e27a5274903fc180c405  mles_v12_harness.cs
665b0a06d3079c23fd55691f9e361e64573d62ee434f1d277ac5896b94da56fa  tests_mles_v12.py
```

1. **Recorder: spurious `BOOK_READY` after a disconnect.** The gate
   maxima were not reset when the book was invalidated, so the next
   depth row re-emitted `BOOK_READY` with no resync — and
   `mrofyt_runner.py` re-armed on it. Pinned by `T31`. **Needs a real
   NinjaTrader F5 recompile to take effect.**
2. **Auditor: `MISSING_DEPTH_ACTION` had no minimum-row guard**, so
   near-empty runs (a closed market, a few seconds before shutdown)
   failed a completeness claim they could not support. Pinned by `T32`
   and `T32b`. Analysis-side only, no recompile.

The lifecycle harness gained a depth row inside the disconnect gap —
its absence is precisely why defect 1 survived the suite.

3. **Runner: pre-repair recordings corrected retroactively.** The old
   recordings still carry `DISCONNECTED` on every gap row and no resync
   before the spurious ready; the runner now honours both, counts what it
   ignored, and prints the counts in its summary. Analysis-side only.
   Pinned by `R12`–`R12d`. Nothing captured is missing or altered.

4. **`RecorderBuild` bumped to 1.2.2.** The disconnect repair changes
   which quality events a run emits, so it had to be distinguishable in
   the manifest; it was first committed without the bump. `T33` now binds
   the repair and the build together. A `1.2.1` manifest means "may carry
   spurious post-disconnect `BOOK_READY`, runner correction applies".

   **Installing the recorder is two steps:** copy the `.cs` into
   `Documents/NinjaTrader 8/bin/Custom/Indicators/`, *then* press F5.
   F5 alone recompiles whatever is already there.

## Wave two — registered blind, 2026-09-18

`MROF_YT_WAVE2_REGISTRATION.md` (DRAFT, pending operator sign-off) records
the second-wave hypotheses **before** the data that will judge them
exists. Wave one is untouched and keeps running blind to the December
checkpoint; wave-two code, when written, lives in new modules.

The split that makes it meaningful: sessions `<= 20260918` are exposed
DEV and informed the design; sessions `>= 20260921` are untouched and are
the only data the wave-two verdict may be read from.

Design in one line: six families become **two that can actually fire**
(A1 with replenishment redefined to observe every grid tick, and A4
registered honestly as the degraded version that produced all 65 events),
plus `W2-A4-OPEN` where the mechanism is structurally forced, a placebo
level arm, a candle-only arm, a `CAUSAL_SWING` level comparison, and a
`aggrConf == HIGH` robustness variant that measures the inferred-aggressor
weakness instead of assuming it away. A2, A3 and A5 are dropped with
reasons from the funnel, not from outcomes.

`P10`–`P10e` bind the document to the code it references, so the
registration cannot go stale silently, and `P10d` re-pins the wave-one
detector hash so registering wave two provably changed nothing.

5. **Runner: a truncated or corrupt stream no longer kills the pass.**
   Two files copied while the recorder was writing ended mid-row and
   would have crashed a multi-hour run with no ledger written. The
   runner now checks each file's size against its manifest before
   ingest (skip whole as `STREAM_SIZE_MISMATCH`) and catches in-stream
   corruption as `CORRUPT_STREAM`, resetting run state so nothing
   partial survives. Pinned by `R13`-`R13e`. Never copy the capture
   folder while recording.

6. **Pilot 1.2: the validation blind, and the interval the kill criterion
   needs.** Registering wave two created a hole: the weekly wave-one
   pilot would have read markouts on -- and labelled `EXPOSED_PILOT_DEV`
   -- the very sessions the registration declares untouched, and
   `W2-A4r` is A4 as it ran. The pilot now withholds every markout for
   sessions `>= BLIND_FROM = 20260921` by default (events are counted so
   accrual stays visible), labels them `VALIDATION_BLIND_MARKOUTS_WITHHELD`,
   and unblinds only on an explicit, loud, permanent `--blind-from none`.
   Exposure is monotone: blind may become exposed, never the reverse.
   Also added: a seeded percentile-bootstrap 95% interval on every
   markout population (what §7's "interval includes zero" reads; none
   below five events), and the skip-reason and book-integrity counters
   in the report and summary. Pinned by `P11`-`P11k`; `P11k` binds the
   date and label to the registration text.
7. **Auditor: depth completeness is asserted on churn after `BOOK_READY`.**
   A 228-row restart stub still tripped the first floor because ~60 of
   its rows were the book being built, when only ADDs can occur. Rows
   are now counted after the run's first `BOOK_READY`; a run that never
   reached it built no book and can support no completeness claim.
   Pinned by `T32c`/`T32d`.

8. **`mrofyt_recover.py`: manifest reconstruction for runs killed before
   finalizing.** An ungraceful termination (power loss, forced reboot)
   stops the recorder before its finalizer writes the manifest. The CSVs
   survive, often complete, but the manifest IS the authoritative
   entrypoint for both the auditor and the runner — so the data is
   invisible to every downstream tool. The first fourteen-session
   capture had one such run on **every day of a week**.

   The tool rebuilds a manifest from the rows. Three refusals are built
   in, and they are the point of it:

   * **Originals are never modified.** A damaged stream is rewritten as
     a new `_RECOVERED.csv`; the damaged file stays exactly as it is.
   * **The recorder's self-reported integrity counters are never
     invented.** `gaps`, `duplicates`, `droppedRows` and the rest are
     the recorder's own account of what it saw; nothing in the rows can
     reveal them. Writing `0` would assert "no rows were ever dropped",
     the one claim that cannot be made, so they are **omitted**.
   * **A reconstructed manifest cannot validate its own file.** Its
     hashes, counts and sequence bounds are computed from that file and
     match by construction. The auditor now says so —
     `RECONSTRUCTED_RUN_NOT_SELF_VERIFYING` — instead of either a pile
     of `MISSING_COUNTER` noise or an unearned clean pass.

   A damaged run is truncated to one **common** eventSeq across all four
   streams, constrained only by the damaged ones: rows beyond a cut-off
   stream describe a world it can no longer account for, and merged they
   would advance quotes past the last depth update and freeze the book.
   An undamaged run is not cut at all — its streams legitimately end at
   different sequences. Pinned by `V1`–`V6` (18 tests), including that
   the recovered run becomes ingestible, that originals are unchanged by
   hash, and that a run missing a whole stream is refused rather than
   papered over.

   `--dry-run` probes only each file's header and last 64 KB, never the
   middle, so answering "what is recoverable here?" costs the same on a
   6 GB depth file as on a small one and reports total recoverable GB
   plus a per-stream verdict. The first implementation scanned every row
   even for a dry run, which made that question a 30-minute operation on
   a real capture folder. `V7`-`V7c` pin the cheapness by counting bytes
   actually read.

9. **Wave two as running code (2026-09-21).** `mrofyt_wave2.py`
   (MROF-YT-WAVE2-1.0) implements the registration's families, the
   candle-only arm B and the placebo arm C, with the §4.3 CAUSAL_SWING
   comparison declared `not_in_this_version` rather than half-built.
   The registration's §11 records exactly what each family became and
   where implementation had to be more precise than the prose (arm-B
   decision instant, placebo seed rule, the residual model's minimal
   first-wave form). No hypothesis parameter was changed.

   How wave one stays untouched: the module subclasses the pilot runner
   and reads only two new **no-op** observation hooks on the frozen
   runner (`_on_trade_event`, `_on_depth_event`, carrying the full
   adapter event after the frozen handling has run). `R14b` pins that
   the base runner's ledger is unchanged by their presence; `W5c` pins
   that the wave-one ledger the wave-two runner emits — fires, totals,
   feature counters, sessions, baselines, regimes — is byte-identical to
   the pilot's on the same seven synthetic sessions, and that the
   comparison is not vacuous; `W7b` and `P10d` re-pin the frozen signal
   hash.

   What the suite proves and what it does not: `W1`–`W1f` prove each
   wave-two detector IS the frozen one with a single input swapped or
   one threshold parameterised (2,000 random inputs for `W2-A4r == A4`);
   `W4`–`W4e` drive arm B's register → bar close → fire path directly;
   `W6`–`W6c` prove every placebo level sits ≥ 3 radii from every real
   level and that the placebo run is deterministic. The end-to-end run
   is on **synthetic** 33-minute sessions, so it verifies that bars
   close, registrations resolve, baselines mature and the residual
   model reaches a fit — code behaviour only. Zero fires on synthetic
   tape is expected and is not evidence about anything. The first
   real-data run is user-side, on DEV sessions ≤ 20260918, and reads
   nothing from validation sessions: the blind is the pilot's.

10. **`mrofyt_recover.py` 1.1: a run still being written is not an
    orphan (2026-09-21).** The first `--dry-run` on the real capture
    folder found 16 runs without a manifest, 84 GB — and listed the two
    runs being recorded *at that moment* (today's NQ and MNQ, 8.76 and
    7.79 GB, `.partial`, ending mid-flush) under `WOULD_RECONSTRUCT_
    WITH_REPAIR`. They have no manifest because the recorder writes it
    at close, and they end mid-row because a flush was in progress.
    1.0 could not tell that from a crash. Had `--repair` been run, it
    would have pinned a manifest declaring the session complete at
    whatever byte the scan reached, the recorder's own manifest would
    later have contradicted it, and the runner would have ingested a
    truncated day as if it were whole — on a **validation** session.

    1.1 recognises a live run by either of two independent signs and
    refuses it under every flag, re-checking at write time so a direct
    `reconstruct()` call cannot bypass discovery: a stream written
    within `LIVE_MTIME_S = 600 s` (the recorder flushes every 30 s, so
    a live file is never minutes stale), or a session label that is the
    current CME session or later (a recorder alive but idle over a
    weekend goes mtime-stale while its run is still open). Both err
    toward refusing. Such runs are listed as `SKIPPED_LIVE_RUN`, counted
    apart from orphans, and excluded from the recoverable total. Pinned
    by `V8`–`V8d`; `V8c` proves the refusal is per run, so the dead
    orphan beside a live run is still recovered.

    The other fourteen runs on that folder are genuine: seven complete
    sessions (14th–17th, 3–7 GB each) that need only a manifest, and
    seven cut mid-write by the laptop's shutdowns (4th, 8th, 14th, 15th)
    that need `--repair`. Operator rule added to the tool's usage text:
    **run `--repair` only when the recorder is idle** — it rewrites
    every stream of a damaged run as a new file on the drive the
    recorder is writing to.

11. **Recover 1.2: ask Windows, because the indirect signs do not hold
    (2026-09-22).** The second real dry run showed 1.1's live runs were
    caught by the session-label rule alone: the modified-time rule
    never fired, because Windows does not keep a held file's modified
    time current (the operator had seen this in Explorer a week earlier
    — size growing, date not moving). Reading the recorder source then
    showed the label rule would not have held either on the day
    `--repair` is meant to run: the session roll is driven by market
    events (`Process()` rotates when an event's session differs), so
    the run open over a weekend keeps Friday's label; and the
    recorder's idle-loop housekeeping is unreachable (`WorkerLoop`'s
    `while (queue.Count == 0 && accepting) Monitor.Wait(...)` never
    falls through to the `ev == null` branch), so nothing — no flush,
    no heartbeat — is written while the market is closed. A run
    NinjaTrader still held on a Saturday would have passed every 1.1
    sign as dead, been given a reconstructed manifest, and been
    finalized again by the recorder on Sunday: two manifests, one run,
    that stretch of a **validation** session counted twice. 1.1 was not
    used for a repair; 1.2 replaces it before one.

    1.2 asks directly. The recorder opens every stream
    `FileMode.CreateNew, FileAccess.Write, FileShare.Read` and holds it
    for the life of the run (`V9f` pins this in the source), so a
    read-only `CreateFileW(GENERIC_READ, FILE_SHARE_READ)` fails with
    `ERROR_SHARING_VIOLATION` for exactly as long as the recorder holds
    the file. HELD refuses; any other failure refuses too ("a check
    that could not be asked is never read as not held"); FREE still
    yields to a newest row under ten minutes old by the recorder's own
    row clock (a run being closed has released its files but not yet
    written its manifest). Off Windows only the indirect signs exist,
    and they stay in force there. The Windows call itself cannot be
    exercised in this environment; `V9`–`V9d` pin every decision around
    it with an injected answer, and the operator's own dry run is its
    real test: today's runs must be listed as "NinjaTrader still has
    ... open for writing". The reconstructed manifest is now written
    aside and moved into place (`V9g`), so a drive that drops
    mid-repair leaves a `.tmp` every tool ignores.

    The recorder idle-loop finding is a recorder defect (no flush and
    no heartbeat during quiet periods; exposure is the last unflushed
    buffer per stream, a few KB, when the machine dies during a break).
    It is recorded here, not fixed: a recorder change is an F5 the
    operator schedules deliberately, and nothing about it is urgent.

    **The same day, a loose USB cable failed three passes at once.**
    Runner, pilot and wave two all died on `OSError 22` mid-read — and
    the wave-two pass, finding no manifests on the vanished drive,
    printed a clean, well-formatted report of zero fires on zero
    sessions. Read as a result that is "nothing fires". Now: a capture
    folder that cannot be read, holds no manifest for the instruments,
    or stops answering mid-pass raises `CaptureUnavailable` /
    `NoCaptureData`; runner, pilot, wave two and auditor print `STOPPED`
    with the reason, exit 2, and write **nothing** — the pilot's
    exposure ledger stays byte-identical (`P12`), because a pass that
    did not complete labels no session exposed. A read error on ONE run
    while the folder still answers is that run's `IO_ERROR` skip and the
    pass continues (`R15b`, `T34b`). Pinned by `R15`–`R15d`, `T34`–
    `T34c`, `P12`, `W8`.

    Two more closures in the same batch. The runner ingests a run
    **once** when both the recorder's manifest and a reconstructed one
    exist for it, preferring the recorder's and naming the other in the
    ledger (`R15d`) — the double-count above closed a second way. And
    the auditor reports a run still being recorded as `OPEN`, not as
    eight `ORPHAN_PARTIAL` failures plus an instance shortfall (the
    2026-09-21 audit carried ten such lines), using the recovery tool's
    own liveness rule so the two can never disagree (`T30c`); damaged
    originals kept beside their recovered copies are `KEPT`, not
    orphans, so the post-repair audit reads honestly.

    **Repair evidence, because the operator caught a confounder.** "Six
    spurious `BOOK_READY` on builds 1.2.0/1.2.1, zero on 1.2.2" was
    presented as proof the recorder repair works. It is not: old
    sessions *are* the old-build sessions, so build is confounded with
    the calendar. The repair acts only after a feed disconnect, and the
    auditor now counts that trigger per build and prints a verdict:
    `NOT_EXERCISED` (no repaired-build run has had a disconnect — the
    repair is untested, however clean the runs look),
    `EXERCISED_AND_HELD`, or `FAILED`. Runs whose rows could not be read
    are counted, never assumed clean. `T35b` is the end-to-end case on
    the real recorder code: the mono lifecycle harness's
    disconnect/reconnect run, built from `src/`, reads as exercised and
    held. Whether the operator's 1.2.2 sessions have had a disconnect
    is what the next real audit will say.

    A caveat made explicit while touching the skip paths: `CORRUPT_
    STREAM` and `IO_ERROR` reset the run's book and report the run
    skipped, but windows, fires and baseline observations produced
    *before* the failing row are not rolled back — they came from valid
    rows. `R13c` ("a partly read run leaves nothing behind") passes
    because its fixture cannot produce a window before the bad row, not
    because anything is undone. No real run has taken either path yet:
    the damaged files on the capture are caught by the pre-flight size
    check, before any row is read.

12. **God's Eye View: a read-only dashboard over the project
    (2026-09-22).** `analysis/godseye/` — registry, policy, bounded
    replay reader, exporter, local server, synthetic demo, 28 tests,
    Windows launchers, an optional Pinokio launcher and
    `GODS_EYE_README.md`. Built from a second directive, supplied as an
    upload and archived under `docs/prompts/` (hash below), after the
    operator said "stop" on the previous batch — that batch was committed
    as its own revertible commit (d650dac) before this one began.

    What it is: four views — recording health (LIVE / IDLE / STALE /
    DISCONNECTED / UNAVAILABLE / UNKNOWN, decided by the recovery tool's
    own liveness rule so the two can never disagree; an unreadable folder
    is UNAVAILABLE with its error, never zero; shared NQ+MNQ gaps shown
    beside the pair overlap because a 1.000 overlap cannot see them),
    hypothesis readiness (registry-driven statuses with reasons, counts
    quoted from the released reports, nothing ranked), data quality and
    provenance (DST-aware ET session timeline, UTC in the inspector,
    recorder / reconstructed / orphan / open / failed distinguished, gaps
    shown as gaps), and a replay of exposed sessions (session →
    instrument → approach → 10-s window → the frozen inputs, book rebuilt
    with the runner's own `KLevelBook`, a level never seen is `unknown`).

    How the blind holds, in the backend: the policy classifies every
    session EXPOSED (ledger label), BLIND (≥ 20260921 or the blind
    label), PROTECTED_UNLISTED (before the hold-out but not in the
    ledger) or UNKNOWN (missing/unreadable ledger, mixed or absent
    label), and fails closed; the exporter strips event-level fields from
    every record of a non-exposed session and then scans the whole
    document outside its `exposed` section, refusing to write on any hit;
    the server re-runs the policy on every replay request (403). December
    changes nothing by itself; the outcome-unlock file is only ever
    tested for existence. `G2`, `G2b`, `G3`, `G3b`, `G8`, `G8e`, `G10`.

    What it costs the recorder laptop: a separate process; `scandir`,
    manifests and the last 64 KB of open runs; no row scan on load; the
    demo export read 8.8 MB from 32 files in 0.43 s at 22.75 MB peak
    heap; the server sits at ~45 MB resident; a replay window is one
    bounded seek per stream, capped at 250,000 rows and saying so when
    capped (`G9`). It writes only into its own `out_dir`, refuses an
    `out_dir` inside the capture folder (`G4b`), and the capture folder's
    tree hash is identical after export, demo build and tests (`G3d`).

    Two additive flags on predecessors so nothing is recomputed:
    `mles_v12_audit.py --out` and `mrofyt_pilot.py --windows-out`
    (exposed sessions only). No detector, threshold, level, window,
    baseline or feature definition changed; `P10d` and `W7b` re-pin the
    frozen signal hash, and `G1b` shows the registry's written conditions
    reproduce every frozen detector on 20,000 random inputs.

    Discrepancies found by inspection and recorded, not changed (the
    README's §6 and the registry's `DISCREPANCIES`, pinned by `G1c`): A2
    and A6 are continuations, not fades; A5 resumes with the trend and
    has four of five inputs passed as `None`; A6 (09:30–09:45 ET, six
    open-type levels, continuation) is not W2-A4-OPEN (09:30–10:30 ET,
    three levels, reversal); z-scores need 5 prior sessions per bucket
    while the residual model needs 20 prior observations; the swing
    module exists but is not a level provider and has never run on real
    tape; the Asia labels have no code; the repository ledger exposes
    20260901–20260905 only, so a pre-hold-out date not in the ledger is
    protected here; the fourteen level ids match `ACTIVE_LEVEL_IDS`.

    Not verified here, said plainly: Pinokio (no Pinokio in this
    environment; scripts follow the documented API; `launch_godseye.bat`
    is the fallback), the `.bat` files and the Windows file-sharing
    liveness check (no Windows here — the health card names which rule
    decided liveness), and every number on real data (all verification
    is on the labelled synthetic demo). The browser render was verified
    with headless Chromium 141 on all four views.

13. **God's Eye 1.1: the Mechanism theatre, and where the study stands
    (2026-09-23).** The operator asked for a demonstration of how each
    hypothesis should work. Rather than prose, each of the fifteen
    registry entries now carries a scripted five-beat scenario
    (`godseye_registry.DEMOS`): a synthetic tape in ticks from the level,
    resting size at the level, executions, and the inputs the frozen rule
    reads appearing beat by beat; the condition checklist lights up as
    they arrive and the verdict quotes the direction rule. Each script has
    a counter-example that changes ONE thing and does not fire. None of
    it is data and every page says so. What makes it more than a story:
    `G11` runs the frozen detector itself (`mrofyt_signals.DETECTORS`,
    `mrofyt_wave2.w2_*`) on every script's final beat and asserts it fires
    in the named direction; `G11b` asserts every counter-example does not
    fire in the frozen code and fails exactly one resolved clause; `G11c`
    runs `arm_b1`/`arm_b2` on the candle arms' bars. The registry gained
    `resolve()`, which derives each wave-two family's conditions from its
    base with the registration's one change (input swapped, forced None,
    required, threshold, gate) — `G11d` shows it agrees with `mrofyt_wave2`
    on 6,000 random inputs for all six derived families — so the theatre,
    the inspector and the replay evidence are judged by one evaluator. A
    thought-experiment panel puts each input on a slider and re-evaluates
    the written conditions; it calls no frozen function and touches no
    data.

    On Recording health: a "where the study stands" rail — complete
    sessions (window passed, both instruments ≥ 95%, no shared gap over 5
    min, every manifest run audit-clean; `G12`) against the runbook's 20
    and 60 milestones, the registration's 2026-12-01 checkpoint with
    trading days left (`G12c`), NQ signal-source events per family against
    the 30-event minimum with a linear accrual projection that is a count
    and never a result, families in registry order; disk runway in
    session-days from the median finalized bytes per session-day (`G12d`);
    the next scheduled market change; alerts that call "not recording"
    critical only while the market is scheduled open and say by when
    recording must resume; an opt-in local browser notification when
    recording stops during market hours. Keyboard shortcuts throughout.
    No frozen file changed; the package suites stay 490/490; the dashboard
    suite is 36/36.

14. **Before the first real deployment: four things the real data would
    have hit (2026-09-23).** Found while writing the operator's steps
    against the capture's real numbers, not the demo's.

    *The replay file.* The first real pilot produced 44,628 windows from
    ~10 sessions; the pilot's `--windows-out` file is ~1.5 KB per window,
    so the September DEV sessions make ~100 MB. God's Eye 1.0 parsed the
    whole file on every export (284 MB peak each time, every 5 minutes if
    scheduled) and the server held all of it (183 MB) -- on the laptop
    that is recording. It is now split once per pilot run (or ledger
    change) into one piece per (session, instrument) of inspectable
    sessions, in `out_dir`; a routine export reads the ~1.5 MB index
    (0.06 s, 5.7 MB); the server holds at most four pieces (~30 MB).
    Measured on a synthetic 63,000-window, 100 MB file. `G13`-`G13b`.
    The server also re-reads the exposure ledger when it changes, so a
    weekly pilot run needs no restart (still fail-closed).

    *The repair's size.* `reconstruct()` copies every `.partial` stream
    in full as `_RECOVERED.csv` (the original is never renamed), not only
    damaged ones, and every orphan on the real folder is `.partial`: a
    `--repair` writes up to the orphans' full size (~67 GB at the last
    dry run) onto the drive the recorder resumes writing to on Sunday
    18:00 ET. Nothing checked the space. Recover 1.3 prints what
    `--repair` would write against the free space in every dry run,
    refuses a pass that would leave under 40 GB free (about three
    session-days) before writing anything, and re-checks per run.
    `V10`-`V10c`; the suite now states the drive each test simulates,
    because this sandbox itself has only ~30 GB free.

    *Complete sessions after the repair.* The auditor flags every
    reconstructed run `RECONSTRUCTED_RUN_NOT_SELF_VERIFYING` (correctly:
    such a manifest cannot verify its own file). The progress rail read
    any flag as "not complete", so after the repair the repaired DEV
    sessions would never have counted toward the 20/60 milestones even
    though the runner ingests them. A session whose only flag is that
    one now counts and is labelled "relying on N reconstructed
    manifest(s)"; any other flag still excludes it. `G12e`.

    *Memory the pilot does not need.* The pilot kept each window's level
    snapshot for blind sessions too, though `write_windows` never writes
    them; validation sessions grow every week to December. Now kept only
    for non-blind windows (`P13`); no detector, threshold, level, window
    or feature definition touched.

    Also: the Windows launcher could open the browser before the server
    listened ("site can't be reached"); the server now opens it once
    bound (`--open`, `G13c`). And the snapshot went stale 15 minutes
    after launch unless the operator set up Task Scheduler, which would
    have made the new watchdog report "stale while the market is open"
    all day; the server now re-runs the export every 5 minutes while it
    is open, as a separate below-normal-priority process, one at a time
    (`--refresh 300` in both launchers, `G13d`).

    *Addendum, the same day.* The operator's first real dry run with 1.3
    died with `OSError: [Errno 22] Invalid argument` reading the first
    line of one leftover file, while the recorder was demonstrably fine
    (the live `.partial` files were growing). Python reports many
    Windows disk errors as errno 22; the likely cause is a file cut off
    when the drive dropped on 2026-09-22. Recover 1.4 catches a read
    error on ONE file, names it with its Windows error code, sets that
    run aside as `SKIPPED_UNREADABLE_FILE` (never repaired, nothing
    written for it), and carries on; a vanished drive still stops the
    pass. The dashboard's own tail reader already survived this. `V11`.

    *Second look, the same day.* Reading the same failure again: a file
    cut off when a drive drops is often zero-filled, with no line break
    at all, and every reader here iterated lines -- `readline()` on such
    a file pulls the whole multi-GB file into memory before it can fail
    (on the recording laptop). Now every read is bounded: the header is
    read from the first 1 MB, rows come from a chunked reader that stops
    at any line over 1 MB and names the stretch, and the repair copy
    uses the same reader. `V12` asserts peak memory under 8 MB on a
    40 MB zero-filled file; `V12b` that a repair keeps every good row
    before such a stretch and writes no zero byte.

    *Replay evidence, found in a screenshot.* Two levels approached at
    the same instant share a window end time; the evidence endpoint
    matched on time only and returned the first, so the panel could
    explain a different level than the header named. It now matches the
    approach id too, and the page sends it. `G8f` (the demo has such
    twins).

    *Review pass, the same day.* Three things the dashboard did not yet
    say or show well. (1) The two files the 9/22 drive drop left
    unreadable are a drive fact the operator should see without running
    the recovery tool: the exporter now carries recover 1.4's
    `SKIPPED_UNREADABLE_FILE` verdict, with the file name and the
    Windows error, into the health section and the session timeline;
    the page raises a warn alert for it ("check the drive / cable") and
    the orphan table shows it; nothing touches the file (`G14`, the
    capture folder's tree hash is identical before and after). (2) A
    long history of overnight restarts produced one shared-gap alert
    per session and buried the ones that matter: the five largest are
    listed, then one line for the rest (`G14b`). (3) Replay level labels
    were drawn under the candles and a candle body could swallow them;
    they are now drawn last, on a dark box, still pushed apart when two
    levels sit within a text height of each other. Rendered in headless
    Chromium: no page errors, no console errors.

    *The next morning.* On the recorder laptop Windows kept raising
    "python3.13.exe - Corrupt File: ...5919a82d-R002_depth.csv.partial
    is corrupt and unreadable. Please run the Chkdsk utility": NTFS
    itself flags that file (the 9/22 drive drop), and every read of it
    raises the warning. The dashboard's refresher exports every 5
    minutes and the recovery module's readers touch the file several
    times per export. The exporter now remembers a file that failed to
    read in its own output folder (`godseye_unreadable.json`, keyed by
    size and modification time, which stat() gives without reading)
    and does not open it again until either changes -- e.g. after
    chkdsk; the verdict, the liveness check and the classification are
    the recovery tool's own code, unchanged. `G14c` counts opens: zero
    while remembered, a real read again after the file's time changes,
    and a readable file loses the mark. The recorder is unaffected by
    the warning; the file system on D: needs chkdsk (runbook).

15. **Runner: the truncated-stream guard covers every decode failure,
    and an abandoned run leaves nothing behind.** The 2026-09-19 handler
    caught `MalformedHeaderError` and `UnknownEnumError`, but the
    adapter's numeric and timestamp primitives raise a bare `ValueError`,
    so a same-byte-count row that kept all twenty columns and garbled a
    price, a sequence number or a timestamp still killed the pass. Row
    decoding now raises `CorruptStream` for any of them, and the skip
    names the file and how far the stream got. Separately, a run reported
    `events=0` was still leaving its prefix's windows, wall states,
    latency samples and open approaches in the ledger; the run is now
    wound back to a mark taken before its first event. Pinned by
    `R13f`-`R13j`.

    *Merged 2026-09-24.* The amendment above was written in a parallel
    session on 2026-09-19 and never reached this branch; it is merged
    here together with that session's ingest suite
    (`tests_mrofyt_ingest.py`) and run guide (`RUNNER_GUIDE.md`). Where
    the two lines of work met: this branch's `IO_ERROR` skip (a read
    error on one run while the folder answers) now winds the run back
    to the same mark as `CORRUPT_STREAM`, instead of only resetting the
    book (`R15e`: a late device error leaves no approach or latency
    sample of that run behind); `R15b`/`R15c` inject their device error
    at the runner's new row-reading boundary (`AD.iter_file`), since
    rows no longer pass through `AD.merge_run`; the ingest suite's `G6`
    ages its partial by an hour, because the auditor shares the
    recovery tool's liveness rule and a partial written seconds ago may
    still be recording. Runner version `MROF-YT-RUNNER-1.2.2`: ledgers
    written before this revision may still carry a skipped run's
    prefix.

16. **Recovery: a pass that stops says where and why, and never writes
    after a refusal.** The first real `--repair` on the operator's drive
    (1.4, 2026-09-26) printed nothing while it ran -- its summary comes
    at the end -- then stopped when Windows refused to create
    `...d5223c43-R001_depth_RECOVERED.csv` (errno 22) and the capture
    folder stopped listing. The only record of how far it got was the
    manifests on the drive, and its message ("the drive was disconnected
    or lost power") was a guess: Python reports several Windows disk
    errors as errno 22, including a damaged folder index on a drive that
    is still attached, and chkdsk had already found two damaged entries
    in that folder. `MROF-YT-RECOVER-1.5`:

    * a real pass prints each run as it starts (`[i/n]` session,
      contract, run, size), each phase (reading every row, writing the
      copies, checking what was written, fingerprinting and the
      manifest) and each outcome with its time (`V13`);
    * runs are taken oldest session first, then by name, so the
      development days the study needs next come before the sealed
      hold-out days; on the operator's folder that puts NQ 9/08
      (`b96e5fe5`) before the 13.9 GB 9/25 run (`V13`);
    * after a failed read or write the drive root and the folder are
      listed separately, at once, and the stop names which stopped
      answering: `DRIVE_GONE` (the root), `FOLDER_UNREADABLE` (the root
      answers, the folder does not), `WRITE_REFUSED` / `READ_REFUSED`
      (both answer) -- with each one's own Windows error and a next step
      that differs: reconnect and re-run, or do not write to the drive
      again until it has been checked (`V14`, `V14c`, `V14d`);
    * a refused write ends the pass. Where the drive still answers, the
      copies that run had started are removed, so the folder never holds
      a `_RECOVERED.csv` no manifest references (the auditor would call
      it `ORPHAN_FINALIZED_CSV`); from a vanished drive nothing can be
      removed and the next pass overwrites it. `FAILED_REPAIR` takes its
      copies back out the same way (`V14b`, `V14d`);
    * before anything is read in bulk, the folder must take a small
      check file (created, synced, read back, removed); a folder that
      refuses stops the pass with nothing read or written. The recorder
      needs the same thing each time it opens a run (`V15`, `V15b`);
    * a manifest an earlier pass wrote is checked, not trusted: one
      that does not parse, or whose files are missing or not the byte
      count it records (acknowledged writes a dropping drive lost), marks
      the run for redoing, with the reason; the dry run counts the runs
      whose manifests check out (`V13b`, `V16`, `V16b`);
    * a run the probe already found unreadable is not read a second
      time in the real pass -- every read of such a file can raise a
      Windows "Corrupt File" warning (`V16c`);
    * declared fields (declaredDepth, build, aggressor source) are
      borrowed only from a manifest the recorder wrote. A reconstructed
      one holds them second-hand or inferred, and a redone run would
      otherwise borrow from its own stale manifest; with no recorder
      sibling the value is inferred and labelled so (`V16d`). Nothing
      downstream reads the label; the auditor's minimum-row rule uses
      the same number either way.

    No original is ever opened for writing; the no-order proof, the
    outcome lock, the frozen detectors and every threshold are untouched.
    Runs rebuilt by 1.4 stay rebuilt: their manifests are re-checked,
    not rewritten. Battery: 584/584 + 46/46.

17. **Recovery 1.6: a file Windows will not even date is set aside, not
    a stop (2026-10-02).** The first 1.5 dry run of the weekend, with
    NinjaTrader closed, stopped before listing a single run:
    `READ_REFUSED` on `MLES12_MNQ_MNQ_DEC26_20261001_20260929211720256-
    7a01b30b-R003_depth.csv.partial`, Windows error 1392 ("The file or
    directory is corrupted and unreadable"), in the live-run check.
    Windows had answered that no process held the file, the tail read
    had failed quietly (`newest_recv` returns None on any read error),
    and then `os.path.getmtime` itself raised: the file's directory
    entry is damaged, not just its bytes. 1.4 set aside files whose
    bytes cannot be read, but only in the probe, which runs after the
    live check. 1.6:

    * in the live check, a stream whose modification time cannot be
      read marks its run `unreadable` with the file name and the Windows
      error, and the run is not live (Windows already said it is not
      held); `probe_run` returns it as `SKIPPED_UNREADABLE_FILE` before
      anything else is read, and the real pass never opens it (`V17`);
    * a live run's byte total no longer stats a file that cannot be
      dated.

    The auditor and the dashboard call the same check, so both now list
    the run (the auditor as `ORPHAN_PARTIAL`, the dashboard with the
    unreadable file) instead of stopping. The runner and the pilot read
    manifests only and never reached this file. No original is opened
    for writing; no detector, threshold, window, level, baseline or
    feature definition is touched. This is the second file-system error
    on this drive (the first two files on 2026-09-22), now on a run from
    the week of 2026-09-28, which is the case for copying the capture
    off the drive before any further long pass. Battery: 585/585 + 46/46.

18. **Wave three: a registered search for order-flow events that precede
    25-point moves (2026-10-03).** The operator, reading the pilot's
    A4 markouts (a +2-point typical move with a −3-point average, no
    interval excluding zero), asked for recurring order-flow events
    that produce 25+ point moves, "built the right way". The right way
    is the one this package already uses: write down what will be
    looked for, how it is scored and how many things are tried, before
    looking. `MROF_YT_WAVE3_BIGMOVE_REGISTRATION.md` was committed
    (85084ff5…) before `mrofyt_bigmove.py` existed, and the tool has not
    been run on a recorded session here (none exists in this
    environment).

    * eight patterns on the frozen runner's own grid ticks and approach
      windows, with the frozen fields unchanged: flow shock with and
      against the response, a two-tick control run, a held open break,
      a sweep-and-reclaim of a range level, a VWAP band snapback, a
      failed retest of a held break, and a 10:30 ET trend read;
    * one path score, fixed: target 100 ticks, stops 40/60/80 ticks,
      1800 s limit, a tie is a stop, mid-to-mid inside one recording
      run, no fill, spread, slippage or commission. This is the first
      wave in the package that reads a path outcome; it does so on DEV
      sessions (`<= 20260918`) only, in its own module, and feeds
      nothing back into a wave-one or wave-two threshold. The wave-one
      ledger it emits is byte-identical to the pilot's (`B9`) and the
      frozen signal module keeps its pinned hash (`B10`);
    * an hour-matched baseline (every grid tick, both directions, cells
      by instrument and ET hour), because the patterns cluster in cash
      hours where 25-point moves are routine; the lift is observed minus
      the events' own cells, with a seeded bootstrap interval and p;
    * the wave-two placebo arm for the level patterns, same seed rule
      (`B6`);
    * 24 tests under Holm, fixed in the registration; fewer than 30
      resolved NQ events is NOT TESTED;
    * the gate: every session after 20260918 is refused and listed;
      `--unblind` is the checkpoint read, announces itself, and writes
      every session read to the exposure ledger as exposed by this
      wave, monotone (`B5`, `B7`, `B7b`);
    * a census of grid-feature deciles against the share of ticks that
      reach ±100 ticks inside 1800 s, labelled diagnostic, producing no
      verdict; a rule read off it is a wave-four registration.

    Battery: 612/612 + 46/46.

19. **A folder listing Windows cannot finish is a stop, never "no
    manifest" (2026-10-03).** With 71 manifests visible to `dir`, the
    wave-two pass stopped twice with "no MLES-CAPTURE-1.2 manifest ...
    the wrong folder, or a drive that came back under another letter".
    `glob.glob` swallows an OSError raised partway through a directory
    scan and returns what it had; on a drive whose folder index carries
    two damaged entries (error 1392, Amendment 17) that is nothing, and
    nothing reads exactly like the wrong folder. `discover_manifests`
    now enumerates with `os.listdir`, which raises, and turns the error
    into `CaptureUnavailable` naming the Windows code (`T36`); every
    tool that discovers manifests (audit, runner, pilot, waves two and
    three, the dashboard's exporter through the runner) inherits it.
    The runner's "no plan" stop now counts the manifest files it saw
    and says why none gave a plan (`R16`, `R16b`). No rule, threshold
    or detector changed. Battery: 615/615 + 46/46.

20. **Wave four: a counted search of the DEV tape for what precedes
    25-point moves, and two corrections found by building it
    (2026-10-09).** The operator asked again for the search they had
    proposed on 2026-10-03 — look in the recorded order flow for
    something recurring with positive expectancy, and make that the
    hypothesis — which had been agreed and then not built.
    `MROF_YT_WAVE4_DISCOVERY_REGISTRATION.md` was committed (9d35c018…)
    before `mrofyt_discover.py` existed: fourteen causal features on the
    frozen 10 s grid, a fixed grammar of 736 rules (singles at decile
    tails, pairs at quintile tails, direction part of the rule), each
    scored at wave three's three stops — 2 208 tests, a number fixed
    before the data is seen — with session-clustered t-tests,
    Benjamini–Hochberg over all 2 208, replication in both
    chronological halves of DEV, and at most five nominated rules
    frozen with numeric cut-points and judged once on the validation
    sessions (`--evaluate --unblind`, Holm over the set). One read of
    DEV yields this report and wave three's (`F10`). It has not been
    run on a recorded session here (none exists in this environment).

    * **Direction-matched baseline (pre-run correction, waves three
      and four).** The planted-effect test — a long-only edge on one
      feature, noise elsewhere — showed that a baseline cell pooling
      both directions gives every long rule a positive lift whatever
      its feature: 27 unrelated rules passed. On real tape the same
      happens whenever the sample drifted one way. Cells are now
      (instrument, ET hour, direction) in both waves; the unrelated
      candidates fall to 2, inside a 10 % false-discovery rate, and pure
      noise yields none (`F6`, `F6b`, `B5e`). Both registrations record
      the correction; neither tool had read a recorded session.
    * **The runner's quote fields.** `st.bid, st.ask, st.bsz, st.asz =
      b, bs, a, asz` put the bid SIZE in `st.ask` and the ask PRICE in
      `st.bsz`. Nothing read either field — order-flow imbalance and the
      mid use their own correctly labelled values — so no result of any
      wave changed (the wave-one ledger is byte-identical, `B9`, `F13`).
      Wave four's spread feature read them and printed spreads of
      −60 000 ticks on synthetic tape. Assigned in order now (`R17`);
      the spread reads the quote order-flow imbalance is built from.

    Battery: 632/632 + 46/46.

21. **An abandoned run is wound back whole in waves two, three and
    four (2026-10-10).** The first real wave-two report (2026-10-10,
    27 sessions) showed W2-A4r with 1 736 raw fires against the pilot's
    1 734 A4 fires, where the two must be identical (`W1`). The two
    extra fires, and 51 more across the wave-two families (on NQ: 9
    ARM-B1 and 3 ARM-B2 raw fires; the rest MNQ), came from the two
    20260917 runs the runner skips as corrupt. The runner winds an
    abandoned run back (Amendment 15) and the pilot winds back its own
    buffers, but `Wave2Runner` kept its own fires, counters and
    per-instrument state (top-3 adds and executions, high-confidence
    trades, the residual model's history, the bar cache) outside both.
    Wave three wound back its fires and grid records but not its
    pattern state or counters; wave four not its feature history.
    Each now snapshots and restores its own state with the run (`W9`,
    `B12`, `F14`, each against a pass that never saw the run, and the
    first two with a control showing the old wind-back leaked). Wave
    two is 1.1. The 2026-10-10 wave-two report is superseded: its NQ
    W2-A4r numbers match the pilot exactly, but ARM-B's NQ counts carry
    the leaked fires, so it is re-run with 1.1 rather than corrected by
    hand. No detector, threshold or definition changed.
    Battery: 635/635 + 46/46.

22. **A refused size check is a skip or a stop, never a crash
    (2026-10-20).** The first wave-four search on the operator's drive
    died with `TypeError: Runner._skip_io_error() missing 1 required
    positional argument: 'mark'`, raised while handling
    `WinError 433: A device which does not exist was specified` from
    the runner's size pre-flight (`os.path.getsize` on a 20260914 MNQ
    stream). The drive had dropped. The pre-flight's error path called
    `_skip_io_error` without the wind-back mark that the 9/19 merge
    added to it, so instead of skipping that run (folder still
    answering) or stopping with STOPPED (folder gone), every tool on the
    runner — pilot, waves two to four — would crash there. Nothing has
    been read at the pre-flight, so the call passes no mark and
    `_skip_io_error` winds back only when it has one (`R18`, `R18b`;
    under the old code `R18` raises). No result changed: the path had
    never been reached by a completed run. Battery: 637/637 + 46/46
    (`tests_mles_v12.py` needs the Mono C# compiler `mcs`, which this
    container lacked until installed).

23. **One study across two drives (2026-10-23).** The capture drive is
    full (1 TB) and the operator bought a second 1 TB drive, which
    cannot hold a copy of the first and still record. Recording moves
    to the new drive; the old one is kept as the archive of every
    session to date. The study has to be read as ONE capture in session
    order: robust baselines look back 20 sessions per minute bucket,
    yesterday's and last week's levels come from earlier sessions, and
    wave two's residual model carries history, so two separate passes
    would start the second drive's sessions with no history and differ
    from a continuous pass. Every tool that takes a capture folder now
    accepts two separated by a semicolon,
    `"D:\\MLES_Capture;E:\\MLES_Capture"`: the auditor and the runner
    discover manifests in each and read them as one plan; a run present
    in both (a backup copy) is read once, from the first folder named,
    and reported; one folder gone is the capture gone (STOPPED). Each
    run's streams were already resolved beside its own manifest, so no
    reading code changed. The pilot, wave two and the wave-four search
    on two folders give results identical to one folder holding every
    run (checked here on synthetic tape; `T37`, `R19`). The recovery
    tool and the dashboard stay one folder at a time: repair is run per
    drive, and the dashboard watches the drive being recorded to.
    Battery: 639/639 + 46/46.

24. **Waves three and four on DEV, frozen (2026-10-24).** The
    operator's first complete wave-four search (one read of the 15 DEV
    sessions, which also wrote wave three's real-level report) is
    committed byte for byte under `frozen_dev_20261024/` with
    `MROF_YT_W3_W4_DEV_FREEZE.md`, before any validation session is
    read. Both reports list the 23 sessions 20260921 → 20261023 as
    refused, and no event in them is later than 20260918. Wave four: 0
    CANDIDATEs of 2 208 tests (best q 0.377), five LEAD nominees. That
    commit is the hypothesis set §5 requires. Wave three: Holm over 24
    rejected only L2 SWEEP_RECLAIM at the 60-tick stop (116 NQ events,
    lift +0.155, p 0.001, +5.00 points before costs), which is carried to
    the checkpoint at that stop. L1 fired on no session. A descriptive
    per-session and one-position-at-a-time read of L2's DEV events is
    recorded there as not a test: positive on all six sessions it fired
    on, 55 of 116 events on 20260916 (FOMC). No code changed; the
    package zip was unchanged then (98bc03c1…); it ships them from V26.

25. **What an intraday trader needs that the study lacked (2026-10-26).**
    The operator asked for everything a consistently profitable
    intraday order-flow trader needs that this study did not have. Four
    tools were added; nothing frozen changed (the signal module keeps
    06ce854a…; every earlier suite passes unchanged).
    - **Context** (`mrofyt_context.py`, registration
      `MROF_YT_CONTEXT_REGISTRATION.md`): long, short or neither by
      10:30 ET, from NinjaTrader one-minute exports, which reach back to
      about 2006 where the order-flow recordings reach weeks. A search
      for the registration found that this repository's earlier
      minute-bar studies already read NQ bars from 2019-06-02 to
      2026-08-25 (NQ-DIRECTION-V1 among them, which found no robust
      intraday directional mechanism), and nothing earlier. So the
      search runs on 2019-06-01 .. 2026-06-30 and the verdict comes from
      every session before 2019-06-01; each mode drops the other's bars
      the moment their session is known (`X9`, `X11`). Exports are UTC,
      end of bar; a stamp check refuses any file whose cash-open volume
      jump is not at 09:30 ET and names the fix (`X7`).
    - **Exits** (`mrofyt_exitstudy.py`, wave five, registration
      `MROF_YT_WAVE5_EXIT_REGISTRATION.md`): when price has run 20
      points and momentum looks to be dying, is holding worth less than
      usual? Eight tape signs against a plain 10-point trailing stop on
      every 20-point run of the DEV tape, plus how long each wave-one
      and wave-three signal's edge lasts (5 s to 3 h). The operator's
      own read was asked for and not supplied; the standard inventory
      was fixed instead.
    - **Costs** (`mrofyt_costs.py`): on the frozen DEV report, L2 at 60
      ticks keeps +6.15 points a trade on NQ one position at a time after
      $5 commission, a tick of spread and a tick of stop slippage, and
      +0.15 on MNQ, where commission is four times larger per point.
    - **Risk** (`mrofyt_risk.py`): resampling whole recorded sessions
      cannot show a losing streak longer than the sample's own days held
      (6 trading days for L2), and gave a flattering picture; trades are
      therefore drawn one by one, in three scenarios (as sampled, half
      the edge, no edge), and contracts are sized on the half-edge one.
    Battery: 693/693 + 46/46 (`tests_mles_v12.py` needs the Mono C#
    compiler `mcs`).

26. **Fade the failed break or follow the held one (2026-10-26).** The
    operator asked whether to add "break and reclaim" (that is L2
    itself) and how to set stops, including tight ones placed by the
    order flow. On L2's September DEV trades, half of the eventual
    winners first went 4 points or more against the entry (winners that
    never went 2 / 4 / 10 / 15 points against: 32 / 49 / 69 / 97 %), so
    a stop of a few points meets NQ's own noise; a stop placed by the
    tape is another matter, and is now registered rather than chosen.
    `MROF_YT_WAVE6_LEVELBREAK_REGISTRATION.md` fixes, before either tool
    read real data: part A (`mrofyt_levelbreak.py`) on the recordings --
    L2 with a fixed, a STRUCTURAL (beyond the sweep extreme) and a
    FLOW-INVALIDATION exit, L4 (break and retest), and L2 filtered by
    TRAPPED volume, net of costs, Holm over five, judged on a replay
    holdout folder (sessions before 2026-09-01 only) or at the
    checkpoint; part B (`mrofyt_smt.py`) on NQ and ES minute bars -- ES
    confirming or denying the break, four tests, judged on the years
    before 2019-06-01. Synthetic tape never flips its flow, so the frozen
    L2 detector never fires on it; the suite swaps in a plumbing
    detector inside the suite only and restores it. Nothing frozen
    changed (06ce854a…). Battery: 710/710 + 46/46.

27. **Review of V26–V27 before any real export is read (2026-10-26).**
    A second reading of the six new modules against their registrations
    found no leak and no registration mismatch, and one robustness gap:
    the context stamp check ranked every minute by its volume jump over
    the minute before, so on real NQ tape a thin minute with a sharp
    jump (08:30 on a news day, the Globex reopen) could outrank 09:30 and
    the tool would refuse a correctly stamped file. It now ranks only
    minutes carrying at least half the day's peak average volume
    (`X6a`); the hints for Eastern-stamped and start-stamped files are
    unchanged. Also: files are read BOM-tolerant, mrofyt_smt reads
    through mrofyt_context's one parsing loop instead of a copy, and a
    Tick export (lines that are not minute bars) stops with that reason.
    No threshold, feature, split or test changed. Battery: 711/711 +
    46/46.

28. **Order-flow levels, graded, with targets from the order flow
    (2026-10-30).** L2's September DEV result (+351 points net, 57
    trades, one position at a time) owes 260 points to one day, the
    16 September Fed day: the six daily levels it watches are reached
    on few days. The operator proposed trading the levels the order
    flow builds every day (swing highs and lows), grading each setup
    A+ / A / B / skip from the order flow at the level, and taking the
    target from the order flow too ("could be 10R, not the same every
    time"), and asked that both target ideas be registered.
    `MROF_YT_WAVE7_FLOWLEVELS_REGISTRATION.md` fixes, before the tool
    read real data: three level types (one-minute swing highs and lows,
    absorption prices, yesterday's POC / VAH / VAL), one attempt per
    level, FAILED (fade) and HELD (follow) entries 09:30-15:30 ET, five
    grade points (trapped volume, absorption at the level, a strong
    turn, a fresh level, confluence with a daily level), a structural
    stop of 12-60 ticks, and four exits judged side by side: E1 the next
    level ahead (at least 1.5 x the stop, no cap; a nearer level means no
    trade), E2 no target and an exit when 2 of 4 tape signs say the move
    is dying, E3 half and half, E4 the original 25 / 15 as the baseline.
    Nine tests (FAILED and HELD at grade A or A+ on each exit, and
    whether net R rises with the grade), Holm over nine. DEV describes
    and freezes two cuts; the replay holdout folder or the December
    checkpoint judges. Wave six and wave seven are both registered
    before anyone has read the replay folder, so each reads it once as a
    fresh test. `mrofyt_flowlevels.py` uses wave four's runner, hooks
    only (`FL10`: wave four's grid, wave three's fires and the wave-one
    ledger identical); nothing frozen changed (06ce854a…). Battery:
    731/731 + 46/46.

29. **Waves five to seven run on DEV; their cuts frozen (2026-10-31).**
    The operator ran `mrofyt_levelbreak.py`, `mrofyt_flowlevels.py` and
    `mrofyt_exitstudy.py` on the old drive: 15 DEV sessions read, 23
    later sessions refused unread. `w6_frozen.json` and
    `w7_frozen.json` are committed under `frozen_dev_20261031/` before
    any held-out read, and `MROF_YT_W6_W7_DEV_FREEZE.md` records the
    descriptive DEV results. Wave six's trapped cut is 0 on both
    instruments (the median L2 event traded nothing beyond its level),
    so T5 equals T1 as registered; it stays frozen. Wave seven shows no
    edge after costs on DEV and its grade does not order results. Wave
    five nominated no sign. No code, threshold or test changed.

30. **L2 on the first test, in the morning, both, or held five minutes
    (2026-10-31).** The operator asked whether the first test of a level
    and the 09:30-11:30 window were treated differently. They were not:
    L2 traded every approach at every hour. On the saved DEV report the
    first L2 signal at a level made +12.79 points a trade net (12 trades,
    67 %) against +4.38 for later ones, and the morning +7.25 (14) against
    +4.39 for the afternoon; wave five's half-life showed L2's move in its
    favour to 5 minutes and against it from 10. These are DEV numbers,
    seen, so `MROF_YT_WAVE8_L2VARIANTS_REGISTRATION.md` fixes four
    variants before any held-out session is read by any tool: V1 the
    first approach to the level that CME session (every approach counted,
    signal or not), V2 09:30-11:30 ET, V3 both (the operator's pick), V4
    out at the mid after 5 minutes; wave six's T1 is reported beside as
    the reference. Holm over four; nothing is frozen from DEV.
    `mrofyt_l2variants.py` numbers approaches through the hook where the
    runner opens one (`_select_wall`, called once per approach), on wave
    six's runner (`LV5`: wave six's fires, grid and the wave-one ledger
    identical). Nothing frozen changed (06ce854a…). Battery: 738/738 +
    46/46.

31. **L2 without the fixed 25-point target (2026-10-31).** The operator
    asked whether the target can come from the market. Wave five's tape
    signs and trail, and wave seven's tape exit, did not beat a fixed
    target on DEV, so they are not repeated; two targets never tried on
    L2 are registered in `MROF_YT_WAVE9_L2TARGETS_REGISTRATION.md` before
    any held-out session is read by any tool: NEXT LEVEL (the nearest of
    the six daily range levels and the session VWAP at least 10 points
    ahead, 2 ticks short of it, no cap) and SCALED (25 points x the
    recent average daily range over its DEV median, 10-75 points). Each
    is judged against the fixed 25 on the same trades, on every L2 and on
    the first test (wave eight's V1), with the same stop and limit:
    paired, session-clustered, Holm over four. The DEV run freezes only
    the median range (no outcome) and describes how far each trade ran
    without a target. `mrofyt_l2targets.py` keeps each session's range at
    its close and the levels at each fire, on wave eight's runner (`LT8`:
    wave eight's fires, grid and the wave-one ledger identical). Nothing
    frozen changed (06ce854a…). Battery: 748/748 + 46/46.

32. **Break and reclaim on candle closes (2026-10-31).** L2 fades a
    failed test of a big level within seconds of the order flow
    flipping: on a chart, a wick. The operator asked for the same
    principle on candle closes. `MROF_YT_WAVE10_CLOSERECLAIM_REGISTRATION.md`
    fixes, before any held-out session is read by any tool: a one-minute
    close a tick or more through one of the six daily range levels, a
    close back within 5 one-minute candles, and an order-flow filter at
    the reclaim close (the candle's net aggression and the last 10 s,
    z >= 1.0, against the break); faded at that close with wave six's T1
    exit. C1 every filtered reclaim, C2 the first test of the level;
    Holm over two; the unfiltered reclaims and L2 (wave eight V0 / V1)
    reported beside from the same read. Nothing is frozen from DEV.
    `mrofyt_closereclaim.py` puts the six levels on every grid record of
    wave nine's runner (`CR6`: wave nine's grid, fires and ranges and the
    wave-one ledger identical), so one read also yields waves three, six,
    eight and nine. Nothing frozen changed (06ce854a…). Battery: 756/756
    + 46/46.

33. **An earlier entry, and more key levels judged apart (2026-11-01).**
    The operator asked to enter before wave ten's reclaim close, using
    the order flow, and to add VWAP and its bands, the pivots (with R1
    and S1), confirmed 1-hour and 4-hour swings and the two opens.
    `MROF_YT_WAVE11_EARLY_LEVELS_REGISTRATION.md` fixes, before any
    held-out session is read by any tool: the EARLY entry (a one-minute
    close through, then the first 10 s tick back through with the
    aggression against the break, z >= 1.0, within 5 candles), tested on
    the six daily range levels (E1, E2; Holm over two) beside L2, wave
    ten and a 10 s WICK analogue; and four groups never mixed into those
    six, each judged alone with WICK, EARLY and CLOSE entries and its own
    Holm: A swings (2 candles each side, confirmed, until a close beyond
    or 5 more sessions), B opens, C VWAP and bands, D PP / R1 / S1 / M2 /
    M3. A promising group joins the main levels only after the combined
    set is judged again on later unseen days. The tests use the fixed
    25 / 15 exit; wave nine's scaled target is shown beside. On the six
    levels the CLOSE entry reproduces wave ten exactly (`EL4`).
    `mrofyt_earlylevels.py` runs on wave ten's runner (`EL8`: its grid,
    fires and ranges and the wave-one ledger identical). Nothing frozen
    changed (06ce854a…). Battery: 766/766 + 46/46.

34. **Skip L2 on the wrong kind of day (2026-11-01).** The operator
    asked for the day-type filter: fade failed breaks on normal days,
    not on strong trend days or unusually big days. The context study
    reads day type from years of minute bars but only at 10:30 ET, and
    several of L2's best DEV trades came earlier.
    `MROF_YT_WAVE12_L2CONTEXT_REGISTRATION.md` fixes, before any
    held-out session is read by any tool, two filters known at each
    trade at any hour, every threshold set in advance: TREND (a fade
    against price that is at least 0.25 x the recent average daily
    range from the session VWAP is removed) and BIG DAY (trades after the
    session range reaches 1.0 x that range are removed). Each is judged
    by whether the kept trades beat the removed ones, on every L2 and
    on the first test, session-clustered, Holm over four; a filter that
    helps is combined with L2 only in a later registration judged on
    sessions read by nothing before it. `mrofyt_l2context.py` runs on
    wave eleven's runner (`CX6`: its fires, grid and ranges and the
    wave-one ledger identical). `calendar_2026_events.csv` lists the
    FOMC, CPI and jobs-report days of July-December 2026 for the event
    split, which is described only. Nothing frozen changed (06ce854a…).
    Battery: 773/773 + 46/46.

35. **Back into yesterday's value area with speed (2026-11-01).** The
    operator proposed a fair-value setup: price leaves the value area,
    is not accepted outside, and comes back fast with the order flow
    behind it; and asked that the volatility-scaled target be tested
    with it. `MROF_YT_WAVE13_VALUEAREA_REGISTRATION.md` fixes, before
    any held-out session is read by any tool: yesterday's cash-session
    value area from real trades, out 2 points beyond VAH or VAL, back
    in by a tick after a 4-point move in 30 s with aggression into
    value at z >= 2.0, faded into value 09:30-15:30 ET, 15-point stop,
    30 minutes; VA1 the fixed 25 (does it make money), VA2 the POC, VA3
    the far edge, VA4 the scaled target, each against the fixed 25 on
    the same trades; Holm over four. Wave seven's POC / VAH / VAL
    levels made no trade (their one attempt was used up overnight), so
    this idea had not been tested. `mrofyt_valuearea.py` runs on wave
    twelve's runner (`VA-7`: its fires, grid and ranges and the
    wave-one ledger identical). Nothing frozen changed (06ce854a…).
    Battery: 781/781 + 46/46.

36. **Eight code-review findings on waves seven to thirteen
    (2026-11-01).** The operator asked for a review of the code of
    waves seven to thirteen and then for its eight findings to be
    applied with minimal edits. No held-out session had been read by
    any of these waves. Three change what a wave counts:

    - *Wave seven, yesterday's value levels.* The registration (§1)
      makes POC / VAH / VAL known from the session's first grid tick.
      A recording run that started later in the session saw them as
      starting before its first mid, so they could never break there
      (one reason wave seven's DEV read had no POC / VAH / VAL trade).
      They now count from the later of that tick and the run's first
      mid (`run_levels`), as registered.
    - *Wave seven, HELD.* The return through the level was looked for
      only up to 120 s after the break, while the entry is the first
      grid tick up to 20 s later. A break that failed in between was
      still entered as HELD. A HELD entry now also needs no return a
      tick through the level up to its entry tick. The registration
      does not state this case, so it is a precision added here. It was
      made after wave seven's DEV read (HELD: 26 NQ DEV events, 0–5
      trades per test), for correctness and not from those numbers. No threshold,
      window, stop or exit changed.
    - *Wave eleven, WICK.* When the 300 s window ran out, the tick that
      ended it could not start the next break even when it was on the
      other side of the level. It now can, as in EARLY and CLOSE and as
      §1 describes ("the next break needs a close on the other side").
      Wave eleven has not been run on any recorded session.

    Five leave every result unchanged:

    - the two read ledgers in one module, `mrofyt_ledgers.py`;
    - yesterday's value area looked up once per run and session in
      wave thirteen;
    - wave eleven's hourly Eastern offset made public
      (`et_offset_hourly`) for wave thirteen's profile;
    - one set of compressed mid paths per read, shared by waves eight
      to thirteen (`V.compressed_paths`), ready for the combined read;
    - wave eight's wind-back logging only the run's own writes. Approach
      numbers restart each session, so the log keeps an entry's old
      value and does not just count new keys; LV6 caught the first,
      size-only version.

    `tests_mrofyt_shared.py` has one test per finding. SH3 and SH4 fail
    on the code before the fix. All earlier suites pass unchanged.

    **Wave seven must be re-frozen.** Its DEV cuts in
    `frozen_dev_20261031/w7_frozen.json` (trapped medians by instrument
    and kind) came from the events before these fixes. Wave seven's DEV
    run is to be repeated and the new file committed before wave seven
    reads any held-out session. That repeated DEV run is still DEV and
    exposes nothing new. Wave six's frozen cut is untouched, since wave
    six's code did not change. Nothing frozen changed (06ce854a…).
    Battery: 789/789 + 46/46.

37. **The one test the unseen days decide (2026-11-01).** After wave
    nine's DEV run the operator learned that wave eight's V1 (the very
    first touch of a level) holds 3 NQ DEV trades, all on one session,
    too rare to reach a verdict on the unseen days. The version the
    operator had been looking at counts the first L2 *signal* at a
    level, even when earlier touches gave none. The operator chose it
    as the version to test. `MROF_YT_WAVE14_L2FIRSTSIGNAL_REGISTRATION.md`
    fixes it, before any validation or replay holdout session was read
    by any tool, as the **primary test** of those sessions:

    - **Trades:** wave six's L2 events. Only the first L2 signal at each
      level per CME session, at any hour; an event uses up every level
      it touches, taken or not.
    - **Exit:** 25-point target, 15-point stop, 30 minutes. One position
      at a time, net of costs.
    - **Verdict (NQ only):** PASS needs 30 or more trades, the
      session-clustered 95 % interval of net a trade above 0, and a
      profit still without the best day. Anything else is NOT PROVEN,
      with the reason.
    - **Withholding:** a held-out read with fewer than 30 trades shows
      the count only and withholds every result from screen and file,
      so the verdict comes at the first read that holds 30. No threshold
      is lowered.
    - MNQ, every L2 and the strict first touch are reported beside,
      never tested.

    The count shown to the operator earlier (13 trades, 62 %, +10.60)
    keyed signals by the set of levels each touched. One signal at two
    levels at once let a later signal at one of them through. Counting
    each level separately, as registered, the saved DEV report gives 12
    trades, 7 won (58 %), +9.44 net a trade over 6 sessions; FS3
    reproduces both counts. `mrofyt_l2firstsignal.py` runs on wave
    eight's runner (FS6: its fires and grid identical). Nothing frozen
    changed (06ce854a…). Battery: 795/795 + 46/46.

38. **Three more obvious levels (2026-11-01).** The operator asked to
    add three levels that many traders watch for the reason L2 works
    (stop and breakout orders sitting just beyond them):

    - the initial balance high and low (09:30–10:30 ET);
    - round numbers every 100 points;
    - equal highs and lows.

    `MROF_YT_WAVE15_OBVIOUSLEVELS_REGISTRATION.md` fixes them before any
    tool computed them on any recorded session and before any validation
    or replay holdout session was read:

    - **IB:** known 10:30–17:00 ET, and only when the recording covers
      the window.
    - **ROUND:** every multiple of 100.00 points, per session.
    - **EQUAL:** two 15-minute swing highs (lows) within 4 ticks,
      standing until a 15-minute close a tick beyond it, or 5 sessions.
    - **Signal:** wave eleven's WICK entry, the 10-second L2 analogue,
      unchanged. Only the first signal at each level per session is
      taken.
    - **Trade:** 25 / 15 / 30 minutes, one position at a time per group,
      net of costs.
    - **Verdict:** each group judged alone on NQ: 30 or more trades,
      Holm over the three, the 95 % interval above 0 and a profit
      without the best day. A held-out read withholds a group that has
      fewer than 30 trades.
    - It is **secondary** to wave fourteen on sessions on or after
      2026-09-21, and judged separately on the replay holdout.

    `mrofyt_obviouslevels.py` adds no runner hook: the levels are built
    after the read from the mids and the grid, on wave fourteen's runner
    (OL6: its fires and grid identical). Nothing frozen changed
    (06ce854a…). Battery: 802/802 + 46/46.

39. **Years of minute bars, a limit entry, and a second strategy
    (2026-11-02).** The operator asked for the three ideas that follow
    from fifteen waves: L2 rests on about nine usable recorded sessions,
    costs take 2–3 ticks of every trade, and everything so far is one
    strategy. `MROF_YT_WAVE16_REGISTRATION.md` fixes all three before
    any part was computed on any data:

    - **16A, L2's six levels without order flow.**
      - **Rule:** a bar 2 ticks through, closed back within 5 bars; the
        first signal per level per session; 25 / 15 / 30 minutes.
      - **History:** tested on NQ minute exports, month-clustered,
        described on 2019-06 .. 2026-06 and judged once on the years
        before 2019-06-01.
      - **Recordings:** the same rule on minute bars of the mid, beside
        wave fourteen's first L2 signals, so the difference measures
        what the order flow adds.
    - **16B, a limit entry.**
      - **Order:** 2 or 4 ticks better than the signal mid, live for
        60 s. It fills only when price trades a full tick through it,
        and a missed signal counts as 0.
      - **Test:** each signal's limit result minus its market result,
        session-clustered, Holm over the two.
    - **16C, intraday momentum** (Gao, Han, Li and Zhou, 2018).
      - **Rule:** the move from yesterday's cash close to 10:00 sets the
        side of a 15:30–16:00 trade.
      - **Data:** NQ minute exports, judged as 16A-H.

    The minute-bar parts reuse the context study's reader, stamp check,
    front contract and split. They skip the first 14 sessions of each
    read, its ATR rule, recorded in the implementation record. The
    recordings parts add no runner hook (16A on wave ten's runner, 16B
    on wave fourteen's; ML6 and LE3 show the fires and grid identical).
    `mrofyt_ledgers.py` gains `record_history_read`. Nothing frozen
    changed (06ce854a…). Battery: 816/816 + 46/46.

40. **Every recordings test in one read (2026-11-02).** The operator
    asked why the coming test of the unseen sessions would not include
    everything they had added. Everything was already registered, but
    each wave was its own command and its own read.

    `mrofyt_checkpoint.py` reads the recordings once, with wave
    thirteen's runner, which carries every wave's hooks. It then runs
    each wave's own, unchanged report code on that read: waves 6, 8–15,
    16A and 16B. CP1 and CP2 show every report byte-identical to the
    wave's own command, on DEV and on an unblind read.

    - **Output:** wave fourteen's verdict as the headline, a scorecard
      of every NQ row with its status, and the number of tests.
    - **The luck note:** a pass outside the headline is promising, to be
      confirmed on later sessions, not proven.
    - **Not in the read:** wave seven (its own engine; its DEV cuts are
      to be refreshed first) and the minute-export parts.
    - **Exposure:** an `--unblind` read writes every wave's version to
      the exposure ledger.

    No rule, threshold or verdict is added or changed, and it has no
    registration of its own. Nothing frozen changed (06ce854a…).
    Battery: 820/820 + 46/46.

41. **Confluence, and whether to size into it (2026-11-03).** The
    operator asked whether a level many traders see from different
    angles (yesterday's high near a round 100, the initial balance on an
    overnight high) makes a better trade, and if so whether to size into
    the best setups. `MROF_YT_WAVE17_CONFLUENCE_REGISTRATION.md` fixes
    it before confluence was computed on any session and before any
    validation or replay holdout session was read:

    - **Signal:** wave eleven's WICK entry at every level of every
      family. The first signal per level per session; signals within
      60 s are one event.
    - **Grade:** the distinct families within 2 points: **A+** three or
      more, **A** two, **B** one.
    - **Trades:** 25 / 15 and 40 / 15, one at a time.
    - **Tests:** C1 confluence minus none, C2 A+ minus A, C3 the 40-point
      target minus the 25, C4 confluence makes money; Holm over four on
      NQ.
    - **Ladder:** 1 / 2 / 3 contracts for B / A / A+ against 1, described
      only. It may be adopted only after C1 (and, for the A+ step, C2)
      passes on held-out sessions, in a later registration.

    `mrofyt_confluence.py` runs on wave thirteen's runner with its hooks
    unchanged (CF6), and joins the one-read checkpoint: CP1 and CP2 show
    its report byte-identical to its own command. Nothing frozen changed
    (06ce854a…). Battery: 827/827 + 46/46.

42. **The whole bracket scaled to the market (2026-11-03).** Wave nine
    scaled only the target, and on DEV its target came out at about 25.5
    points, because September was its own reference. The operator asked
    what quants do instead. `MROF_YT_WAVE18_SCALEDBRACKET_REGISTRATION.md`
    fixes the textbook answer before any held-out session was read, on
    the headline's own trades (wave fourteen's first signals):

    - **Bracket:** stop 15 × k and target 25 × k, where k is wave nine's
      recent 14-session range over its frozen DEV reference, clamped
      0.4 .. 3.0.
    - **B1:** scaled minus fixed, net points a contract.
    - **B2:** scaled minus fixed, net in units of each trade's own stop,
      i.e. with every trade risking the same dollars.
    - **Verdict:** session-clustered, Holm over two, and profitable
      without the best day.

    The headline stays judged on the fixed 25 / 15. `mrofyt_scaledbracket.py`
    runs on wave nine's runner (SB4: its fires and grid identical) and
    joins the one-read checkpoint when `--a-ref` is given (CP1, CP2).
    Nothing frozen changed (06ce854a…). Battery: 832/832 + 46/46.

43. **One first signal from each side of a level (2026-11-05).** The
    operator asked whether "first touch" meant one side of a level or
    both. Wave fourteen takes one L2 signal per level per session from
    either side; once price breaks a level and comes back to it from the
    other side, the trapped traders are different ones.
    `MROF_YT_WAVE19_L2FIRSTSIDE_REGISTRATION.md` fixes the per-side rule
    as its own test before any held-out session was read:

    - **Rule:** an L2 event is taken when none of its levels has had an
      L2 event in the same direction earlier in the session, so each
      level gives at most one short and one long.
    - **Trade and verdict:** wave fourteen's, unchanged.
    - **Beside:** wave fourteen's per-level trades and the trades only
      this rule takes.

    It is a **secondary** test; wave fourteen stays the headline. On DEV
    (seen, so motivation only) it took 16 trades, 11 won, +13.20 net a
    trade, against wave fourteen's 12 and +9.44. Three of its five extra
    trades fell on 16 September (the FOMC day); without that day it made
    +10.45 a trade, no better than wave fourteen without it (+11.97). The
    suite reproduces these rows from the saved DEV report (FD2).
    `mrofyt_l2firstside.py` runs on wave fourteen's runner (FD3: its
    fires and grid identical) and joins the one-read checkpoint (CP1,
    CP2). Nothing frozen changed (06ce854a…). Battery: 836/836 + 46/46.

44. **A faster read, proved before it is used (2026-11-08).** The
    one-read checkpoint on both drives (about 1.2 TB) was measured at
    about 8.5 MB a second, a day or more on one core. The operator
    asked for it to be faster, with results the same as the full read.
    Nothing registered changes; the same sessions are read and marked.

    - **`--nq-only`:** the checkpoint reads NQ's recordings only. Every
      test is judged on NQ, and the runner keeps each instrument's
      levels, flow, baselines and trades apart (checked in the code:
      nothing but bookkeeping is shared), so NQ's results are those of
      the full read; MNQ, described beside and never tested, is not
      read. About half the work.
    - **`mrofyt_cpcompare.py`:** compares the NQ values of two
      checkpoint reports. The operator first runs the DEV checkpoint
      with `--nq-only` and compares it with the full DEV report
      (`cp_dev.json`, already read); only on MATCH is `--nq-only` used
      for the held-out read. A day MNQ alone recorded drops out of the
      sessions read, and the comparison names it.
    - **PyPy:** runs the checkpoint unchanged, its report identical
      byte for byte on synthetic captures, about 1.6 times faster. It
      exposed a fault the checkpoint would have hit: the exposure
      ledger, recorded once per wave with each call reading the one
      before, was written to a file left open, which PyPy closes only
      when collected; the next call read it unwritten and the ledger
      was lost (shown on the old code). `mrofyt_ledgers.py` now writes
      and closes before returning (the same bytes), and the checkpoint
      writes its report the same way. The single tools' own commands
      keep their writes, so PyPy is for the checkpoint and the
      comparison only.

    `tests_mrofyt_nqonly.py` (5) runs under CPython and PyPy;
    `tests_mrofyt_l2firstside.py` collects garbage after writing its
    synthetic runs so it does too (`mles_v12_synth.py` unchanged,
    3231659f…). Nothing frozen changed (06ce854a…). Battery: 841/841 +
    46/46.

45. **The Traders Reality Psy levels, matched to the chart before any
    test (2026-11-09).** The operator trades with the Traders Reality
    indicator (TR_MAIN, "Psy calc type: forex", overridden, since a
    futures symbol would otherwise be given the crypto calc that starts
    on Saturday night) and asked that its weekly Psy-Hi / Psy-Lo be
    among the levels. The operator supplied the indicator's and its
    library's source. The forex calc is the highest high and lowest low
    while `time('240', '0000-0800:2', "GMT")` is in session -- Monday
    00:00-08:00 GMT -- then fixed for the week. Whether TradingView
    tests that session on the chart's candles (7 PM-3 AM New York in
    winter, 8 PM-4 AM in summer) or on the 4-hour candles it names
    (10 PM-6 AM New York) is not settled by the source, so
    `mrofyt_psycheck.py` rebuilds both, and the project's earlier
    18:00-02:00 adaptation, from the recordings' NQ trades, and compares
    them with the operator's chart (last week 28,834.50 / 28,666.25 and
    this week 27,321.00 / 26,751.50, read from the chart). It reads only
    DEV or EXPOSED Monday sessions, so the week of 2 November is checked
    once the held-out read in progress has marked it; this week stays
    unread. Nothing is registered or tested yet: a Psy wave is
    registered on the window that matches, judged on sessions read by
    nothing before it, or on years of minute exports. `tests_mrofyt_
    psycheck.py` (6) runs under CPython and PyPy. Nothing frozen changed
    (06ce854a…). Battery: 847/847 + 46/46.

46. **Levels like the value area (2026-11-10).** On DEV, wave thirteen's
    return into yesterday's value area was the cleanest small result
    (7 trades, 7 won, three sessions: far too few to judge). The
    operator asked which other levels of that kind belong beside it and
    asked for them in the held-out read. `MROF_YT_WAVE20_PROFILELEVELS_
    REGISTRATION.md` fixes five, none computed on any session before it
    was frozen:

    - **ONVA:** the overnight (18:00-09:29:59 ET) value area, known from
      09:30. **WKVA:** last ISO week's value area. **CLOSE:**
      yesterday's 16:00 close. **MID:** yesterday's midpoint.
    - **Four tests:** the first WICK signal at each level per session,
      wave fifteen's code and trade; Holm over four.
    - **Two tests:** wave thirteen's back-into-value event against the
      overnight and the weekly value area; Holm over two.
    - **Two tests:** an untested POC of the last 5 sessions, 10+ points
      ahead, as the target of an L2 trade, against the fixed 25 on the
      same trades; Holm over two.

    All are **secondary**; wave fourteen stays the headline, and eight
    tests are added to a read of about fifty-four, so a pass is a lead.
    The registration discloses what is known of the held-out sessions:
    two `--unblind` checkpoint runs (7 and 8 November) were stopped
    before finishing and wrote no report and no ledger entry, and a
    chart of early November was seen while the Psy levels were matched.

    `mrofyt_profilelevels.py` runs on wave thirteen's runner plus hooks
    (PL9: fires, grid, value areas, ranges and ledger identical), and
    the one-read checkpoint (1.2) now reads with that runner; every
    earlier wave's report is still byte-identical to its own command
    (CP1, CP2), and the NQ-only read still gives every NQ value of the
    full read (NQ1, NQ2). `mrofyt_cpcompare.py` compares the waves two
    reports both hold, so a DEV report made before this wave can still
    prove the NQ-only read. Nothing frozen changed (06ce854a…). Battery:
    859/859 + 46/46.

47. **The Traders Reality levels (2026-11-13).** The operator trades with
    the Traders Reality indicator and, before the held-out read, asked
    for three of its level kinds that no wave has tested.
    `MROF_YT_WAVE21_SESSIONLEVELS_REGISTRATION.md` fixes five groups,
    none computed on any session before it was frozen:

    - **PSYC / PSYH:** the weekly Psy high and low. The indicator's
      forex calculation takes the highs and lows inside Monday
      00:00-08:00 GMT; its source does not settle whether that is the
      chart's own candles (PSYC) or the CME 4-hour candles opening
      there, Sunday 22:00 - Monday 06:00 ET (PSYH). Both are registered
      as they stand; `mrofyt_psycheck.py` (Amendment 45) names the
      chart's one after the read. Known from the window's end to Friday
      17:00 ET.
    - **ASIA:** the Tokyo session (00:00-06:00 GMT) high and low.
      **LONDON:** the high and low from 08:00 London time to 09:30 ET.
      Both known to 17:00 ET that session.
    - **ADR:** the session's lowest mid so far plus wave nine's recent
      range, and its highest so far minus it.
    - **Five tests:** the first WICK signal at each level per session,
      wave fifteen's code and trade; Holm over five.

    Window highs and lows come from trades, under a completeness rule
    (first and last trade within 120 s of the window's edges, no
    10-minute hole). All are **secondary**; wave fourteen stays the
    headline, and five tests are added to a read of about sixty-two, so
    a pass is a lead. A Psy group has two levels a week: it is expected
    to stay under 30 trades in this read and show its count only. The
    registration repeats Amendment 46's disclosure and adds the four Psy
    prices the operator read from the chart.

    `mrofyt_sessionlevels.py` runs on wave twenty's runner plus hooks
    (SL8: fires, grid, profiles, value areas, ranges and ledger
    identical), and the one-read checkpoint (1.3) now reads with that
    runner; every earlier wave's report is still byte-identical to its
    own command (CP1, CP2), and the NQ-only read still gives every NQ
    value of the full read (NQ1, NQ2). In SL9 every window high and low
    equals the highest and lowest trade read straight from the files,
    and both Psy pairs equal `mrofyt_psycheck.py`'s two windows.
    `tests_mrofyt_sessionlevels.py` (11) runs under CPython and PyPy.
    Nothing frozen changed (06ce854a…). Battery: 870/870 + 46/46.

48. **The held-out read, and the stretched fade on minute bars
    (2026-11-17).** The one-read checkpoint (V47) read every recorded
    session through 2026-11-13 on 13-17 November: 55 sessions, the 40
    from 2026-09-21 being the validation hold-out. All 55 are now
    `EXPOSED_PILOT_DEV`. The ledger in this package is the operator's,
    as that read wrote it; it replaces the pilot's 5-day copy. No test of
    the 67 passed:

    - **Wave fourteen, the headline:** 48 NQ trades, 42 % won, +1.02
      points a trade, 95 % range −5.6 to +7.6, nothing left without the
      best day: NOT PROVEN. September had shown 12 trades, +9.44.
    - Every L2 signal, one at a time: 379 trades, −0.65. With the order
      flow against without it (16A-R): +1.02 against +2.95. The scaled
      bracket, the targets, the day filters, the confluence grades and
      the limit entry did not help. Back into yesterday's value area,
      September's 7 of 7: 95 trades, −1.35.
    - The new levels: fading the overnight value area lost (31 trades,
      16 % won, −9.26); the others held fewer than 30 trades and show
      counts only.

    Read afterwards, not a test: wave twelve's TREND filter, registered
    to remove a fade taken back toward VWAP from far away, separated the
    trades the other way on NQ and MNQ in the unseen days and on MNQ in
    September. `MROF_YT_WAVE22_STRETCHFADE_REGISTRATION.md` puts that one
    cut to years of NQ minute bars, which 16A-R allows, since the order
    flow did not add:

    - part 16A's minute-bar failed break, every signal, split by wave
      twelve's rule unchanged (`|close − VWAP| >= 0.25 × A`, fading back
      toward VWAP);
    - **ST1:** the stretched fade makes money. **ST2:** it beats the
      rest. Month-clustered, 100+ trades, Holm over the two;
    - judged in each era, 2019-06 to 2026-06 without a flag and before
      2019-06-01 once with `--unblind`; confirmed only if ST1 passes in
      both.

    The registration discloses that plain VWAP reversion and a
    VWAP-stretch fade of structure breaks already lost on minute bars
    here (RVMR-STRAT B4, N-SERIES N10), and that close − VWAP closes with
    a 106-minute half-life. It is a lead with a low prior.
    `mrofyt_stretchfade.py` reads exactly part 16A's sessions, bars and
    levels: in SF4, on one contract and across a roll, its unsplit
    trades are part 16A's "every" trade for trade. A year of full-size
    minute bars reads in seconds. `tests_mrofyt_stretchfade.py` (7) runs
    under CPython and PyPy. Nothing frozen changed (06ce854a…). Battery:
    877/877 + 46/46.

49. **Reading the order flow, and three rules for years of minute bars
    (2026-11-17).** After the checkpoint, the operator asked for new
    order-flow strategies built from everything learned. Wave four's
    anatomy (the 15 DEV sessions, about 48 000 ten-second snapshots of
    NQ) was read as long minus short (direction) apart from long plus
    short (how much price moves at all):

    - The aggressor delta, the order-flow imbalance and the top-3 book
      imbalance mostly moved direction by under 3 points. Their extremes
      marked activity: both sides reached their targets more often. That
      is the checkpoint's 16A-R result (the flip did not add) seen from
      the other side.
    - The distance from VWAP showed two zones on both sides: moderately
      away, price kept going away; far away, it came back. The last 30
      minutes' move continued, except after the largest drops.
    - The checkpoint agreed in three places: fades at the VWAP bands lost
      on both instruments in both periods, L2 fades toward VWAP from far
      away won 46 % on both, and failed breaks of the overnight value
      area resumed 26 times in 31.

    `MROF_YT_WAVE23_VWAPVALUE_REGISTRATION.md` fixes three rules from
    that reading, for the same minute export as wave twenty-two:

    - **RUBBER:** far from VWAP with the last 30 minutes turning back:
      toward VWAP, 25 / 15.
    - **MOMENTUM:** moderately away and moving away: with it, 25 / 15.
    - **ACCEPT:** a failed break of the overnight value area: with the
      break, 15 / 25.

    Each is month-clustered, needs 100+ trades and goes through Holm
    over three, judged in each era, and is confirmed only if it passes
    in both. A confirmed rule comes back to the recordings' fresh
    sessions with the order flow as a timing filter, the one job the
    anatomy suggests it can do. `tests_mrofyt_vwapvalue.py` (8) re-derives
    every trade of a synthetic export without the module's helpers and
    runs under CPython and PyPy; a full year of minute bars reads in
    about 3 seconds. Nothing frozen changed (06ce854a…). Battery:
    885/885 + 46/46.

50. **The suites on Windows (2026-11-19).** The operator installed V49
    and ran the four minute-bar suites on Windows before exporting:
    intraday momentum 3/3 and the minute levels 7/7 passed, but VV8
    (wave twenty-three) and SF7 (wave twenty-two) failed. Both check
    phrases of their registration and opened it with Python's default
    text encoding, which on Windows is cp1252, not UTF-8, so the phrases
    holding `×` and `−` could not match. Run here with every file opened
    as cp1252 by default, both failed exactly as on the operator's
    machine, and with only the registration read as UTF-8 they passed
    8/8 and 7/7, the command's stops, report and JSON included.

    The whole battery was then run the same way. Eleven more suites
    failed only there, each on a check that reads a UTF-8 file with the
    default encoding: the registration in waves eight, nine, twelve to
    fifteen and eighteen to twenty-one (`tests_mrofyt_l2variants`, `l2targets`,
    `l2context`, `valuearea`, `l2firstsignal`, `obviouslevels`,
    `scaledbracket`, `l2firstside`, `profilelevels`, `sessionlevels`),
    and in `tests_godseye.py` the dashboard's own `app.js` (a decode
    error before any check). Every other suite passed unchanged. Those
    reads now name UTF-8, and with them all 46 suites pass with cp1252
    as the default as they do here. The tools were never involved: no
    tool, rule, registration or frozen file changed, and every module's
    hash is as in Amendment 49 (the checkpoint and the recorder tools
    had already run on the operator's machine). Battery: 885/885 +
    46/46.

51. **NinjaTrader's newer contract names (2026-11-19).** Before
    exporting, the operator sent a picture of NinjaTrader's Historical
    Data window: the contracts are listed as "NQ SEP16", "NQ DEC26",
    not "NQ 09-16". The minute reader every minute-bar tool shares
    (`mrofyt_context.Reader`) took the contract from the file name in
    the numbered form only; a file named "NQ SEP16.Last.txt" was read
    as a series without a month, "NQ CONT". With one file per contract
    under the newer names, every file would have been "NQ CONT", and on
    the days two contracts overlap one file's bars would have replaced
    the other's, with no error. Shown here on the context suite's
    planted export renamed to "NQ MAR15" and "NQ JUN15": the old reader
    labelled all 260 sessions "NQ CONT" and none of its day records
    matched the numbered read.

    `contract_of` now also takes the month-name form and returns the
    same contract string ("NQ SEP16" is NQ 09-16), so everything after
    it is unchanged; and the reader refuses, before reading a bar, a
    folder in which two files hold one contract (the same contract under
    both names, or two series without a month), naming them. X14 checks
    the names, that the renamed export reads exactly as the numbered
    one, and both refusals. MROF-YT-CTX-1.1; no rule, registration,
    threshold or frozen file changed, and no export had been read with
    either version. Every minute-bar tool reads through it: the context
    study, wave six's ES check, waves sixteen (A and C), twenty-two and
    twenty-three. Battery: 886/886 + 46/46.

52. **Fifteen ideas, screened on the ten years (2026-11-24).** The
    operator ran the eight minute-bar commands of waves sixteen,
    twenty-two and twenty-three through this session on the exports sent
    on 2026-11-22 (43 contract files, 2016 to June 2026): no test
    passed. The four reads of the years before 2019-06-01 are in the
    operator's `MROF_MINUTE_HISTORY_EXPOSURE.json`; the reports are with
    the operator and not in this repository.

    The operator then set a funnel: fifteen ideas as exact rules, a
    screen on the ten years, the survivors to the recorded order flow,
    and what is left to sessions nothing has read.
    `MROF_YT_WAVE24_SCREEN15_REGISTRATION.md` fixes the fifteen (five of
    our own, five public trading ideas, five from quantitative research)
    and the bar before any was computed. `mrofyt_screen15.py` applies
    them; `tests_mrofyt_screen15.py` (11) checks each rule on hand-built
    sessions and the pipeline on a synthetic export. The screen was run
    once on 2026-11-24; its report is with the operator and not in this
    repository. It is a screen on bars already read: a pass earns the
    next step and proves nothing.

    **Found while building it:** the export holds a stray bar on most
    weekends. Wave twenty-two's `history_sessions` (and part 16A's)
    takes the session before in the file as yesterday, so on this export
    it kept 137 of the 486 complete Mondays; the eight tests above ran
    on the rest (about 83 % of the sessions). Their verdicts stand as
    read, and they were not run again. The screen counts trading days,
    and keeps Mondays.

    No package was built: nothing here has to run on the operator's
    machine yet, and the files above are not in V49.2. Nothing frozen
    changed (06ce854a…). Battery: 897/897 + 46/46 (`tests_mles_v12.py`
    needs the Mono compiler, `mcs`).

53. **The second step changed: the three survivors on data they have
    not seen (2026-11-25).** Three of the fifteen passed the screen: A
    (the 5-minute opening range breakout), B (out of the noise area)
    and E (buy weakness at the close). The funnel's second step was to
    be a check on the recorded order flow. A review of how order flow
    is used on index futures (published research and practitioners)
    found no support for order flow choosing direction beyond about a
    second, which is what every test in this repository had found. The
    operator changed the step: the three rules are confirmed on data
    they have not seen, and the recordings are used for what they
    measure well, the real cost of a trade.

    `MROF_YT_WAVE25_CONFIRM_REGISTRATION.md` fixes it before any of its
    bars was read. 2a: the same rules on ES and RTY (YM if the feed has
    it) over the same ten years, each with its own tick and costs, by
    wave twenty-four's bar. 2b: NQ from 2026-07-01 to 2026-11-13, read
    once with `--later-months`, the reader's refusal moved to 2026-11-14
    for that read only; about 96 sessions cannot prove a rule, so only a
    collapse counts against one. 2c: the spread, the size shown and the
    stop slip of every A and B trade on the 55 recorded sessions; its
    tool is still to be written. A rule that passes all three goes to
    the third step, tracked day by day without orders on sessions from
    2026-11-16, which stay unread until then.

    `mrofyt_confirm25.py` runs 2a and 2b. It calls wave twenty-four's
    own rule functions and sets only the market's tick and costs around
    them. `tests_mrofyt_confirm25.py` (9) checks the cost table against
    the registration, that under NQ's costs the tool is wave twenty-four
    trade for trade, the gate, the once-only read and its ledger, the
    four verdicts and the stops. A run stops before any rule is computed
    when a contract was not exported, so a half-read cannot happen by
    accident; the later-months read is recorded before it is shown.

    One regression was run on real bars: on the NQ exports the screen
    had already read, the tool gave wave twenty-four's numbers for A, B
    and E exactly. A, B and E have not been computed on any session
    after 2026-06-11 or on any other market: no such export has been
    read. No package was built; the files above are not in V49.2.
    Nothing frozen changed (06ce854a…). Battery: 906/906 + 46/46
    (`tests_mles_v12.py` needs the Mono compiler, `mcs`).

54. **What a trade costs, measured on the recordings (2026-11-25).**
    Section 2c of wave twenty-five as a tool. `mrofyt_tradecost.py`
    reads NQ's recorded quotes and trades, not the depth files, for the
    sessions from 2026-09-01 to 2026-11-13 that the exposure ledger
    marks EXPOSED_PILOT_DEV. It builds one-minute bars of the trades,
    lets wave twenty-four's own functions decide every A and B trade on
    them, and measures at each entry and exit the spread and the
    contracts shown on the side taken, and for A's stops the slip. The
    measured average round trip is set against the assumed one; the bar
    is at most twice it. A session outside those dates, or not in the
    ledger, is listed and never opened, so the sessions from 2026-11-16
    stay unread.

    `tests_mrofyt_tradecost.py` (10) writes thirty recorder-format
    sessions with known spreads, sizes and slips, across a contract roll
    and the November clock change, and checks every measured number
    against a hand count; then sessions that must stay unopened, a
    missing depth file, a damaged run, and a run that breaks mid-read.

    The registration's second implementation record states the
    precisions, fixed before any recording was read for this: the quote
    taken for a stop is the first one after the triggering trade when it
    comes within a second; a quote older than 10 seconds is no quote;
    the histories come from the recordings alone, so A can trade from
    the 15th recorded session and B from the 29th. No recording has been
    read by the tool: it runs on the operator's machine.

    The read takes hours, so with `--out` it is written to its own file
    before anything is computed from it, and `--from-raw` makes the
    report again from that file. Both wave twenty-five tools now try the
    report file before they read, so the once-only read of section 2b
    cannot be used up by a report that cannot be written
    (`mrofyt_confirm25.py` changed in that alone).

    Package V50 carries waves twenty-four and twenty-five: the two
    registrations, the three tools and their three suites (212 files).
    Nothing frozen changed (06ce854a…). Battery: 916/916 + 46/46
    (`tests_mles_v12.py` needs the Mono compiler, `mcs`).

55. **Three changes to A, and A and B on a prop account
    (2026-11-26).** The operator asked whether A and B can be improved.
    `MROF_YT_WAVE26_IMPROVE_REGISTRATION.md` fixes the only changes
    that will be tried, before ES, RTY or NQ's later months are read,
    so that those data judge them too: A1 trades only on busy opens, A2
    puts the stop at a tenth of the normal day's range, A3 closes A when
    B's own rule turns against it. Each must pass wave twenty-four's bar
    on NQ, ES and RTY and beat unchanged A on ES and RTY; none goes on
    unless A itself passes wave twenty-five. It also fixes how A and B
    would be sized and stopped in micros on a $150,000 prop account, and
    what follows from the ten years of NQ (halved budgets after more
    than one failure; a daily stop kept only if it helps and costs little).

    `mrofyt_improve26.py` applies it with wave twenty-four's functions
    and wave twenty-five's costs and reader; `tests_mrofyt_improve26.py`
    (10). The expectations were written into the registration before
    anything was computed. The files are not in V50. Nothing frozen
    changed (06ce854a…). Battery: 926/926 + 46/46.

56. **Every key level, every way of trading it, counted (2026-11-26).**
    The operator asked for the widest search: every idea that research,
    books, forums and well-known futures traders offer for NQ, ES, QQQ
    and SPY, key levels and swing highs and lows in particular, with
    trades of about 15 minutes to 3 hours. The ideas collected reduce to
    a level being reached and then broken or rejected, so
    `MROF_YT_WAVE27_LEVELS_REGISTRATION.md` runs all the combinations
    instead of a chosen few: 877 strategies, counted as 181 hypotheses.

    Testing many and keeping the best breeds lucky winners, so the file
    fixes first how luck is kept out. Half of the ISO weeks are locked
    away by a hash of their label. Stage 1 selects on the other half,
    after regressing out what A and B already earn, so that a copy of
    them cannot pass as something new. Stage 2 reads the lockbox once
    and confirms by Benjamini-Hochberg at 10 %. The rules already judged
    on these bars (wave twenty-four's ten failures, part 16A, waves
    twenty-two and twenty-three) are listed and left out.

    `mrofyt_levels27.py` applies it; `tests_mrofyt_levels27.py` (14)
    checks every level and event on hand-built bars, that no signal
    changes when later bars do, and the two stages on an export with a
    planted effect. The expectations were written into the registration
    before anything was computed. The files are not in V50. Nothing
    frozen changed (06ce854a…). Battery: 940/940 + 46/46.

57. **Wave twenty-seven, stage 1: nothing went forward (2026-11-26).**
    Stage 1 was run once on NQ's discovery weeks through this session,
    on the exports of 2026-11-22. Of the 181 hypotheses none met the
    rule for going forward; one reached t of 2.5, about what luck alone
    gives among 181, and its strategies averaged fewer than 150 trades.
    The report is with the operator and not in this repository.

    **The lockbox weeks were not read**: with nothing forwarded there is
    nothing to confirm, and stage 2 was not run. They stay locked for a
    later wave. By the registration, the hypotheses of this wave are
    dropped and no variant of them is tried on these bars.

58. **The export script, and the check of an export (2026-11-26).** The
    operator exported NQ's 43 contracts one by one in the Historical
    Data window; ES and RTY need 82 more files, and any other market as
    many again. `src/MrofBarExport.cs` is a NinjaTrader indicator that
    does a whole market in one go: it takes the contract months from
    NinjaTrader's own table, asks for each contract's one-minute bars
    on its own (not merged with the others), and writes one file a
    contract in the Historical Data window's format, so the minute
    reader reads them as it reads the manual exports and the front
    contract is still chosen by the previous session's volume. It
    places no order and names no account API.

    **It has not been compiled against NinjaTrader.** The F5 compile
    and the first real run are the operator's. The types whose
    namespace differs between builds are never named (they are read
    and set by name at run time), every other type is written out in
    full, and the script says in its summary what it could not do.
    `nt8_stubs_export.cs` and `mrof_export_harness.cs` are a stand-in
    written from the public help pages; `tests_mrof_barexport.py` (12)
    runs the script on it with mono and proves the script's own logic
    and nothing about the real API.

    The real test is `mrofyt_exportcheck.py` (8 tests): NQ written by
    the script against the NQ files exported by hand, bar for bar before
    the reader's gate. The same tool checks any export before a rule is
    run on it: the contracts, the trading days and their holes, and
    what the script said of each contract. It prints no price and
    compares nothing from the gate on. Run on the 43 manual NQ files it
    found the one known hole (NQ 09-26 was never exported).

59. **Wave twenty-eight: A and B on markets that are not stock indices
    (2026-11-26).** The operator lifted every limit on what may be
    studied and asked for the plan a quantitative firm would follow.
    Wave twenty-seven found nothing more in NQ's bars, so the plan is
    breadth: the two day-trading rules that passed NQ's screen,
    unchanged, on markets that do not move with NQ and whose bars have
    never been read here. `MROF_YT_WAVE28_MARKETS_REGISTRATION.md` was
    frozen before any such bar was read: crude oil, natural gas, gold,
    silver, copper, the euro, the yen and bitcoin, each on its own day
    session with its own costs.

    Fixed beforehand: four data gates applied before any result (the
    time stamps, holes, 1,500 eligible sessions, and a round trip of at
    most 2 % of a normal day's move, which is why Treasuries, grains and
    the other currencies are not in the wave); one number per session
    in units of its own risk; a pooled test per rule (weekly t of 2.5 or
    more, above zero in each half); class tests under Benjamini and
    Hochberg at 10 %; what goes on to the shadow step in each case; one
    read a market and one decision, both on the ledger. Sessions from
    2026-07-01 stay unread on every market.

    `mrofyt_markets28.py` runs wave twenty-four's own functions with
    the market's session and costs set around them; `tests_mrofyt_
    markets28.py` (17) checks it on hand-built days, fabricated series
    and synthetic exports. On NQ's own exports the set-up path gave the
    same sessions, chain and trades as wave twenty-four's untouched
    functions (an equality check on bars already read). No bar of any
    of the eight markets has been read. The expectations are in the
    registration: most likely neither rule holds outside stock indices.

    Package V51 carries waves twenty-six to twenty-eight, the export
    script and the export check (227 files). Nothing frozen changed
    (06ce854a…). Battery: 977/977 + 46/46 (`tests_mles_v12.py` and
    `tests_mrof_barexport.py` need the Mono compiler, `mcs`).

60. **Wave twenty-nine: the fastest trade a retail account can win
    (2026-11-26).** The operator asked for the closest thing to
    high-frequency trading that a retail account can compete in, and
    left the rules to the registration. `MROF_YT_WAVE29_SPEED_
    REGISTRATION.md` was frozen before its tool was written. It sets
    out why a retail account cannot win below about a second (it sees
    the market late, it is at the back of every queue, and it pays to
    trade), and turns what is left into one question: does anything on
    the recorded tape forecast NQ well enough, between ten seconds and
    ten minutes, to pay for a retail account's costs and delay?

    Fixed beforehand: the 55 exposed sessions only, as one row every 5
    seconds from NQ's and MNQ's quotes and trades (the depth files are
    not opened); a linear forecast from 48 inputs, walked forward by
    session; three ways to trade it (take, join the best price, rest
    deep), each with commission, spread, a delay of 0.5 s and of 1.0 s
    as the stress, and passive fills that are harder than in a real
    book; the bar (60 seconds or more, 200 trades, a session t of 3.0,
    both halves, the stress); the best way of each kind frozen and
    confirmed once on sessions from 2026-11-16, which nothing has
    read. A pass on the exposed sessions is not evidence by itself.

    `mrofyt_speed29.py` reads the tape once into a panel that is saved
    before anything is computed; the study is made from that file, so
    it can be made again without the drives. `tests_mrofyt_speed29.py`
    (29) works a row, the passive orders, the 48 inputs and every kind
    of trade out by hand, sets the panel's rows and the inputs against
    a slow second implementation on random tapes and sessions, and
    runs the whole study and the command on simulated panels and
    recorder-format runs. The implementation
    record names one difference from the text, in the map that is never
    judged: a correlation taken session by session showed a figure
    below zero for inputs that follow the price on a simulated tape
    with nothing in it, so the map pools the sessions instead (on
    sixty simulated panels with nothing in them its t is spread as a t
    should be), and it says what the best of 48 inputs reaches by
    chance. No recording has been read by this wave; nothing in it is
    a result.

    Package V52 adds the registration, the tool and the suite (230
    files). Nothing frozen changed (06ce854a…). Battery: 1006/1006 +
    46/46 (`tests_mles_v12.py` and `tests_mrof_barexport.py` need the
    Mono compiler, `mcs`).

61. **Wave thirty: B several times a day (2026-11-27).** The operator
    asked for a strategy that trades several times a day, as fast as a
    retail account can go. Three things decide where to look: a trade's
    cost is fixed while the move grows with the root of the time held;
    prices tend to give back below about half an hour and to go on from
    a few hours (Safari and Schmidhuber); and a fast signal that cannot
    pay its own costs can still time the fills of a slow rule (Zarattini
    and Pagani, 2026, on B's kind of rule). So no new fast rule is
    looked for. `MROF_YT_WAVE30_CLOCKS_REGISTRATION.md` takes the one
    rule that already decides several times a day and fixes three
    changes to it, before ES and RTY are read by anything.

    BS runs B on two other clocks, ten and twenty minutes later: a
    check that B's pass does not hang on the minute it looks at. BF
    runs B's rule every ten minutes. BT keeps B's decisions and moves a
    fill five minutes when the last three five-minute changes ran in
    the order's direction. BF and BT are judged against B itself,
    session by session, on ES and RTY, with a weekly t of 2.5, and must
    pass the screen's bar on all three markets. What the next five
    minutes give back after such a run is measured and never judged.

    `mrofyt_clocks30.py` is wave twenty-four's B step for step on B's
    own minutes; `tests_mrofyt_clocks30.py` (12) works a day out by
    hand on every clock and sets every rule against a second
    implementation. The reads of ES and RTY can be made in the same
    sitting as waves twenty-five and twenty-six. No bar has been read
    by this wave; nothing in it is a result. The expectations are in
    the registration: most likely B does not hang on its clock and
    neither change is worth making.

    Package V53 adds the registration, the tool and the suite (233
    files). Nothing frozen changed (06ce854a…). Battery: 1018/1018 +
    46/46 (`tests_mles_v12.py` and `tests_mrof_barexport.py` need the
    Mono compiler, `mcs`).

62. **Wave thirty-one: how far, used for size (2026-11-27).** The
    operator asked whether a forecast of how far the market will move
    can make A and B steadier, after the account plan on NQ's ten years
    blew six accounts. `MROF_YT_WAVE31_SIZING_REGISTRATION.md` was
    frozen before its tool was written. Two measures of how wild the
    market is at a decision: RVMR, the range regime frozen in August
    and certified for use as a registered context variable, and a plain
    20-minute ATR against its usual level at that minute. Under each, a
    position of A or B decided in a HIGH state is taken at half size;
    nothing else changes.

    A measure goes on for a rule when, on both ES and RTY, its Sharpe
    is at least 5 % higher than the unchanged rule's and its largest
    fall, counted in average sessions, is smaller; RVMR only when it is
    also at least as good as the plain ATR. NQ's ten years are reported,
    never judged. The expectation written down: most likely neither
    goes on, because A already risks a fixed share on each trade, B is
    already sized by its own volatility, and the account's drops came
    from runs of ordinary losses.

    `mrofyt_sizing31.py` imports the frozen RVMR file and stops if it
    has changed; `tests_mrofyt_sizing31.py` (10) works the states out by
    hand and checks the unchanged rules against wave twenty-four's own
    functions on every session. No bar has been read by this wave.

    Package V54 adds the registration, the tool and the suite (236
    files). Nothing frozen changed (06ce854a…, and RVMR's e348f035…).
    Battery: 1028/1028 + 46/46 (`tests_mles_v12.py` and
    `tests_mrof_barexport.py` need the Mono compiler, `mcs`).

63. **Wave thirty-two: when in the day B earns, and for how long
    (2026-11-27).** The operator asked for a search of what is known
    about forecasting which way the market goes and for how long. What
    was found, in search summaries only: the one direction forecast
    with a reason behind it is a flow. Option market makers who are
    short gamma, and leveraged funds, have to trade in the direction
    the day has gone, near the close; B's own authors tie their rule to
    those flows; independent re-runs of B's source find it weaker since
    its publication, and one finds it on NQ futures and not on ES.

    If those flows are what B earns from, B's result should sit late in
    the day. `MROF_YT_WAVE32_LATEDAY_REGISTRATION.md` was frozen before
    its tool was written and before any ES or RTY bar was read. It
    reports B's twelve half-hour legs by time of day and by the age of
    the position; writes down beforehand that the four legs from 14:00
    earn more than half of B's result, and more on NQ than on ES and
    RTY; and judges BL, B's rule from 14:00 only, against B: the bar of
    wave twenty-four on NQ, ES and RTY, and on both ES and RTY a Sharpe
    at least 5 % higher with a lower fall ratio. The expectation written
    down: B earns through the day, a little more late, and is better
    left whole.

    `mrofyt_lateday32.py` builds the legs so that they add up to wave
    twenty-four's `day_b`, which `tests_mrofyt_lateday32.py` (10) checks
    on every session, with BL against B's late legs. No bar has been
    read by this wave.

    Package V55 adds the registration, the tool and the suite (239
    files). Nothing frozen changed (06ce854a…, and RVMR's e348f035…).
    Battery: 1038/1038 + 46/46 (`tests_mles_v12.py` and
    `tests_mrof_barexport.py` need the Mono compiler, `mcs`).

64. **Wave thirty-three: when B works, the dealers' side read from
    price (2026-11-28).** The research, read in full where it could
    be, agrees on one switch: when option dealers are short gamma they
    have to trade with the move and trends run; when they are long,
    they trade against it and prices snap back. B's own authors found
    their rule earned more after a five-day fall and read it that way.
    The dealers' positions are not on hand; they are sold, and even
    then estimated. `MROF_YT_WAVE33_DEALER_REGISTRATION.md` was frozen
    before its tool was written and before any ES or RTY bar was read.

    Two readings from price alone. FALL, known before the open: the
    five trading days before the session fell. MODE, known at 12:00:
    TREND when the morning's five-minute changes continue (their
    autocorrelation is above 0), FIGHT otherwise. Two changes to B are
    judged against B by wave thirty-two's bar: BFALL, B on FALL
    sessions only, and BMODE, B flat from 12:00 after a FIGHT morning.
    Three statements are written down beforehand and reported as held
    or not: B earns more after a fall; B's afternoon earns more after a
    TREND morning; the afternoon continues as the morning did. The
    expectation written down: the readings describe something, and B
    is better left whole.

    `mrofyt_dealer33.py`; `tests_mrofyt_dealer33.py` (10) checks BMODE
    against wave twenty-four's `day_b` and against B's legs before
    12:00 on every session. No bar has been read by this wave.

65. **Wave thirty-four: how far, from the options market
    (2026-11-28).** How far the market will move is the part of a
    forecast the research finds most predictable, and the options
    market's own forecast is free: FRED carries the daily closes of VXN
    (Nasdaq-100), VIX (S&P 500) and RVX (Russell 2000).
    `MROF_YT_WAVE34_RANGE_REGISTRATION.md` was frozen before its tool
    was written and before any ES or RTY bar was read.

    The log of the cash session's range is forecast before the open by
    four linear models, each calendar year fitted on the sessions
    before it: a 14-session average range, HAR (the last session, the
    last 5 and the last 22), the index's last close, and HAR with the
    index. IMPLIED ADDS when HAR with the index has the smaller squared
    error on ES and on RTY and, over both together, with a weekly t of
    2.5 or more; then the describing tool's expected range starts from
    the options market's forecast, otherwise from HAR. NQ is reported,
    never judged. Reported beside: downside volatility, RVMR at 09:35,
    option-expiry days, month and quarter ends, and, from a file of
    official dates, Fed, CPI and employment-report days. Nothing about
    trading changes by this wave.

    `mrofyt_range34.py` stops when the index file is not the market's
    and uses no value from the session's own day;
    `tests_mrofyt_range34.py` (10) checks the walk forward against a
    rule that changes in the forecast year. The index files are the
    operator's copies and are not in the repository or the package. No
    bar has been read by this wave.

66. **Wave thirty-five: the account plan in another order, and the
    research reference (2026-11-28).** A prop account is lost by its
    worst stretch, and ten years are one order of their days.
    `MROF_YT_WAVE35_STRESS_REGISTRATION.md`, frozen before its tool,
    resamples wave twenty-six's account plan on NQ: years of 252
    sessions from blocks of 20 consecutive sessions, 5,000 of them from
    a fixed seed, at the plan's budgets, a half and a quarter, without
    and with the day stop. It reports the share of years that lose the
    account, the year's result and its largest fall. It judges nothing
    and is not a forecast: planning numbers for the size of the
    positions. `mrofyt_stress35.py`; `tests_mrofyt_stress35.py` (8)
    sets the plan and the account, in the history's own order, against
    wave twenty-six's.

    `docs/MROF_RESEARCH_REFERENCE_AND_ROADMAP.md` collects the outside
    research behind waves thirty-one to thirty-five (which way, when,
    for how long, how far, what a trade costs, what option data exists
    and its listed prices) and the roadmap of the describing and
    forecasting tools. It holds no result of this project.

    Package V56 adds the three registrations, the three tools, their
    suites and the reference (249 files). Nothing frozen changed
    (06ce854a…, and RVMR's e348f035…). Battery: 1066/1066 + 46/46
    (`tests_mles_v12.py` and `tests_mrof_barexport.py` need the Mono
    compiler, `mcs`).

67. **The stamp check on the real ES export (2026-11-29).** The
    operator's NQ and ES exports from the export script arrived before
    any rule had read them. Checked here with `mrofyt_exportcheck.py`:
    both complete, 45 contracts each. Every read of the minute bars
    begins with the stamp check, which finds the minute where volume
    jumps most and refuses the file unless it is 09:30 ET. On ES it
    named 15:59: the closing minute carries several times the open's
    average volume, with a sharper jump over the minute before, so 09:30
    fell below half the day's peak and was not even ranked. The stamps are right: the same file gives 09:30 once
    the close is left out, and read deliberately as Eastern or as bar
    starts it is still refused. NQ named 09:30 before and after.

    `mrofyt_context.py` now leaves the minutes of the cash close, 15:50
    to 16:14 ET, out of the peak and of the ranking, as Amendment 27
    left out thin minutes. Its version string is unchanged, because the
    ledgers record reads by it; the check decides only whether a file
    is read, never what a read computes, so no earlier result changes.
    `tests_mrofyt_context.py` gains X6e on ES's shape. No rule,
    threshold, window or registration changed, and no bar was read by
    any rule.

    Two findings of the same check, which the operator is told and
    nothing here changes: the ES export starts on ES 03-16, so the
    autumn of 2015, before it became the front contract, holds one
    hole the reads' own rule sees (2015-10-09 to 2015-10-19), more than
    two months before the first session any rule uses; the ES reads
    are to be run with `--gaps-ok`. And against the 43 NQ files
    exported by hand, the export is identical bar for bar on every
    contract to 2024 and differs on a small share of the bars of each
    contract from 06-25 on, mostly in volume: the export asks the data
    feed, the window exported what this computer had stored.

    The research reference adds the two working papers on Nasdaq-100
    dealer gamma read in full (Khan, a model with no estimates; Cha, a
    QQQ rule whose option filter does not beat a rule without it).

    Package V57: the same 249 files with these three changed. Nothing
    frozen changed (06ce854a…, and RVMR's e348f035…). Battery:
    1067/1067 + 46/46 (`tests_mles_v12.py` and `tests_mrof_barexport.py`
    need the Mono compiler, `mcs`).

68. **Wave thirty-six: how far, second version (2026-11-30).** Four
    studies of the range forecast were read in full after wave
    thirty-four was frozen: implied volatility, the gap from
    yesterday's close to the open and yesterday's move on ten stock
    indices (Kambouroudis, McMillan and Tsakou); a smoother model than
    HAR and one set of coefficients for 58 markets (Bollerslev, Hood,
    Huss and Pedersen); the day's forecast times the time of day times
    how today is running (Engle, Sokalska and Chanda); and the first 30
    minutes of NQ and ES against the rest of the session (Astreka).
    `MROF_YT_WAVE36_RANGE2_REGISTRATION.md` was frozen before its tool
    was written and before any report of wave thirty-four, or of any
    wave on ES or RTY, was seen.

    Eight statements, each a change judged by what it adds to the
    forecast before it: the index's week and month beside its last
    value; yesterday's move; Fed, CPI and jobs-report days; four
    weighted means of past ranges in place of HAR; the gap at the open;
    one set of slopes for NQ, ES and RTY; the first five minutes for
    the range after 09:35; the first thirty for the range after 10:00.
    A statement is HELD on wave thirty-four's bar: above 0 on ES and on
    RTY and, over both, a weekly t of 2.5 or more. NQ is reported,
    never judged. A ninth, ODDS HONEST, asks whether the base
    forecast's 50, 80 and 90 % calls came true that often, within 4
    points. Each change is judged alone; the combination of what is
    held is left to a later file on the sessions from 2026-07-01, which
    this wave never reads. Nothing about trading changes by this wave.

    `mrofyt_range36.py` reads each market once; the pooled fit and the
    verdicts are worked out from the three reports, with no bar read
    again. `tests_mrofyt_range36.py` (12) sets every forecast against a
    least squares worked out apart and the pooled fit against one with
    a column a market. The index files and the events file are the
    operator's copies and are not in the repository or the package. No
    bar has been read by this wave.

    The research reference adds the four studies as read in full.

    Package V58 adds the registration, the tool and its suite (252
    files). Nothing frozen changed (06ce854a…, and RVMR's e348f035…).
    Battery: 1079/1079 + 46/46 (`tests_mles_v12.py` and
    `tests_mrof_barexport.py` need the Mono compiler, `mcs`).

69. **Wave thirty-seven: A and B with the forecast (2026-11-30).** The
    forecasts of waves thirty-four and thirty-six exist to grade A and
    B: take the signal or not, and at what size. Once a forecast or a
    result on ES or RTY has been seen, the ten years can no longer
    test that use cleanly, so `MROF_YT_WAVE37_USE_REGISTRATION.md` was
    frozen on the same day as wave thirty-six, before its tool was
    written and before any forecast was computed on any bar.

    At 09:35, where A enters, the session is BIG5 when wave
    thirty-six's forecast of the rest of the day is above the mean of
    the 14 sessions before; at 10:00, B's first decision, BIG30 the
    same way. Three changes: A on BIG5 sessions only; B on BIG30
    sessions only; B on every session with its volatility multiplied
    by the 10:00 forecast over the usual. Each is judged against its
    own rule by wave thirty-three's bar: it passes wave twenty-four's
    bar on NQ, ES and RTY, and on ES and on RTY the rule's Sharpe is
    above 0, the change's is at least 1.05 times it and its fall ratio
    is lower. A better change goes on only if its rule passes wave
    twenty-five, and only after a later file has confirmed the
    forecast and its use together on the sessions from 2026-07-01,
    which this wave never reads.

    `mrofyt_use37.py` takes the forecasts from wave thirty-six's own
    table and walk; `tests_mrofyt_use37.py` (8) sets A and B over the
    sessions that have a forecast against wave twenty-four's own
    trades. No bar has been read by this wave.

    Package V59 adds the registration, the tool and its suite (255
    files); V58 (0cf468ae…, 252 files, waves to thirty-six) was built
    and tested and is superseded by it. Nothing frozen changed
    (06ce854a…, and RVMR's e348f035…). Battery: 1087/1087 + 46/46
    (`tests_mles_v12.py` and `tests_mrof_barexport.py` need the Mono
    compiler, `mcs`).

70. **Holes in the other markets' exports, said before any read
    (2026-12-01).** The operator's exports of RTY, CL, NG, GC, SI, HG,
    6E, 6J and BTC, made with the export script, were checked with
    `mrofyt_exportcheck.py` before any rule read them. No price, range
    or result was looked at; the check reports contracts, dates and
    holes only.

    RTY starts with CME's contract in July 2017. It has one hole the
    reads' rule sees: no trading day between 2023-04-05 and
    2023-04-17. The contract that spans it, RTY 06-23 (from 2022-12-13
    to 2023-06-16), came back from the feed with those days missing,
    so the feed has no bars for them and a new export would give the
    same. The same days are missing from NG, GC, SI, 6E, 6J and BTC;
    NQ, ES and CL have them. CL, NG and 6E also have holes in 2015,
    and BTC in its first years (2017 to 2020).

    As wave twenty-five's reads and wave twenty-eight's gate 2 allow
    where the feed has no bars for the missing days, every read of
    RTY, CL, NG, GC, SI, 6E, 6J and BTC is made with `--gaps-ok`; this
    is said here before any result on them exists. HG's check wrote no
    report; HG is not read until it has one.

    Added the same day, before HG was read: HG was exported again and
    checked. It has holes in October 2015 and the same April 2023 days
    the feed lacks; it is read with `--gaps-ok` as the others are.

71. **Wave twenty-nine was read: nothing qualifies (2026-12-01).** The
    operator ran the speed study once on the recordings on 2026-12-01.
    The read is in the operator's `MROF_W29_SPEED_READS.json`; the
    report and the saved panel are with the operator and not in this
    repository. Run again here from the saved panel, the tool gave the
    same report, number for number.

    **The verdict, by §6:** no way to trade the tape qualifies at 60
    seconds or more: not taking, not joining, not the deep orders.
    Nothing was frozen. By the registration there is then nothing to
    confirm: §8 is not run, the sessions from 2026-11-16 stay unread
    for a later wave, and no variant of this wave is tried on the
    sessions it read.

    Two facts about the recordings, for whoever reads the report: not
    every session the exposure ledger names was in the folders, and the
    micro contract's recordings end before the last weeks, so its
    inputs were missing on part of the sessions the forecast was judged
    on. The verdict stands as read.

    The tape's spread, measured over whole sessions for the first time,
    is in the report. It bears on what an A or B trade costs, which
    wave twenty-five's 2c measures and which has not been run yet.

72. **RTY and seven other markets were read; every read of NQ and of
    ES stopped before a bar was read (2026-12-02).** The operator ran
    the lines of waves twenty-five, twenty-six, twenty-eight and thirty
    to thirty-seven. The reports are with the operator and not in this
    repository; what follows is verdicts only.

    **What was read.** RTY, once by each of waves twenty-five (2a),
    twenty-six, thirty, thirty-one, thirty-two, thirty-three,
    thirty-four, thirty-six and thirty-seven. CL, NG, GC, SI, HG, 6E
    and 6J, once each by wave twenty-eight. Each read is in the
    operator's `MROF_MINUTE_HISTORY_EXPOSURE.json`.

    **What stopped, with nothing computed and nothing recorded.** Every
    read of ES (nine), of NQ's ten years (seven) and of NQ's later
    months (five), and wave thirty-five's account stress. The two
    export folders held a zipped copy of a contract file beside the
    file itself (two contracts in ES's folder, one in NQ's), and the
    minute reader refuses two files of one contract. The eight
    `--decide` lines stopped for want of those reports. The copies are
    moved out of the folders and the same lines are run again; no tool
    and no rule changes. BTC stopped at wave twenty-eight's gate 3: its
    export holds every monthly contract, and too few of its sessions
    are eligible (a complete day session needs a bar in nearly every
    minute). By the registration a market that never passes gates 1
    to 3 is never read.

    **What RTY alone settles, under the rules as frozen.**

    - *Wave twenty-five.* On RTY, A fails the bar, B fails the bar and
      E passes it. By §3 a rule goes on only when it passes on ES and
      on RTY: **A and B do not go on to the third step, whatever ES
      shows**, and no variant of them is tried on this wave's data. E
      waits for ES and for the later months.
    - *Wave twenty-six.* A1 and A3 fail the bar on RTY and are
      dropped. A2 passes it there; a change goes on only if A passes
      wave twenty-five, so none goes on.
    - *Wave thirty.* BF and BT fail the bar on RTY: NOT BETTER. The
      verdict on the clocks (BS) waits for NQ and ES.
    - *Wave thirty-one.* On RTY neither measure is better for B, and
      RVMR is not better for A. Nothing can go on for a rule that did
      not pass wave twenty-five.
    - *Wave thirty-two.* BL is NOT BETTER: it fails the bar on RTY,
      where B's Sharpe is not above 0. LATE-HEAVY is NOT HELD on RTY.
    - *Wave thirty-three.* BFALL and BMODE are NOT BETTER. FALL HELPS
      and MODE HELPS are NOT HELD on RTY, so neither holds on both.
      MODE PERSISTS is HELD on RTY and waits for ES.
    - *Wave thirty-four.* The mean of d is not above 0 on RTY: the
      options market's forecast DOES NOT ADD, and by the registration
      the describing tool's expected range starts from HAR.
    - *Wave thirty-six.* GAP ADDS is NOT HELD: its d is not above 0 on
      RTY. On RTY the six other statements read there have d above 0
      and BASE's odds are within the 4 points; all wait for ES, and
      POOLING HELPS for the three reports. Its statements are judged
      against BASE as registered; the later file that confirms the
      next forecast sets it against HAR as well.
    - *Wave thirty-seven.* ABIG, BBIG and BSIZE each fail the bar on
      RTY: NOT BETTER, all three.

    **Wave twenty-eight.** Six markets were judged (CL, NG, GC, SI, HG,
    6E); 6J was left out by the cost gate, as expected beforehand; BTC
    is never read. The decision line (`--decide --final`) is the
    operator's to run and record. Worked out here from the seven
    reports, without a ledger, it reads: **neither A nor B holds
    outside stock indices, no class passes, and nothing goes on to the
    shadow step.** The registration called that the most likely
    outcome.

    **Against what was expected beforehand.** As expected: wave
    twenty-eight's decision; none of wave thirty-seven's three changes
    better; none of the changes to B better. Not as expected: the
    options index (wave thirty-four, given two chances in three) and
    the gap (wave thirty-six, two in three) add nothing on RTY, and B
    did not earn more on the days the forecast called big (two in
    three).

    **Expected of the reads still to be made (written 2026-12-02, with
    RTY's reports seen and before any read of ES or NQ).** On ES, by
    wave twenty-five's bar: A about one chance in four, B about two in
    five, E about two in three. Wave thirty-six, held on ES and RTY
    together: THREE ADDS, YESTERDAY ADDS, EVENTS ADD and THIRTY ADDS
    each about four chances in five; FIVE ADDS about one in two;
    POOLING HELPS about one in three; SMOOTH BEATS HAR about one in
    ten; ODDS HONEST a little under one in two. MODE PERSISTS on both:
    about one in two. NQ's later months: A and B IN LINE or WEAK, E TOO
    FEW.

73. **Wave twenty-eight's decision was made and recorded
    (2026-12-02).** The operator ran `--decide --final` once on the
    seven market reports; it is the 23rd entry of the operator's
    ledger. It reads as Amendment 72 worked out: neither A nor B holds
    outside stock indices, no class passes, nothing goes on to the
    shadow step. No market of the wave is read again. In the same
    sitting every read of NQ and ES stopped again, as in Amendment 72:
    the zipped copies were still in the export folders. Nothing was
    computed or recorded for them.

74. **ES and NQ were read: the verdicts of waves twenty-five,
    twenty-six and thirty to thirty-seven (2026-12-02).** Verdicts
    only; the reports are with the operator.

    **How the reads were made.** NQ's reads (its ten years and its
    later months) ran first, from the export folder once NQ's zipped
    copy was out of it. ES's folder still held its copies, so ES's
    reads stopped again with nothing computed. The operator then copied
    the minute files alone (no other file) into a folder of their own,
    and ES was read from it. The lines were pasted twice: the second
    pass was refused read by read, as the tools are built to do, and
    the reports written by the first pass were kept. One output of the
    second pass came out empty (a line the window garbled); wave
    twenty-five's 2a read of ES, which its record allows to repeat, was
    then made again by hand and gave the same report. The texts were
    rebuilt here from the saved reports with each tool's own text, no
    tool changed.

    **Wave twenty-five.** On ES, A fails the bar, B passes it and E
    passes it. In NQ's later months A and B are IN LINE and E is TOO
    FEW; none is COLLAPSED. By §3: **A is dropped** (it fails on ES and
    on RTY) and **B is dropped** (it fails on RTY). **E goes on to the
    third step**: it passes on ES and on RTY and is not COLLAPSED, and
    the cost bar of §2c applies to A and B only. E's third step tracks
    it on sessions from 2026-11-16 with no orders, read once at a date
    fixed beforehand, in a file frozen before any of those sessions is
    read. Nothing trades.

    **Wave twenty-six.** No change goes on. A2 passes on NQ and RTY and
    is better than A on ES and RTY, but A did not pass wave twenty-five.

    **Wave thirty.** The clock: MIXED. BF and BT: NOT BETTER.

    **Wave thirty-one.** Neither measure goes on, for A or for B.

    **Wave thirty-two.** LATE-HEAVY: NOT HELD on any market. NQ-MORE:
    HELD. BL: NOT BETTER.

    **Wave thirty-three.** FALL HELPS is held on NQ and ES, not on RTY;
    MODE HELPS on none of the three (it is held in NQ's later months);
    MODE PERSISTS on NQ and RTY, not on ES. None is held on both ES and
    RTY. BFALL and BMODE: NOT BETTER.

    **Wave thirty-four.** IMPLIED ADDS: DOES NOT ADD. The describing
    tool's expected range starts from HAR.

    **Wave thirty-five** (planning, nothing judged). The account is
    lost often at wave twenty-six's sizes and rarely at a quarter of
    them. Neither A nor B passed wave twenty-five, so the plan has no
    rule to carry.

    **Wave thirty-six.** HELD: THREE ADDS, YESTERDAY ADDS, EVENTS ADD,
    FIVE ADDS, THIRTY ADDS and ODDS HONEST. NOT HELD: SMOOTH BEATS
    HAR, GAP ADDS and POOLING HELPS. The next forecast is BASE with
    the index's week and month, yesterday's move and the three event
    kinds, updated at 09:35 and at 10:00. Its combination is confirmed
    by a later file, frozen first, on sessions from 2026-07-01 before
    the describing tool uses it.

    **Wave thirty-seven.** ABIG, BBIG and BSIZE: NOT BETTER, each
    failing the bar on RTY. BSIZE gained on NQ and on ES by Sharpe and
    fall ratio; the verdict stands as registered.

    **Against what was expected beforehand.** As expected: A failing
    on ES; E passing on ES; the four inputs given four chances in five
    each held; POOLING and SMOOTH not held; NQ's later months IN LINE
    for A and B and TOO FEW for E. Less likely beforehand and held: B
    passing on ES (two in five), FIVE ADDS (one in two), ODDS HONEST
    (a little under one in two). MODE PERSISTS, given one in two on
    both, is not held on ES.

    **Not changed.** No rule, threshold, window or cost. That B passes
    on NQ and ES and fails on RTY is a fact of these reads; a claim
    that B works on the large-company indices is new, and is tested
    only by a file frozen before the sessions it reads.

75. **Wave thirty-eight: the next forecast on sessions it has not seen
    (2026-12-02).** Wave thirty-six left the combination of what it
    held to a later file on the sessions from 2026-07-01. This is that
    file, frozen (commit 1520b99) before its tool was written and
    before any session from 2026-07-01 was read by anything that
    computes a range.

    The next forecast (HAR, the index with its week and month,
    yesterday's move and the event days) and its updates at 09:35 and
    at 10:00 are each fitted once on every compared session before
    2026-07-01 and set to the sessions of 2026-07-01 to 2026-11-13 on
    NQ, ES and RTY. Four statements, each a d: the next forecast
    against HAR, against wave thirty-four's HAR+IMPLIED, and each
    update against the next forecast's own inputs. A statement HOLDS UP
    when d is above 0 on ES and on RTY, is AGAINST when at or below 0
    on both, and MIXED otherwise. About 96 sessions cannot prove a
    forecast, so only AGAINST counts against one: the describing tool
    then starts from HAR, or leaves that update out. NQ is reported.
    The odds in the window are reported, not judged.

    `mrofyt_next38.py` runs wave thirty-six's own rows and least
    squares; the reader's refusal stands at 2026-11-14 for the read and
    is put back. `tests_mrofyt_next38.py` (10) sets every number of a
    market against least squares worked out apart and shows that no
    session of the window, and none after it, enters a fit. No bar has
    been read by this wave. Sessions from 2026-11-16 stay unread.

76. **Wave thirty-nine: the third step (2026-12-02).** Frozen (commit
    3e5bc73) before its tool was written, before any session from
    2026-11-16 was read by anything and before any ES session from
    2026-07-01 was read by a tool that runs a rule.

    **E** goes on as wave twenty-five's §3 decides: tracked on sessions
    from 2026-11-16, no orders. Four read dates are fixed (sessions to
    2027-02-12, 2027-05-14, 2027-08-13 and 2027-11-12), each read once,
    where wave twenty-five speaks of one date: E trades too rarely for
    one early date to say anything. E is judged on NQ, ES and RTY
    together, one number a week.

    **B** stays dropped by wave twenty-five. That B earns on NQ and ES
    and not elsewhere is a claim made after the reads. This file states
    it as a new and narrower claim and tests it only on sessions no
    tool running B has read: ES's from 2026-07-01 to 2026-11-13, read
    once now under wave twenty-five's own later-months verdict, and
    both markets' sessions from 2026-11-16 at the four dates. B is
    unchanged. A is reported beside on NQ and leads to nothing.

    The forward verdicts are wave twenty-five's with two and a half
    standard errors in place of two, because the file reads four times
    and judges three series. Only COLLAPSED drops a rule, and a dropped
    rule is tracked no further. The record can show a rule breaking; it
    cannot prove one, and no verdict of the file authorizes an order.

    `mrofyt_shadow39.py` runs wave twenty-four's rules under wave
    twenty-five's costs; `tests_mrofyt_shadow39.py` (9) gets wave
    twenty-five's own later-months numbers from the same path on
    synthetic NQ exports. No bar has been read by this wave.

    Package V60 adds the two registrations, the two tools and their
    suites (261 files). Nothing frozen changed (06ce854a…, and RVMR's
    e348f035…). Battery: 1106/1106 + 46/46 (`tests_mles_v12.py` and
    `tests_mrof_barexport.py` need the Mono compiler, `mcs`).

77. **A research reference for the other markets (2026-12-03).**
    `docs/MROF_OTHER_MARKETS_RESEARCH_AND_CANDIDATES.md` collects the
    outside research on crude oil, natural gas, gold, silver, copper,
    the euro, the yen and bitcoin, and sets down ten sketches for each
    market with the odds given them beforehand. It holds no result of
    this project: waves are named by their verdicts only.

    **Nothing is registered by it.** A sketch becomes a rule only in a
    registration committed before its data is read. No tool was
    written, no bar was read and no package was built; V60 stands.

    **How it was read.** Seven papers and two articles were read in
    their own text (the last half hour across sixty futures; two
    centuries of trend following; the currency fixes; currencies in
    their own working hours; the Tokyo fixing; the natural gas storage
    report; a decade of trend following in bitcoin; bitcoin by the
    hour). The rest was read in abstracts and summaries, and each is
    marked so. Reading in full changed the list: the natural gas
    storage-report rule is published as profitable after costs, and
    its own table by period shows nothing after 2011.

    **What it proposes, for later files:** one test of the clock on
    all eight markets, with the signs fixed by the papers; the
    scheduled reports; the range forecast on each market, used to
    choose the market and never the direction; E unchanged; trend
    logged forward with no orders. Sessions from 2026-07-01 of these
    markets stay unread.

    **Expected beforehand (written 2026-12-03, before anything is
    frozen or read):** of the 64 sketches that choose a direction and
    are not trend, about eight pass a first frozen test, and about
    half of those are real; the eight range forecasts are the
    likeliest to hold.

78. **The other-markets reference after five more papers were read in
    full (2026-12-03).** The operator asked whether the papers
    themselves had been read. Seven had, with two articles; the rest
    in summaries. Five more were then read in their own text: the gold
    study behind the first gold sketch, the month-end fix paper, the
    bitcoin trend paper, the paper on the returns of cryptocurrencies
    and the one on bitcoin's last half hour. Twelve papers and two
    articles are now read in full; the file marks every other source
    as a summary.

    **What changed in the file.** Gold's first sketch takes its hours
    from the study (long from 11:00 to 02:00 New York time, flat from
    02:00 to 11:00) in place of the day session's close and open,
    which came from a summary; the study chose those hours after
    seeing its sample and says so. The sketch at the London fixings is
    marked as found from 2007 to 2011 only. The month-end fix is
    smaller than its summary suggested and mostly reverses; its odds
    are lowered on the euro and on the yen. Bitcoin's trend sketch and
    its last-half-hour sketch are written as their papers define them.
    No odds were raised.

    **Not changed.** Nothing is registered, no tool was written, no
    bar was read. Two papers stay unread behind addresses this session
    could not open (the Fed-day paper on currencies and the crude oil
    report-day paper); their sketches stay marked as summaries.

79. **The Fed-day paper was read (2026-12-03).** Its address, and the
    one the crude oil report-day summary forwards to, were opened
    after Amendment 78. The Fed-day paper on currencies was read in
    full: the euro's sketch is written with the paper's day (16:00 to
    16:00 New York) and its odds are lowered, since eight days a year
    cannot show an effect of that size in ten years; the paper finds
    nothing for the yen, which is noted among the things set aside.
    The crude oil summary is no longer at its address and stays
    unread; that sketch stays marked as a summary. Thirteen papers and
    two articles are now read in full. Nothing is registered, no tool
    was written and no bar was read.

80. **Ninety sketches of this project's own (2026-12-03).** At the
    operator's request, `docs/MROF_OWN_SKETCHES_NINE_MARKETS.md` sets
    down ten sketches for NQ and ten for each of crude oil, natural
    gas, gold, silver, copper, the euro, the yen and bitcoin: five
    statistical and five free-form for each market. None comes from a
    paper and none has been tested; each is a guess reasoned from how
    its market is built, with the odds given it beforehand.

    **NQ.** The registrations of this repository were read first. NQ's
    own bars have been tested from many sides, so each of NQ's ten
    brings information from outside NQ's chart (other markets, the
    options index, other institutions' calendars), and none repeats a
    wave or a study here as far as their registrations show.

    **Nothing is registered by it.** No tool was written, no bar was
    read and no package was built. What the file says of how a market
    works (an auction's hour, a fixing window, a report's timetable) is
    from memory and is checked against the official source before any
    rule is frozen.

    **Expected beforehand (written 2026-12-03):** about ten of the
    ninety would pass a first frozen test; four or five more would
    pass by luck if all ninety were tried; fewer than half of the
    passes would be real. The file names the few it would test first.

81. **The architecture, as it is now and as it was (2026-12-03).** At
    the operator's request, the README's Architecture section is
    rewritten to the way the work has been done since 2026-11-24, and
    the earlier ways are shown with how each ended.
    `docs/MROF_ARCHITECTURE_HISTORY.md` is the full account.

    **Now.** Seven steps: ideas with a reason; a registration frozen
    first; the tool and its suite; the hash-pinned package; one read
    on the operator's PC; a verdict in words; the ladder (a screen on
    NQ's ten years, then the same rule, unchanged, on other markets
    and on later months, then the forward record with no orders). The
    file says when each part began: the funnel on 2026-11-24
    (Amendment 52), its second step the next day (Amendment 53),
    written expectations from wave twenty-six, the registration before
    the tool from wave twenty-nine.

    **Before.** Five architectures, each with what it was, how it
    ended, why as read now, and what was kept: the rule-built
    strategy; record in NinjaTrader and mine afterwards; the
    statistics laboratory; the Level II order-flow programme; chart
    levels on years of minute bars. Their outcomes are quoted from
    records already in this repository (the spent-hypothesis registry,
    the findings documents, Amendments 39 to 57 and 71). No number of
    a later report is given. The file states one limit plainly: the
    tool that measures what a trade costs on the recordings (wave
    twenty-five's 2c, Amendment 54) is built and has not been run.

    **The README.** Its general flow diagram is replaced by one
    diagram of the present way and one small diagram for each earlier
    architecture, ending where it ended. The Level II capture diagram
    stays, under a heading that says the search for rules there is
    over and the capture still runs. Lines that had fallen behind were
    brought up to date: the status sentence (the held-out read passed
    none of its 67 tests), the check count, wave twenty-nine's line
    (read once, nothing qualifies), the size table and the structure
    block. All seven diagrams were rendered once to check that they
    parse.

    Nothing is registered by this, no tool was written, no bar was
    read and no package was built. Nothing frozen changed (06ce854a…).
    No suite and no tool reads the README, this manifest or the new
    file, so the battery stands as at V60: 1106/1106 + 46/46.

82. **Wave forty: the clock (2026-12-03).** The operator asked for the
    new strategies to be tested. The research reference (§8) puts
    first the lines that need nothing beyond the minute exports: rules
    that say the same hours do the same thing every day. Frozen (commit
    fb68443) before its tool was written and before any return between
    two clock times was computed on any of its markets,
    `MROF_YT_WAVE40_CLOCK_REGISTRATION.md` fixes thirteen such lines on
    gold, silver, natural gas, the euro, the yen and bitcoin. Eleven
    take their hours and their side from published studies (gold
    through the Asian day, the last half hour, the three currency
    fixes, bitcoin's evening hours). Two are this project's own
    sketches, "after the settle" on silver and on natural gas.

    **How a line is judged.** One number a day: the return, less the
    cost, less holding that side anyway for the same hours, over the
    day's own s. A long line is not credited with a market that rose.
    The thirteen are judged together (Benjamini and Hochberg at 10 %
    over thirteen, a line left out or never read counted). A line
    passes when it is kept, above 0 in each half, and above 0 with
    every cost doubled. A pass leads to one second look on its
    market's sessions from 2026-07-01 to 2026-11-13 and then to a
    forward record with no orders. A line that does not pass is
    dropped, and no variant of it is tried on these bars.

    **Taken from the sources, not from memory.** The fixes are at
    their local times, as the study defines them, so they fall an hour
    later in New York in the weeks the clocks differ. The summer-time
    rule of Frankfurt and London was checked against the IANA
    database for 2010 to 2030 before the file was frozen. The yen's
    line that needs the forecast, the lines that need a calendar and
    bitcoin's fund fix are left for later files.

    `mrofyt_clock40.py` applies it. `tests_mrofyt_clock40.py` (21)
    works every line out apart on hand-built days and checks the price
    rule, the fixes, the gates, the reader's refusal, the three
    conditions of a pass and the once-only reads. The expectations
    were written into the registration before anything was computed:
    a little over one line of the thirteen is expected to pass, and
    none about one time in three. No bar of these markets has been
    read by the tool. The files are not in V60. Nothing frozen changed
    (06ce854a…).

83. **Wave forty-one: E, unchanged, on eight markets (2026-12-03).**
    E is the one rule of wave twenty-four's fifteen that passed on NQ,
    on ES and on RTY, three markets that move together. Wave
    twenty-eight left it out because it holds overnight. Frozen in the
    same commit (fb68443) before its tool was written,
    `MROF_YT_WAVE41_EELSEWHERE_REGISTRATION.md` takes E as wave
    twenty-four coded it to crude oil, natural gas, gold, silver,
    copper, the euro, the yen and bitcoin, each on its own day session
    under wave twenty-eight's costs.

    **The verdicts have wave twenty-eight's shape.** One number a
    trade, over being long anyway and over s. E holds outside stock
    indices when the pooled weekly t is 2.5 or more and each half is
    above 0. Four class tests under Benjamini and Hochberg at 10 %
    say what goes on when it does not. What goes on is tracked
    forward under a later file; sessions from 2026-07-01 of these
    markets stay unread. When nothing goes on, E stays a rule for the
    index futures and its forward record is untouched.

    `mrofyt_e41.py` runs wave twenty-four's own functions inside wave
    twenty-eight's set-up; `tests_mrofyt_e41.py` (12) checks them on a
    hand-built chain and on synthetic exports. Expected beforehand: E
    holds here about one time in six; most likely it does not, and no
    class passes. No bar has been read by this wave. The files are not
    in V60; the package that carries both waves is recorded when it is
    built. Nothing frozen changed (06ce854a…, and RVMR's e348f035…).

84. **The two suites against deliberate breaks, and package V61
    (2026-12-03).** Before anything was packaged, each new suite was
    run against deliberate breaks of its tool, one at a time, to see
    whether it notices: a wrong tolerance, a side or a leg reversed, a
    fix an hour off, a condition of a verdict removed, a second read
    allowed.

    - **Wave forty:** 26 breaks, each caught. Nothing changed.
    - **Wave forty-one:** 14 breaks, 12 caught. The two missed were the
      halves condition of the pooled test and the doubling of the costs
      beside. A thirteenth test covers the first. For the second the
      report gained one number beside (the mean over being long anyway
      with costs doubled), which the suite works out apart. Both
      breaks, and two more, are caught now. Nothing registered
      changed; both implementation records say what was done.

    Package V61 adds the two registrations with their implementation
    records, the two tools and their suites (267 files). The reads are
    made first; the decision of each wave is made in a second sitting,
    once it is seen that every market was read, so that a market that
    stopped for a small reason is not left out for good. No bar of
    these markets has been read by either tool. Nothing frozen changed
    (06ce854a…, and RVMR's e348f035…). Battery: 1140/1140 + 46/46
    (`tests_mles_v12.py` and `tests_mrof_barexport.py` need the Mono
    compiler, `mcs`).

85. **Fifty strategies of this project's own for NQ (2026-12-03).** At
    the operator's request, `docs/MROF_NQ_FIFTY_OWN_STRATEGIES.md` sets
    down fifty rules that trade NQ, written from this project's own
    reasoning with no source opened. Each has its rule in one line, the
    reason it might be true, what would kill it, a guess at how often
    it would trade and the odds given it beforehand.

    The spent-hypothesis registry, wave twenty-four's fifteen and
    waves two to forty-one were read first; none of the fifty repeats
    a tested idea, a line kin to a dead one says so, and nine ideas
    left out for being too near are listed with the reason. By kind of
    reason: ten from forced trading at known times, fourteen from
    other markets moving first, eleven from risk somebody is paid to
    hold, ten from news with a timetable, five from the clock and the
    chart. Batch one is the best 25 by the odds among the rules that
    need nothing new; batch two holds the rest, six of which need a
    small free file. Expected beforehand: about two of batch one and
    about one of batch two pass.

    Nothing is registered, no tool was written and no bar was read.
    The times and calendar facts written from memory are named in the
    file and are taken from their official sources before anything is
    frozen. Nothing frozen changed (06ce854a…, and RVMR's e348f035…).

86. **Package V61 was run: the verdicts of wave thirty-eight and of
    wave thirty-nine's part one; waves forty and forty-one read
    (2026-12-03).** Verdicts only; the reports are with the operator.

    **How the reads were made.** The operator ran V60's five lines and
    V61's fourteen. Each read was made once and none stopped: wave
    thirty-eight on NQ, ES and RTY; wave thirty-nine's part one on ES;
    wave forty-one on its eight markets; wave forty on its six. The
    ledger sent with the reports holds one entry for each.

    **Wave thirty-eight.** NEXT BEATS HAR: **AGAINST**. NEXT BEATS
    BASE: MIXED. THE 09:35 UPDATE: HOLDS UP. THE 10:00 UPDATE: HOLDS
    UP. By §4 the describing tool's expected range before the open is
    **HAR**, the three past ranges, and no update is shown. NEXT is
    not taken up again on these sessions and no variant of it is tried
    on them; it stays in the forward log of the describing tool, which
    a later file sets up on sessions from 2026-11-16. On NQ, which is
    reported and not judged, NEXT was not the better one either. The
    odds in the window are reported and not judged. Nothing about
    trading changes.

    **Wave thirty-nine, part one.** B on ES's sessions from 2026-07-01
    to 2026-11-13: **WEAK**. It is not COLLAPSED, so the claim (B on
    NQ and ES) stands for part two. Nothing is proved by it.

    **Against what was expected beforehand.** AGAINST was given about
    one chance in twenty for NEXT BEATS HAR and HOLDS UP three in
    four: the least likely outcome came. Wave thirty-six held each of
    NEXT's additions on ten years; their combination, fitted once, did
    not show itself on the new months of either judged market. The two
    updates held up, given three chances in five and one in two. B on
    ES was given three chances in four of IN LINE; WEAK came.

    **Waves forty and forty-one.** Every market of each was read once.
    The decision of a wave is made by its own command in a second
    sitting, once it is seen that no market stopped; it has not been
    made, and no verdict of either wave is recorded here. It follows
    from the reports with nothing left to choose. The two commands
    were rehearsed here on a copy of the operator's ledger, which
    changes nothing on the operator's PC.

    **For the fifty of Amendment 85.** Where a line of that file uses
    the forecast, the forecast meant is the one the describing tool
    starts from, which is HAR by this verdict. The registration of a
    batch fixes it; no line of the fifty has been tested.

    **Not changed.** No rule, threshold, window or cost. Nothing
    frozen changed (06ce854a…, and RVMR's e348f035…).

87. **Wave forty-two: the first twenty-five of the fifty, on NQ, ES and
    RTY (2026-12-03).** The operator asked for the fifty strategies of
    Amendment 85 to be tested. Frozen (commit 13e1d20) before its tool
    was written and before any of its lines was computed on a bar,
    `MROF_YT_WAVE42_FIFTY1_REGISTRATION.md` takes batch one and fixes
    each of its twenty-five lines exactly: the clock times, the sizes,
    the counts of days, the side, the costs and the markets. Where the
    sketch left a choice open, the choice was made there, before a bar
    was read for it.

    **How a line is judged.** A trade is its pieces: between two clock
    times, from close to close, or from the open to the close. Each
    piece gives one number: its return with the trade's side, less the
    round trip (once a trade), over the day's own s, less holding that
    same piece on every day of the half at the same risk. A long trade
    is not credited with what the market gave anyway. A line's pieces
    on its markets are pooled by week. The twenty-five are judged
    together (Benjamini and Hochberg at 10 %, a line with fewer than
    40 trades in a half counted and not kept). A line passes when it is
    kept, above 0 in each half, above 0 with every cost doubled, and
    above 0 on each market it runs on, taken alone. A pass leads to
    one second look on the sessions from 2026-07-01 to 2026-11-13 and
    then to a forward record with no orders. A line that does not pass
    is dropped, and no variant of it is tried on these bars.

    **Settled between the sketch and the registration, none of it
    from a result.** The forecast of lines 1, 4 and 15 is HAR, by wave
    thirty-eight's verdict (Amendment 86), walked forward by year.
    Lines 3 and 9 need a neighbour and run on two of the three
    markets; line 11 is NQ's alone, and its pass, if it comes, rests
    on NQ's ten years and is to be read so.

    **Taken from the sources, not from memory.** Eleven facts were
    looked up before the file was frozen, and the registration lists
    each with its source and with whether the document was read or
    only a summary of it. Two changed a line. The index futures did
    not trade from 16:15 to 16:30 New York time until June 2021, so
    the after-hours lines measure and enter at 16:35. The Fed's quiet
    period has begun on the second Saturday before a meeting only
    since the amendment of January 2017, so line 19 starts with the
    decision of 2017-03-15. Line 17 keeps one clock for every year
    although the exchanges moved the time of their closing imbalance
    twice; the registration says when the clock fits and when it does
    not.

    `mrofyt_fifty42.py` applies it. Seven markets are read first for
    their prices only (ES and RTY as neighbours, the yen, gold, copper,
    crude oil and bitcoin), no line computed; then NQ, ES and RTY, each
    once; then the decision, once. `tests_mrofyt_fifty42.py` (35) works
    every line out on hand-built days at its thresholds, checks the
    forecast against least squares written apart, and runs eight
    markets from synthetic exports through the command.

    **One precision was added while the tool was written,** before any
    bar was read: line 9 uses ES's daily return only when ES's day
    before is the market's own day before. Where a file has a hole the
    two returns would otherwise cover different days. The
    implementation record says so.

    The expectations were written into the registration before
    anything was computed: about one and a half of the twenty-five are
    expected to pass, and none about one time in five. No bar has been
    read by the tool. The files are not in V61; the package that
    carries them is recorded when it is built. Nothing frozen changed
    (06ce854a…, and RVMR's e348f035…).

88. **The suite against deliberate breaks, the rehearsal, and package
    V62 (2026-12-04).** Before anything was packaged, the suite of
    wave forty-two was run against 109 deliberate breaks of its tool,
    one at a time, in a complete copy of the repository: a wrong clock
    time, a size or a count off by one, a side reversed, a condition
    of a line or of the verdict removed, a gate switched off, a second
    read allowed.

    - **At the first run 106 were caught and three were not:** line 1
      taking the bottom fifth of its ranking as well as the top; line 18
      trading at nine tenths of its normal size; and line 16 firing when
      any one of the three indices stood at a high. A case was added to
      the suite for each.
    - **The third was first recorded as caught, wrongly.** After a break
      that crashed within a second, the run's own harness ran the next
      break on the compiled file of the one before, since the two files
      had one size and one time stamp. It was found when that crash was
      looked at. The harness now removes the compiled file before every
      run.
    - **Eight more were caught only where the suite compares a number or
      a printed line with the registration's:** the 200 sessions a
      forecast year needs, the quarter of line 6, the 19 values a high
      stands above, the 10 % of the decision, and four clock times. A
      case of the behaviour itself stands for each now.
    - **All 109 were run again, with the corrected harness.** Each was
      caught. Five of the eight were still caught only by the comparison
      of a number: the cases of the four clock times placed their bars
      by the tool's own names for those times, and the case of the 200
      sessions set that number itself. The five cases were rewritten
      with the numbers themselves and run against their breaks, with the
      22 breaks nearest to them: each was caught.
    - **All 109 were run a last time, against the suite as packaged.**
      Each was caught: 105 by a check that fails, and 4 because the
      suite itself stops with an error under the break (a weekend
      counted after any gap, a decision on two markets, a decision
      without `--final`, the days of mourning held to the holiday gate).
      Each of the eleven named above is caught by its own case.

    Nothing registered changed; the implementation record says what
    was done.

    **Rehearsed as the operator will run it.** Eight markets were
    written as made-up exports of four years, the listed holidays kept
    as days without a session or as short sessions, and the tool was run
    with every registered number unchanged. The ten read lines of the
    steps were pasted as written and then pasted again: every line of
    the second paste was refused and the reports of the first were kept.
    The decision was shown, made once and refused a second time, and a
    read after it was refused. Two effects had been planted in the tape,
    a push into the close and a first hour that follows bitcoin's night:
    lines 17 and 7 passed, and so did line 2, whose vote counts
    bitcoin's night. This shows that the commands run and that the
    numbers behave; it says nothing about the market.

    **The files beside, as the operator has them.** The three index
    files and the events file sent with the reports of V61 were put
    through the tool's own gate for them and pass it. No price of any
    market was read, and no line was computed.

    Package V62 adds the registration with its implementation record,
    the tool, its suite and the sketch of the fifty (271 files). The
    ten reads are made first; the decision is made in a second
    sitting, once it is seen that the three markets were read. No bar
    of a real market has been read by the tool. Nothing frozen changed
    (06ce854a…, and RVMR's e348f035…). Battery: 1175/1175 +
    46/46 (`tests_mles_v12.py` and `tests_mrof_barexport.py` need the
    Mono compiler, `mcs`).

89. **The decisions of waves forty and forty-one; wave forty-two
    read (2026-12-04).** Verdicts only; the reports are with the
    operator.

    **Wave forty.** The operator made the decision once, on the six
    markets. PASSED: nothing. The thirteen fixed-hour lines are
    dropped; none goes to a second look or to a forward record.

    **Wave forty-one.** The operator made the decision once, on the
    eight markets. The pooled test: E does not hold outside stock
    indices. No class test kept a class, so E goes on to a forward
    record on none of the eight. It stays a rule for the index
    futures, where wave thirty-nine tracks it; this decision costs
    that record nothing.

    **Against what was expected beforehand.** Wave forty gave no line
    passing a little over one chance in three, and it came. Wave
    forty-one gave E holding here about one chance in six and named
    "E does not hold and no class passes" the most likely outcome; it
    came. Bitcoin was read in both and was not left out by its
    history.

    **Wave forty-two.** The seven prices reads and the three market
    reads were each made once, and none stopped at a gate. The
    decision is made by its own command in a second sitting; it has
    not been made, and no verdict of the wave is recorded here. It
    follows from the three reports with nothing left to choose.

    **Not changed.** No rule, threshold, window or cost. Nothing
    frozen changed (06ce854a…, and RVMR's e348f035…).

90. **Wave forty-three: the second batch of the fifty, nineteen lines
    on NQ, ES and RTY (2026-12-04).** The operator asked for batch two
    once batch one was read. Frozen (commit e5a5b63) before its tool
    was written and before any of its lines was computed on a bar,
    `MROF_YT_WAVE43_FIFTY2_REGISTRATION.md` takes lines 26 to 50 of
    Amendment 85 and fixes each one that can be run exactly.

    **Six are left out, before anything was computed, because their
    data cannot be had,** none for a result: the high-yield spread
    (FRED keeps three years of it from April 2026, and its history is
    licensed), the put–call ratio, the Treasury auctions' times, the
    purchasing managers' report dates, the weekly positioning file,
    and the next contract's price, which the operator's NQ exports do
    not hold on most days. Nineteen remain: 27, 30 to 33 and 37 to 50.

    **Batch one held no kind of reason,** so batch two is the sketch's,
    fixed exactly, with nothing added and nothing moved. Batch one's
    three market reports had been seen when this file was frozen; its
    decision follows from them and passes nothing. The odds written
    beforehand are about half the sketch's: about a third of a line
    expected to pass, and none about two times in three.

    **How a line is judged** is wave forty-two's, unchanged: pieces,
    one number a piece over the day's own s and over holding that same
    piece anyway, the nineteen judged together by Benjamini and
    Hochberg at 10 %, above 0 in each half, with every cost doubled
    and on each market alone. Lines 30 and 45 are NQ's alone, line 46
    NQ's and ES's against RTY.

    **Taken from the sources, not from memory:** the Treasury's and
    the Fed's account of the ten-year yield and when it is known; the
    settlement of the monthly index options on the third Friday's
    opening prices (NDX, SPX and RUT); London's closing auction at
    16:30; the American and British rules for summer time; FRED's file
    of the yield. The registration lists each with its source and
    with whether the document was read or only a summary of it.

    `mrofyt_fifty43.py` applies it, importing wave forty-two's tool
    unchanged for the words both share. Seven markets are read first
    for their prices only (ES, RTY, the euro, the yen, gold, copper
    and bitcoin), then NQ, ES and RTY, each once, then the decision,
    once. A market's read needs FRED's ten-year yield (`DGS10.csv`)
    beside the events file. `tests_mrofyt_fifty43.py` (39) works each
    line out on hand-built days, the words this wave adds apart, the
    decision on fabricated reports, and eight markets from synthetic
    exports through the command. At its first run three of its cases
    failed, each a mistake of the suite's own fixtures; the tool was
    not changed for them.

    The suite was run against 135 deliberate breaks of the tool,
    one at a time, in a complete copy of the repository: a wrong
    clock time, a size, a count or a threshold changed, a side
    reversed, a condition of a line or of the verdict removed, a
    gate switched off, a second read allowed. At the first run 122
    were caught and 13 were not, and nine more were caught only
    where the suite compares a number with the registration's. Two
    of these breaks change nothing the tool does, and no case of
    behaviour can catch them: the five-minute search beginning at
    10:00 itself, which can never find a price above 10:00's, and
    line 50's full day asked for twice. For each of the other
    twenty the suite now holds a case of the behaviour itself. All
    135 were then run against the suite as it stands: 134 were
    caught, 130 by a check that fails and four because the suite
    itself stops with an error under the break; the one not caught
    is line 50's full day asked for twice. Of the 134, only the
    five-minute search beginning at 10:00 is caught by the
    comparison of a number alone; every other is caught by a case
    of the behaviour or by the stop.

    **Rehearsed as the operator will run it.** Eight markets were
    written as made-up exports of four years, the listed holidays kept
    as days without a session or as short sessions, with FRED's
    ten-year file and the events file beside, and the tool was run
    with every registered number unchanged. The ten read lines of the
    steps were pasted as written and then pasted again: every line of
    the second paste was refused and the reports of the first were
    kept. The decision was shown, made once and refused a second time,
    and a read after it was refused. The one effect planted in the
    tape, a turn at London's close, passed as line 43, and no other
    line did. This shows that the commands run and that the numbers
    behave; it says nothing about the market.

    No bar of a real market has been read by the tool. The files are
    not in V62; the package that carries them is recorded when it is
    built. Nothing frozen changed (06ce854a…, and RVMR's e348f035…).

91. **Package V63 (2026-12-04).** V62 with wave forty-three's
    registration and its implementation record, its tool and its suite
    (274 files). The ten reads are made first, with FRED's ten-year
    yield downloaded beside the events file; the decision is made in a
    second sitting, once it is seen that the three markets were read.
    The steps also carry wave forty-two's decision line, for the
    operator to run once if not yet run. No bar of a real market has
    been read by wave forty-three's tool. Nothing frozen changed
    (06ce854a…, and RVMR's e348f035…). Battery: 1214/1214 + 46/46, the
    same suite by suite from the repository and from inside the
    unzipped package (`tests_mles_v12.py` and `tests_mrof_barexport.py`
    need the Mono compiler, `mcs`).

92. **The decision of wave forty-two (2026-12-04).** Verdict only;
    the reports are with the operator. The operator made the decision
    once, on the three market reports. PASSED: nothing. None of the
    twenty-five lines of batch one is kept by the test over
    twenty-five, so each is dropped; none goes to a second look or to
    a forward record, and no variant of any is tried on these bars.

    **Against what was expected beforehand.** The registration gave
    no line passing about one chance in five and named lines 1, 2 and
    3 the likeliest to pass; nothing passed. The odds were too
    generous, as the registration of wave forty-three, frozen before
    this decision was made but after the three reports were seen,
    says of itself.

    **Not changed.** No rule, threshold, window or cost. Wave
    forty-three is unaffected: it was frozen with batch one's reports
    seen. Nothing frozen changed (06ce854a…, and RVMR's e348f035…).

93. **Wave forty-three read (2026-12-04).** No verdict; the reports
    are with the operator. The operator ran package V63: FRED's
    ten-year file was downloaded with its whole history, the seven
    prices reads and the three market reads were each made once, and
    none stopped at a gate. The ledger sent with the reports holds one
    entry for each, after the entry of wave forty-two's decision.

    **A first try read nothing.** The ten lines were first pasted
    before the package had been unzipped, and each failed because the
    tool's file was not there: nothing was read and nothing was
    recorded. A first download of the yield's file held only its last
    years and was replaced before any read; the tool's gate for it was
    not reached.

    **The decision** is made by the wave's own command in a second
    sitting; it has not been made, and no verdict of the wave is
    recorded here. It follows from the three reports with nothing left
    to choose. The command was rehearsed here on a copy of the
    operator's ledger, which changes nothing on the operator's PC.

    **Not changed.** No rule, threshold, window or cost. Nothing
    frozen changed (06ce854a…, and RVMR's e348f035…).

94. **Wave forty-four: a million rules from one frozen menu, and the
    luck of a million taken out (2026-12-04).** The operator asked for
    a million different rules for NQ, tested so that none gets through
    by luck, and named what would earn attention: a rule with 1,000
    trades that is positive in eight years or more. Frozen (commit
    ee2e069) before its tool was written and before any rule of its
    menu was computed on a bar,
    `MROF_YT_WAVE44_MILLION_REGISTRATION.md` keeps those two
    conditions as requirements and puts in front of them a test built
    for a million tries.

    **The million are a menu, not a choice:** every pairing the file
    allows of 67 measured quantities, each with the time by which it
    is known and in four states against its own last 250 values, and
    eight states of the calendar, with 92 stretches of holding and two
    sides. That is 1,074,712 rules of one or two conditions, none
    picked by hand before or after. A condition may be used only with
    a stretch that begins at or after the time its quantities are
    known.

    **Luck is measured, not assumed.** NQ's results are rotated
    against its conditions 300 times, each day's condition paired with
    the results of another day and the runs of both left as they are;
    the best t among the eligible rules in a rotation is what luck did
    there. A rule beats luck when fewer than 15 of the 300 show a best
    at or above its own t: at most one chance in twenty, counted over
    the whole menu at once. A rule passes when it also has 1,000
    trades on NQ, is above zero in eight of the nine years 2017 to
    2025, in each half and with every cost doubled, and is above zero
    on ES and on RTY, each alone. The decision is made once, on the
    three reports. The odds written beforehand: a rule passing, about
    one chance in fifteen.

    `mrofyt_million44.py` applies it, importing the tools of waves
    forty-two and forty-three unchanged for the words all three share.
    Six markets are read first for their prices only (the euro, the
    yen, gold, copper, crude oil and bitcoin), then NQ, where the
    rules are found, then ES and RTY, which compute only the rules
    NQ's report names, then the decision, once. A rule's sums are
    exact whole numbers counted from the days' bits, so the million
    rules are computed whole under all 301 pairings, with nothing
    sampled; the 300 rotations may be shared among processes, the same
    arithmetic. `tests_mrofyt_million44.py` (36) holds the menu and
    its numbers against the registration, works each of the 67
    quantities out apart on every day of a hand-built world, and shows
    that none of them changes when anything not yet known at its time
    is changed. It compares the counted sums with plain sums, a
    rotation with pairing day by day, and the level with luck's bests
    worked out rule by rule; it runs the gates, the reads and the
    decision through the command on nine made-up markets; and in 150
    small worlds with nothing real in them it counts how often a rule
    stands above luck. At their first runs five of its cases failed,
    each a mistake of the suite's own fixtures or of what it assumed
    of them; the tool was not changed for them.

    The suite was run against 273 deliberate breaks of the tool, one
    at a time, in a complete copy of the repository: a clock time, a
    count or a threshold changed; a quantity taken from the day itself
    or from a later minute; a state's tie or its side reversed; the
    cost, the side or the holding-anyway term of x changed; a rotation
    turned the other way, cut short or left out; the level taken a
    place higher or lower; a condition of the verdict removed; a gate
    switched off; a second read allowed. At the first run 262 were
    caught, 215 by a check that fails and 47 because the suite itself
    stops with an error under the break; three ran past the time limit
    of fifteen minutes, each a break under which the tool sets about
    naming a great part of the menu; eight were not caught; and two of
    the 262 were caught only where the suite compares a number with
    the registration's. Two of the eight change nothing the tool does,
    and no case of behaviour can catch them: the scan of a day keeping
    the bar that starts at 16:00, which no clock time of the menu
    reaches, and a prices read counted as a market's read, when no
    market is read for both. For each of the other six, and for the
    two caught by a number alone, the suite now holds a case of the
    behaviour itself: a market's own index; the events file's days
    reaching the calendar; a ledger that already holds other waves'
    reads and a decision of theirs; a decision asked for with one
    market given twice and another missing; a read without a file for
    its report; the mark on a rule that passed; the level as the 15th
    largest of luck's bests; and the census counted against its own
    numbers. Three of the six were seen by review while the run was
    still going, three by the run. One line of the tool was changed
    during the run, by review against the registration's §5: where no
    rule at all is above zero under a rotation, luck's best is now the
    largest t there is and is no longer left without a value. Two
    breaks of that line were added, and all 275 were then run against
    the suite as it stands: 273 were caught, 221 by a check that
    fails, 51 because the suite stops with an error, and one by checks
    that fail before it runs past the time limit; the two not caught
    are the two that change nothing. None is caught by the comparison
    of a number alone.

    **Rehearsed as the operator will run it.** Nine markets were
    written as made-up exports from 2015-12 to 2026-06, the listed
    holidays kept as days without a session or as short sessions, with
    the three index files, the yield's file and an events file beside,
    and the tool was run with every registered number unchanged, on a
    copy of the operator's ledger. The nine read lines of the steps
    were pasted as written and then pasted again: every line of the
    second paste was refused and the reports of the first were kept.
    The decision was shown, made once and refused a second time, and a
    read after it was refused. One effect was planted in the tape of
    NQ, ES and RTY: from 13:00 to 14:00 the price goes on, by a
    little, the way it went from 09:30 to 13:00. Eighty-six rules
    stood above luck, every one of them holding over some of the
    planted hour; fifty-five of them passed, each beginning its
    stretch at 13:00 or at 13:30, and no other rule passed. The whole
    was run twice, the second time with the tool as it stands, and the
    reports of the two runs are the same byte for byte.

    **And where there is nothing to find.** NQ was written twice more,
    the same length, with no effect in it, and the whole test was run
    on each. No rule stood above luck in either, and the best of the
    million was in each an ordinary one among luck's 300 bests. In the
    suite, of 150 small worlds with nothing real in them a rule stood
    above luck in 6, where the count of rotations used there allows
    about 11. All of this shows that the commands run and that the
    numbers behave; it says nothing about the market.

    **Two things the rehearsal showed about the test itself,** written
    into the implementation record before NQ is read. Luck is measured
    after costs: under a rotation every rule still pays its costs, so
    luck's best is lower than a million tries without costs would
    show, and the level expected beforehand is probably too high; it
    is left as written. And the first five rotations, by 20 to about
    60 days, pair a day's condition with results that its 20- and
    60-day returns contain, so they can show a best that luck alone
    would not. That can only raise the level a rule needs, never lower
    it; the registered rotations are left as they are.

    No bar of a real market has been read by the tool. The files are
    not in V63; the package that carries them is recorded when it is
    built. Nothing frozen changed (06ce854a…, and RVMR's e348f035…).

95. **Package V64 (2026-12-04).** V63 with wave forty-four's
    registration and its implementation record, its tool and its suite
    (277 files). The nine reads are made first: the prices of six
    markets, then NQ, then ES and RTY on the rules NQ's report names;
    the decision is made in a second sitting, once it is seen that the
    three markets were read. No new file is needed beside the bars.
    The steps also carry wave forty-three's decision line, for the
    operator to run once if not yet run. No bar of a real market has
    been read by wave forty-four's tool. Nothing frozen changed
    (06ce854a…, and RVMR's e348f035…). Battery: 1250/1250 + 46/46, the
    same suite by suite from the repository and from inside the
    unzipped package (`tests_mles_v12.py` and `tests_mrof_barexport.py`
    need the Mono compiler, `mcs`).

96. **The decision of wave forty-three, and wave forty-four read
    (2026-12-04).** A verdict for the one and none for the other; the
    reports are with the operator.

    **Wave forty-three.** The operator made the decision once, on the
    three market reports. PASSED: nothing. None of the nineteen lines
    of batch two is kept by the test over nineteen; lines 27, 30, 45
    and 46 had too few trades in a half, as the registration said
    rarely traded lines might. Each of the nineteen is dropped; none
    goes to a second look or to a forward record, and no variant of
    any is tried on these bars. With batch one, forty-four of the
    fifty lines have been tested and none passes; six could not be
    tested for want of their data.

    **Against what was expected beforehand.** The registration gave no
    line passing about two chances in three, and it came. It named
    lines 27, 30 and 32 the likeliest to pass; none did.

    **Wave forty-four.** The operator ran package V64: the six prices
    reads and the three market reads were each made once, and none
    stopped at a gate. The ledger sent with the reports holds one
    entry for each, after the entry of wave forty-three's decision.
    Before the read the operator asked about downloading again a few
    days whose sessions the NQ files hold incompletely; the files were
    read as they were, the same trading days as in waves forty-two and
    forty-three.

    **The decision** is made by the wave's own command in a second
    sitting; it has not been made, and no verdict of the wave is
    recorded here. It follows from the three reports with nothing left
    to choose. The command was rehearsed here on a copy of the
    operator's ledger, which changes nothing on the operator's PC.

    **Not changed.** No rule, threshold, window or cost. Nothing
    frozen changed (06ce854a…, and RVMR's e348f035…).

97. **The rules of wave forty-four described in points, at the
    operator's request (2026-12-04).** No verdict and no result. After
    the reads of wave forty-four the operator asked to see the fifty
    best rules in trading terms: what each does, and by year its
    trades, its share of winners and its points a trade on NQ. The
    wave's reports hold a rule's trades, its means and its years in
    units of a day's own s, not points or winners, so a describing
    tool was written: `mrofyt_describe44.py`.

    **A description, not a test.** The tool describes the rules NQ's
    report names and no other, on NQ's bars as the wave read them:
    each rule in one plain sentence, and for every calendar year its
    trades, the share that ended above zero after the round trip, its
    points a trade and its total, beside what the same stretch and
    side gave on every day a rule could have traded it; over all years
    the size of a win and of a loss, the profit factor, the worst
    trade and the deepest fall of the running total. No rule is
    judged, changed or added, and nothing here can alter the wave's
    verdict. The registration drops every rule that does not pass and
    tries no variant of it on these bars; a description of the dropped
    rules is no variant and changes none of that.

    **Held to the wave.** The tool runs only after the wave's decision
    is on the ledger. It records itself there under its own name,
    which is none of the wave's reads, before anything is shown. It
    stops if a rule's trades or its mean on the bars differ from the
    wave's report: then the bars are not the ones the wave read. It
    writes the same numbers as a page that opens in a browser, and the
    page begins by saying what the described rules are: the
    best-looking of a million, picked for looking good.

    `tests_mrofyt_describe44.py` (14) holds the words for every
    quantity, state and calendar state of the menu, counts trades in
    points by year and over all on lists made by hand, works a rule's
    points out on a hand-built board for both sides, and then runs
    wave forty-four through its own commands on synthetic exports and
    describes its rules through this tool's command, the planted
    rule's years worked out apart from the bars themselves. At its
    first runs one case stopped on an example that is no rule of the
    menu, and three failed. Two of the three failed for one reason: a
    report changed in the second of a rule's two records was not
    noticed, because the tool held only the first against the bars; it
    now holds both. The third was a tolerance of the suite's own.

    The suite was run against 68 deliberate breaks of the tool, one at
    a time, in a complete copy of the repository: a word for the wrong
    state or the wrong side, a clock time said wrongly, the cost or
    the side of a trade's points changed, the rule's days or every
    day's taken wrongly, a count, a share or a total miscounted, a
    check against the wave's report or the ledger switched off,
    something left out of the text or the page. At the first run 62
    were caught, 56 by a check that fails and six because the suite
    itself stops with an error under the break; six were not caught.
    The suite now holds cases that catch all six: a deepest fall that
    is not the last one, a report in which only some of the named
    rules stood above luck, the note that nothing is judged, the
    page's words escaped where they hold an apostrophe, and the rule's
    own points beside every day's in the page's first table. All 68
    were then run against the suite as it stands, and all 68 are
    caught, 62 by a check that fails and six because the suite stops
    with an error.

    The tool was also run on the made-up market of ten years written
    for wave forty-four's rehearsal, with every registered number
    unchanged, and the steps were rehearsed on a copy of the
    operator's ledger: the describing line stopped while the wave's
    decision was not on it and ran once it was; given the operator's
    own NQ report beside the made-up bars it stopped, those not being
    the bars that report was read from. No bar of a real market has
    been read by it. The files are not in V64; the package that
    carries them is recorded when it is built. Nothing frozen changed
    (06ce854a…, and RVMR's e348f035…).

98. **Package V65 (2026-12-04).** V64 with the describing tool for
    wave forty-four's rules and its suite (279 files); of V64's files
    two differ, this manifest and the document of the fifty
    strategies, each as it stood when the package was built. The steps
    carry wave forty-four's decision line, for the operator to run
    once if not yet run, and then the one describing line for NQ,
    which writes a page beside its report.

    From a fresh unzip of the package the two lines were run on the
    made-up market of ten years and its reports, the ledger made to
    hold that market's nine reads: the describing line stopped while
    no decision was on the ledger and ran once it was, its report byte
    for byte the one made before packaging; the decision line given a
    second time was refused and its report kept. No bar of a real
    market has been read by the describing tool.

    Nothing frozen changed (06ce854a…, and RVMR's e348f035…). Battery:
    1264/1264 + 46/46, the same suite by suite from the repository and
    from inside the unzipped package (`tests_mles_v12.py` and
    `tests_mrof_barexport.py` need the Mono compiler, `mcs`).

99. **A, B and E protected, at the operator's instruction
    (2026-12-05).** No verdict and no result. The operator instructed
    that the strategies which came through the recent research be
    identified and written into one record; that their specifications
    be kept as they are; that they be not modified, optimized, tested
    again or varied; and that what is known of how they did be kept
    with the operator, apart from any tool that proposes new
    strategies.

    **Which.** The three rules that passed wave twenty-four's screen:
    A, B and E. Their standing is the one this manifest already holds,
    and the record keeps the three apart by it. E is on the forward
    record. B is on it as a narrower claim, having failed wave
    twenty-five as registered. A is dropped, and is in the record so
    that it is neither brought back nor varied. None is proven, and
    the record says so of each.

    **The record** is `NGUQT_PROTECTED_SUCCESSFUL_STRATEGIES.json`,
    sha256
    8af8b7c088bc7e9b33b52ebf2d9a2a0d987e6f73a945c6354a860e795a2271eb.
    It is with the operator and not in this repository, because it
    holds results. For each rule it gives the frozen paragraph of its
    registration word for word and, under eleven headings, what the
    reports hold: trades and coverage, the years, ratios, falls, the
    resampling of the account plan, the other markets, the months
    nothing had read, how the rules move together, the forward record,
    and what is still required. What is historical is kept apart from
    what was shown on data a rule had not been tried on.

    **How it was made.** No bar was read and no rule was run. A script
    copied every figure from a report that already existed, its file
    and field named beside it, or worked it out by arithmetic from
    such figures and marked it so. A figure that no report holds is
    left empty with the reason: filling it would need the bars again.
    A second script checked the record against the text the tools had
    printed, against the registrations at this commit with their
    hashes here, and for its own sums: 417 checks. At its first run six
    failed, each through a mistake of the checking script and none of
    the record. The record was then broken on purpose in 28 places,
    one at a time, and each was noticed. The record went to the
    operator in a package with the reports it was copied from and the
    registrations it quotes (45 files, sha256
    264195ae10d16100804b44828add6e291696f2f7ae056de81641a03d00e60fa6);
    from a fresh unzip the checking script passed on the package's own
    copies.

    **What it binds.** Nothing in the registrations of waves
    twenty-four, twenty-five and thirty-nine changes. No variant of A,
    B or E is written or tried, under any name; the changes already
    tried (waves twenty-six, thirty to thirty-three and thirty-seven)
    stay closed. The forward record of wave thirty-nine goes on as
    registered: it reads only sessions that nothing has read, at its
    four dates, and it is the validation the instruction asks to be
    reported. No order is authorized by any of this.

    Nothing frozen changed (06ce854a…, and RVMR's e348f035…).

100. **Wave forty-four audited, at the operator's request
    (2026-12-05).** No verdict and no result. The operator asked for
    a technical account of how the wave was designed, generated,
    tested and judged, drawn from the source and the records and not
    from memory, with no new historical test, no rule or requirement
    changed, and no forward data touched.

    **How it was made.** The frozen registration and its
    implementation record, the tool and its suite, Amendments 94 to
    96, the history of this repository, and the operator's three
    reports and ledger were read. No bar of a real market was read
    and no rule was run on one. What the audit works out is
    arithmetic on figures the reports already hold, counts of the
    menu from the tool's own functions, or runs on the made-up
    markets of the rehearsal. Each statement in it is marked as
    verified in a source, derived, measured on made-up data only,
    judged, or in no record. The audit is with the operator and not
    in this repository, because it holds results (sha256
    c63c5d0b044f0a775eb4daab12427a2adeaf84a09fd9abd522a4923354f95bc9).

    **A property of the registered score, found by the audit.** It
    is a property of the formula and is shown without market data.
    When a condition says nothing, a rule's t is not centred on zero
    and its spread is not one. It is centred below zero by the rule's
    costs, as the implementation record says. And its spread is the
    root of one less the share of days the rule trades, because
    holding-anyway is the mean over every day of the half, the rule's
    own days among them. On random numbers, with the tool's own
    arithmetic, a share of 0.25 gave a spread of 0.89 where that root
    is 0.87; a share of 0.50 gave 0.71 for 0.71; a share of 0.75 gave
    0.50 for 0.50. On the made-up market with nothing in it, sixteen
    rules under the 300 registered rotations showed the centre and
    the spread this predicts, to within 0.16 and 0.08.

    **What follows, and what does not.** The level written under
    "Expected beforehand" was reckoned for a score whose spread is
    one. The registered score's is smaller, so that expectation and a
    measured level are not on one scale. And the largest t over the
    menu is not an even contest among rules: one that trades often,
    or over a short stretch, starts lower. On the two made-up markets
    with nothing in them, luck's best was a rule of half an hour in 1
    of 600 rotations, though such rules are about a sixth of the
    menu. None of this changes the registered test, which stands as
    frozen: a rule passes or not by the rotations of its own t. No
    rule is scored again, and no other score is tried on these bars.

    **Checked again by another method.** The whole menu under the
    300 rotations was computed again on three made-up markets with
    ordinary matrix arithmetic in place of the days' bits. Luck's 300
    bests and the best rule came out as in the tool's own reports of
    those markets, to the last printed digit.

    **What no record holds.** The audit could not give, for any rule,
    its trades by year, its share of winners, a profit factor, a
    deepest fall, points, or its results day by day; nor the census
    rotation by rotation, nor the number of rules through each
    requirement over the whole menu. The wave's reports do not hold
    them. The describing tool of Amendment 97 gives some of them for
    the rules NQ's report names, when the operator runs it.

    **Withdrawn.** A comparison made in conversation, of the t of
    earlier waves' rules with this wave's luck, is withdrawn: the two
    are not on one scale, and a rule is judged by its own wave's
    registered test alone.

    Nothing frozen changed (06ce854a…, and RVMR's e348f035…).

101. **Wave forty-five: five rules that did not pass wave forty-four,
    watched on sessions that did not yet exist; nothing here can
    qualify a rule (2026-12-06).** No verdict and no result. The
    operator named five rules of wave forty-four and instructed that
    they be saved in a separate exploratory forward-observation
    registry, subject to a check that their mechanisms are distinct;
    that their exact specifications and their failed standing be kept;
    that A stay archived as failed and B and E stay under their own
    forward record unchanged; that the five be neither joined with the
    protected registry nor called qualified; that their absolute net
    result, profit factor, Sharpe ratio, drawdown, trade frequency and
    statistical significance be tracked on untouched future data under
    rules written beforehand; and that nothing be optimized, no
    parameter changed, no historical data used again and no order
    placed.

    **The registry** is
    `NGUQT_EXPLORATORY_FORWARD_OBSERVATION_REGISTRY.json`, sha256
    e1271728cb68d5ad53359ad60b6296db4cffa28ab880461cdc59a5fb9b12e737.
    It is with the operator and not in this repository, because naming
    the five tells what the reports showed. For each rule it holds its
    name in wave forty-four's menu and its specification written out
    from that menu, unchanged; its failed standing in that wave, with
    the figures the wave's reports hold; and its standing here,
    observed and not qualified. It is a file of its own: it is not the
    record of Amendment 99 and holds nothing of A, B or E. A script
    wrote it from the three reports and the frozen menu, and a second
    script checked it against the same sources by another route (116
    checks).

    **The check of distinctness** was made by criteria written down
    before anything was computed: the same condition, a shared term, a
    shared quantity, a shared family of quantities, how two windows
    lie on the clock and on which sides, and, on a made-up market with
    nothing in it, the days two rules share and how their results move
    together by the windows alone. It used the specifications, what
    the reports already held and that made-up market. No bar of a real
    market was read: the history is not used again. It found three
    mechanisms among the five, not five. Three of the rules belong to
    one group and the other two are each alone. The five were kept as
    the operator named them, in those three groups, and rules of one
    group are read as one finding. What the ten years could not give
    without being used again, the days two rules share and how their
    results move together, is measured on the observed sessions.

    **Frozen first.** `MROF_YT_WAVE45_OBSERVE_REGISTRATION.md` was
    committed (748f064, 2026-12-06 06:12 UTC) before its tool was
    written and before any session it observes existed. The observed
    sessions are NQ's from 2026-12-08; earlier sessions are read for
    what a rule's definition needs to know its state on a day, and no
    result of them is computed. Eight reads are fixed, with last
    sessions 2027-02-12, 05-14, 08-13 and 11-12, and 2028-02-11,
    05-12, 08-11 and 11-10; each is made once, in order, from exports
    that go past its last session. Tracked for each rule: its net
    points and dollars after the round trip, in total, a trade and a
    year, also with costs doubled and before costs; its profit factor;
    its Sharpe ratio; its deepest fall and longest time under; how
    often it trades; and two questions kept apart, whether it made
    money beyond its own noise, and whether its condition added
    anything, the second measured against the rule's own luck by
    rotating the observed results against the observed conditions.

    **Judged once.** Reads one to seven describe. At the eighth a rule
    is SHOWN when its chance against luck, by Holm's steps over the
    five, is 0.025 or less and its net result is above zero as
    registered and with costs doubled; the five are SHOWN TOGETHER
    when their chance together is 0.025 or less and their net results
    with costs doubled add to more than zero. With nothing in the five
    the chance that anything is SHOWN is at most one in twenty. SHOWN
    qualifies nothing: it allows a later file, frozen before any later
    session is read, to test on sessions after the last read. NOT
    SHOWN closes a rule. No rule is ended alone before the eighth
    read; the operator may end the whole observation, and then nothing
    is ever judged. The odds written beforehand: something SHOWN,
    about one chance in seven; most likely nothing.

    **Not reopened, and kept apart.** Wave forty-four's verdict
    follows from its three reports as before; a rule that did not pass
    it stays dropped by that file, and what is observed here leads to
    no pass of it. A stays archived as failed. B and E stay under wave
    thirty-nine's forward record exactly as registered; the first four
    read dates here are that record's dates so that one sitting serves
    both, and the two tools, the two records and their reports stay
    apart. The tool of this wave computes nothing of A, B or E: it
    calls none of their rules and does not import wave thirty-nine's
    tool. Of the earlier waves' modules it uses the reader, the chain
    of trading days, the costs, the gaps and the ledger.

    `mrofyt_observe45.py` applies it. It takes the rules from the
    registry file only when the file's sha256 is the one the
    registration holds, works each rule out with wave forty-four's own
    functions imported unchanged, asks only for the files beside that
    those rules need, moves the reader's refusal to the day after a
    read's last session for that call, and records a read before
    anything of it is shown. `tests_mrofyt_observe45.py` (40) holds
    the numbers against the registration, works what is tracked out on
    series made by hand, sets luck beside pairing day by day and the
    judgment beside a report built by hand, and then reads made-up
    exports through the command with a made-up registry: every rule's
    trades against wave forty-four's own board on the same bars, its
    figures from its list of trades, no return asked of a session
    before the first observed one, every stop, the ending, and the
    judgment at the eighth read. The rules the suite names are made up
    for it and none is the registry's. At its first runs six of its
    cases stopped or failed, and one of the cases added later had a
    slip of its own arithmetic; each was a mistake of the suite's
    fixtures or of what it expected of them, and the tool was not
    changed for any.

    **Against deliberate breaks.** The tool was broken on purpose 126
    times, one break at a time, each in a complete copy of the
    repository, and the suite was run against each. 123 were caught:
    118 by a check that failed and 5 because the suite stopped with an
    error. Three were not: the longest time under taken from the last
    fall alone, the deepest fall's dollars left as points, and the
    judgment given the result before costs in place of the net result.
    Each was something the suite did not yet hold, and not a fault of
    the tool. The suite was given a case of each: a series whose
    earlier fall is the longer one, with the fall worked out apart day
    by day; the fall in dollars against the list of trades; and the
    judgment made from a report built by hand. For the last, the
    tool's judgment was put in a function of its own that reads the
    report, and a date in the printed report was written with dashes;
    no figure of a report changed, and the rehearsal's eight reports
    made with the tool before and after are the same byte for byte.
    Two breaks of that function were added, and all 128 were run
    against the tool and the suite as they stand: 123 were caught by a
    check that failed and 5 because the suite stopped with an error.
    None was missed.

    **Rehearsed as the operator will run it.** NQ was written as
    made-up one-minute bars from 2025-06 to 2028-12, the listed
    holidays kept, with made-up files beside for what the registry's
    rules need, and the tool was run with every registered number
    unchanged and with the registry file itself, on a copy of the
    operator's ledger. A read from exports that end on its own last
    session stopped; an edited copy of the registry was refused; a
    read without a file beside that a rule needs stopped; the third
    read asked before the first stopped. The eight reads then ran in
    order; the first given a second time was refused and its report
    kept; the eighth made the judgment, nothing SHOWN, as it should be
    where there is nothing; a ninth attempt was refused. The whole was
    run twice, and the reports of the two runs are the same byte for
    byte. All of this shows that the commands run and that the numbers
    behave; it says nothing about the market.

    No observed session has been read: none existed when the file was
    frozen, and the first read is made after 2027-02-12. The files are
    not in V65; the package that carries them is recorded when it is
    built. Nothing frozen changed (06ce854a…, and RVMR's e348f035…).

102. **Package V66 (2026-12-06).** V65 with the registration of wave
    forty-five, its forward-observation tool and its suite (282
    files); of V65's files one differs, this manifest, as it stood
    when the package was built. The registry file is not in the
    package: it is with the operator, who saves it beside the reports
    and checks its sha256 against the one the registration holds.
    The steps then run nothing: the first read is made from exports
    that hold a session after 2027-02-12.

    From a fresh unzip of the package the rehearsal of Amendment 101
    was made again on the same made-up exports, with the registry
    file itself and a copy of the operator's ledger: a read from
    exports that end on its own last session stopped, an edited copy
    of the registry was refused, the eight reads ran in order, the
    first and the eighth given a second time were refused, and the
    eight reports are byte for byte those made before packaging. No
    observed session has been read: none exists before 2026-12-08.

    Nothing frozen changed (06ce854a…, and RVMR's e348f035…). Battery:
    1304/1304 + 46/46, the same suite by suite from the repository and
    from inside the unzipped package (`tests_mles_v12.py` and
    `tests_mrof_barexport.py` need the Mono compiler, `mcs`).
