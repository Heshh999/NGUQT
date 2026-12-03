# MROF_YT_WAVE40_CLOCK_REGISTRATION.md — the clock: fixed hours from the studies, on six markets

**Status: FROZEN on 2026-12-03, before its tool was written and before
any return between two clock times was computed on any market below by
anything in this repository.** What had been seen beforehand is listed
in §0.

**THIS PROJECT DOES NOT AUTHORIZE LIVE TRADING.** Everything below is
read-only research on historical bars. No order is placed.

---

## 0. Where this comes from, and what was already seen

On 2026-12-03 the operator asked for the new strategies to be tested.
`docs/MROF_OTHER_MARKETS_RESEARCH_AND_CANDIDATES.md` (§8) puts first
the lines that need nothing beyond the minute exports: rules that say
the same hours do the same thing every day. This file fixes thirteen of
them on gold, silver, natural gas, the euro, the yen and bitcoin.
Eleven come from published studies, with their hours and their side
taken from the study. Two are this project's own sketches
(`docs/MROF_OWN_SKETCHES_NINE_MARKETS.md`, "after the settle") and are
marked so.

**Seen beforehand:**

- The studies' own results, which is why each line has the side it
  has. Part of the operator's history lies inside the years those
  studies were made on: 2016 to 2018 for gold's line, 2016 to 2019 for
  the currency lines, 2016 to May 2020 for the last half hour, 2017 to
  2023 for bitcoin's. The second half of the history (from 2021) lies
  outside all of them but bitcoin's.
- Wave twenty-eight's reports of A and B on the day sessions of GC, SI,
  NG and 6E (per session, by half, with costs), its cost number for 6J,
  and that BTC held too few complete day sessions. B holds to the close
  on days that leave its noise area, so those reports say something,
  loosely, of the last half hour there.
- On NQ: "the last half hour follows the day" failed wave
  twenty-four's screen.

**Not seen:** any return of any of these six markets between two clock
times; any bar of theirs outside the day session in any result; any
session of theirs from 2026-07-01.

## 1. The markets and the costs

Wave twenty-eight's table, unchanged:

| market | day session (ET) | tick | dollars a point | spread assumed | round trip |
| --- | --- | --- | --- | --- | --- |
| GC | 08:20–13:30 | 0.10 | 100 | 1 tick | 0.15 |
| SI | 08:25–13:25 | 0.005 | 5,000 | 1 tick | 0.006 |
| NG | 09:00–14:30 | 0.001 | 10,000 | 1 tick | 0.0015 |
| 6E | 08:20–15:00 | 0.00005 | 125,000 | 1 tick | 0.00009 |
| 6J | 08:20–15:00 | 0.0000005 | 12,500,000 | 1 tick | 0.0000009 |
| BTC | 09:30–16:00 | 5.00 | 5 | 4 ticks | 21.00 |

- **A round trip** pays 5 dollars of commission and one spread, in the
  market's own price (wave twenty-eight's `market_costs`).
- **The tick** is the one in the table, or the smallest step the
  market's prices are seen to move in when that is larger (wave
  twenty-eight's rule). Costs can only rise by this.
- **The spread outside the day session is not known here** (the
  recordings are of NQ). It is wider at night than one tick on some of
  these markets, which is why a line must also stand with every cost
  doubled (§6).
- **Exports:** the operator's one-minute files of these markets, one
  file a contract, read by the same reader as wave twenty-eight.

## 2. Days, contracts and prices

- **A trading day, the daily chain, the front contract and s** are wave
  twenty-eight's, unchanged (`setup`, wave twenty-four's `build`, wave
  twenty-seven's `daily_vol`): a trading day is a weekday with 100 bars
  or more in the market's day session; the front contract is chosen by
  the previous session's volume; **s** is the standard deviation of the
  14 daily returns before the day, each from one day session's close to
  the next on one contract.
- **A session** runs from 18:00 ET of the evening before to 18:00 ET,
  as the reader cuts it. Until bitcoin traded around the clock, every
  market here was closed in the session's last hour.
- **A line's trade on trading day D is made on D's front contract**,
  every price of it on that same contract.
- **The price at a time T, P(T),** is the close of the last one-minute
  bar that starts before T and no more than five minutes before it.
  When there is none and T is 18:00 ET, the reopening after the daily
  break, it is the close of the first bar that starts at T or within
  five minutes after it. Without such a bar there is no price, and a
  line that needs it has no trade that day.
- **Clock times** are New York time unless a line names another place.
  Frankfurt and London keep summer time from the last Sunday of March
  to the last Sunday of October, changing at 01:00 UTC; Tokyo keeps
  none; New York's is the reader's. Checked for 2010 to 2030 against
  the IANA time-zone database before this file was frozen: no
  difference.
- **The previous and the next trading day** are the chain's.

## 3. The thirteen lines

| line | market | the rule | round trips a day | from |
| --- | --- | --- | --- | --- |
| G1 | GC | long from 11:00 to 02:00 of the next trading day | 1 | Donati and Jung (thesis, 2019) |
| S4 | SI | the same as G1 | 1 | by analogy with gold; no silver study |
| G4 | GC | from 13:00 to 13:30, the way the day has gone | 1 | Baltussen, Da, Lammers, Martens (2021) |
| S1 | SI | from 12:55 to 13:25, the way the day has gone | 1 | the same |
| N3 | NG | from 14:00 to 14:30, the way the day has gone, on big days only | 1 | the same; the condition is this project's |
| S6 | SI | from 13:25 to 14:10, against the 12:55–13:25 move, when that move was larger than normal | 1 | this project's own sketch |
| N6 | NG | from 14:30 to 15:15, against the 14:00–14:30 move, when that move was larger than normal | 1 | this project's own sketch |
| E1 | 6E | short from 02:00 to the Frankfurt fix, 14:15 Frankfurt time | 1 | Krohn, Mueller, Whelan (2024); Breedon and Ranaldo (2013) |
| E2 | 6E | long from the London fix, 16:00 London time, to 17:00 | 1 | the same two |
| E7 | 6E | short from 17:00 of the previous trading day to the Tokyo fix, 09:55 Tokyo time; long from the fix to 02:00 | 2 | Krohn, Mueller, Whelan |
| J8 | 6J | the same as E7 | 2 | the same; Ito and Yamada (2017) |
| B3 | BTC | long from 21:00 UTC to 23:00 UTC of the same day | 1 | Quantpedia (two articles) |
| B4 | BTC | long from 16:00 to 09:30 of the next trading day | 1 | Quantpedia; press |

**Where each price is taken.** D is the trading day; every time is on
D unless said.

- **G1, S4:** in at P(11:00), out at P(02:00) of the next trading day.
  A Friday's trade ends on Monday at 02:00.
- **G4, S1, N3:** the side is the sign of P(the window's start) less
  P(the day session's close) of the previous trading day. In at the
  window's start, out at its end, which is the day session's close. No
  trade when the sign is 0. **N3's big day:** the size of that same
  move, as a share of the previous close, is larger than s.
- **S6, N6:** the half hour is the last of the day session. Its move is
  P(its end) over P(its start), less one. **Larger than normal:** its
  absolute size is above the average absolute size of the same half
  hour on the last 20 earlier trading days that have one. Then short
  when the half hour rose and long when it fell, in at the day
  session's close, out 45 minutes later. No trade otherwise. A day
  with fewer than 20 such earlier days is not in the series.
- **E1:** short at P(02:00), out at P(the Frankfurt fix): 08:15 New
  York time on most days, 09:15 in the weeks when one of the two
  cities has changed its clocks and the other has not.
- **E2:** long at P(the London fix): 11:00 New York time on most days,
  12:00 in those weeks. Out at P(17:00), the last price before the
  daily break.
- **E7, J8:** short at P(17:00) of the previous trading day; at P(the
  Tokyo fix), 19:55 or 20:55 New York time of the evening before D, the
  short is closed and a long opened; out at P(02:00). A Monday's trade
  begins on Friday at 17:00, as the study's day does.
- **B3:** long at P(21:00 UTC), out at P(23:00 UTC) of the same
  calendar day. That is 16:00 to 18:00 New York time in winter and
  17:00 to 19:00 in summer, across the daily break while there was
  one. An evening without bars (a Friday, before the market traded at
  weekends) gives no trade.
- **B4:** long at P(16:00), out at P(09:30) of the next trading day.

## 4. What is measured

For each line and each trading day D that has s and every price the
line needs, one number:

**x = (g − c − b) ÷ s**

- **g** is the gross return: for each leg, its exit price over its
  entry price, less one, with the leg's side; the legs are added.
- **c** is the cost: for each round trip, the market's round trip (§1)
  over the entry price of its leg.
- **b** is "holding that side anyway", for the lines that hold one side
  for a fixed part of every day (G1, S4, E1, E2, E7, J8, B3, B4): the
  mean daily return of the market over the trading days of D's half,
  times the line's share of the 24 hours. The share is the hours it is
  long less the hours it is short, between the clock times of its legs
  that day, over 24. (G1 and S4: 15 hours. B3: 2. B4: 17.5. E1: minus
  6.25. E2: 6. E7 and J8: 3 hours 10 minutes in winter, 1 hour 10 in
  summer.) A long line in a market that rose is not credited with the
  rise; a short line in a market that fell is not credited with the
  fall. For the other five lines b is 0: their side changes with the
  day.
- **x is 0** on a day when a line's condition is not met (N3, S6, N6)
  or its side is 0 (G4, S1, N3). **A day without one of its prices, or
  without s, is not in the series.** For N3, S6 and N6 a day needs the
  prices its condition is worked out from; on a day when the condition
  is met it also needs the prices of the trade.

**The statistic** is wave twenty-seven's, as wave twenty-eight used
it: x is summed by ISO week of D, and t is the mean of the weekly sums
over its standard error. **p** is one-sided, from t with the number of
weeks less one. **The halves** are to 2020-12-31 and from 2021-01-01;
a half's mean is the plain mean of x over its days.

## 5. Data gates (each market, before any result is computed)

A market that fails gate 1, 2 or 3 is not read: nothing is computed,
nothing is recorded, and a completed export can still be read.

1. **The time stamps.** Among the bars of the sessions to 2020-12-31,
   fewer than 1 in 1,000 start between 17:00 and 18:00 ET, when these
   markets were closed.
2. **No hole.** No two trading days in a row more than 5 calendar days
   apart. Where the operator's feed has no bars for such days the read
   is made with `--gaps-ok`; Amendment 70 said so for each of these
   markets before any result on them existed.
3. **Enough history.** 750 trading days or more.
4. **Each line:** 500 days or more in its series. A line with fewer is
   **left out**; the market's other lines stand.

The gate of the minute reader stands: sessions from 2026-07-01 are not
read by this wave's market reads. A trade that would need a price from
such a session is not made.

## 6. The verdicts

**The thirteen lines are judged together.** Over their thirteen p's,
Benjamini and Hochberg at 10 %. A line that was left out, or whose
market was never read, counts among the thirteen and is not kept.

**A line PASSES** when all three hold:

- it is kept by that rule;
- its mean is above 0 in each half;
- its mean over all its days is above 0 with every cost doubled.

**The decision is made once**, on every market this wave has read. A
market that was read cannot be left out of it.

**A line that does not pass is dropped.** No variant of it is tried on
these bars: no other hour, tolerance, side, condition, weekday, season
or market.

## 7. What a pass leads to

**First, a second look, made once.** For each market with a line that
passed: its sessions from **2026-07-01 to 2026-11-13**, read once, the
reader's refusal standing at 2026-11-14 for that read alone. Only the
lines that passed are computed. A trade belongs to the window by its
day D, and every price of it must lie in the bars read. b is the mean
daily return of the window's trading days times the line's share.
Wave twenty-five's table, on the line's x:

| verdict | when |
| --- | --- |
| IN LINE | 30 days or more, mean above 0 |
| WEAK | 30 or more, mean at or below 0 but within two standard errors of 0 |
| COLLAPSED | 30 or more, mean below 0 by more than two standard errors |
| TOO FEW | fewer than 30 |

About 96 sessions cannot prove a line. Only COLLAPSED counts against
it, and COLLAPSED drops it. The tool for this read is a later file
written against this section; nothing in the section changes when it
is written.

**Then the forward record.** A line that passed and is not COLLAPSED
is tracked on sessions from 2026-11-16, with no orders, read at dates
fixed in a later file that is frozen before any of those sessions is
read. Only that record adds evidence. Nothing trades.

## 8. Reported beside, never judged

For each line: its days, its trades and its days without a price; its
mean before costs, after costs and with costs doubled, in basis points
a day and in hundredths of s; the same by half and by calendar year;
g alone, before b is taken off. E1 and E2 together, as the study adds
them.

## 9. Reads

- Each market is read **once** by this wave's own command and recorded
  in `MROF_MINUTE_HISTORY_EXPOSURE.json` before any result is shown.
- The decision of §6 is recorded there, once, with the lines that
  passed.
- §7's read is made once for a market, and only after the decision.
- Sessions from 2026-11-16 are read by nothing here.

## Explicitly NOT registered

- any other hour, window, tolerance, side or holding time for any line
- conditions the sources mention and this file does not use: winter
  against summer, the trend, the day's volatility, the 5th and 10th
  days of the month, month ends
- the yen's line with the forecast (it waits for a forecast on the
  yen); the lines that need a calendar (reports, Fed days, the month-end
  fix); the fund fix on bitcoin (its window is first taken from the
  benchmark's own rules)
- crude oil and copper (the reference gives them no line of this kind
  worth a test)
- sizes, stops, budgets or contract counts on an account
- combining lines into one portfolio
- order flow, machine-learned models
- live, paper or simulated order placement

## Expected beforehand (written 2026-12-03, before anything was computed)

The odds of the reference were given for a single test. This test is
harder: thirteen judged together, each half above 0, costs doubled,
and the long lines judged over holding anyway. The odds that a line
PASSES here:

| line | odds | line | odds |
| --- | --- | --- | --- |
| G1 gold through the Asian day | 1 in 5 | E1 the European morning | 1 in 10 |
| S1 silver's last half hour | 1 in 6 | E2 the American afternoon | 1 in 12 |
| N3 natural gas, big days | 1 in 8 | E7 the euro's Tokyo legs | 1 in 20 |
| S6 silver after the settle | 1 in 8 | J8 the yen's Tokyo legs | 1 in 30 |
| S4 silver through the Asian day | 1 in 10 | B3 bitcoin's two evening hours | 1 in 25 |
| G4 gold's last half hour | 1 in 12 | B4 bitcoin outside stock hours | 1 in 30 |
| N6 natural gas after the settle | 1 in 12 | | |

Together: a little over one line. No line passing: a little over one
chance in three. Most likely one passes, gold's or silver's.

- **The currency lines** have shrunk to about the cost of the trade in
  the study's own last years; the Tokyo legs pay two round trips a day
  for it.
- **Bitcoin's round trip is fixed in dollars.** At the prices of 2018
  to 2020 it is a large part of the move the lines are after, so both
  are expected to fail on the first half. Bitcoin may also be left out
  by its history.
- **Luck.** With nothing real in any of the thirteen, the rule lets a
  line through at most about one time in ten.

## Implementation record — 2026-12-03

`mrofyt_clock40.py`, `tests_mrofyt_clock40.py` (21 tests), written
against this file after it was frozen (commit fb68443) and before any
bar of its markets was read by them; verified on hand-built days,
fabricated series and synthetic exports, never on market evidence.
Nothing above this line was changed.

| registered | implemented as | precision |
| --- | --- | --- |
| §1 the costs | wave twenty-eight's `market_costs`, `observed_tick` | unchanged; a round trip is in the market's price and is divided by the entry price of the leg it belongs to |
| §2 the trading day, the chain, the front contract, s | `run_market`: wave twenty-eight's `setup` and `read`, wave twenty-four's `build`, wave twenty-seven's `daily_vol` | unchanged. On a day when no contract has a complete day session, `build` takes the contract with the most volume in that day's own day session, as it did in wave twenty-eight |
| §2 P(T) | `Prices.at`, `Prices._bar` | a bar belongs to the minute it starts in; "the five minutes before" are the five bars that start one to five minutes before T, the latest first; at 18:00 ET the bars that start at 18:00, 18:01, 18:02, 18:03 and 18:04 are tried after them, the earliest first |
| §2 clock times | `tokyo_fix`, `frankfurt_fix`, `london_fix`, `utc_hour`, `eu_summer`, `locate` | an instant is placed in a session and a minute exactly as the reader places a bar that starts at it; the suite checks the three fixes against the IANA database for every weekday of 2015 to 2028 where the machine has one, and against nine days worked out by hand everywhere |
| §3 the lines | `LINES`, `held_day`, `rows_of` | B3's two instants are 21:00 and 23:00 UTC of D's own date; E7 and J8 take their 17:00 on D's front contract in the previous trading day's session; "previous" and "next" are the chain's |
| §3 N3 | `rows_of` (`last_big`) | "larger than s" is strictly larger; a flat day is not a big day |
| §3 S6, N6 | `rows_of` (`after`) | the 20 earlier half hours are those of earlier trading days, each on its own day's front contract, whether or not that day has s; "larger" is strictly larger |
| §4 x, b | `x_of`, `held_day` | b's mean daily return is wave twenty-four's `session_returns`: the mean of the chain's daily returns in D's half; the hours are those between the clock times of that day's legs |
| §4 the statistic | wave twenty-eight's `stats` | unchanged: the ISO week of D; a report keeps six decimals of x, and the decision is worked out from the reports |
| §5 the gates | `break_share`, `run_market`, `line_report` | in the order 1, 2, 3, then the tick; gate 4 marks a line left out and the market's read stands |
| §6 the verdicts | `decide` | q is Benjamini and Hochberg's over thirteen entries, an entry without a p counted; a line is kept at q of 0.10 or less; "above 0" is strictly above |
| §6, §9 once | `main`, `_main_decide`, `reads`, `record` | a market's report is written, the read recorded, and only then anything shown; `--decide` alone lists the markets and computes nothing, `--final` decides; it stops when a market that was read has no report among those given, or a report has no read; after the decision no market is read; the lines that passed are written on the ledger |
| §7 the second look | not in this tool | a later file, written against §7 when a line has passed |
| §8 beside | `_beside`, `run_market` | per line, by half and by calendar year; E1 and E2 together on the days that have both |

**Added the same day, before any bar was read.** The suite was run
against 26 deliberate breaks of the tool, one at a time (a wrong
tolerance, a side or a leg reversed, a fix an hour off, a condition of
the pass removed, a second read allowed, and others). It caught each of
them. Nothing changed.
