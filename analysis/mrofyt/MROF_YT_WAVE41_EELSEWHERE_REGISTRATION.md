# MROF_YT_WAVE41_EELSEWHERE_REGISTRATION.md — E, unchanged, on eight markets that are not stock indices

**Status: FROZEN on 2026-12-03, before its tool was written and before
E was computed on any bar of any market below by anything in this
repository.** What had been seen beforehand is listed in §0.

**THIS PROJECT DOES NOT AUTHORIZE LIVE TRADING.** Everything below is
read-only research on historical bars. No order is placed.

---

## 0. Where this comes from, and what was already seen

E (buy weakness at the close) is the one rule of wave twenty-four's
fifteen that passed on NQ, on ES and on RTY; wave thirty-nine tracks it
forward on those three. Wave twenty-eight took A and B outside stock
indices and left E out, because E holds overnight. This file takes E
there, **unchanged**: the line "E" of each market in
`docs/MROF_OTHER_MARKETS_RESEARCH_AND_CANDIDATES.md` (§4, §8).

The three index futures move together, so E passing on all three is
close to one result. Eight markets that do not move with them are the
first place where E can be shown to be more than a habit of American
shares, or shown not to be.

**Seen beforehand:** everything waves twenty-four, twenty-five and
thirty-nine reported of E on NQ, ES and RTY (by half and by year, its
trades, also with costs doubled); wave twenty-eight's reports of A and
B on the day sessions of CL, NG, GC, SI, HG and 6E, its cost number for
6J, and that BTC held too few complete day sessions.

**Not seen:** E, or any rule that buys after a weak close, on any bar
of any market of §2; any session of theirs from 2026-07-01.

## 1. The rule

E **exactly as wave twenty-four registered and coded it**
(`mrofyt_screen15.py`: `rule_e`, `nets`, `judge`, `session_returns`),
on the daily chain that wave twenty-eight builds for each market:

- each trading day has the high, the low and the close of the market's
  **own day session** (§2), on its front contract;
- where the close lies in the bottom tenth of the day's range, buy at
  the close; sell at the first later close in the top tenth;
- long only; one position at a time; a trade's return is the daily
  returns between its two closes, compounded.

Everything that was tied to 09:30 or 16:00 on NQ is tied to the day
session's open and close, as in wave twenty-eight. Nothing else
changes: not the tenths, not the exit, not the side.

## 2. The markets and the costs

Wave twenty-eight's table, unchanged:

| market | class | day session (ET) | tick | dollars a point | spread assumed | round trip |
| --- | --- | --- | --- | --- | --- | --- |
| CL | energy | 09:00–14:30 | 0.01 | 1,000 | 1 tick | 0.015 |
| NG | energy | 09:00–14:30 | 0.001 | 10,000 | 1 tick | 0.0015 |
| GC | metals | 08:20–13:30 | 0.10 | 100 | 1 tick | 0.15 |
| SI | metals | 08:25–13:25 | 0.005 | 5,000 | 1 tick | 0.006 |
| HG | metals | 08:10–13:00 | 0.0005 | 25,000 | 1 tick | 0.0007 |
| 6E | currencies | 08:20–15:00 | 0.00005 | 125,000 | 1 tick | 0.00009 |
| 6J | currencies | 08:20–15:00 | 0.0000005 | 12,500,000 | 1 tick | 0.0000009 |
| BTC | crypto | 09:30–16:00 | 5.00 | 5 | 4 ticks | 21.00 |

A trade pays one round trip: 5 dollars of commission and one spread,
in the market's own price, over the close it was bought at. The tick
is the table's, or the larger one the prices are seen to move in (wave
twenty-eight's rule). A trading day, the chain, the front contract and
s are wave twenty-eight's.

There is no cost gate here. E trades a few times a month and holds for
days; a round trip is small against what it holds through. The yen is
read.

## 3. Data gates (each market, before any result is computed)

A market that fails a gate is not read: nothing is computed, nothing
is recorded, and a completed export can still be read.

1. **The time stamps.** Among the bars of the sessions to 2020-12-31,
   fewer than 1 in 1,000 start between 17:00 and 18:00 ET.
2. **No hole.** No two trading days in a row more than 5 calendar days
   apart. Where the operator's feed has no bars for such days the read
   is made with `--gaps-ok`; Amendment 70 said so for each of these
   markets before any result on them existed.
3. **Enough history.** 750 trading days or more.

The gate of the minute reader stands: sessions from 2026-07-01 are
never read by this wave.

## 4. What is measured

For each trade of E, one number, set on the day it was bought:

**x = (g − c − b) ÷ s**

- **g** is the trade's return; **c** its cost (§2);
- **b** is being long anyway: the mean daily return of the market over
  the trading days of the trade's half, times the days held (wave
  twenty-four's bench);
- **s** is the standard deviation of the 14 daily returns before the
  day it was bought. A trade bought before s exists is left out.

**A market's series** is its trades' x. **The pooled series** is, for
each ISO week, the sum of x over the trades of every market bought in
that week. **A class's series** is the same over the markets of the
class. A week without a trade is left out.

**The statistic:** t is the mean of the weekly sums over its standard
error; p is one-sided, from t with the number of weeks less one. **The
halves** are to 2020-12-31 and from 2021-01-01; a half's mean is the
plain mean of x over the trades bought in it.

## 5. The verdicts

**The pooled test.** E **holds outside stock indices** when the pooled
series has **t of 2.5 or more** and a mean above 0 in **each half**.

**The class tests.** For each of the four classes: the one-sided p of
its t. Over the four, Benjamini and Hochberg at 10 %; a class with no
market read counts among the four and is not kept. A class **passes**
when it is kept and its mean is above 0 in each half.

**What goes on**, fixed now:

- when E holds outside stock indices: every class whose own mean is
  above 0 in each half;
- when it does not: the classes that pass their class test, if any.

E goes on, on **every market of such a class**, unchanged, to a forward
record: sessions those markets' rules have never read, no orders, read
at dates fixed in a later file that is frozen before any session of
theirs from 2026-07-01 is read. This wave reads none of them.

**When nothing goes on, E stays a rule for the index futures.** No
variant of it is tried on these bars: no other tenths, exit, side,
filter or market.

**The decision is made once**, on every market this wave has read. It
needs at least four markets from at least two classes; with fewer
there is no decision. A market that was read cannot be left out of it.

## 6. Reported beside, never judged

Each market alone: its trades, the days it held, its mean x and its
weekly t; wave twenty-four's own bar on it (in each half 30 trades, a
profit after costs and over being long anyway, and still one without
its best month), also with costs doubled; its mean in basis points a
trade before and after b.

## 7. Reads

- Each market is read **once** by this wave's own command and recorded
  in `MROF_MINUTE_HISTORY_EXPOSURE.json` before any result is shown.
- The decision of §5 is recorded there, once.
- Sessions from 2026-07-01 stay unread on every market of §2.

## Explicitly NOT registered

- any change to E: the tenths, the exit, a stop, a short side, a
  filter by trend, volatility, weekday or news
- another day session than §2's for any market
- other markets; Treasuries, grains and other currencies
- sizes, budgets or stops on an account
- order flow, machine-learned models
- live, paper or simulated order placement

## Expected beforehand (written 2026-12-03, before anything was computed)

- **E holds outside stock indices:** about one chance in six. Buying
  weakness is a habit of share indices, where falls are bought back;
  commodities and currencies trend more, and the reference gives E one
  chance in six to one in eight on each of them alone.
- **A class passing by itself:** about one in eight for metals, less
  for the others.
- **Most likely:** E does not hold here and no class passes. That
  would leave E as it stands, a rule for the index futures, and would
  cost its forward record nothing.
- **Bitcoin** may be left out by its history; it is alone in its
  class, so its class test is one market's.

## Implementation record — 2026-12-03

`mrofyt_e41.py`, `tests_mrofyt_e41.py` (12 tests), written against
this file after it was frozen (commit fb68443) and before E was
computed on any bar of its markets; verified on a hand-built chain,
fabricated series and synthetic exports, never on market evidence.
Nothing above this line was changed.

| registered | implemented as | precision |
| --- | --- | --- |
| §1 the rule | `e_trades` calls `rule_e`, `nets` and `session_returns` of `mrofyt_screen15.py` inside wave twenty-eight's `setup` | nothing is copied or rewritten: wave twenty-four's own functions run under the market's day session and costs, and its settings are put back. As there, a trade with a day in between that has no return (no contract holds both closes) is dropped and counted, and a position still open at the end is no trade |
| §2 the costs | wave twenty-eight's `market_costs`, `observed_tick` | unchanged |
| §3 the gates | wave forty's `break_share`, `run_market` | in the order 1, 2, 3, then the tick; nothing is recorded when one stops the read |
| §4 x | `series_e` | wave twenty-four's net in basis points (after the cost and the bench), as a share, over s of the day it was bought; a trade belongs to the half and the week of that day |
| §4 the series, the statistic | `_pairs`, wave twenty-eight's `stats` | the trades' x are summed by ISO week, the weeks without a trade being absent; a report keeps six decimals |
| §5 the verdicts | `decide` | p is one-sided; q is Benjamini and Hochberg's over the four classes, a class without a market counted; a class is kept at q of 0.10 or less; "above 0" is strictly above; what goes on is the markets read of the classes that go on |
| §5, §7 once | `main`, `_main_decide`, `reads`, `record` | as in wave forty: the report, then the record, then the text; `--decide` alone computes nothing, `--final` decides; a market that was read cannot be left out; after the decision no market is read |
| §6 beside | `run_market`, `_bar` | wave twenty-four's `judge` on the market's own nets, and again with both costs doubled |

**Added the same day, before any bar was read.** The suite was run
against 14 deliberate breaks of the tool, one at a time. It caught 12.
The two it missed were the halves condition of the pooled test and the
doubling of the costs beside. One test was added for the first (13
tests now). For the second the report gained one number beside, the
mean over being long anyway with costs doubled, which the suite works
out apart. Both breaks, and two more, are caught now. Nothing
registered changed.
