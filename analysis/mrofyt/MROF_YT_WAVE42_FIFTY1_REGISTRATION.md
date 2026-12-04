# MROF_YT_WAVE42_FIFTY1_REGISTRATION.md — the first twenty-five of the fifty, on NQ, ES and RTY

**Status: FROZEN on 2026-12-03, before its tool was written and before
any of its twenty-five lines was computed on any bar of any market by
anything in this repository.** What had been seen beforehand is listed
in §0.

**THIS PROJECT DOES NOT AUTHORIZE LIVE TRADING.** Everything below is
read-only research on historical bars and public files. No order is
placed.

---

## 0. Where this comes from, and what was already seen

`docs/MROF_NQ_FIFTY_OWN_STRATEGIES.md` (Amendment 85) sets down fifty
rules for NQ, each from a reason, with its odds given beforehand. This
file takes **batch one**, its first twenty-five, and fixes each one
exactly: the clock times, the sizes, the side, the costs and the test.
Where the sketch left a choice open, the choice is made here, before a
bar is read for it. The reasons stay in the sketch and are not
repeated.

Three things were settled between the sketch and this file. None comes
from a result of these lines.

- **The forecast is HAR.** Wave thirty-eight's verdict (Amendment 86)
  leaves the describing tool with HAR, the three past ranges. Lines 1,
  4 and 15 use it, walked forward year by year (§2).
- **The facts written from memory were looked up** (§10). Two of them
  changed a line. The index futures did not trade from 16:15 to 16:30
  until June 2021, so the after-hours lines measure and enter at
  16:35. The Fed's quiet period has begun on the second Saturday
  before a meeting only since 2017, so line 19 starts there.
- **Which markets a line runs on** (§3). Lines 3 and 9 need a
  neighbour, so each runs on two of the three. Line 11 is NQ's alone.

**Seen beforehand:** every report of waves twenty-four to forty-one:
A, B, E and their changes on NQ, ES and RTY, by half and by year; the
range forecasts on the three; A and B, the thirteen clock lines and E
on eight other markets, read for wave forty and forty-one on the day
this file was frozen; NQ's recorded sessions as the order-flow waves
read them.

**Not seen:** any of the twenty-five lines, on any market. As far as
the registrations and the spent-hypothesis registry of this repository
record, no return of NQ, ES or RTY has been set against an options
index, an announcement, a holiday, an expiry week, a quarter's
calendar or another market's move, except the one-minute lead of ES
over NQ (the cross-market study, which held nothing) and the range of
event days (waves thirty-four and thirty-six: how far, not which way).

**Kin to ideas that failed here,** as the sketch says of each: line 17
(the last half hour following the day failed twice), line 18 (the
night's rebound after late selling failed), lines 16 and 21 (E already
buys those days). Their odds are lower for it.

## 1. The markets, the costs and the files

**Traded:** NQ, ES and RTY, each on its own one-minute exports, under
wave twenty-five's costs: a round trip pays 5 dollars of commission
and one tick of spread.

| market | tick | dollars a tick | round trip, in points |
| --- | --- | --- | --- |
| NQ | 0.25 | 5.00 | 0.50 |
| ES | 0.25 | 12.50 | 0.35 |
| RTY | 0.10 | 5.00 | 0.20 |

The spread outside the cash session is wider than one tick at times;
that is one reason a line must also stand with every cost doubled
(§6).

**Read for their prices only:** the yen (6J), gold (GC), copper (HG),
crude oil (CL) and bitcoin (BTC), under wave twenty-eight's day
sessions; and ES and RTY, for what lines 3 and 9 need of them. No
line trades them here.

**Beside the bars:** FRED's daily files of VXN, VIX and RVX
(`VXNCLS`, `VIXCLS`, `RVXCLS`) and the operator's events file, as wave
thirty-four reads them. **The index** of NQ is VXN, of ES VIX, of RTY
RVX.

## 2. Days, prices and words

- **A trading day, the daily chain and the front contract** are wave
  twenty-four's (`build`): a weekday with 100 one-minute bars or more
  between 09:30 and 16:00. A half day counts, and so does a holiday on
  which the futures traded a short session. t−1 and t+1 are the
  trading days before and after t. For the five other markets a
  trading day is wave twenty-eight's, on the market's own day session.
- **A full day** is a trading day with a price at 16:00.
- **C(t)** is the cash close of t. **r(t)** is C(t) over C(t−1), less
  one, on one contract: the chain's daily return.
- **P(T), the price at a clock time,** is wave forty's: the close of
  the last one-minute bar that starts before T and no more than five
  minutes before it. Times are New York's. "18:05 of the evening
  before t" lies in t's session, which opens at 18:00.
- **Every price of a piece (§4) is taken on the front contract of the
  day the piece ends.** Without one of them the piece has no return.
  A quantity worked out on a day takes its prices on that day's front
  contract; without one of them it does not exist that day.
- **s(t)** is the standard deviation of the 14 daily returns before t
  (wave twenty-seven's `daily_vol`).
- **The normal size** of a quantity on t is the mean of its absolute
  value over the 20 earlier days on which it exists. With fewer than
  20 there is none, and nothing that needs it happens.
- **In the top fifth of the last 250:** greater than at least 200 of
  the 250 values before it. **In the bottom fifth:** smaller than at
  least 200 of them. With fewer than 250 before it, neither.
- **I(t)** is the index's value dated t in its file. Its change on t
  is taken from the value before it in the file, which must be dated
  no more than 5 calendar days earlier.
- **R(t)** is wave thirty-four's range of an eligible session: the
  highest high less the lowest low of its 390 minutes, over its open.
- **F(t), the forecast made at the close of t** for the next session,
  exists when t is an eligible session with a range. It is wave
  thirty-four's HAR. **The fit:** the log of an eligible session's R
  on a constant and on the logs of the mean R of the 1, 5 and 22
  eligible sessions before it, by least squares over every such
  session before the calendar year of t. **F(t)** is that fit applied
  to the means over the last 1, 5 and 22 eligible sessions up to and
  including t. A calendar year has forecasts when 200 or more of
  those sessions lie before it.
- **The events** are the operator's file: scheduled Fed decisions
  (`FOMC`), CPI days (`CPI`) and payroll days (`NFP`). An event day is
  a day of any of the three. Unscheduled decisions are not used.
- **The holidays** are the exchange's: New Year's Day, Martin Luther
  King Jr. Day (third Monday of January), Washington's Birthday (third
  Monday of February), Good Friday, Memorial Day (last Monday of May),
  Juneteenth (19 June, from 2022), Independence Day, Labor Day (first
  Monday of September), Thanksgiving (fourth Thursday of November) and
  Christmas. One that falls on a Sunday is kept on the Monday; one on
  a Saturday is kept on the Friday before, except New Year's Day,
  which is then not kept. To these are added the two days of mourning,
  2018-12-05 and 2025-01-09.
- **The third Friday** of a month is its Friday dated the 15th to the
  21st.

## 3. The twenty-five lines

The number and the name are the sketch's. Each line runs on NQ, ES
and RTY, each with its own index and its own prices, unless it says
otherwise. A clock time without a day is on t.

**1. The fear premium.** gap(t) = ln I(t) − F(t). When gap(t) is in
the top fifth of the last 250: long from P(16:35) on t to P(16:35) on
t+1, kept without trading while that repeats.

**2. The macro vote.** A market's night on t is P(09:25) over P(16:00)
of t−1, less one; t−1 must be the same day for it as for the market
traded. Copper, crude oil and bitcoin vote risk-on with a night above
0 and risk-off below it; the yen and gold the other way; a night of 0,
or none, casts no vote. When four or more vote the same way, and the
traded market's own night exists and is 0 or on the other side, on a
full day: from P(09:30) to P(11:00), long with a risk-on vote and
short with a risk-off one.

**3. Small caps lead.** *On NQ and on ES.* m = P(11:00) over P(09:30),
less one, for the market traded; the same for RTY on that day. z is m
over its normal size, each market its own. On a full day: long from
P(11:00) to P(16:00) when z is above 0 and RTY's z is above it; short
when z is below 0 and RTY's is below it.

**4. Calm days only.** When F(t) is below the median of the 60
forecasts before it: long from C(t) to C(t+1), kept without trading
while that repeats.

**5. Announcement days.** For every event day d that is a trading day:
long from C(d−1) to C(d).

**6. The options disagree.** v(t) is the log change of I on t. Both
moves are worth noticing when |r(t)| is a quarter of s(t) or more and
|v(t)| a quarter of its normal size or more. Then, when t+1 is a full
day: short from P(09:30) to P(16:00) on t+1 when r(t) and v(t) are
both above 0; long when both are below 0.

**7. Bitcoin's night.** When the size of bitcoin's night on t (as in
line 2) is above its normal size (over bitcoin's own 20 earlier
nights), on a full day: trade its way from P(09:30) to P(10:30).

**8. Expiry week.** For each month, with F3 its third Friday. Long
from P(09:30) of the first trading day of the week (Monday to Friday)
that holds F3 to the close of the last trading day before F3. Short
from P(09:30) of the first trading day of the week after to the close
of that week's last trading day.

**9. The index that broke away** (the sketch's "tech-only selling").
*On NQ and on RTY, each against ES.* d(t) = r(t) − ES's r(t). When
|d(t)| is more than twice its normal size: from C(t) to C(t+1), short
when d(t) is above 0 and long when it is below.

**10. The first reaction.** On CPI and payroll days that are full
days: the way of P(08:35) less P(08:30), from P(08:35) to P(10:30).

**11. The tech fear spread.** *On NQ alone.* q(t) = VXN's value over
VIX's, both dated t. After a day when q is in the top fifth of the
last 250, long for the five trading days after it; in the bottom
fifth, short. A later such day inside the five starts the count again,
with its own side. A stretch starts at P(09:30) of its first day and
ends at the close of its last.

**12. The after-hours shock.** a(t) = P(16:35) over P(16:00), less
one. When |a(t)| is more than three times its normal size: trade its
way from P(16:35) on t to P(09:30) on t+1.

**13. Bitcoin's weekend.** On a Monday t that is a full day, with t−1
the Friday three days before, for bitcoin as for the market traded: a
market's weekend is P(18:05 of the evening before t) over P(16:00) of
t−1, less one. When bitcoin's weekend is larger in size than its
normal size and the traded market's is smaller than half its own
normal size: trade bitcoin's way from P(18:05 of the evening before
t) to P(09:30). The normal size of a weekend is over the market's own
20 earlier weekends.

**14. The day before a holiday.** For each holiday, with L the last
trading day dated before it: long from C(L−1) to C(L).

**15. Relief after the number.** For a CPI or payroll day d that is an
eligible session: when ln R(d) is at or below F(d−1), long from C(d)
to C(d+1).

**16. Fear everywhere.** After a day on which VIX, VXN and RVX, each
dated that day, each stand above the 19 values before them in their
files: long for the five trading days after it, from P(09:30) of the
first to the close of the fifth. A later such day inside the five
starts the count again.

**17. The closing auction.** On a full day: the way of P(15:52) less
P(15:50), from P(15:52) to P(16:00).

**18. After the cash close.** c(t) = P(16:00) over P(15:50), less one.
When |c(t)| is above its normal size: against it, from P(16:00) to
P(16:15).

**19. The Fed's quiet period.** For each scheduled decision day d from
2017-03-15: long from the close of the last trading day before the
second Saturday before d to the close of the last trading day before
d. The policy's footnote on a federal holiday is not used.

**20. The day after the Fed.** For a scheduled decision day d that is
a full day, with d+1 a full day: on d+1, from P(09:30) to P(16:00),
against the way of P(16:00) less P(14:00) on d.

**21. The margin-call hour.** After a day with r(t) below minus twice
s(t), when t+1 is a full day: on t+1, short from P(09:30) to P(10:30),
then long from P(10:30) to P(16:00). Two trades.

**22. The fear exit.** After a day on which I fell by more than a
tenth (I(t) below nine tenths of the value before it): long for the
three trading days after it, from P(09:30) of the first to the close
of the third. A later such day inside the three starts the count
again.

**23. The press-conference turn.** On the scheduled decision days with
a press conference (each one from 2019-01-30; before that, those of
March, June, September and December), when a full day: against the way
of P(14:30) less P(14:00), from P(14:30) to P(16:00).

**24. The buyback window.** In each calendar quarter, long over the
trading days dated from its 36th day to the day 14 days before its
last, both included: from the close of the trading day before the
first of them to the close of the last.

**25. The eve's last hour.** For each event day d, with e the last
trading day dated before d, when e is a full day: short on e from
P(15:00) to P(16:00). An eve of two events is one trade.

"The way of" a difference is long when it is above 0 and short when
below; at 0 there is no trade. "Against" is the reverse.

## 4. What is measured

**A trade** has a side and one or more **pieces**, each one stretch
of holding:

- **a clock piece,** between two prices P that the line names;
- **a daily piece,** from C(t−1) to C(t): r(t);
- **an opening piece,** from P(09:30) to C(t): the first day of a
  trade that starts at an open and runs on.

A trade from a close to a later close is its daily pieces. Lines 4, 5,
9, 14, 15, 19 and 24 are of that kind; lines 8, 11, 16 and 22 start
with an opening piece and go on in daily ones; line 1's pieces run
from 16:35 to 16:35. **Pieces of one line that join, the one ending
where the next begins, on the same side, are one trade.** Every other
piece is a trade of its own. A trade belongs to the half of its first
piece.

**A piece belongs to the trading day on which it ends:** that day's
s, half and week are its own. For each piece that has a return and an
s, one number:

**x = (σ·g − c) ÷ s − σ·b**

- **g** is the piece's return, its last price over its first, less
  one. **σ** is +1 for a long trade and −1 for a short one.
- **c** is the cost: the market's round trip (§1) over the piece's
  first price, on the first piece of its trade that has a return; 0
  on the trade's other pieces.
- **b** is **holding it anyway**: the mean of g ÷ s over every trading
  day of the piece's half on which the same piece (the same two clock
  times, or a daily piece, or an opening piece) has a return and an
  s, whether the line traded that day or not. A long trade is not
  credited with what the market gave in those hours on an ordinary
  day, at the same risk; a short one is not charged with it.
- A piece without a return, or on a day without s, is left out and
  counted.

**A line's series on a market** is the x of its pieces. **Its pooled
series** is, for each ISO week, the sum of x over the pieces of every
market the line runs on that end in that week; a week without a piece
is left out.

**The statistic** is wave twenty-eight's: t is the mean of the weekly
sums over its standard error, and p is one-sided, from t with the
number of weeks less one. **The halves** are to 2020-12-31 and from
2021-01-01; a half's mean is the plain mean of x over its pieces.

## 5. Data gates (each market, before anything is computed)

A market that fails a gate is not read: nothing is computed, nothing
is recorded, and a completed export can still be read.

1. **The time stamps.** Among the bars of the sessions to 2020-12-31,
   fewer than 1 in 1,000 start between 17:00 and 18:00 ET.
2. **No hole.** No two trading days in a row more than 5 calendar days
   apart. Where the operator's feed has no bars for such days the read
   is made with `--gaps-ok`, as the earlier waves read ES, RTY and the
   five other markets (Amendments 67 and 70).
3. **Enough history.** 750 trading days or more.
4. **The holidays** (the three traded markets). None of the ten
   holidays of §2 is a full day in the files: the list would be wrong.
   The two days of mourning are reported and not checked, since the
   futures may have traded while the stock market was closed. A
   weekday without a trading day that is no listed holiday is reported
   too; nothing is traded for it.
5. **The files beside.** A traded market's read needs the three index
   files, the events file reaching to 2026-06 or later, and the
   prices of every market its lines draw on.

The gate of the minute reader stands: sessions from 2026-07-01 are not
read by this wave.

## 6. The verdicts

**A line with fewer than 40 trades in either half,** over its markets
together, is TOO FEW.

**The twenty-five lines are judged together.** Over the p's of their
pooled series, Benjamini and Hochberg at 10 %. A line that is TOO FEW
counts among the twenty-five and is not kept.

**A line PASSES** when all four hold:

- it is kept by that rule;
- its pooled mean is above 0 in each half;
- its pooled mean is above 0 with every cost doubled;
- its mean is above 0 on each market it runs on, taken alone.

**The decision is made once,** on the three market reports together.
It needs all three.

**A line that does not pass is dropped.** No variant of it is tried on
these bars: no other time, size, count of days, side, market or
condition. Batch two may be shaped by which kinds of reason held
here, never by changing a number in a line that failed.

NQ's own ten years have been searched from many sides in this
repository, and the writer of these lines has seen much of what they
showed. That is why a line must hold on each market it runs on, in
each half and with costs doubled, and why a pass here is the start of
a test and not its end (§7). Line 11 has no second market; its pass,
if it comes, rests on NQ's ten years alone and is to be read so.

## 7. What a pass leads to

**First, a second look, made once.** For each line that passed: the
sessions from **2026-07-01 to 2026-11-13** of its markets, which no
tool has run these lines on, under wave twenty-five's table on the
line's x:

| verdict | when |
| --- | --- |
| IN LINE | 30 pieces or more, mean above 0 |
| WEAK | 30 or more, mean at or below 0 but within two standard errors of 0 |
| COLLAPSED | 30 or more, mean below 0 by more than two standard errors |
| TOO FEW | fewer than 30 |

Only COLLAPSED counts against a line, and COLLAPSED drops it. The tool
for this read is a later file written against this section.

**Then the forward record.** A line that passed and is not COLLAPSED
is tracked on sessions from 2026-11-16, with no orders, read at dates
fixed in a later file that is frozen before any of those sessions is
read for it. Only that record adds evidence. Nothing trades.

## 8. Reported beside, never judged

For each line and market: its trades, its pieces, its pieces without
a return; its mean x, its weekly t, its halves and its mean with
costs doubled; a trade's result in basis points before and after
costs; the same by calendar year. For each line pooled: the same, and
the trades of each half.

## 9. Reads

- **The prices of the other markets.** ES, RTY, 6J, GC, HG, CL and BTC
  are each read once for the prices the lines draw on. No line is
  computed by these reads.
- **The three markets.** NQ, ES and RTY are each read once by this
  wave's own command, after the prices they need exist.
- Every read is recorded in `MROF_MINUTE_HISTORY_EXPOSURE.json` before
  any result of it is shown.
- The decision of §6 is recorded there, once, with the lines that
  passed.
- Sessions from 2026-07-01 stay unread by this wave.

## 10. The facts, and where they were taken from

"Read" means the document was opened and read for this file. "In
summary" means the exchange's or the regulator's page could not be
opened from here and was read in a search service's summary of it.

| fact | source | how |
| --- | --- | --- |
| CPI and the employment report come out at 08:30 New York time | Bureau of Labor Statistics, schedules of releases | in summary |
| the Fed's statement comes out at 14:00 and the press conference starts at 14:30 | Federal Reserve Board, calendar of January 2019; meeting page of December 2016 | in summary |
| a press conference follows every scheduled meeting from January 2019; before that, the meetings of March, June, September and December | Federal Reserve Board, schedule announcements for 2016 to 2018; note of 2021-10-12 on the press conference | in summary |
| the quiet period begins on the second Saturday before a meeting and ends the day after it | FOMC Policy on External Communications of Committee Participants, as reaffirmed 2026-01-27 | read |
| that rule dates from the amendment effective 2017-01-31; before it the period began seven days before the meeting | FOMC Rules and Authorizations, January 2016 and January 2017 | read |
| the options indices are worked out until 16:15, and a day's closing value is the last one | Cboe, volatility index methodology and questions page | in summary |
| the index futures did not trade from 16:15 to 16:30 New York time until 2021-06-28 | CME and CBOT filing with the CFTC of 2021-06-14 | in summary |
| Nasdaq published its closing imbalance from 15:50 until 2018-10-26 and from 15:55 from 2018-10-29; an early indicator from 15:50 was filed in February 2019 (the day it began was not found) | Nasdaq trader alert 2018-82; SEC releases on SR-NASDAQ-2018-068 and SR-NASDAQ-2019-010 | in summary |
| the NYSE moved its closing imbalance from 15:45 to 15:50 (approved February 2019; the day it began was not found) | SEC order on the NYSE's rule change, Federal Register of 2019-02-06 | in summary |
| the exchange's holidays and the rule for weekends | NYSE Rule 7.2 as filed in October 2021; the NYSE's calendar page | in summary |
| the markets were closed on 2018-12-05 and on 2025-01-09 | press reports of both days | in summary |

Line 17 keeps one clock, 15:50, for every year. It is the time of the
first published imbalance on Nasdaq to October 2018 and again once
the early indicator ran, and on the NYSE from 2019; it is not in the
months between. The line is not fitted to those changes.

## Explicitly NOT registered

- any other time, size, count of days, threshold or side for a line;
  line 17's clock moved with the years
- the sketch's other twenty-five (batch two), and the nine ideas it
  left out
- a line on a market this file does not give it
- the lines combined, weighted or switched on by one another
- sizes, stops, budgets or contract counts on an account
- the second look and the forward record themselves (§7): later files
- order flow, machine-learned models
- live, paper or simulated order placement

## Expected beforehand (written 2026-12-03, before anything was computed)

The sketch gave each line its odds for a test it only outlined. The
test fixed here is the harder one: twenty-five judged together, each
half, costs doubled, each market alone, and every trade measured over
holding it anyway at the same risk. Lines 1, 4 and 15 also lose their
first year or more to the forecast. The odds that a line PASSES here:

| line | odds | line | odds |
| --- | --- | --- | --- |
| 1 the fear premium | 1 in 8 | 14 the day before a holiday | 1 in 20 |
| 2 the macro vote | 1 in 10 | 15 relief after the number | 1 in 20 |
| 3 small caps lead | 1 in 10 | 16 fear everywhere | 1 in 15 |
| 4 calm days only | 1 in 15 | 17 the closing auction | 1 in 20 |
| 5 announcement days | 1 in 12 | 18 after the cash close | 1 in 15 |
| 6 the options disagree | 1 in 12 | 19 the Fed's quiet period | 1 in 20 |
| 7 bitcoin's night | 1 in 12 | 20 the day after the Fed | 1 in 25 |
| 8 expiry week | 1 in 15 | 21 the margin-call hour | 1 in 25 |
| 9 the index that broke away | 1 in 15 | 22 the fear exit | 1 in 20 |
| 10 the first reaction | 1 in 12 | 23 the press-conference turn | 1 in 30 |
| 11 the tech fear spread | 1 in 15 | 24 the buyback window | 1 in 25 |
| 12 the after-hours shock | 1 in 15 | 25 the eve's last hour | 1 in 20 |
| 13 bitcoin's weekend | 1 in 20 | | |

Together: about one and a half lines. No line passing: about one
chance in five.

- **Most likely to pass:** 1, 2 and 3.
- **Most lines from 8 on trade rarely** and can pass only with a large
  effect: ten years hold a hundred or two of their cases a market.
- **Luck.** With nothing real in any of the twenty-five, the rule lets
  a line through at most about one time in ten.
- **Of what passes,** about three in four would be real. The second
  look and the forward record are there for the fourth.

## Implementation record — 2026-12-03

`mrofyt_fifty42.py`, `tests_mrofyt_fifty42.py` (35 tests), written
against this file after it was frozen (commit 13e1d20) and before any
of its lines was computed on a bar of any market; verified on
hand-built days, fabricated series and synthetic exports, never on
market evidence. Nothing above this line was changed.

| registered | implemented as | precision |
| --- | --- | --- |
| §1 the costs | wave twenty-five's `market_costs` | unchanged; the round trip is in points and is divided by the first price of the piece it falls on |
| §2 days, the chain, the contract | wave twenty-four's `build`; for the five other markets inside wave twenty-eight's `setup` | nothing is copied or rewritten. A holiday on which the futures traded 100 minutes or more of the cash hours is a trading day of the chain, as in every earlier wave |
| §2 a full day | `Ctx.full` | P(16:00) exists by the five-minute rule |
| §2 P(T) | wave forty's `Prices.at` | its own function; no line asks for 18:00 itself, so its rule for the reopening is never used |
| §2 the contract of a price | `Ctx.P`, `Ctx.Q`, `Ctx.ret` | a piece that begins on the day before takes that day's price on the contract of the day it ends. A daily piece is the chain's return, on the contract the chain takes it from; its first price is C(t) ÷ (1 + r(t)) |
| §2 s, the normal size | wave twenty-seven's `daily_vol`; `normal_sizes` | the last 20 values that exist, in time order; for an index, in the order of its file |
| §2 the fifths | `fifth` | strict: a value equal to another counts for neither side |
| §2 I(t), its change, a high | `iv_before`, `iv_moves`, `iv_highs` | wave thirty-four's `read_iv` reads the three files; a change exists when the value before it is dated no more than 5 calendar days earlier; a high is strictly above each of the 19 before it |
| §2 R and F | `forecasts`, wave thirty-four's `cash_range` and `ols` | the rows of the fit are the eligible sessions with 22 eligible sessions before them; a year's fit is over the rows dated before it and needs 200; F(t) is that fit on the means of the last 1, 5 and 22 sessions up to and including t |
| §2 the events | wave thirty-four's `read_events`; `Ctx.events_of` | **an event dated after the last trading day read is not used:** the days around it cannot be seen |
| §2 the holidays | `easter`, `holidays`, `listed_holidays` | Easter by the Gregorian reckoning; a holiday dated after the last trading day read is not used |
| §3 line 1 | `line01` | the history of the gap is the days that have both the index and the forecast |
| §3 lines 2, 7, 13 | `line02`, `line07`, `line13`, `_of_other` | another market's night or weekend counts only when its day before is the traded market's own; its normal size is over its own earlier ones, that condition aside. Line 13's own weekends are the market's Mondays after a Friday on which the quantity exists, full days or not |
| §3 line 3 | `line03` | RTY's morning of the same date; its normal size over RTY's own 20 earlier mornings |
| §3 line 8 | `line08` | the weeks are calendar weeks; a leg holds the trading days of the files that fall in it |
| §3 line 9 | `line09` | **ES's return is used only when ES's day before is the market's own day before.** Otherwise the two returns cover different days and d does not exist that day. The registration writes d(t) with both returns over one day; where a file has a hole they are not, and this says what is done then |
| §3 line 11 | `line11`, `_stretches` | the spread's history is every date that has both indices; a day's side is that of the latest signal among the five trading days before it; a day whose side differs from the day before opens a new stretch at 09:30 |
| §3 lines 16 and 22 | `_held`, `_stretches` | the days held are the trading days after each signal, joined; a signal on the last held day keeps the stretch running without a new opening |
| §3 line 14 | `line14` | L is the last trading day dated before the holiday, whether the futures traded on the holiday or not |
| §3 line 19 | `line19`, `second_saturday_before` | the Saturday is counted back from the decision day, which gives the Saturday of the policy for a meeting that begins the day before |
| §3 line 25 | `line25` | the eve is the last trading day dated before the event day, whether the event day is a trading day or not |
| §4 pieces and trades | `measure`, `_ends` | two pieces join when the first ends at the price the second begins at and the side is the same; a trade none of whose pieces has a return is no trade; a trade's half is that of its first piece, with or without a return |
| §4 x and b | `measure`, `Ctx.bench` | b is worked out for each market, half and kind of piece over every trading day that has that piece's return and an s; a report keeps six decimals |
| §4 the statistic | wave twenty-eight's `stats` | unchanged |
| §5 the gates | `gates`, `holiday_check`, `load_beside`, `load_prices` | the files beside and the prices are looked at first, so that a missing one stops before a bar is read; then gates 1, 2 and 3; then the holidays. A stop records nothing |
| §6 the verdicts | `decide` | a line's trades in a half are summed over its markets; p is one-sided; a line that is TOO FEW, or has fewer than three weeks, has no p and counts among the twenty-five; "above 0" is strictly above; a market without a piece is not above 0 |
| §9 once | `main`, `_main_decide`, `run_prices`, `reads`, `record` | a prices read keeps only the day's quantities the lines draw on (the night, the weekend, the morning, the daily return) and computes no line; a market is read only when the ledger holds the prices reads it needs; the report is written, then the read is recorded, then the text is shown; `--decide` alone computes nothing and `--final` decides; after the decision nothing is read |

**Against deliberate breaks, before any bar was read.** The suite was
run against 109 deliberate breaks of the tool, one at a time, in a
complete copy of the repository: a wrong clock time, a size or a count
off by one, a side reversed, a condition of a line or of the verdict
removed, a gate switched off, a second read allowed. At the first run
106 were caught and three were not: line 1 taking the bottom fifth of
its ranking as well as the top; line 18 trading at nine tenths of its
normal size; and line 16 firing on any one of the three indices, which
the run first recorded as caught because its harness had reused the
compiled file of the break before it. Eight more were caught only
where the suite compares a number or a printed line with this file's.
The suite now holds a case of the behaviour itself for each of the
eleven, and the harness was corrected. The runs against the suite as
it stands are recorded in the manifest (Amendment 88). Nothing
registered changed.

**Dry run, on synthetic data only.** Eight markets were written as
synthetic exports with two effects planted in them: a push from 15:52
into the close the way of the two minutes before, and a first hour
that follows bitcoin's night. The seven prices reads, the three market
reads and the decision ran end to end through the command. Lines 17
and 7 passed over the twenty-five, as they must on such a tape. This
shows that the code does what this file says; it says nothing about
the market.
