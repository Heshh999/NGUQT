# MROF_YT_WAVE36_RANGE2_REGISTRATION.md — how far, second version: what the open and the first minutes add

**Status: FROZEN on 2026-11-30, before the tool was written, before any
forecast below was computed on any bar, and before any report of wave
thirty-four, or of any wave on ES or RTY, was seen.** What had been seen
beforehand is listed in §0.

**THIS PROJECT DOES NOT AUTHORIZE LIVE TRADING.** Everything below is
read-only research on historical bars and public index values. No order
is placed.

---

## 0. Where this comes from, and what was already seen

Wave thirty-four asks one question: does the options market's forecast
add to HAR before the open. Four studies, read in full on 2026-11-30,
say what else to try and how to judge it:

- **Kambouroudis, McMillan and Tsakou (Journal of Futures Markets,
  2021)**, ten stock indices, 2001 to 2019. For the Nasdaq-100 the gap
  from yesterday's close to today's open was the second most useful
  input after implied volatility, and yesterday's up or down move came
  third; the three together gave the best forecast. The index entered
  as three terms: its last value, its week and its month. For the
  Nasdaq-100, models with the gap were the most accurate and not the
  best calibrated.
- **Bollerslev, Hood, Huss and Pedersen (Review of Financial Studies,
  2018)**, 58 markets (commodities, stock indices, bonds and
  currencies). A smoother model than HAR (four
  exponentially weighted averages of past volatility) and one set of
  coefficients for all markets each improved forecasts out of sample;
  the main results are a month ahead.
- **Engle, Sokalska and Chanda (2005)**, US stocks over three months of
  2000: the day's forecast, times the time of day, times how today is
  running. A design, not evidence about futures.
- **Astreka (2026)**, NQ and ES trades from December 2024 to August
  2026: the range of the first 30 minutes had a rank correlation of
  0.43 to 0.59 with the range after 10:00; the direction did not carry
  over. It does not ask what the first 30 minutes add to a forecast
  made before the open.

**Seen beforehand:** those four texts and their numbers, the last of
which covers NQ and ES sessions inside this file's own years; RVMR's
replications; NQ's cash ranges as any chart shows them; NQ's reports of
earlier waves (the screen, the levels, A and B in micros), none of
which holds a range forecast; the export checks of the operator's NQ
and ES files (contracts, dates, holes) and the shape of their volume
through the day, seen when the reader's stamp check was repaired.

**Not seen:** any forecast below or of wave thirty-four, or any error
of one, on any bar of any market; any result of any rule on ES or RTY.

## 1. The three quantities

For each eligible session (wave twenty-four's), on the front contract,
with O the open:

- **R**, the cash range, as wave thirty-four: (the highest high − the
  lowest low of the 390 minutes from 09:30) ÷ O.
- **R after 09:35**: the same over minutes 6 to 390.
- **R after 10:00**: the same over minutes 31 to 390.

Every forecast is of the log of one of them. A forecast of R is made
before or at the open; of R after 09:35, at 09:35; of R after 10:00, at
10:00. No forecast uses a bar of the minutes it forecasts.

## 2. The inputs

| group | inputs | known at |
| --- | --- | --- |
| **H** | wave thirty-four's HAR: log R of the previous eligible session; log of the mean R of the previous 5; log of the mean R of the previous 22 | the previous close |
| **I** | wave thirty-four's IMPLIED: log of the index's last value dated before the session (VXN for NQ, VIX for ES, RVX for RTY), none when that is more than 5 calendar days before | the previous close |
| **I3** | I; the log of the mean of the index's last 5 values dated before the session; the log of the mean of its last 22 | the previous close |
| **L** | yesterday's move: the previous trading day's return r (its cash close over the cash close before it, on one contract), as two sizes: max(r, 0) and max(−r, 0) | the previous close |
| **EV** | three inputs that are 1 or 0: the session's date is in the events file as FOMC, as CPI, as NFP | before the open |
| **E** | four weighted means of the R of every previous eligible session (at least 22), the i-th previous one weighted (c ÷ (1 + c))^(i − 1), for c = 1, 5, 25 and 125; their logs | the previous close |
| **G** | the gap g = log(O ÷ the previous trading day's cash close on the same contract), as two sizes: max(g, 0) and max(−g, 0) | 09:30 |
| **F5** | log of ((the highest high − the lowest low of minutes 1 to 5) ÷ O); log of (the volume of minutes 1 to 5 ÷ its mean on the 14 previous eligible sessions) | 09:35 |
| **F30** | the same two over minutes 1 to 30 | 10:00 |

Sessions are compared only where all three quantities and every input
above exist. EV needs the events file (wave thirty-four's, with dates
only from the official calendars); without one, EVENTS and its
statement are left out and nothing else changes. An input that is 0 on
every session of a fit gets the coefficient 0 in that fit.

## 3. The forecasts and the eight statements

All forecasts are linear in their inputs with a constant, fitted by
least squares on the log of the quantity.

| forecast | of | inputs |
| --- | --- | --- |
| **BASE** | R | H, I (wave thirty-four's HAR+IMPLIED) |
| **THREE** | R | H, I3 |
| **YESTERDAY** | R | H, I, L |
| **EVENTS** | R | H, I, EV |
| **SMOOTH** | R | E, I |
| **GAP** | R | H, I, G |
| **POOLED** | R | H, I, with one set of slopes for the three markets and each market its own level |
| **OPEN** | R | H, I, L, G |
| **OPEN5** | R after 09:35 | H, I, L, G |
| **FIVE** | R after 09:35 | H, I, L, G, F5 |
| **OPEN30** | R after 10:00 | H, I, L, G |
| **THIRTY** | R after 10:00 | H, I, L, G, F30 |

**Walk-forward**, as wave thirty-four: each calendar year is forecast
with the coefficients fitted on every compared session before that
year; the first forecast year is the third calendar year of the
market's eligible sessions; a fit needs 60 sessions. Only forecast
years are scored. For POOLED, a market's forecast year is fitted on the
compared sessions of NQ, ES and RTY together that are dated before that
year, with a level for each market that has sessions among them and no
other constant.

For each scored session the loss of a forecast is the squared error of
the log. Each statement has a **d**, above 0 when the change helps:

| statement | d = the loss of | less the loss of |
| --- | --- | --- |
| **THREE ADDS** | BASE | THREE |
| **YESTERDAY ADDS** | BASE | YESTERDAY |
| **EVENTS ADD** | BASE | EVENTS |
| **SMOOTH BEATS HAR** | BASE | SMOOTH |
| **GAP ADDS** | BASE | GAP |
| **POOLING HELPS** | BASE | POOLED |
| **FIVE ADDS** | OPEN5 | FIVE |
| **THIRTY ADDS** | OPEN30 | THIRTY |

A statement is **HELD** when:

- the mean of its d is above 0 on ES and above 0 on RTY; and
- over ES and RTY together (a session's d is the average of the markets
  that have it; weeks are ISO weeks) the mean of d is above 0 with a
  **weekly t of 2.5 or more** (wave twenty-eight's statistic).

Otherwise **NOT HELD**. NQ is reported, never judged. Eight statements
at this bar: about one chance in twenty that one of them is held by
luck when none is true.

**What it leads to.** The next forecast is BASE with each held change
made: I3 in place of I (THREE ADDS); L, EV and G added (YESTERDAY ADDS,
EVENTS ADD, GAP ADDS); E in place of H (SMOOTH BEATS HAR); pooled
slopes (POOLING HELPS). The updates at 09:35 and at 10:00 exist when
FIVE ADDS and THIRTY ADDS are held. Each change is judged alone; their
combination is not judged here. A later file, frozen before those
sessions are read, confirms the next forecast on the sessions from
2026-07-01 before the describing tool uses it. Nothing about trading
changes by this file.

## 4. The odds

A forecast says more than one number when it is read with the errors
of its own fit. For a forecast year, take the errors of that year's fit
on its fitting sessions (the log of the quantity less the fitted
value). The **level-q error** is the k-th smallest of them, k being the
smallest whole number at or above q × their count. The forecast's
level-q value for a session is its forecast plus the level-q error; a
call at level q **came true** when the session's log is at or below
that value.

**ODDS HONEST** is HELD when, on ES and on RTY, the share of BASE's
calls that came true over the scored sessions is within 4 points of the
level at each of 50 %, 80 % and 90 %. Otherwise NOT HELD, and the
describing tool shows no odds until a later file repairs them. NQ is
reported, never judged.

## 5. Reported beside, never judged

- For each forecast and market: the mean loss and the out-of-sample R²
  against the scored sessions' mean of the log of its quantity.
- OPEN against BASE, as a statement's d.
- The first minutes' range without their volume, and their volume
  without their range, against OPEN5 and OPEN30, as a statement's d.
- **The published 30 minutes, our way:** the rank correlation
  (Spearman's, ties sharing the mean rank) over the scored sessions
  between the log of the first 30 minutes' range and the log of R after
  10:00, and between it and OPEN30's error (the log of R after 10:00
  less OPEN30's forecast); the same for the first 5 minutes with R
  after 09:35 and OPEN5.
- The odds of OPEN, FIVE and THIRTY as BASE's; BASE's by forecast
  year; the level of 95 %.
- Each forecast fitted once on every compared session, with its
  coefficients and the spread of its out-of-sample errors: what the
  later file starts from.

## 6. Reads

- NQ, ES and RTY (the exports of waves twenty-five and thirty-four),
  each read by this wave's own command **once**, recorded before any
  result is shown. The index files and the events file are wave
  thirty-four's; the tool stops when an index file's series is not the
  market's.
- POOLING HELPS is worked out from the three reports, which hold each
  compared session's log R and BASE's inputs. No bar is read again.
- Sessions from 2026-07-01 are never read.

## Explicitly NOT registered

- the combination of the held changes: a later file
- other inputs (the night session's range, leveraged funds' flows,
  option positioning), horizons, windows or fitting schemes;
  machine-learned models
- the forecasts used for sizing, stops, targets or filters of A and B:
  a later file
- markets other than NQ, ES and RTY
- live, paper or simulated order placement

## Expected beforehand (written 2026-11-30, before anything was computed)

- **GAP ADDS:** about two chances in three. It was the second-largest
  gain for the Nasdaq-100 in the main study.
- **YESTERDAY ADDS:** about one in three. On top of the index it was
  not significant for the Nasdaq-100 and was worse for the S&P 500.
- **THREE ADDS:** about one in three.
- **EVENTS ADD:** about one in two.
- **SMOOTH BEATS HAR:** about one in three. Its published gain is a
  month ahead.
- **POOLING HELPS:** about one in three. It was published on 58
  markets; these are three closely related ones.
- **FIVE ADDS:** about three in four. **THIRTY ADDS:** about nine in
  ten.
- **ODDS HONEST:** about one in two.
- The first 30 minutes' rank correlation with what is left of the day:
  near the published 0.4 to 0.6; with OPEN30's error: clearly lower.

## Implementation record — 2026-11-30

`mrofyt_range36.py`, `tests_mrofyt_range36.py` (12 tests), written
after this file was frozen and before any bar was read by it; verified
on days worked out by hand and on synthetic exports, never on market
evidence. Nothing above this line was changed.

| registered | implemented as | precision |
| --- | --- | --- |
| §1 the three quantities | `W34.cash_range`, `rest_range`, `table` | R is wave thirty-four's. R after 09:35 and after 10:00 are the highest of the minute highs less the lowest of the minute lows from minute 6 and from minute 31 to minute 390, over wave twenty-four's open. A session without one of the three has no logarithm and is not compared |
| §2 H and I | `W34.table` | wave thirty-four's own rows: "previous eligible sessions" are the eligible sessions with a range, in their order |
| §2 I3 | `iv_means` | the last 1, 5 and 22 values of the index dated before the session's date, when the last is at most 5 calendar days before and 22 exist; the older values have no age limit |
| §2 L | `table`, `sizes` | the return wave twenty-four's chain holds for the trading day before the session, which need not be an eligible session; no return there, no input. The two sizes are in per cent; least squares does not depend on the unit |
| §2 EV | `table`, `W34.read_events` | wave thirty-four's events file; FOMC_UNSCHEDULED may be in it and is not an input |
| §2 E | `table` | every previous eligible session with a range, the newest weighted 1 and each one before it c ÷ (1 + c) times the one after it; the weights are divided by their sum; 22 previous sessions are needed |
| §2 G | `table`, `sizes` | wave twenty-four's open over its previous close (the previous trading day's cash close on the session's own contract), in per cent |
| §2 F5 and F30 | `first_range`, `table` | the range of the first 5 and of the first 30 minute bars over the open; the sum of their volumes over the mean of the same sum on the 14 eligible sessions before. A range or a volume of 0 has no logarithm, and the session is not compared |
| §2 compared | `usable` | all three quantities and every input of the table; EV exists whenever an events file is given, and without one EVENTS is neither fitted nor reported |
| §2 an input that is 0 | `solve` | such an input is left out of that fit and its coefficient is 0. The fit is worked on the inputs less their means, which is the least squares with a constant; the suite sets it against wave thirty-four's `ols`. An input that never moves and is not 0 does not determine a fit and stops the run with nothing recorded |
| §3 walk-forward | `walk`, `fit`, `W34.forecast_years` | wave thirty-four's years; they are in each report |
| §3 POOLED | `rows_of`, `pooled_fit`, `pooling` | from the three reports' rows (log R and BASE's four inputs, to ten decimals). Each market's rows less that market's own means over the fitting sessions, one least squares over all of them, each market's level from its means: the same fit as one 0-or-1 input a market, which the suite checks. BASE is worked out again from the rows and must give back the report's mean loss, or nothing is decided |
| §3 d and HELD | `evaluate`, `over_both`, `judge`, `decide` | d per scored session is in each market's report to nine decimals. The bar is put to the unrounded mean and weekly t (wave twenty-eight's `stats`); "above 0" is strict. A statement without a report of it from ES or from RTY is NOT TESTED |
| §3 what it leads to | `decide`, `CHANGES` | the next forecast is listed, never fitted or used here |
| §4 the odds | `level_errors`, `odds`, `within` | the levels are whole per cents; k is the whole part of (level × count + 99) ÷ 100; "at or below" counts as came true; within 4 points when 100 × the calls that came true differs from level × the sessions by at most 4 × the sessions |
| §5 beside | `evaluate`, `ranks`, `rank_corr` | R² as wave thirty-four's. A rank correlation needs three sessions and a spread in both. The fit on every compared session and the spread of the out-of-sample errors are in the report for each of the eleven forecasts fitted on one market |
| §6 once | `main`, `read_made`, `record_read` | each market is read once, recorded in the minute-history ledger before anything is shown; the index file, the events file and the output are checked before the bars are read, and a run that stops uses nothing up. The reader's own gate keeps out every session from 2026-07-01 |

**Dry run, on synthetic data only.** On a tape built so that a day's
range follows its gap and its first minutes, GAP ADDS, FIVE ADDS and
THIRTY ADDS came out with d above 0, as they must on such a tape, and
the forecasts, the odds and the pooled fit agreed with an independent
linear-algebra library to the rounding of the reports. This shows that
the code measures what this file says; it says nothing about the
market.
