# MROF_YT_WAVE39_SHADOW_REGISTRATION.md — the third step: E on unread sessions, and B on the large-company indices

**Status: FROZEN on 2026-12-02, before its tool was written, before any
session from 2026-11-16 was read by anything, and before any session of
ES from 2026-07-01 was read by a tool that runs a rule.** What had been
seen beforehand is listed in §0.

**THIS PROJECT DOES NOT AUTHORIZE LIVE TRADING.** Everything below is
read-only research on historical bars. No order is placed, and no
verdict of this file authorizes one.

---

## 0. Where this comes from, and what was already seen

**E.** Wave twenty-five's verdicts are in (Amendment 74). E passed its
bar on ES and on RTY and was not COLLAPSED in NQ's later months, so by
that file's §3 it goes on to the third step: tracked day by day on
sessions from 2026-11-16, no orders, read at a date fixed beforehand.
This file fixes the dates and the verdict. It fixes four dates where
wave twenty-five speaks of one, because E trades about fifteen times a
year on a market and one early date would say nothing.

**B.** By the same §3, B is dropped: it failed the bar on RTY. What the
reads show of B is this: it passed NQ's screen and ES's bar, it was IN
LINE in NQ's later months, it failed on RTY, and outside stock indices
it earned nothing (wave twenty-eight). "B earns on the futures of the
large-company indices, NQ and ES, and not elsewhere" is a claim made
after seeing all of that. It is not the claim wave twenty-five tested;
it is a narrower one, and the ten years that were looked at before it
was made cannot test it. Only sessions that no tool running B has read
can: ES's from 2026-07-01, and both markets' from 2026-11-16. B itself
is unchanged, and none of these sessions is wave twenty-five's data.

**A** failed on ES and on RTY and stays dropped. It is reported beside
on NQ and leads to nothing.

**Seen beforehand:** everything in the reports of waves twenty-four to
thirty-seven: A, B and E on NQ, ES and RTY to 2026-06-30, by half and
by year, also with costs doubled; A, B, E and their changes on NQ from
2026-07-01 to 2026-11-13; A and B on six other markets; A and B in
micros on an account.

**Not seen:** any rule on any session of ES or RTY from 2026-07-01; any
session from 2026-11-16 of any market, by anything in this repository.

## 1. The rules and the costs

A, B and E exactly as wave twenty-four registered and coded them
(`mrofyt_screen15.py`), under wave twenty-five's costs for each market.
Nothing in them is changed. A rule's history (its 14 sessions, its
daily chain) is built from the earlier sessions. As in wave
twenty-five's later months: a trade belongs to a window by its entry
session; E must be bought and sold within the bars read; E's bench is
the mean return of the window's trading days, times the days held.

## 2. Part one: B on ES's later months, read once now

ES, sessions **2026-07-01 to 2026-11-13**: B's net result on each day
it trades, in the source's sizing. The verdict is wave twenty-five's
2b, unchanged:

| verdict | when |
| --- | --- |
| IN LINE | 30 days or more, mean net above 0 |
| WEAK | 30 or more, mean net at or below 0 but within two standard errors of 0 |
| COLLAPSED | 30 or more, mean net below 0 by more than two standard errors |
| TOO FEW | fewer than 30 |

For this read the reader's refusal moves to 2026-11-14 and is put back
whatever happens. Only B is computed. RTY's sessions of these months
are not read by this wave.

About 96 sessions cannot prove a rule of this size; only COLLAPSED
counts against it. **COLLAPSED ends the claim:** B is then not tracked
in part two, and no variant of it is tried on these sessions. Any other
verdict leaves the claim standing for part two.

## 3. Part two: the forward record

**The sessions:** from **2026-11-16** on.

**What is tracked:**

- **E** on NQ, on ES and on RTY (wave twenty-five's third step);
- **B** on NQ and on ES (the claim of §0), unless part one ended it;
- beside, reported and never judged: **A** on NQ.

**Four reads, at dates fixed now.** Each takes every session from
2026-11-16 to its last session, and is made once for each market:

| read | last session |
| --- | --- |
| 1 | 2027-02-12 |
| 2 | 2027-05-14 |
| 3 | 2027-08-13 |
| 4 | 2027-11-12 |

A read is made only from exports that go past its last session, so
that its window is whole. For that call the reader's refusal stands at
the day after the last session, and is put back whatever happens. A
read that was missed is made later with its own last session, never
with more.

**The series judged at each read:**

- **B on NQ** and **B on ES:** the net result of each day traded, in
  the source's sizing.
- **E on the three markets together:** one number a week, the sum of
  the net results (over being long anyway) of the trades of NQ, ES and
  RTY entered in that ISO week. A week without a trade is left out.

| verdict | when |
| --- | --- |
| IN LINE | enough results, mean above 0 |
| WEAK | enough, mean at or below 0 but within two and a half standard errors of 0 |
| COLLAPSED | enough, mean below 0 by more than two and a half standard errors |
| TOO FEW | not enough |

Enough is 30 days for B and 12 weeks with a trade for E. The standard
error is the plain one, as in wave twenty-five. It is two and a half
standard errors here, where the later months took two, because this
file reads four times and judges three series.

**What the verdicts lead to.**

- **E:** COLLAPSED at any read drops E. It is tracked no further, and
  no variant of it is tried on these sessions.
- **B:** COLLAPSED on NQ or on ES, at any read, ends the claim on both
  markets.
- A rule that is not dropped stays tracked to the fourth read. What its
  record is then worth is for a later file, frozen before any later
  session is read.

A year of sessions cannot prove a rule of B's size or of E's: one that
earns what the ten years show would still end a year at or below 0 now
and then, and more often on ES than on NQ. The record can show a rule
breaking; it adds to the ten years and does not replace them.

## 4. Reported beside, never judged

At each read, for each market read:

- E on that market alone: its trades, their mean and standard error.
- B's and E's mean over the same market's sessions before 2026-07-01,
  as the earlier waves reported it, beside the mean of the read.
- B on NQ and ES together: a session's result is the average of the two
  markets' results that day, a market without a trade counting 0; its
  mean and weekly t (wave twenty-eight's statistic). Worked out from
  the two reports.
- A on NQ: its trades, their mean and standard error.
- The sessions and the trades of each rule by calendar month.

In part one: B's result on ES for each month of the window.

## 5. Reads

- Part one: ES, once, by this wave's own command.
- Part two: NQ, ES and RTY at each of the four reads, each once.
- Every read is recorded in `MROF_MINUTE_HISTORY_EXPOSURE.json` before
  any result is shown. A read stops, with nothing computed and nothing
  used up, when the exports have a hole inside its window, when they do
  not go past its last session, when fewer than 85 in 100 of the
  window's weekdays are trading days, or when a session after its last
  one would be read.
- The verdict on E, and B on the two markets together, are worked out
  from the reports of a read. No bar is read again.
- The describing tool's forward log, which a later file sets up, may
  read the ranges, volumes and index values of these sessions day by
  day. It runs no rule.

## Explicitly NOT registered

- any change to A, B or E: thresholds, times, stops, targets, filters
- sizes, budgets, daily stops or contract counts on an account: a later
  file, if the record holds
- B sized by the forecast (wave thirty-seven's BSIZE): a later file
- B on RTY or on any other market; RTY's sessions from 2026-07-01 to
  2026-11-13
- order flow as a filter; machine-learned models
- live, paper or simulated order placement

## Expected beforehand (written 2026-12-02, before anything was computed)

- **Part one, B on ES's later months:** IN LINE about three chances in
  four: ES moves with NQ, and B was IN LINE on NQ in the same months.
  COLLAPSED about one in fifty.
- **Part two, at the fourth read:** B on NQ IN LINE about three in
  four; B on ES about two in three; E on the three markets together IN
  LINE about three in four, and TOO FEW at the first two reads.
- A COLLAPSED of any of the three series at any read: about one chance
  in twenty-five.
- Most likely: the record neither breaks a rule nor proves one, and a
  later file has to say what a longer record would be worth.

## Implementation record — 2026-12-02

`mrofyt_shadow39.py`, `tests_mrofyt_shadow39.py` (9 tests), written
after this file was frozen and before any bar was read by it; verified
on hand-built series and synthetic exports, never on market evidence.
Nothing above this line was changed.

| registered | implemented as | precision |
| --- | --- | --- |
| §1 the rules, the costs | `run_window` | `S.rule_a`, `S.rule_b`, `S.rule_e` and `S.nets` under `W25.costs(market)`; nothing is copied or rewritten. On NQ's later months the suite gets wave twenty-five's own numbers for the three rules from this path |
| §1 a window | `run_window` | a trade belongs to the window by its entry session; E's bench is the mean return of the window's trading days; an E trade still open at the last bar read is not counted, and is noted |
| §2 part one | `main`, `run_window`, `verdict` | ES only, B only; the verdict is wave twenty-five's `window_verdict` (the suite checks that they agree); its word is recorded with the read, and part two reads it there |
| §3 the reads | `READS`, `read`, `next_day`, `run_window` | the refusal stands at the calendar day after the read's last session for the call; "exports that go past" means the files held a session from that day on, refused unread |
| §3 what is tracked | `tracked`, `dropped_so_far`, `main` | E on the three markets, B on NQ and ES, A on NQ while E or B is tracked there; part two is not read before part one; a read is not made while an earlier read has reports and no verdicts |
| §3 the series and the verdict | `verdict`, `weekly_sums`, `decide` | B: a market's days traded in the read's sessions, 30 needed. E: the sum per ISO week (wave twenty-eight's week) over the three markets' trades, the weeks with a trade, 12 needed. The standard error is the standard deviation (n − 1) over the root of the count; exactly two and a half standard errors below 0 is still WEAK |
| §3 what the verdicts lead to | `decide`, `record_decide`, `tracked` | the verdicts of a read are recorded once in the ledger with what they drop; a COLLAPSED E is not computed at later reads; a COLLAPSED B on either market, or in part one, ends B on both. A market on which nothing is tracked any more is not read |
| §4 beside | `run_window`, `together`, `decide` | the mean before 2026-07-01 is over the same rule's trades entered before that day, E's bench there being the half's mean return of the trading days before it; B together is over every session that is an eligible session of the window on NQ or on ES; months are those of the entry |
| §5 once | `main`, `read_made`, `record_read` | each (part, read, market) once, recorded before anything is shown; the output is tried before the bars are read |
| §5 the stops | `run_window` | in this order: a session after the last one read; exports that do not go past it; fewer than 200 trading days before the window; fewer than 85 in 100 of its weekdays as trading days; a hole reaching into the window (always), an older hole (unless `--gaps-ok`). A stop records nothing |

**Dry run, on synthetic data only.** On random-walk exports that run
to February 2027, part one, the three markets of read 1 and its
verdicts ran end to end, and read 2 stopped because the exports did not
go past its last session. This shows that the code does what this file
says; it says nothing about the market.
