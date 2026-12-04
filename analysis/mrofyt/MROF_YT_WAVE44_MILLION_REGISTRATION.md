# MROF_YT_WAVE44_MILLION_REGISTRATION.md — a million rules from one frozen menu, and the luck of a million taken out

**Status: FROZEN on 2026-12-04, before its tool was written and before
any rule of its menu was computed on any bar of any market by anything
in this repository.** What had been seen beforehand is listed in §0.

**THIS PROJECT DOES NOT AUTHORIZE LIVE TRADING.** Everything below is
read-only research on historical bars and public files. No order is
placed.

---

## 0. Where this comes from, and what was already seen

The operator asked for a million different rules for NQ, tested so
that none gets through by luck, and named what would earn attention:
a rule with 1,000 trades that is positive in eight years or more.

That alone does not keep luck out. Of a million rules with nothing
real in any, about one in eighteen is positive in eight of ten years
by chance, and the best of them shows a t of about five. So the
operator's two conditions are kept as requirements (§7), and in front
of them stands a test built for a million tries (§5).

**The million are a menu, not a choice.** They are every pairing this
file allows of 67 measured quantities and eight calendar states with
92 stretches of holding and two sides: 1,074,712 rules (§3). No rule
is picked by hand, before or after.

**Seen beforehand:** every report of waves twenty-four to forty-three
on NQ, ES and RTY: A, B, E and their changes; the range forecasts; the
forty-four lines of the fifty (waves forty-two and forty-three), by
market, half and year. Wave forty-three's decision had not been made
when this file was frozen; it follows from its three reports, and
passes nothing. The writer of this file therefore knows where some
rules of the menu will look good and where they will look bad on
these bars. The menu is not built around any of that. It takes every
quantity with every stretch on both sides, and the test of §5 charges
for all of them.

**Not seen:** any rule of the menu as such, on any market. One timing
trial of bit arithmetic was made on random numbers, with no market
data, to see that the test of §5 can be run on the operator's PC.

## 1. The markets, the costs and the files

**The rules are found on NQ.** The test of §5 is made on NQ's bars
alone. **ES and RTY confirm:** a rule that stands on NQ is then run,
unchanged, on each of them with its own bars and its own options
index (§7).

**Costs** are wave twenty-five's, as in waves forty-two and
forty-three: a round trip of 0.50 points on NQ, 0.35 on ES and 0.20
on RTY. Every trade pays one round trip.

**Read for their prices only:** the euro (6E), the yen (6J), gold
(GC), copper (HG), crude oil (CL) and bitcoin (BTC), under wave
twenty-eight's day sessions. No rule trades them.

**Beside the bars:** FRED's daily files of VXN, VIX and RVX (the index
of NQ is VXN, of ES VIX, of RTY RVX), FRED's daily file of the
ten-year Treasury yield (`DGS10`) as wave forty-three reads it, and
the operator's events file.

## 2. Days, prices and words

**Wave forty-two's §2 holds here unchanged:** a trading day, the
chain and the front contract; a full day; C(t), r(t) and P(T); s(t);
the events; I(t) and its change. And wave forty-three's: a market's
level L(t), the yield's change, another market's quantity on t. And:

- **t−1** is the market's trading day before t. **Q(T)** is the price
  at clock time T of t−1 taken on t's front contract (as the pieces of
  wave forty-two that begin on the day before). A quantity worked out
  on t−1 takes its prices on t−1's own front contract.
- **The clock** of the day is the fourteen times 09:30, 10:00, 10:30
  and so on every half hour to 16:00. **18:05** is 18:05 of the
  evening before t, which lies in t's session.
- **H and Lo to T** on a day are the highest and the lowest one-minute
  close of the bars that start from 09:30 to one minute before T, on
  that day's front contract. **V to T** is the volume of those bars.
  Without such a bar there is none.
- **The last 250** of a quantity on t are its values on the 250
  trading days of the market before t on which it exists. With fewer
  than 250 there is no state on t (§3).

## 3. The menu

### 3.1 The quantities

Each quantity is known at a time: **E**, by 18:05 of the evening
before t; **M**, by 09:25 on t; or a clock time T on t.

**Known the evening before (27):**

| name | what it is |
| --- | --- |
| `r1` | r(t−1) |
| `r5`, `r20`, `r60` | L(t−1) over L 5, 20 or 60 trading days before t−1, less one |
| `dd` | L(t−1) over the highest L of the 20 trading days up to and including t−1, less one |
| `absr` | the size of r(t−1) over s(t−1) |
| `s` | s(t) |
| `day1` | P(16:00) over P(09:30), less one, on t−1 |
| `first1` | P(10:30) over P(09:30), less one, on t−1 |
| `last1` | P(16:00) over P(15:00), less one, on t−1 |
| `rng1` | H less Lo to 16:00, over P(09:30), on t−1 |
| `loc1` | P(16:00) less Lo, over H less Lo, to 16:00 on t−1; none when H equals Lo |
| `vol1` | V to 16:00 on t−1 over the mean of V to 16:00 on the 20 trading days before t−1 that have one |
| `night1` | P(09:25) of t−1 over the price at 16:00 of the trading day before t−1 taken on t−1's contract, less one |
| `mtd` | L(t−1) over L of the last trading day dated in a calendar month before that of t−1, less one |
| `iv` | I(t−1), the market's own index dated t−1 |
| `div` | the log change of I on t−1 (wave forty-two's v) |
| `ivt` | I(t−1) over the mean of the 20 values before it in its file |
| `ivr` | I(t−1) over s(t) |
| `ivx` | I(t−1) over the mean of VXN, VIX and RVX, each dated t−1 |
| `o6E`, `o6J`, `oGC`, `oHG`, `oCL`, `oBTC` | that market's r on its trading day dated t−1 |
| `after` | P(18:05) over Q(16:00), less one |

**Known by 09:25 (13):**

| name | what it is |
| --- | --- |
| `night` | P(09:25) over Q(16:00), less one |
| `part1` | P(03:00) over P(18:05), less one |
| `part2` | P(09:25) over P(03:00), less one |
| `pre` | P(09:25) over P(08:25), less one |
| `nrng` | the highest less the lowest one-minute close of the bars of t's session that start from 18:00 of the evening before to 09:24, on t's contract, over P(09:25) |
| `n6E`, `n6J`, `nGC`, `nHG`, `nCL`, `nBTC` | that market's night on t: its P(09:25) over its P(16:00) of its trading day before, less one, that day being the traded market's t−1 |
| `dy1` | the ten-year yield's change dated t−1 |
| `ytr` | the yield dated t−1 less the mean of the 20 values before it in its file |

**Known at a clock time T on t (27):**

| names | T | what it is |
| --- | --- | --- |
| `m1000`, `m1030`, `m1100`, `m1200`, `m1300`, `m1400`, `m1500` | the time in the name | P(T) over P(09:30), less one |
| `h1100`, `h1200`, `h1300`, `h1400`, `h1500` | the time in the name | P(T) over P(one hour before T), less one |
| `c1000`, `c1100`, `c1200`, `c1300`, `c1400`, `c1500` | the time in the name | P(T) over Q(16:00), less one |
| `g1030`, `g1200`, `g1400` | the time in the name | H less Lo to T, over P(09:30) |
| `k1030`, `k1200`, `k1400` | the time in the name | P(T) less Lo, over H less Lo, to T; none when H equals Lo |
| `w1030`, `w1200`, `w1400` | the time in the name | V to T over the mean of V to T on the 20 trading days before t that have one |

### 3.2 The states

**Of a quantity on t,** against its last 250:

| state | when |
| --- | --- |
| `A` | greater than at least 126 of them |
| `B` | smaller than at least 126 of them |
| `NL` | not smaller than at least 188 of them: not in the bottom quarter |
| `NH` | not greater than at least 188 of them: not in the top quarter |

**Of the calendar** (each known the evening before): `notMon`,
`notTue`, `notWed`, `notThu`, `notFri` (t is not that weekday);
`notEvent` (t is not a day of a Fed decision, CPI or payrolls);
`firstHalf` (t is dated the 1st to the 15th) and `secondHalf` (the
16th on).

### 3.3 A rule

**A condition** is one of:

1. one state of one quantity (67 × 4);
2. one calendar state (8);
3. `NL` or `NH` of one quantity together with `NL` or `NH` of another
   quantity (2,211 pairs × 4);
4. one of the six `not` calendar states together with `NL` or `NH` of
   one quantity (6 × 134).

That is 9,924 conditions.

**A stretch** is from P(a) to P(b) for two times a before b of the
clock (91 stretches), or from P(18:05) to P(09:30) (the evening
stretch). A condition may be used with a stretch of the clock only
when a is at or after the time each of its quantities is known (09:30
for E and M); with the evening stretch only when each of its
quantities is known the evening before. The calendar is.

**A side** is long or short.

**A rule** is a condition, a stretch it may be used with, and a side.
There are **1,074,712**. A rule trades on every full day t on which
its condition holds: it holds its side over its stretch.

## 4. What is measured

**Wave forty-two's §4, for one stretch a trade:** for each trade with
a return and an s,

**x = (σ·g − c) ÷ s − σ·b**

with g the stretch's return, σ the side, c the round trip over the
stretch's first price, s the day's s, and b holding it anyway: the
mean of g ÷ s over every trading day of the trade's half on which the
stretch has a return and an s. The halves are to 2020-12-31 and from
2021-01-01.

**x is kept in 256ths:** rounded to the nearest 1/256 (a half goes
up), and held within 4,095/256 either way.

**A rule's t** is the mean of its x over the standard error of that
mean: with n trades, S the sum of x and Q the sum of its squares,
t = S ÷ √((Q − S²÷n) · n÷(n−1)). Without two trades, or with no
spread, there is none.

**A rule is eligible** when it has 1,000 trades or more on NQ.

## 5. The luck of a million

**A rotation by k** pairs each condition of day number i of NQ's
trading days with the results of day number i − k, counting round
from the last day to the first. Every rule then trades the wrong
days: what a rule shows under a rotation is luck, with the conditions'
own runs and the results' own runs left as they are.

**Three hundred rotations** are made: with n the number of NQ's
trading days, k = 20 + the whole part of j·(n − 40) ÷ 300, for j from
0 to 299. For each, the largest t among the eligible rules is noted:
**the best that luck did** in that rotation.

**A rule beats luck** when fewer than 15 of the 300 rotations have a
best at or above the rule's own t: its chance of being luck's best is
at most 1 in 20, counted over the whole menu at once.

## 6. Data gates (each market, before anything is computed)

Wave forty-two's gates 1 to 4 hold unchanged: the time stamps, no
hole unless read with `--gaps-ok` (Amendments 67 and 70), 750 trading
days or more, and none of the holidays a full day in the files of NQ,
ES or RTY. **Gate 5, the files beside:** the three index files; the
events file reaching to 2026-06 or later; the yield's file holding a
value dated 2026-06-01 or later and one dated before the market's
first trading day; and the prices of the six other markets.

The gate of the minute reader stands: sessions from 2026-07-01 are not
read by this wave.

## 7. The verdict

**A rule PASSES** when all of these hold:

- it is eligible: 1,000 trades or more on NQ;
- it beats luck (§5);
- on NQ the sum of its x is above 0 in at least eight of the nine
  calendar years 2017 to 2025 (2016 holds almost no trade, since a
  state needs its last 250; a year without a trade is not above 0);
- on NQ its mean x is above 0 in each half;
- on NQ its mean x is above 0 with every cost doubled;
- its mean x is above 0 on ES and on RTY, each alone, the same rule
  on that market's own bars; a market on which it has no trade is not
  above 0.

**The decision is made once,** on the three market reports together.

**A rule that does not pass is dropped.** No variant of it is tried on
these bars. Rules that pass may be near twins of one another; each is
named, and they are read as one finding.

## 8. What a pass leads to

Wave forty-two's §7 holds unchanged: a second look, made once, on the
sessions from **2026-07-01 to 2026-11-13** of NQ, ES and RTY under
wave twenty-five's table (only COLLAPSED drops a rule), then the
forward record on sessions from 2026-11-16, with no orders, at dates
fixed in a later file. Nothing trades.

## 9. Reported beside, never judged

- How many of the 1,074,712 rules are eligible.
- **The census.** For t above 2.0, 2.5, 3.0, 3.5, 4.0, 4.5 and 5.0:
  how many eligible rules show it on NQ, beside the mean and the
  largest count over the 300 rotations. It says whether the menu as a
  whole holds more good-looking rules than luck makes.
- **The fifty best** eligible rules by t on NQ, each with its trades,
  its mean x, its halves, its years, its mean with costs doubled, and
  then its mean x on ES and on RTY.
- The 300 bests of luck, and the level a rule needed.

## 10. Reads

- **The prices of the other markets.** 6E, 6J, GC, HG, CL and BTC are
  each read once for their nights and daily returns. No rule is
  computed by these reads.
- **NQ** is read once: the menu, the rotations, the census and the
  fifty best.
- **ES and RTY** are each read once, after NQ: only the rules NQ's
  report names (those that beat luck, and the fifty best) are computed
  on them.
- Every read is recorded in `MROF_MINUTE_HISTORY_EXPOSURE.json` before
  any result of it is shown.
- The decision of §7 is recorded there, once, with the rules that
  passed.
- Sessions from 2026-07-01 stay unread by this wave.

## Explicitly NOT registered

- any other quantity, state, time, stretch or count than §3's; rules
  of three quantities; rules that hold over more than one session
- a rule chosen, changed or joined with another after its result is
  seen; the other side of a rule that did badly
- models that weigh many quantities at once, machine-learned or not
- sizes, stops, budgets or contract counts on an account
- the second look and the forward record themselves (§8): later files
- order flow
- live, paper or simulated order placement

## Expected beforehand (written 2026-12-04, before anything was computed)

- **The level a rule needs** will lie between a t of 4.3 and 5.0. The
  rules overlap heavily, so luck's best is a little below what a
  million separate tries would give.
- **The best rule on NQ** will show a t between 3.8 and 4.8: about
  what luck's best shows. Nothing this project has measured on these
  bars came near the level needed; E, the best survivor, trades too
  rarely to be in the menu at all.
- **A rule passing:** about one chance in fifteen. Luck alone accounts
  for at most one in twenty of that, and the conditions of §7 take
  most of it away.
- **The census** will show no more good-looking rules than the
  rotations do, or a small excess near a t of 2 to 3, too small to
  pass.
- **If nothing passes,** that is the answer to the question this file
  asks: simple rules of one or two conditions on these ten years hold
  nothing a retail account can show apart from luck. The search by
  rules ends there.

## Implementation record — 2026-12-04

`mrofyt_million44.py`, `tests_mrofyt_million44.py` (36 tests),
written against this file after it was frozen (commit ee2e069) and
before any rule of its menu was computed on a bar of any market;
verified on hand-built days, fabricated tables and synthetic exports,
never on market evidence. Nothing above this line was changed.

| registered | implemented as | precision |
| --- | --- | --- |
| §1, §2 the words of waves forty-two and forty-three | `mrofyt_fifty42.py` and `mrofyt_fifty43.py`, imported unchanged: `Ctx` and its prices, `ret`, `bench`, `gates`, `holiday_check`, `iv_before`, `_of_other`, `levels`, `read_yield`, `yield_changes` | nothing is copied or rewritten; their implementation records hold for them. P(T) at any clock time is wave forty's `Prices.at`: the close of the last one-minute bar that starts in the five minutes before T |
| §2 H, Lo and V to T | `day_scan` | the bars of the day's own front contract that start from 09:30 to one minute before T; their closes and their own volumes |
| §2 the last 250 | `states_of` | the 250 most recent trading days on which the quantity exists, the oldest leaving as a new one comes; a day without a value is passed over and takes no place |
| §3.1 the quantities | `quantities` | each from what is known by its time, and nothing after it. s(t) is wave twenty-seven's, from the daily returns before t. `vol1` and the `w` take the mean over the 20 earlier trading days that have a volume to that time. `div` and `dy1` need the value before dated no more than 5 calendar days earlier, as waves forty-two and forty-three read them. `ivt` and `ytr` take the 20 values before in the file, on trading days or not. An `o` is the other market's own record dated t−1; an `n` needs that market's day before to be the traded market's t−1 |
| §3.2 the states | `states_of`, `calendar` | strict: a value equal to another is neither greater nor smaller than it. The days of a Fed decision, CPI or payrolls are the events file's kinds FOMC, CPI and NFP, as in wave forty-two |
| §3.3 the menu | `conditions`, `known`, `allowed`, `is_condition`, `rule_id`, `parse_rule` | enumerated whole, never sampled: 9,924 conditions, 537,356 pairings of a condition with a stretch it may be used with, two sides. A rule has one name, and a name is refused unless it is a rule of the menu written as the tool writes it |
| §4 x | `Board.outcome`, `keep` | wave forty-two's x of one clock piece; b is over every trading day of the half on which the stretch has a return and an s, full or not; kept as the whole number of 256ths nearest to it, a half going up, within 4,095 either way |
| §4 t, eligible | `t_of`, `planes_of`, `sums`, `sweep`, `find` | the sums S and Q are exact whole numbers, counted from the days' bits; nothing is sampled or approximated, and the suite compares them with plain sums. A rule's trades are NQ's full days with a return and an s on which its condition holds |
| §5 the rotations | `rotate`, `offset`, `luck_bests`, `find` | round NQ's trading days in date order. Under a rotation the eligible rules are the same rules: eligibility is not counted again. A rotation's best is over the rules that then have two trades and some spread. The level is the 15th largest of the 300 bests; a rule beats luck when its t is greater than the level, not when it equals it |
| §5 at once | `luck_bests`, `default_workers` | the rotations may be shared among processes (half the machine's processors, eight at most): the same arithmetic on the same numbers, checked to give what one process gives; what a pool that fails leaves undone is done in one process |
| §6 the gates | `board_of`, `load_beside`, `load_prices`, `run_prices` | the files beside are checked before a bar is read, the yield's first value once the market's first trading day is known; a prices file must be this wave's, a prices report, and that market's |
| §7 the verdict | `detail`, `decide` | a year's sum, a half's mean and the mean with costs doubled must each be greater than 0; a year without a trade is not; the other market's mean must be greater than 0 and exist |
| §9 beside | `find`, `decide`, `text` | the census counts eligible rules with a t greater than each level, on NQ and in each rotation |
| §10 once | `main`, `_main_decide`, `reads`, `record` | this wave's entries carry its own version. The ledger is tried for writing before a read begins, and a read is recorded before its result is shown. ES and RTY compute the rules NQ's report names: those above luck, then the rest of the fifty best |

**Two things the dry run showed about the test itself.** Neither
changes what is registered; both are written here before NQ is read.

- *Luck is measured after costs.* Under a rotation every rule still
  pays its costs, so its t leans below zero, the more so the shorter
  its stretch and the more often it trades. Luck's best of a million
  such rules is therefore lower than a million tries without costs
  would show. The expectation written above for the level (a t of 4.3
  to 5.0) and for the best rule did not allow for this and is probably
  too high. It is left as written and will be set beside what NQ
  shows. A rule passes or not by the rotations, not by that
  expectation.
- *The first few rotations show more than luck.* A rotation by k pairs
  a day's condition with the results of k days before. The returns
  over 20 and 60 days, the drop from the 20-day high and the month to
  date contain those results while k is no more than their own length,
  so the rotations by 20 to about 60 days (the first five of the 300)
  can show a best that luck alone would not. This can only raise the
  level a rule needs: it makes passing harder, never easier. The
  registered rotations are left as they are.

**Against deliberate breaks, before any bar was read.** The suite was
run against 273 deliberate breaks of the tool, one at a time, in a
complete copy of the repository: a clock time, a count or a threshold
changed; a quantity taken from the day itself or from a later minute;
a state's tie or its side reversed; the cost, the side or the
holding-anyway term of x changed; a rotation turned the other way, cut
short or left out; the level taken a place higher or lower; a
condition of the verdict removed; a gate switched off; a second read
allowed. At the first run 262 were caught, 215 by a check that fails
and 47 because the suite itself stops with an error under the break;
three ran past the time limit of fifteen minutes, each a break under
which the tool sets about naming a great part of the menu; eight were
not caught; and two of the 262 were caught only where the suite
compares a number with the registration's. Two of the eight change
nothing the tool does, and no case of behaviour can catch them: the
scan of a day keeping the bar that starts at 16:00, which no clock
time of the menu reaches, and a prices read counted as a market's
read, when no market is read for both. For each of the other six, and
for the two caught by a number alone, the suite now holds a case of
the behaviour itself: a market's own index; the events file's days
reaching the calendar; a ledger that already holds other waves' reads
and a decision of theirs; a decision asked for with one market given
twice and another missing; a read without a file for its report; the
mark on a rule that passed; the level as the 15th largest of luck's
bests; and the census counted against its own numbers. Three of the
six were seen by review while the run was still going, three by the
run. One line of the tool was changed during the run, by review
against the registration's §5: where no rule at all is above zero
under a rotation, luck's best is now the largest t there is and is no
longer left without a value. Two breaks of that line were added, and
all 275 were then run against the suite as it stands: 273 were caught,
221 by a check that fails, 51 because the suite stops with an error,
and one by checks that fail before it runs past the time limit; the
two not caught are the two that change nothing. None is caught by the
comparison of a number alone. The run is recorded in the manifest
(Amendment 94). Nothing registered changed.

**Dry run, on synthetic data only.** Nine markets were written as
made-up exports from 2015-12 to 2026-06, the listed holidays kept as
days without a session or as short sessions, with the three index
files, the yield's file and an events file beside, and one effect
planted in NQ, ES and RTY: from 13:00 to 14:00 the price goes on, by a
little, the way it went from 09:30 to 13:00. The tool was run with
every registered number unchanged, on a copy of the operator's ledger.
The nine read lines of the steps were pasted as written and then
pasted again: every line of the second paste was refused and the
reports of the first were kept. The decision was shown, made once and
refused a second time, and a read after it was refused. Eighty-six
rules stood above luck, every one of them holding over some of the
planted hour; fifty-five of them passed, each beginning its stretch at
13:00 or at 13:30, and no other rule passed. The whole was run twice,
the second time with the tool as it stands, and the reports of the two
runs are the same byte for byte.

**Two more made-up markets, with nothing planted.** NQ was written
twice more, the same length, with no effect in it, and the whole test
of §5 was run on each with every registered number unchanged. No rule
stood above luck in either. The best of the million showed a t of 2.48
in the one and 2.58 in the other, below 186 and below 140 of luck's
300 bests: an ordinary best, as it should be where there is nothing to
find. In the suite, 150 small worlds with nothing real in them, their
conditions coming in runs and their results leaning on the day before,
showed a rule with a t above 2 in 138 and a rule above luck in 6,
where the count of rotations used there allows about 11. This shows
that the code does what this file says; it says nothing about the
market.
