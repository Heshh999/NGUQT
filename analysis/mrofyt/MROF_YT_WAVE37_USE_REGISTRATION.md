# MROF_YT_WAVE37_USE_REGISTRATION.md — A and B with the forecast: the big days, and size by the forecast

**Status: FROZEN on 2026-11-30, before its tool was written, before any
forecast of waves thirty-four or thirty-six was computed on any bar,
and before any report of those waves, or of any wave on ES or RTY, was
seen.** What had been seen beforehand is listed in §0.

**THIS PROJECT DOES NOT AUTHORIZE LIVE TRADING.** Everything below is
read-only research on historical bars and public index values. No order
is placed.

---

## 0. Where this comes from, and what was already seen

The forecasts of waves thirty-four and thirty-six say how far a day is
likely to go. They are built to grade A and B: take the signal or not,
and at what size. This file freezes that use now, before any forecast
and before any result on ES or RTY is seen; afterwards those ten years
could no longer test it cleanly.

What the outside research says is mixed:

- Intraday momentum, the effect B trades, is stronger on more volatile
  days (Gao, Han, Li and Zhou, 2018, in abstract).
- The authors of A's rule later traded the same breakout only on
  unusually active opens (Zarattini, Barbon and Aziz, in summary); wave
  twenty-six tests that filter.
- A better volatility forecast is worth most to someone who sizes by
  it (Bollerslev, Hood, Huss and Pedersen, 2018, read in full).
- Volatility-managed sizing failed out of sample across about a
  hundred strategies (Cederburg and co-authors, in summary).

**Seen beforehand:** everything in NQ's reports of waves twenty-four
and twenty-six (A's and B's results on NQ's ten years, by halves and by
year); the outside results above and in wave thirty-six's §0; the
export checks of the operator's NQ and ES files, and how many of their
sessions have each of wave thirty-six's inputs.

**Not seen:** any forecast, or A or B split by one, on any bar of any
market; any result of any rule on ES or RTY.

## 1. Common to all

Wave twenty-four's bars, eligible sessions, A and B; wave twenty-five's
markets (NQ, ES, RTY), costs, halves and the reader's refusals; wave
twenty-six's A as it computes it and B's bounds and volatility; wave
thirty-two's Sharpe and fall ratio; wave thirty-six's compared
sessions, quantities, forecasts and walk-forward, all unchanged.

A session's result is the rule's net basis points of capital in its
own sizing, 0 on a session without a trade. **The sessions of this
file** are wave thirty-six's scored sessions (its compared sessions in
its forecast years) that have the 14 previous eligible sessions §2
needs; for B and its changes, those of them on which B has its bounds
and its volatility.

## 2. The forecast at the decision

- **At 09:35, for A.** f5 = wave thirty-six's FIVE, its forecast of
  the log of R after 09:35. u5 = the mean of the log of R after 09:35
  over the 14 previous eligible sessions. **BIG5** when f5 is above u5.
- **At 10:00, for B.** f30 = wave thirty-six's THIRTY, its forecast of
  the log of R after 10:00. u30 = the mean of the log of R after 10:00
  over the 14 previous eligible sessions. **BIG30** when f30 is above
  u30. **q** = exp(f30 − u30): the forecast over the usual.

Neither uses anything after its minute: FIVE's inputs end at 09:35,
where A enters; THIRTY's end at 10:00, B's first decision.

## 3. Three changes

- **ABIG — A on the big days:** A's trade, unchanged, on BIG5 sessions
  only.
- **BBIG — B on the big days:** B's day, unchanged, on BIG30 sessions
  only.
- **BSIZE — B sized by the forecast:** B on every session, its
  leverage min(2 % ÷ (σ × q), 4) in place of min(2 % ÷ σ, 4), σ being
  B's own volatility. Its trades and their times are B's.

## 4. The verdict

For each change X of its rule Y (A for ABIG; B for BBIG and BSIZE),
**BETTER THAN Y** when:

- X passes wave twenty-four's bar on NQ, on ES and on RTY, over this
  file's sessions; and
- on each of ES and RTY, Y's Sharpe is above 0, X's Sharpe is at least
  **1.05 times** Y's, and X's fall ratio is lower than Y's.

Otherwise **NOT BETTER**. Three changes at this bar. A better change
goes on only if its rule passes wave twenty-five, and only after a
later file has confirmed the forecast and its use together on the
sessions from 2026-07-01. Nothing about trading changes by this file.

## 5. Reported beside, never judged

- A's result on BIG5 sessions and on the others, and B's on BIG30
  sessions and on the others: their numbers and means, the difference
  and its Welch t (wave thirty-three's comparison), on each market and
  by year; the share of BIG sessions.
- The same with the forecast before the open: wave thirty-six's BASE
  against the mean of log R over the 14 previous eligible sessions.
- B's mean result in each quarter of the market's sessions by q.
- BSIZE's mean leverage beside B's.

## 6. Reads

- NQ, ES and RTY, each read by this wave's own command **once**,
  recorded before any result is shown. The index files are wave
  thirty-four's.
- Sessions from 2026-07-01 are never read.

## Explicitly NOT registered

- other thresholds, other lengths of "usual", or other forecasts as
  the judged ones
- stops, targets or exits from the forecast; A's size from it
- a held change together with those of waves twenty-six and thirty to
  thirty-three
- markets other than NQ, ES and RTY
- live, paper or simulated order placement

## Expected beforehand (written 2026-11-30, before anything was computed)

- **BBIG better than B:** about one chance in three.
- **ABIG better than A:** about one in four.
- **BSIZE better than B:** about one in four.
- None of the three: about as likely as not.
- B's mean on BIG30 sessions above its mean on the others, on ES and
  on RTY: about two in three.
