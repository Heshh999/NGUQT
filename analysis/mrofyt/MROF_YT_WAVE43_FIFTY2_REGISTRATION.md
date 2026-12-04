# MROF_YT_WAVE43_FIFTY2_REGISTRATION.md — the second batch of the fifty, nineteen lines on NQ, ES and RTY

**Status: FROZEN on 2026-12-04, before its tool was written and before
any of its nineteen lines was computed on any bar of any market by
anything in this repository.** What had been seen beforehand is listed
in §0.

**THIS PROJECT DOES NOT AUTHORIZE LIVE TRADING.** Everything below is
read-only research on historical bars and public files. No order is
placed.

---

## 0. Where this comes from, and what was already seen

`docs/MROF_NQ_FIFTY_OWN_STRATEGIES.md` (Amendment 85) sets down fifty
rules for NQ, each from a reason, with its odds given beforehand.
Wave forty-two fixed the first twenty-five. This file takes **batch
two**, lines 26 to 50, and fixes each one that can be run exactly:
the clock times, the sizes, the side, the costs and the test. Where
the sketch left a choice open, the choice is made here, before a bar
is read for it. The reasons stay in the sketch and are not repeated.

**Six lines cannot be run, and are left out before anything is
computed** (§1). None is left out for a result.

**Batch one held no kind of reason.** The sketch says batch two is
shaped by which kinds held in batch one, never by changing a number
in a line that failed. None held, so nothing is added and nothing is
moved: the nineteen are the sketch's, fixed exactly.

**Seen beforehand:** every report of waves twenty-four to forty-two:
A, B, E and their changes on NQ, ES and RTY, by half and by year; the
range forecasts on the three; A, B, the thirteen clock lines and E on
eight other markets; and **the three market reports of wave
forty-two**, read on 2026-12-04 for batch one. Wave forty-two's
decision had not been made when this file was frozen; it follows from
those reports with nothing left to choose, and no line of batch one
passes it.

**Not seen:** any of the nineteen lines, on any market. Batch one set
NQ, ES and RTY's returns against announcements, holidays, expiry
weeks, the options indices and the nights of the yen, gold, copper,
crude oil and bitcoin. Where a line here is near one of those, §3
says so.

**Kin to ideas that failed here,** as the sketch says of each, and now
also to batch one: line 33 (bitcoin's night, line 7, did not pass);
lines 31 and 32 (the macro vote, line 2, did not pass); lines 41 and
48 (the first reaction, line 10, went the wrong way on all three);
line 42 (daily direction from NQ's own bars failed); lines 44 and 50
(the night against the day failed three times); line 47 (the opening
range failed); line 49 (volume and close-location rules failed). Their
odds are lower for it.

## 1. The markets, the costs, the files, and the six left out

**Traded:** NQ, ES and RTY, each on its own one-minute exports, under
wave twenty-five's costs, as in wave forty-two: a round trip of 0.50
points on NQ, 0.35 on ES and 0.20 on RTY.

**Read for their prices only:** ES and RTY (for lines 45 and 46), the
euro (6E) and the yen (6J) (lines 32 and 37), copper (HG) and gold
(GC) (line 31), and bitcoin (BTC) (line 33), under wave twenty-eight's
day sessions for the five that are not stock indices. No line trades
them here.

**Beside the bars:** the operator's events file, as wave thirty-four
reads it, and **FRED's daily file of the ten-year Treasury yield**
(`DGS10`), as it is downloaded: a first line `observation_date,DGS10`
(or `DATE,DGS10`), then one line a day, a day without a value written
with an empty value or a `.`.

**Left out, with the reason:**

| line | why it cannot be run |
| --- | --- |
| 26 credit leads | FRED keeps three years of the high-yield spread from April 2026; the full history is licensed from its owner |
| 28 the hedged crowd | the exchange's daily put–call file is not to hand |
| 29 Treasury auction afternoons | the auctions' dates and times are not to hand |
| 34 the financing gauge | the operator's NQ exports hold a contract from about the time it becomes the front one, so the next contract's price is missing on most days |
| 35 the ten o'clock numbers | the reports' dates are not to hand |
| 36 the crowded short | the weekly positioning file is not to hand |

None of the six is moved to another wave by this file.

## 2. Days, prices and words

**Wave forty-two's §2 holds here unchanged:** a trading day, the
chain and the front contract; a full day; C(t), r(t) and P(T); every
price of a piece taken on the front contract of the day the piece
ends; s(t); the normal size; the top and bottom fifth of the last 250;
the events; the holidays, with the two days of mourning; the third
Friday. And:

- **The top tenth of the last 250:** greater than at least 225 of the
  250 values before it. **The top quarter of the last 52:** greater
  than at least 39 of the 52 values before it. With fewer before it,
  neither.
- **A market's level** L(t) is the product of (1 + r) over its chain
  up to t, so that L(t) over L(u), less one, is its return from the
  close of u to the close of t, one contract a day. **Its 5-day
  return on t** is L(t) over L five of its trading days before, less
  one.
- **Another market's quantity on t** is the one of its trading day
  dated t; where it is worked out from the day before, that day must
  be the traded market's t−1 (as wave forty-two's line 2).
- **Held for n days after t:** from P(09:30) of t+1 to the close of
  t+n, on the traded market's trading days. A later such day inside
  the n starts the count again, with its own side where the line has
  two. **The day t of a line** is always a trading day of the traded
  market.
- **The yield's change on t** is the ten-year yield dated t less the
  value before it in the file, which must be dated no more than 5
  calendar days earlier.
- **Summer time.** The United States is on summer time from the
  second Sunday of March to the day before the first Sunday of
  November; the United Kingdom from the last Sunday of March to the
  day before the last Sunday of October.

## 3. The nineteen lines

The number and the name are the sketch's. Each line runs on NQ, ES
and RTY, each with its own prices, unless it says otherwise. A clock
time without a day is on t.

**27. Stocks and bonds fall together.** On a day t when r(t) is
below minus s(t) and the yield's change on t is in the top tenth of
the last 250 changes: short, held for 2 days after t.

**30. The megacap fortnight.** *On NQ alone.* For each January,
April, July and October, with M its fourth Monday: long over the ten
trading days dated from M on, from P(09:30) of the first to the close
of the tenth.

**31. The copper–gold tilt.** k(t) is copper's 5-day return on t less
gold's, on the days that are trading days of both. When k(t) is in
the top fifth of the last 250 values of k: long, held for 5 days
after t; in the bottom fifth: short, held for 5 days after t.

**32. The dollar's week.** On a day that is a trading day of the euro
and of the yen: the dollar rose when each one's 5-day return is below
minus its normal size (over its own 20 earlier 5-day returns), and
fell when each is above its normal size. Rose: short, held for 5 days
after t. Fell: long, held for 5 days after t.

**33. Bitcoin's month.** For each trading day t, with b bitcoin's
last trading day dated on or before t−1: long over the daily piece of
t when bitcoin's level on b is above its level 20 of its trading days
before b.

**37. The yen alarm.** The yen's night on t is its P(09:25) over its
P(16:00) of its trading day before, less one, that day being the
traded market's t−1. When it is above twice its normal size (over the
yen's 20 earlier nights), on a full day: short from the first of
P(10:05), P(10:10), … P(15:00), every five minutes, that is above
P(10:00), to P(16:00). None above: no trade.

**38. The volatility echo.** For a day k with |r(k)| above three times
s(k): long over the trading days k+21, k+22 and k+23, from P(09:30)
of k+21 to the close of k+23.

**39. Weekend risk.** For a Friday f that is a full day, on f's front
contract: W(f) is the highest less the lowest one-minute close of the
bars that start from 09:30 to 15:59 on the week's trading days before
f and from 09:30 to 14:59 on f, over P(09:30) of the week's first
trading day (the week is Monday to Friday). W(f) exists when each of
those trading days has such bars on f's front contract. When W(f) is
in the top quarter of the last 52 values of W: short from P(15:00) to
P(16:00) on f.

**40. After the expiry print.** On a third Friday that is a full day:
against the way of P(09:35) less P(09:15), from P(09:35) to P(10:30).

**41. The week after a big number.** For a CPI or payroll day d that
is a trading day, with |r(d)| above one and a half times s(d): the
way of r(d), held for 5 days after d.

**42. Smart money flow.** f(t) is P(10:00) over P(09:30), less one;
l(t) is P(16:00) over P(15:00), less one. On a full day t when f(t)
and l(t) are of opposite signs and |l(t)| is greater than |f(t)|, with
t+1 a full day: the way of l(t), from P(09:30) to P(16:00) on t+1.

**43. The European close turn.** E(t) is 12:30 on a day when the
United States is on summer time and the United Kingdom is not, and
11:30 on every other day. m(t) is P(E(t)) over P(09:30), less one.
When |m(t)| is above its normal size (over the 20 earlier values of
m), on a full day: against it, from P(E(t)) to P(13:00). Days on which
London is closed are not taken out.

**44. The Sunday gap.** On a Monday t that is a full day, with t−1
the Friday three days before: g(t) is P(18:05 of the evening before
t) over P(16:00) of t−1, less one. When |g(t)| is above half of s(t):
against it, from P(18:05 of the evening before t) to P(09:30).

**45. Window dressing.** *On NQ alone, against ES and RTY.* For each
calendar quarter, with q1, q2 and q3 NQ's last three trading days
dated in it and e NQ's trading day before q1: when NQ's return from
the close of its last trading day dated in the quarter before to the
close of e is above ES's and above RTY's over the same two days (each
day a trading day of each): long from the close of e to the close of
q3. A quarter counts when its last calendar day is no later than the
last trading day of the files.

**46. The narrow market.** *On NQ and on ES, each against RTY.* On a
day t that is a trading day of both: when RTY's level on t is below
each of its 19 values before it, and the traded market's level on t
is at least 0.97 times its highest over its 20 trading days up to and
including t: short, held for 5 days after t.

**47. After a holiday.** For each holiday h (the ten, and the two
days of mourning), with A the first trading day dated after h, when A
is a full day: the way of P(10:00) less P(09:30), from P(10:00) to
P(12:00) on A.

**48. Shrugged off.** On CPI and payroll days that are full days: when
P(08:35) is below P(08:30) and P(10:30) is above P(08:30), long from
P(10:30) to P(16:00); when P(08:35) is above P(08:30) and P(10:30) is
below P(08:30), short from P(10:30) to P(16:00).

**49. Absorption days.** V(t) is the volume of the one-minute bars
that start from 09:30 to 15:59 on t, on t's front contract; A(t) is
their closes weighted by their volumes. On a full day t, when V(t) is
in the top fifth of the last 250 values of V and t+1 is a full day:
when r(t) is below 0 and P(16:00) is above A(t), long from P(09:30) to
P(16:00) on t+1; when r(t) is above 0 and P(16:00) is below A(t),
short from P(09:30) to P(16:00) on t+1.

**50. The night against the day.** n(t) is P(09:30) over P(16:00) of
t−1, less one; d(t) is P(16:00) over P(09:30), less one. When on t−2,
t−1 and t, three trading days in a row and each a full day, n is above
0 and d below 0: short from P(09:30) to P(16:00) on t+1, a full day.
When n is below 0 and d above 0 on all three: long.

"The way of" a quantity is long when it is above 0 and short when
below; at 0 there is no trade. "Against" is the reverse.

## 4. What is measured

**Wave forty-two's §4 holds here unchanged:** trades and their
pieces (clock, daily and opening pieces); pieces of one line that
join, on the same side, are one trade; a piece belongs to the trading
day on which it ends; for each piece with a return and an s,

**x = (σ·g − c) ÷ s − σ·b**

with c the round trip over the piece's first price on the first piece
of its trade that has a return, and b holding it anyway, the mean of
g ÷ s over every trading day of the piece's half on which the same
piece has a return and an s; a line's series on a market; its pooled
series by ISO week over its markets; wave twenty-eight's statistic;
the halves to 2020-12-31 and from 2021-01-01.

Lines 30, 33 and 45 are long while they hold and are judged, like
every line, over holding it anyway.

## 5. Data gates (each market, before anything is computed)

Wave forty-two's gates 1 to 4 hold unchanged: the time stamps, no
hole unless read with `--gaps-ok` (Amendments 67 and 70), 750 trading
days or more, and none of the holidays a full day in the files of a
traded market. **Gate 5, the files beside:** a traded market's read
needs the events file reaching to 2026-06 or later, the ten-year
yield's file holding a value dated 2026-06-01 or later and one dated
before the market's first trading day, and the prices of every market
its lines draw on.

The gate of the minute reader stands: sessions from 2026-07-01 are not
read by this wave.

## 6. The verdicts

**A line with fewer than 40 trades in either half,** over its markets
together, is TOO FEW.

**The nineteen lines are judged together.** Over the p's of their
pooled series, Benjamini and Hochberg at 10 %. A line that is TOO FEW
counts among the nineteen and is not kept.

**A line PASSES** when all four hold:

- it is kept by that rule;
- its pooled mean is above 0 in each half;
- its pooled mean is above 0 with every cost doubled;
- its mean is above 0 on each market it runs on, taken alone.

**The decision is made once,** on the three market reports together.
It needs all three.

**A line that does not pass is dropped.** No variant of it is tried on
these bars: no other time, size, count of days, side, market or
condition. Lines 30 and 45 have no second market; their pass, if it
comes, rests on NQ's ten years alone and is to be read so.

## 7. What a pass leads to

Wave forty-two's §7 holds unchanged: a second look, made once, on the
line's markets' sessions from **2026-07-01 to 2026-11-13** under wave
twenty-five's table (only COLLAPSED drops a line), then the forward
record on sessions from 2026-11-16, with no orders, at dates fixed in
a later file. Nothing trades.

## 8. Reported beside, never judged

For each line and market: its trades, its pieces, its pieces without
a return; its mean x, its weekly t, its halves and its mean with
costs doubled; a trade's result in basis points before and after
costs; the same by calendar year. For each line pooled: the same, and
the trades of each half.

## 9. Reads

- **The prices of the other markets.** ES, RTY, 6E, 6J, GC, HG and
  BTC are each read once for the prices the lines draw on. No line is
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
summary" means the page could not be opened from here and was read in
a search service's summary of it.

| fact | source | how |
| --- | --- | --- |
| the ten-year yield is interpolated by the Treasury from its daily curve, which rests on closing bid yields; the Fed posts H.15 daily at 16:15 | Federal Reserve Board, H.15 release page | read |
| the curve's input prices are taken at about 15:30 each business day, and the Treasury usually posts the day's rates by 18:00 | U.S. Treasury, interest rate statistics and yield curve methodology | in summary |
| FRED's ten-year file starts in 1962, its first line is `observation_date,DGS10`, and a day without a value is written with an empty value | FRED, the file itself | read |
| FRED keeps three years of the high-yield spread from April 2026, and the series is licensed | FRED, the series page | read |
| the monthly options on the Nasdaq-100, the S&P 500 and the Russell 2000 expire on the third Friday and settle on a value worked out from the opening prices of the shares that day; when the exchange is closed that Friday, on the business day before | Nasdaq's NDX fact sheet; Cboe's SPX and RUT specifications | in summary |
| London's closing auction runs from 16:30 London time, its match at 16:35 | London Stock Exchange notice | in summary |
| American summer time from the second Sunday of March to the first Sunday of November, since 2007 | NIST; U.S. Naval Observatory; 15 U.S.C. 260a | in summary |
| British summer time from the last Sunday of March to the last Sunday of October | gov.uk | in summary |
| the operator's NQ exports hold a contract from about the time it becomes the front one | an export of the June 2019 contract the operator sent | read |

Lines 31, 32, 33 and 37 use the other markets' own day sessions,
which end by 16:00 New York time. The ten-year yield of t is known
before the open of t+1, when line 27 first trades.

## Explicitly NOT registered

- any other time, size, count of days, threshold or side for a line
- the six lines left out (§1), and the nine ideas the sketch left out
- a line on a market this file does not give it
- the lines combined, weighted or switched on by one another, or with
  batch one's
- sizes, stops, budgets or contract counts on an account
- the second look and the forward record themselves (§7): later files
- order flow, machine-learned models
- live, paper or simulated order placement

## Expected beforehand (written 2026-12-04, before anything was computed)

The sketch's odds were for a test it only outlined. Batch one, with
the same test and odds that added to two lines, passed none: those
odds were too generous, and the odds here are about half the
sketch's.

| line | odds | line | odds |
| --- | --- | --- | --- |
| 27 stocks and bonds fall together | 1 in 30 | 42 smart money flow | 1 in 60 |
| 30 the megacap fortnight | 1 in 40 | 43 the European close turn | 1 in 50 |
| 31 the copper–gold tilt | 1 in 50 | 44 the Sunday gap | 1 in 60 |
| 32 the dollar's week | 1 in 40 | 45 window dressing | 1 in 60 |
| 33 bitcoin's month | 1 in 50 | 46 the narrow market | 1 in 60 |
| 37 the yen alarm | 1 in 50 | 47 after a holiday | 1 in 60 |
| 38 the volatility echo | 1 in 50 | 48 shrugged off | 1 in 60 |
| 39 weekend risk | 1 in 50 | 49 absorption days | 1 in 60 |
| 40 after the expiry print | 1 in 50 | 50 the night against the day | 1 in 60 |
| 41 the week after a big number | 1 in 60 | | |

Together: about a third of a line. No line passing: about two chances
in three.

- **Most likely to pass,** for what that is worth: 27, 30 and 32.
- **Many lines trade rarely** (27, 30, 38, 40, 41, 45, 46, 47, 48) and
  can pass only with a large effect: ten years hold a few dozen to a
  hundred or two of their cases a market.
- **Luck.** With nothing real in any of the nineteen, the rule lets a
  line through at most about one time in ten.

## Implementation record — 2026-12-04

`mrofyt_fifty43.py`, `tests_mrofyt_fifty43.py` (39 tests), written
against this file after it was frozen (commit e5a5b63) and before any
of its lines was computed on a bar of any market; verified on
hand-built days, fabricated series and synthetic exports, never on
market evidence. Nothing above this line was changed.

| registered | implemented as | precision |
| --- | --- | --- |
| §1, §2, §4 the words of wave forty-two | `mrofyt_fifty42.py`, imported unchanged: `Ctx`, `measure`, `_stretches`, `_daily`, `normal_sizes`, `fifth`, `listed_holidays`, `third_friday`, `gates`, `holiday_check` | nothing is copied or rewritten; wave forty-two's implementation record holds for them |
| §2 P(T) at this wave's clock times | `Ctx` | wave forty-two's prices at its own times, and this wave's computed the same way, by wave forty's `Prices.at` |
| §2 the top tenth, the top quarter | `top_of` | strict: a value equal to another is not below it |
| §2 a level, a 5-day return | `levels`, `returns_n` | over the market's own records in date order; a record without a return keeps the level; a 5-day return needs five of the market's own days before it |
| §2 summer time, E(t) | `us_summer`, `uk_summer`, `london_close` | by date: a day from the Sunday that starts summer time to the Saturday before the Sunday that ends it |
| §2 the yield's change | `read_yield`, `yield_changes` | the file's dated values in date order, a day without a value left out; a change needs the value before it dated no more than 5 calendar days earlier |
| §3 line 27 | `line27`, `held` | the history of the changes is every change in the file, on a trading day or not |
| §3 lines 31 and 32 | `line31`, `line32`, `_on_market` | the history is every date that is a trading day of both other markets; a flag acts only on the traded market's trading day of that date. A normal 5-day size is over the currency's own 20 earlier 5-day returns |
| §3 line 33 | `line33` | b's twenty days are bitcoin's own trading days |
| §3 line 37 | `line37` | each five-minute price is P(T) of that time; the yen's normal night is over its own 20 earlier nights, the day-before condition aside |
| §3 line 39 | `line39`, `week_range` | the week is the calendar week Monday to Friday; the minutes are the one-minute closes of the bars on f's front contract; the history is the W of earlier Fridays on which W exists |
| §3 line 43 | `line43` | b of each of the two pieces (from 11:30 and from 12:30 to 13:00) is over every trading day of the half on which that same piece has a return, as §4 says, whatever that day's E(t) |
| §3 line 45 | `line45`, `quarter_end` | the quarter before's last close is NQ's trading day before the quarter's first trading day in the files; ES's and RTY's returns need both those dates as their own trading days |
| §3 line 46 | `line46` | RTY's 19 days are its own trading days, the market's 20 its own |
| §3 line 47 | `line47` | a holiday dated before the files' first trading day or after their last is not used |
| §3 line 49 | `line49`, `day_volume` | V and A from the bars' own volumes; a day whose bars in those minutes carry no volume has no V and does not enter the history |
| §3 line 50 | `line50`, `_night_day` | n(t) takes P(16:00) of t−1 on t's contract |
| §5 gate 5 | `load_beside`, `load_prices`, `run_market` | the events file must hold CPI and payroll days from 2026-06 on, the only kinds these lines use; the yield's file is checked for its last value before a bar is read and for its first once the market's first trading day is known |
| §6 the verdicts | `decide` | as wave forty-two's, over nineteen |
| §9 once | `main`, `_main_decide`, `run_prices`, `reads`, `record` | a prices read keeps the night and the daily return and computes no line; this wave's entries carry its own version and are told apart from wave forty-two's |

**Against deliberate breaks, before any bar was read.** The suite was
run against 135 deliberate breaks of the tool, one at a time, in a
complete copy of the repository: a wrong clock time, a size, a count
or a threshold changed, a side reversed, a condition of a line or of
the verdict removed, a gate switched off, a second read allowed. At
the first run 122 were caught and 13 were not, and nine more were
caught only where the suite compares a number with the registration's.
Two of these breaks change nothing the tool does, and no case of
behaviour can catch them: the five-minute search beginning at 10:00
itself, which can never find a price above 10:00's, and line 50's full
day asked for twice. For each of the other twenty the suite now holds
a case of the behaviour itself. All 135 were then run against the
suite as it stands: 134 were caught, 130 by a check that fails and
four because the suite itself stops with an error under the break; the
one not caught is line 50's full day asked for twice. Of the 134, only
the five-minute search beginning at 10:00 is caught by the comparison
of a number alone; every other is caught by a case of the behaviour or
by the stop. The run is recorded in the manifest (Amendment 90).
Nothing registered changed.

**Dry run, on synthetic data only.** Eight markets were written as
synthetic exports with one effect planted in them: from London's close
to 13:00 the price is pulled back toward its 09:30 level. The seven
prices reads, the three market reads and the decision ran end to end
through the command. The ten read lines of the steps were pasted as
written and then pasted again: every line of the second paste was
refused and the reports of the first were kept. The decision was
shown, made once and refused a second time, and a read after it was
refused. The one effect planted in the tape, a turn at London's close,
passed as line 43, and no other line did. This shows that the code
does what this file says; it says nothing about the market.
