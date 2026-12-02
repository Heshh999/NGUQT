# MROF_YT_WAVE38_NEXT_REGISTRATION.md — the next forecast, on sessions it has not seen

**Status: FROZEN on 2026-12-02, before its tool was written and before
any session from 2026-07-01 was read by anything that computes a range
or a forecast of one.** What had been seen beforehand is listed in §0.

**THIS PROJECT DOES NOT AUTHORIZE LIVE TRADING.** Everything below is
read-only research on historical bars and public index values. No order
is placed.

---

## 0. Where this comes from, and what was already seen

Wave thirty-six judged eight changes to the range forecast one at a
time and named the next forecast (Amendment 74): wave thirty-four's
HAR+IMPLIED with the index's week and month, yesterday's move and the
event days, updated at 09:35 and at 10:00. Their combination was never
fitted. Wave thirty-six leaves it to a later file, frozen before those
sessions are read, to confirm the next forecast on the sessions from
2026-07-01 before the describing tool uses it. Wave thirty-four found
that the index's last value alone adds nothing to HAR, so the
describing tool's expected range starts from HAR; the next forecast is
therefore set against HAR first.

This is that file.

**Seen beforehand:** every report of waves thirty-four, thirty-six and
thirty-seven on NQ, ES and RTY to 2026-06-30: each forecast's loss and
R², each statement's d, the odds by year, the coefficients fitted on
every session. The reports of waves twenty-five, twenty-six, thirty,
thirty-two and thirty-three on NQ's sessions from 2026-07-01 to
2026-11-13: A, B, E and their changes, B by half hour; none holds a
range or a forecast of one. Wave twenty-nine's report on NQ's recorded
sessions of September to November 2026: how far NQ moved over seconds
and minutes, and its spread. NQ's recorded sessions to 2026-11-13 as
the order-flow waves read them. The index files to late November 2026,
which are public series.

**Not seen:** the cash range of any session from 2026-07-01 on ES or
on RTY, by anything in this repository; any forecast of a range, or an
error of one, on any session from 2026-07-01 of any market.

## 1. The quantities, the inputs and the compared sessions

Wave thirty-six's, unchanged: R, R after 09:35 and R after 10:00; the
inputs H, I, I3, L, EV, F5 and F30; the compared sessions (all three
quantities and every input of its table, with the events file). The
index files and the events file are wave thirty-four's.

## 2. The forecasts

Each is linear in its inputs with a constant, fitted by least squares
on the log of its quantity, **once**, on every compared session of the
market dated before 2026-07-01. Nothing is fitted again: no session of
the window changes a coefficient.

| forecast | of | inputs |
| --- | --- | --- |
| **HAR** | R | H |
| **BASE** | R | H, I |
| **NEXT** | R | H, I3, L, EV |
| **REST5** | R after 09:35 | H, I3, L, EV |
| **NEXT5** | R after 09:35 | H, I3, L, EV, F5 |
| **REST30** | R after 10:00 | H, I3, L, EV |
| **NEXT30** | R after 10:00 | H, I3, L, EV, F30 |

NEXT is the next forecast before the open; NEXT5 and NEXT30 are its
updates. REST5 and REST30 are what NEXT's own inputs say of the rest of
the day: what each update is set against.

## 3. The window

The sessions from **2026-07-01 to 2026-11-13** of NQ, ES and RTY: wave
twenty-five's later months, on three markets. Earlier sessions are read
to fit the forecasts and to build their inputs. For this wave's reads
only, the reader's refusal moves from 2026-07-01 to 2026-11-14 and is
put back whatever happens. Sessions from 2026-11-16 stay unread.

## 4. Four statements

For each compared session of the window, the loss of a forecast is the
squared error of the log. Each statement has a **d**, above 0 when the
second forecast is the better one:

| statement | d = the loss of | less the loss of |
| --- | --- | --- |
| **NEXT BEATS HAR** | HAR | NEXT |
| **NEXT BEATS BASE** | BASE | NEXT |
| **THE 09:35 UPDATE** | REST5 | NEXT5 |
| **THE 10:00 UPDATE** | REST30 | NEXT30 |

About 96 sessions cannot prove a forecast of this kind: one that is as
much better as the ten years say would still, fairly often, show a d at
or below 0 on one of the two judged markets. What such a window can
show is a forecast that fails. So, as in wave twenty-five's later
months, only a failure counts against one. Each statement is:

| verdict | when |
| --- | --- |
| **HOLDS UP** | the mean of d is above 0 on ES and above 0 on RTY |
| **AGAINST** | the mean of d is at or below 0 on ES and on RTY |
| **MIXED** | anything else |

NQ is reported, never judged: its sessions of these months have been
read by other tools.

**What it leads to.**

- The describing tool's expected range before the open is **NEXT**,
  unless NEXT BEATS HAR is AGAINST; then it is **HAR**, and no update
  is shown.
- The update at 09:35 is shown unless THE 09:35 UPDATE is AGAINST; the
  update at 10:00 likewise.
- The coefficients are those of §2's fits, each market its own.
- NEXT BEATS BASE leads to nothing by itself.
- A forecast that is AGAINST is not taken up again on these sessions,
  and no variant of it is tried on them. It stays in the forward log of
  the describing tool, which a later file sets up on sessions from
  2026-11-16.

Nothing about trading changes by this file.

## 5. Reported beside, never judged

- For each forecast and market, over the window: the compared sessions,
  the mean loss, the mean error (the log of the quantity less the
  forecast: above 0 when the days ran wider than forecast) and the rank
  correlation (wave thirty-six's) between the forecast and the log of
  its quantity.
- Each statement's d on each market, and over ES and RTY together with
  its weekly t (wave twenty-eight's statistic).
- **The odds in the window.** With the level errors of each fit (wave
  thirty-six's §4, from the fit's own sessions): how often the calls of
  NEXT, NEXT5 and NEXT30 at 50 %, 80 %, 90 % and 95 % came true. Not
  judged: one stretch of 96 sessions is calm or wild as a whole, and
  single years of wave thirty-six's own reports came out well away from
  their level. Wave thirty-six judged the odds on ten years; the
  forward log judges them from here.
- **What the describing tool starts from:** for each forecast and
  market, the sessions fitted, the coefficients, the level errors and
  the spread of the fit's errors.

## 6. Reads

- NQ, ES and RTY, each read by this wave's own command **once**,
  recorded in `MROF_MINUTE_HISTORY_EXPOSURE.json` before any result is
  shown.
- A read stops, with nothing computed and nothing used up, when the
  exports have a hole (as wave thirty-six), when a session from
  2026-11-14 on would be read, when fewer than 80 sessions of the
  window can be compared, or when the events file ends before the
  window does.
- The verdicts are worked out from the three reports. No bar is read
  again.

## Explicitly NOT registered

- any fit on a session of the window; other inputs, horizons or fitting
  schemes; the gap, the four weighted means and pooled slopes, which
  wave thirty-six did not hold
- the odds as a verdict
- the forecast used for sizes, stops, targets or filters of any rule
- the forward log itself, and any read of a session from 2026-11-16
- markets other than NQ, ES and RTY
- live, paper or simulated order placement

## Expected beforehand (written 2026-12-02, before anything was computed)

- **NEXT BEATS HAR:** HOLDS UP about three chances in four; AGAINST
  about one in twenty.
- **NEXT BEATS BASE:** HOLDS UP about three in four.
- **THE 10:00 UPDATE:** HOLDS UP about three in five; AGAINST about one
  in ten.
- **THE 09:35 UPDATE:** HOLDS UP about one in two; AGAINST about one in
  seven.
- On NQ, the d of NEXT BEATS HAR above 0: about four in five.

## Implementation record — 2026-12-02

`mrofyt_next38.py`, `tests_mrofyt_next38.py` (10 tests), written after
this file was frozen and before any bar was read by it; verified on
days worked out by hand and on synthetic exports, never on market
evidence. Nothing above this line was changed.

| registered | implemented as | precision |
| --- | --- | --- |
| §1 quantities, inputs, compared sessions | `W36.table`, `W36.usable` | wave thirty-six's own rows; the events file is required, since NEXT has the event days among its inputs |
| §2 the fits | `evaluate`, `W36.fit` | wave thirty-six's least squares with a constant on the compared sessions dated before 2026-07-01 (60 are needed); an input that is 0 on all of them gets 0. The suite sets each fit against least squares worked out apart, and shows that a window three times as wide, or sessions after it, change no coefficient |
| §3 the window, the refusal | `read`, `in_window`, `run_market` | the refusal stands at 2026-11-14 for the call and is put back whatever happens; a session read from 2026-11-14 on stops the run; sessions after the window in the files are refused unread and counted |
| §4 d and the verdicts | `evaluate`, `verdict`, `decide` | d per window session is in each report to nine decimals; the verdict is put to the unrounded means of those; "above 0" is strict and exactly 0 is "at or below"; the verdict needs the three reports, each once |
| §4 what it leads to | `decide` | before the open NEXT unless NEXT BEATS HAR is AGAINST, then HAR and no update; each update unless its own statement is AGAINST; the fits of the forecasts in use are copied into the verdict for each market |
| §5 beside | `evaluate` | the mean error is the mean of the log less the forecast; the rank correlation is wave thirty-six's; the weekly t over ES and RTY together is wave twenty-eight's on wave thirty-six's average of the two; the level errors are wave thirty-six's, from the fit's own sessions; the spread is the standard deviation of the fit's errors |
| §6 once | `main`, `read_made`, `record_read` | each market once, recorded in the minute-history ledger before anything is shown; the index file, the events file and the output are checked before the bars are read |
| §6 the stops | `run_market`, `events_short`, `window_holes`, `evaluate` | the events file must hold an FOMC date in the last 60 days of the window or after it, and a CPI and an NFP date in its last 30 or after it; a hole that reaches into the window stops the read even with `--gaps-ok`, an older one only without it; fewer than 80 compared sessions in the window stop it; a stop records nothing |

**Dry run, on synthetic data only.** On a tape built so that a day's
range follows the index, yesterday's fall, the event days and the first
minutes, NEXT came out better than HAR and the 10:00 update better than
NEXT's own inputs, as they must on such a tape. This shows that the
code measures what this file says; it says nothing about the market.
