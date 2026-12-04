#!/usr/bin/env python3
# MROF-YT-W44-MILLION-1.0 suite. The menu and its numbers against the
# registration; the menu's structure, what a condition may be used with
# and a rule's name; the states against a quantity's last 250; every one
# of the 67 quantities on every day of a hand-built world, worked out
# apart; that no quantity changes when anything at or after the time it
# is known is changed; the calendar; a trade's x in 256ths; the bit
# planes against plain sums; the rotations and the level a rule needs,
# in one process and shared among several; worlds with nothing real in
# them; a rule's years, halves and costs; the decision's conditions;
# then nine markets from synthetic NinjaTrader-format exports with one
# planted effect, read through the command, the planted rule worked out
# apart on each market's own bars.
# Synthetic data verifies CODE BEHAVIOR only, never market evidence. No
# order, fill or P&L exists.
import array
import datetime as _dt
import io
import itertools
import json
import math
import os
import random
import shutil
import subprocess
import sys
import tempfile
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import mrofyt_context as CX          # noqa: E402
import mrofyt_million44 as K         # noqa: E402
import mrofyt_fifty42 as K42         # noqa: E402
import mrofyt_fifty43 as K43         # noqa: E402
import mrofyt_clock40 as K40         # noqa: E402
import mrofyt_confirm25 as W25       # noqa: E402
import mrofyt_markets28 as W28       # noqa: E402
import mrofyt_screen15 as S          # noqa: E402
import mrofyt_levels27 as L27        # noqa: E402

OK = []


def t(name, cond):
    OK.append((name, bool(cond)))
    print('  %-72s %s' % (name[:72], 'PASS' if cond else 'FAIL'))


def near(a, b, tol=1e-9):
    if a is None or b is None:
        return a is None and b is None
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


WORK = tempfile.mkdtemp(prefix='mrofyt_w44_')
D = _dt.date
REG = ' '.join(open(os.path.join(HERE, K.REGISTRATION),
                    encoding='utf-8').read().split())
HOME_LEDGER = os.path.join(HERE, K.HISTORY_LEDGER)
home_before = open(HOME_LEDGER, 'rb').read() \
    if os.path.exists(HOME_LEDGER) else None
EPOCH = _dt.datetime(1970, 1, 1, tzinfo=_dt.timezone.utc)
EVE = -355


def said_by(fn):
    buf = io.StringIO()
    with redirect_stdout(buf):
        rc = fn()
    return rc, buf.getvalue()


def ymd(d):
    return d.strftime('%Y%m%d')


def jload(path):
    with open(path) as fh:
        return json.load(fh)


def weekdays(a, b):
    d, out = a, []
    while d <= b:
        if d.weekday() < 5:
            out.append(d)
        d += _dt.timedelta(days=1)
    return out


def wd(a, n):
    out, d = [], a
    while len(out) < n:
        if d.weekday() < 5:
            out.append(ymd(d))
        d += _dt.timedelta(days=1)
    return out


def stopped_with(fn):
    try:
        fn()
    except CX.ContextDataError as exc:
        return str(exc)
    return None


# ---------------------------------------------------------------------
# F1: the menu and the numbers are the registration's
# ---------------------------------------------------------------------
CONDS = K.conditions()
names = list(K.KNOWN)
n_e = sum(1 for v in K.KNOWN.values() if v == EVE)
n_m = sum(1 for v in K.KNOWN.values() if v == 565)
n_t = sum(1 for v in K.KNOWN.values() if v >= 570)
t('F1a: 67 quantities, each named in the registration: 27 known the '
  'evening before, 13 by 09:25, 27 at the clock time in their names; '
  'four states, eight calendar states, 92 stretches, two sides: '
  '9,924 conditions and 1,074,712 rules, as it says',
  len(names) == len(set(names)) == 67 and (n_e, n_m, n_t) == (27, 13, 27)
  and all('`%s`' % nm in REG for nm in names) and
  '**Known the evening before (27):**' in REG and
  '**Known by 09:25 (13):**' in REG and
  '**Known at a clock time T on t (27):**' in REG and
  all(K.KNOWN[nm] == int(nm[1:3]) * 60 + int(nm[3:5])
      for nm in names if K.KNOWN[nm] >= 570) and
  K.STATES == ('A', 'B', 'NL', 'NH') and K.LOOSE == ('NL', 'NH') and
  all('| `%s` |' % st in REG for st in K.STATES) and
  K.CAL == ('notMon', 'notTue', 'notWed', 'notThu', 'notFri', 'notEvent',
            'firstHalf', 'secondHalf') and K.CAL_NOT == K.CAL[:6] and
  all('`%s`' % c in REG for c in K.CAL) and
  len(K.STRETCHES) == 92 and K.SIDES == (1, -1) and
  len(CONDS) == 9924 and 'That is 9,924 conditions.' in REG and
  K.count_rules() == 1074712 and 'There are **1,074,712**.' in REG and
  K.MARKETS == ('NQ', 'ES', 'RTY') and K.FOUND_ON == 'NQ' and
  '**The rules are found on NQ.**' in REG and
  K.OTHERS == ('6E', '6J', 'GC', 'HG', 'CL', 'BTC') and
  'the euro (6E), the yen (6J), gold (GC), copper (HG), crude oil (CL) '
  'and bitcoin (BTC)' in REG and
  K.INDEX == {'NQ': 'VXNCLS', 'ES': 'VIXCLS', 'RTY': 'RVXCLS'} and
  'a round trip of 0.50 points on NQ, 0.35 on ES and 0.20 on RTY' in REG
  and all(near(W25.market_costs(mk)['rt'], rt)
          for mk, rt in (('NQ', 0.50), ('ES', 0.35), ('RTY', 0.20))))
NUM_OK = (
    K.GRID == tuple(570 + 30 * k for k in range(14)) and
    (K.EVE, K.T_0300, K.T_0825, K.T_0925, K.T_0930) ==
    (-355, 180, 505, 565, 570) and
    (K.T_1030, K.T_1500, K.T_1600) == (630, 900, 960) and
    (K.NIGHT_FROM, K.NIGHT_TO) == (-360, 565) and
    (K.HIST, K.HALF_K, K.QUARTER_K) == (250, 126, 188) and
    (K.MEAN_N, K.HIGH_N, K.RET_N) == (20, 20, (5, 20, 60)) and
    (K.QUANTUM, K.X_MAX, K.MIN_TRADES) == (256, 4095, 1000) and
    (K.N_ROT, K.ROT_EDGE, K.BEAT) == (300, 20, 15) and
    K.YEARS == tuple(str(y) for y in range(2017, 2026)) and
    K.YEARS_UP == 8 and K.TOP_N == 50 and
    K.CENSUS == (2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0) and
    K.EVENT_KINDS == ('FOMC', 'CPI', 'NFP') and K.YIELD_TO == '20260601'
    and K42.MIN_DAYS == 750)
PHRASES = (
    'the fourteen times 09:30, 10:00, 10:30 and so on every half hour to '
    '16:00',
    'its values on the 250 trading days of the market before t on which it '
    'exists',
    '| `A` | greater than at least 126 of them |',
    '| `B` | smaller than at least 126 of them |',
    '| `NL` | not smaller than at least 188 of them',
    '| `NH` | not greater than at least 188 of them',
    'L(t−1) over L 5, 20 or 60 trading days before t−1',
    'the highest L of the 20 trading days up to and including t−1',
    'the mean of V to 16:00 on the 20 trading days before t−1 that have one',
    'over the mean of the 20 values before it in its file',
    'the mean of V to T on the 20 trading days before t that have one',
    'start from 18:00 of the evening before to 09:24',
    'P(03:00) over P(18:05)', 'P(09:25) over P(08:25)',
    'P(T) over P(one hour before T)',
    'rounded to the nearest 1/256 (a half goes up), and held within '
    '4,095/256 either way',
    't = S ÷ √((Q − S²÷n) · n÷(n−1))',
    'when it has 1,000 trades or more on NQ',
    'k = 20 + the whole part of j·(n − 40) ÷ 300, for j from 0 to 299',
    'fewer than 15 of the 300 rotations have a best at or above the '
    'rule\'s own t',
    'in at least eight of the nine calendar years 2017 to 2025',
    'For t above 2.0, 2.5, 3.0, 3.5, 4.0, 4.5 and 5.0',
    '**The fifty best** eligible rules',
    'a value dated 2026-06-01 or later',
    '750 trading days or more')
t('F1b: the clock, the counts, the sizes and the thresholds are the '
  'registration\'s, each written there',
  NUM_OK and all(p in REG for p in PHRASES))

# ---------------------------------------------------------------------
# F2: the menu's structure
# ---------------------------------------------------------------------
one = [c for c in CONDS if len(c) == 1 and c[0][1] != '']
cal1 = [c for c in CONDS if len(c) == 1 and c[0][1] == '']
pair = [c for c in CONDS if len(c) == 2 and c[0][1] != '']
calp = [c for c in CONDS if len(c) == 2 and c[0][1] == '']
day_st = [s_ for s_ in K.STRETCHES if s_[0] >= 570]
t('F2a: a condition is one state of one quantity, one calendar state, '
  'two loose states of two different quantities, or one of the six "not" '
  'calendar states with a loose state; no condition comes twice',
  (len(one), len(cal1), len(pair), len(calp)) == (268, 8, 8844, 804) and
  len(set(CONDS)) == len(CONDS) and
  {c[0] for c in one} == {(q, st) for q in names for st in K.STATES} and
  {c[0][0] for c in cal1} == set(K.CAL) and
  all(a[0] != b[0] and a[1] in K.LOOSE and b[1] in K.LOOSE and
      a[0] in K.KNOWN and b[0] in K.KNOWN for a, b in pair) and
  len({frozenset((a[0], b[0])) for a, b in pair}) == 2211 and
  all(a[0] in K.CAL_NOT and b[0] in K.KNOWN and b[1] in K.LOOSE
      for a, b in calp))
ev_ok = [c for c in CONDS if K.allowed(c, (EVE, 570))]
t('F2b: a stretch runs between two times of the clock or from 18:05 to '
  '09:30; a condition goes with a stretch of the clock only from the '
  'time its last quantity is known, and with the evening stretch only '
  'when all of it is known the evening before',
  len(day_st) == 91 and
  set(day_st) == set(itertools.combinations(K.GRID, 2)) and
  K.STRETCHES[-1] == (EVE, 570) and
  K.known((('r1', 'A'),)) == EVE and K.known((('night', 'A'),)) == 565 and
  K.known((('m1200', 'A'),)) == 720 and
  K.known((('notMon', ''), ('k1400', 'NL'))) == 840 and
  K.known((('r1', 'NL'), ('h1300', 'NH'))) == 780 and
  K.known((('notFri', ''),)) == EVE and
  K.allowed((('m1200', 'A'),), (720, 750)) and
  not K.allowed((('m1200', 'A'),), (690, 750)) and
  K.allowed((('night', 'A'),), (570, 600)) and
  not K.allowed((('night', 'A'),), (EVE, 570)) and
  K.allowed((('after', 'A'),), (EVE, 570)) and
  all(K.KNOWN.get(nm, EVE) == EVE for c in ev_ok for nm, _s in c) and
  len(ev_ok) == 27 * 4 + 8 + 351 * 4 + 6 * 54 and
  sum(1 for c in CONDS for s_ in K.STRETCHES if K.allowed(c, s_)) ==
  537356)
rid_ok = True
rng_ = random.Random(3)
for _k in range(400):
    c_ = rng_.choice(CONDS)
    ok_st = [s_ for s_ in K.STRETCHES if K.allowed(c_, s_)]
    s_ = rng_.choice(ok_st)
    sd_ = rng_.choice(K.SIDES)
    rid_ok = rid_ok and K.parse_rule(K.rule_id(c_, s_, sd_)) == (c_, s_, sd_)
t('F2c: a rule\'s name gives the rule back; a name that is no rule of '
  'the menu, or uses a quantity before it is known, is refused',
  rid_ok and all(K.is_condition(c) for c in CONDS) and
  K.rule_id((('r1', 'NL'), ('night', 'NH')), (570, 660), 1) ==
  'r1.NL+night.NH@0930-1100:L' and
  K.rule_id((('notMon', ''),), (EVE, 570), -1) == 'notMon@eve-0930:S' and
  all('no rule of the menu' in (stopped_with(
      lambda r=r: K.parse_rule(r)) or '')
      for r in ('m1200.A@0930-1100:L', 'night.A@eve-0930:L',
                'r1.X@0930-1000:L', 'zz@0930-1000:L', 'r1.A@0930-0945:L',
                'r1.A@1000-0930:L', 'r1.A@0930-1000:X', 'r1.A', '',
                'r1.A+r5.A@0930-1000:L', 'r1.NL+r1.NH@0930-1000:L',
                'night.NH+r1.NL@0930-1000:L', 'firstHalf+r1.NL@0930-1000:L',
                'r1.NL+notMon@0930-1000:L', 'r1.A.B@0930-1000:L',
                'r1.NL+r5.NL+r20.NL@0930-1000:L', 'r1.A@930-1000:L',
                ' r1.A@0930-1000:L', 'r1.A@0930-1000:L ',
                'r1.NL+r5.A@0930-1000:L', 'notMon+r1.A@0930-1000:L',
                'r1.A+r5.NL@0930-1000:L', 'notMon+notTue@0930-1000:L')))

# ---------------------------------------------------------------------
# F3: the states
# ---------------------------------------------------------------------
base3 = [float(k) for k in range(250)]


def state_at(v, hist=base3):
    st = K.states_of(list(hist) + [v])
    bit = 1 << len(hist)
    return ''.join(sorted(s_ for s_ in K.STATES if st[s_] & bit))


first_low = K.states_of([-1000.0] + base3 + [186.5])
first_high = K.states_of([1000.0] + base3 + [187.5, 187.5])
t('F3: a state is against the 250 values before it: above or below the '
  'median needs 126 of them, the bottom or top quarter 188; a value equal '
  'to another counts for neither; with fewer than 250 there is none; only '
  'the last 250 count, the oldest leaving; a day without a value is '
  'passed over',
  state_at(125.5) == 'ANHNL' and state_at(124.5) == 'NHNL' and
  state_at(123.5) == 'BNHNL' and state_at(125.0) == 'NHNL' and
  state_at(124.0) == 'NHNL' and state_at(123.0) == 'BNHNL' and
  state_at(126.0) == 'ANHNL' and
  state_at(61.5) == 'BNH' and state_at(62.5) == 'BNHNL' and
  state_at(62.0) == 'BNHNL' and state_at(61.0) == 'BNH' and
  state_at(187.5) == 'ANL' and state_at(186.5) == 'ANHNL' and
  state_at(187.0) == 'ANHNL' and state_at(188.0) == 'ANL' and
  state_at(5.0, base3[:249]) == '' and
  all(v == 0 for v in K.states_of(base3).values()) and
  first_low['NH'] >> 251 & 1 == 1 and first_low['A'] >> 251 & 1 == 1 and
  first_high['NH'] >> 251 & 1 == 0 and first_high['NL'] >> 251 & 1 == 1 and
  first_high['NH'] >> 252 & 1 == 1 and
  K.states_of(base3 + [None, 200.0])['A'] == 1 << 251 and
  K.states_of(base3 + [None, 200.0])['NH'] == 0)


# ---------------------------------------------------------------------
# a hand-built world: every minute from 18:00 to 16:00, 70 days
# ---------------------------------------------------------------------
class Rd(object):
    def __init__(self):
        self.days = {}

    def put(self, session, minute, close, vol=0, contract='X'):
        st = self.days.setdefault((contract, session),
                                  {'bars': array.array('d'), 'vols': []})
        st['bars'].extend((minute * 60.0, close + 1.0, close - 1.0, close))
        st['vols'].append(vol)
        return self


ND = 70
WS = wd(D(2021, 1, 4), ND)
PRE = wd(D(2020, 11, 2), 45)[:40]                # file dates before the bars
FILE_DAYS = PRE + WS
I0 = 66
FLAT = 30                                        # a day without a range


def world(cut=None):
    """(bars, rets, s, iv, yl, sig). bars[i][minute] = (close, volume),
    every minute from 18:00 of the evening before to 16:09.
    cut: a clock minute of day I0; everything not yet known then is
    changed."""
    rng = random.Random(11)
    bars, px = [], 5000.0
    for i in range(ND):
        day = {}
        for mm in range(-360, 970):
            px = max(100.0, px + rng.gauss(0, 2.0))
            day[mm] = (round(px, 2), rng.randrange(50, 900))
        if i == FLAT:
            for mm in range(570, 960):
                day[mm] = (day[569][0], day[mm][1])
        bars.append(day)
    rets = [None] + [rng.gauss(0.0005, 0.01) for _ in range(ND - 1)]
    s = [0.008 + 0.004 * rng.random() for _ in range(ND)]
    iv = {nm: [(d, round(15 + 10 * rng.random(), 2)) for d in FILE_DAYS]
          for nm in ('VXNCLS', 'VIXCLS', 'RVXCLS')}
    yl = [(d, round(1.0 + rng.random(), 2)) for d in FILE_DAYS]
    sig = {}
    for mk in K.OTHERS:
        sig[mk] = [dict(d=d, prev=WS[k - 1] if k else None,
                        night=rng.gauss(0, 0.004), ret=rng.gauss(0, 0.01))
                   for k, d in enumerate(WS)]
    if cut is not None:
        for i in range(I0, ND):
            for mm in bars[i]:
                if i > I0 or mm >= cut:
                    c, v = bars[i][mm]
                    bars[i][mm] = (round(c * (1.3 + 0.0007 * (mm % 97)),
                                         2), v * 3 + 7)
            rets[i] = rets[i] + 0.01
            if i > I0:
                s[i] = s[i] * 2
        d0 = WS[I0]
        iv = {nm: [(d, v * 2 if d >= d0 else v) for d, v in rows]
              for nm, rows in iv.items()}
        yl = [(d, v + 1 if d >= d0 else v) for d, v in yl]
        for mk in K.OTHERS:
            for r in sig[mk]:
                if r['d'] >= d0:
                    r['ret'] += 0.02
                if r['d'] > d0 or (r['d'] == d0 and cut < 565):
                    r['night'] += 0.02
    return bars, rets, s, iv, yl, sig


def ctx_from(bars, rets, s, sig, events=None, market='NQ', rt=0.5):
    rd = Rd()
    for i, day in enumerate(bars):
        for mm in sorted(day):
            rd.put(WS[i], mm, day[mm][0], day[mm][1])
    chain = [dict(session=d, contract='X', close=bars[i][959][0], high=1.0,
                  low=1.0, ret=rets[i], prev=WS[i - 1] if i else None)
             for i, d in enumerate(WS)]
    vol = {d: s[i] for i, d in enumerate(WS)}
    return rd, K.Ctx(market, chain, vol, K40.Prices(rd), rt, events, sig)


W0 = world()
bars0, rets0, s0, iv0, yl0, sig0 = W0
rd0, ctx0 = ctx_from(bars0, rets0, s0, sig0)
Q0 = K.quantities(ctx0, rd0, iv0, yl0)
LV = [1.0]
for k_ in range(1, ND):
    LV.append(LV[-1] * (1.0 + rets0[k_]))
_scan = {}


def Pe(i, T):
    """P(T) worked out apart: every minute has a bar here."""
    return bars0[i][T - 1][0]


def scan_e(i, T):
    """(H, Lo, V) to T: the bars that start from 09:30 to T - 1."""
    if (i, T) not in _scan:
        v = [bars0[i][mm] for mm in range(570, T)]
        _scan[(i, T)] = (max(c for c, _v in v), min(c for c, _v in v),
                         float(sum(w for _c, w in v)))
    return _scan[(i, T)]


def mean20_before(seq, k):
    return sum(seq[k - 20:k]) / 20.0 if k >= 20 else None


def days_apart(a, b):
    return (_dt.datetime.strptime(b, '%Y%m%d') -
            _dt.datetime.strptime(a, '%Y%m%d')).days


def expect(nm, i, index='VXNCLS'):
    """Quantity nm on day i from the registration's words, or None
    where it does not exist; `index`: the market's own index."""
    j, T = i - 1, K.KNOWN[nm]
    if nm == 's':
        return s0[i]
    if nm == 'part1':
        return Pe(i, 180) / Pe(i, EVE) - 1.0
    if nm == 'part2':
        return Pe(i, 565) / Pe(i, 180) - 1.0
    if nm == 'pre':
        return Pe(i, 565) / Pe(i, 505) - 1.0
    if nm == 'nrng':
        v = [bars0[i][mm][0] for mm in range(-360, 565)]
        return (max(v) - min(v)) / Pe(i, 565)
    if T >= 570 and nm[0] == 'm':
        return Pe(i, T) / Pe(i, 570) - 1.0
    if T >= 570 and nm[0] == 'h':
        return Pe(i, T) / Pe(i, T - 60) - 1.0
    if T >= 570 and nm[0] in 'gkw':
        hi, lo, v = scan_e(i, T)
        if nm[0] == 'g':
            return (hi - lo) / Pe(i, 570)
        if nm[0] == 'k':
            return (Pe(i, T) - lo) / (hi - lo) if hi > lo else None
        mean = mean20_before([scan_e(u, T)[2] for u in range(ND)], i)
        return v / mean if mean else None
    if j < 0:
        return None                   # everything below needs t-1
    if T >= 570:                      # c: against the close before
        return Pe(i, T) / Pe(j, 960) - 1.0
    d1 = WS[j]
    fk = FILE_DAYS.index(d1)
    fresh = days_apart(FILE_DAYS[fk - 1], d1) <= 5
    own = [v for _d, v in iv0[index]]
    yv = [v for _d, v in yl0]
    if nm == 'r1':
        return rets0[j]
    if nm in ('r5', 'r20', 'r60'):
        k = int(nm[1:])
        return LV[j] / LV[j - k] - 1.0 if j - k >= 0 else None
    if nm == 'dd':
        return LV[j] / max(LV[j - 19:j + 1]) - 1.0 if j >= 19 else None
    if nm == 'absr':
        return abs(rets0[j]) / s0[j] if rets0[j] is not None else None
    if nm == 'day1':
        return Pe(j, 960) / Pe(j, 570) - 1.0
    if nm == 'first1':
        return Pe(j, 630) / Pe(j, 570) - 1.0
    if nm == 'last1':
        return Pe(j, 960) / Pe(j, 900) - 1.0
    if nm in ('rng1', 'loc1'):
        hi, lo, _v = scan_e(j, 960)
        if nm == 'rng1':
            return (hi - lo) / Pe(j, 570)
        return (Pe(j, 960) - lo) / (hi - lo) if hi > lo else None
    if nm == 'vol1':
        mean = mean20_before([scan_e(u, 960)[2] for u in range(ND)], j)
        return scan_e(j, 960)[2] / mean if mean else None
    if nm == 'night1':
        return Pe(j, 565) / Pe(j - 1, 960) - 1.0 if j >= 1 else None
    if nm == 'mtd':
        before = [u for u in range(j) if WS[u][:6] < WS[j][:6]]
        return LV[j] / LV[before[-1]] - 1.0 if before else None
    if nm == 'iv':
        return own[fk]
    if nm == 'div':
        return math.log(own[fk] / own[fk - 1]) if fresh else None
    if nm == 'ivt':
        return own[fk] / mean20_before(own, fk)
    if nm == 'ivr':
        return own[fk] / s0[i]
    if nm == 'ivx':
        return own[fk] / ((iv0['VXNCLS'][fk][1] + iv0['VIXCLS'][fk][1] +
                           iv0['RVXCLS'][fk][1]) / 3.0)
    if nm[0] == 'o':
        return sig0[nm[1:]][j]['ret']
    if nm == 'after':
        return Pe(i, EVE) / Pe(j, 960) - 1.0
    if nm == 'night':
        return Pe(i, 565) / Pe(j, 960) - 1.0
    if nm[0] == 'n':
        return sig0[nm[1:]][i]['night']
    if nm == 'dy1':
        return yv[fk] - yv[fk - 1] if fresh else None
    assert nm == 'ytr', nm
    return yv[fk] - mean20_before(yv, fk)


bad4 = [(nm, i) for nm in names for i in range(ND)
        if not near(Q0[nm][i], expect(nm, i), 1e-9)]
t('F4a: each of the 67 quantities is what the registration says, worked '
  'out apart on a hand-built world, on every one of its 70 days',
  not bad4 and all(Q0[nm][I0] is not None for nm in names) and
  sum(1 for nm in names for v in Q0[nm] if v is not None) > 4000)
day0 = [nm for nm in names if Q0[nm][0] is not None]
t('F4b: on the first day only what needs no day before exists; a return '
  'over more days than the files hold, a mean of fewer than twenty, a '
  'month before the first one and a change from a value more than five '
  'days old do not exist; a day without a range has no place in it',
  set(day0) == {'s', 'part1', 'part2', 'pre', 'nrng'} |
  {nm for nm in names if nm[0] in 'mhgk' and K.KNOWN[nm] >= 570} and
  Q0['r5'][5] is None and Q0['r5'][6] is not None and
  Q0['r60'][60] is None and Q0['r60'][61] is not None and
  Q0['dd'][19] is None and Q0['dd'][20] is not None and
  Q0['vol1'][20] is None and Q0['vol1'][21] is not None and
  Q0['w1200'][19] is None and Q0['w1200'][20] is not None and
  Q0['mtd'][WS.index('20210201')] is None and
  Q0['mtd'][WS.index('20210202')] is not None and
  Q0['c1000'][0] is None and Q0['night'][0] is None and
  Q0['r1'][1] is None and Q0['absr'][1] is None and
  Q0['div'][1] is None and Q0['dy1'][1] is None and
  Q0['div'][2] is not None and Q0['dy1'][2] is not None and
  Q0['iv'][1] is not None and Q0['ytr'][1] is not None and
  all(Q0[nm][FLAT] is None for nm in ('k1030', 'k1200', 'k1400')) and
  Q0['loc1'][FLAT + 1] is None and Q0['rng1'][FLAT + 1] == 0.0 and
  Q0['g1400'][FLAT] == 0.0 and Q0['m1500'][FLAT] == 0.0)

rd_es, ctx_es = ctx_from(bars0, rets0, s0, sig0, market='ES', rt=0.35)
Qes = K.quantities(ctx_es, rd_es, iv0, yl0)
IV_NAMES = ('iv', 'div', 'ivt', 'ivr', 'ivx')
t('F4c: the index of a market is its own: on ES the same world gives '
  'every quantity of the index from VIX, as worked out apart, and every '
  'other quantity as before',
  all(near(Qes[nm][i], expect(nm, i, 'VIXCLS'), 1e-9)
      for nm in IV_NAMES for i in range(ND)) and
  all(Qes[nm][I0] != Q0[nm][I0] for nm in IV_NAMES) and
  all(Qes[nm] == Q0[nm] for nm in names if nm not in IV_NAMES))

# ---------------------------------------------------------------------
# F4d: the calendar, and a condition of two states
# ---------------------------------------------------------------------
ctx0.events = {'FOMC': {WS[10]}, 'CPI': {WS[11], '20991231'},
               'NFP': {WS[12]}, 'GDP': {WS[13]}}
cal0 = K.calendar(ctx0)
ctx0.events = {}


def days_of(m):
    return [WS[i] for i in range(ND) if m >> i & 1]


def weekday_of(d):
    return _dt.datetime.strptime(d, '%Y%m%d').weekday()


bm = K.Board.__new__(K.Board)
bm.n = 6
bm.st = {'r1': {'A': 0b1001111, 'B': 0b110000, 'NL': 0b011110,
                'NH': 0b111001},
         'night': {'A': 0b010101, 'B': 0b101010, 'NL': 0b110111,
                   'NH': 0b011011}}
bm.cal = {'notMon': 0b101111, 'firstHalf': 0b000111}
t('F4d: the calendar: each weekday\'s "not", the days of a Fed decision, '
  'CPI or payrolls and of nothing else, the 1st to the 15th and the 16th '
  'on; a condition holds on the days all its states hold, and on no day '
  'beyond the market\'s own',
  set(cal0) == set(K.CAL) and
  all(days_of(cal0[K.CAL[k]]) == [d for d in WS if weekday_of(d) != k]
      for k in range(5)) and
  days_of(cal0['notEvent']) == [d for d in WS if d not in WS[10:13]] and
  days_of(cal0['firstHalf']) == [d for d in WS if int(d[6:]) <= 15] and
  days_of(cal0['secondHalf']) == [d for d in WS if int(d[6:]) >= 16] and
  '20210115' in WS and '20210216' in WS and
  all(m >> ND == 0 for m in cal0.values()) and
  bm.mask((('r1', 'A'),)) == 0b001111 and
  bm.mask((('notMon', ''),)) == 0b101111 and
  bm.mask((('r1', 'NL'), ('night', 'NH'))) == 0b011010 and
  bm.mask((('r1', 'NH'), ('night', 'NL'))) == 0b110001 and
  bm.mask((('notMon', ''), ('night', 'NL'))) == 0b100111 and
  bm.mask((('firstHalf', ''),)) == 0b000111)

# ---------------------------------------------------------------------
# F5: nothing is used before it is known
# ---------------------------------------------------------------------
leaks, moved = [], {}
for cut in (EVE, 565, 600, 630, 660, 720, 780, 840, 900):
    wb = world(cut)
    rdc, ctxc = ctx_from(wb[0], wb[1], wb[2], wb[5])
    Qc = K.quantities(ctxc, rdc, wb[3], wb[4])
    for nm in names:
        if K.KNOWN[nm] <= cut and Qc[nm][I0] != Q0[nm][I0]:
            leaks.append((nm, cut))
        if any(Qc[nm][i] != Q0[nm][i] for i in range(I0)):
            leaks.append((nm, 'before', cut))
    moved[cut] = sorted(nm for nm in names if Qc[nm][I0] != Q0[nm][I0])
t('F5: with everything changed that is not yet known at a time (the '
  'day\'s bars from then on, every later day, the day\'s own return, the '
  'files\' values dated that day) no quantity known by that time changes, '
  'nor any earlier day; what is known later does change',
  not leaks and
  set(moved[EVE]) == {nm for nm in names if K.KNOWN[nm] > EVE} - {'dy1',
                                                                 'ytr'} and
  set(moved[565]) == {nm for nm in names if K.KNOWN[nm] > 565} and
  all(set(moved[T]) == {nm for nm in names if K.KNOWN[nm] > T}
      for T in (600, 630, 660, 720, 780, 840)) and moved[900] == [])


# ---------------------------------------------------------------------
# F6: a trade's x, in 256ths
# ---------------------------------------------------------------------
def board_on(ctx):
    b = K.Board.__new__(K.Board)
    b.ctx, b.n, b._out = ctx, ctx.n, {}
    return b


s6 = wd(D(2020, 12, 28), 6)                      # two halves
r6 = Rd()
px6 = {0: (100.0, 101.0), 1: (200.0, 198.0), 2: (100.0, 101.5),
       3: (100.0, 99.0), 4: (400.0, 404.0), 5: (100.0, 100.0)}
for i_, (a_, b_) in px6.items():
    r6.put(s6[i_], 599, a_).put(s6[i_], 659, b_)
    if i_ != 3:
        r6.put(s6[i_], 959, 100.0)               # day 3 is not full
chain6 = [dict(session=d, contract='X', close=100.0, high=1, low=1, ret=0.0,
               prev=None) for d in s6]
vol6 = {s6[0]: 0.01, s6[1]: 0.02, s6[2]: 0.01, s6[3]: 0.01, s6[4]: 0.02}
c6 = K.Ctx('NQ', chain6, vol6, K40.Prices(r6), 0.5)
b6 = board_on(c6)
st6 = (600, 660)
g6 = {i: px6[i][1] / px6[i][0] - 1.0 for i in px6}
bh1 = (g6[0] / 0.01 + g6[1] / 0.02 + g6[2] / 0.01 + g6[3] / 0.01) / 4.0
bh2 = g6[4] / 0.02
xl6 = b6.outcome(st6, 1)
xs6 = b6.outcome(st6, -1)
xd6 = b6.outcome(st6, 1, 2)
t('F6a: x is the stretch\'s return with the side, less the round trip '
  'over its first price, over the day\'s s, less holding the stretch on '
  'every day of the half; only full days with an s trade; costs twice',
  xl6[3] is None and xl6[5] is None and
  xl6[0] == K.keep((g6[0] - 0.5 / 100.0) / 0.01 - bh1) and
  xl6[1] == K.keep((g6[1] - 0.5 / 200.0) / 0.02 - bh1) and
  xs6[1] == K.keep((-g6[1] - 0.5 / 200.0) / 0.02 + bh1) and
  xl6[4] == K.keep((g6[4] - 0.5 / 400.0) / 0.02 - bh2) and
  xs6[4] == K.keep((-g6[4] - 0.5 / 400.0) / 0.02 + bh2) and
  xd6[0] == K.keep((g6[0] - 2 * 0.5 / 100.0) / 0.01 - bh1) and
  b6.outcome(st6, -1, 2)[4] ==
  K.keep((-g6[4] - 2 * 0.5 / 400.0) / 0.02 + bh2) and
  near(bh1, 0.25) and near(bh2, 0.5) and
  (xl6[0], xs6[0], xl6[4], xs6[4]) == (64, -320, -16, -16) and
  xl6 is b6.outcome(st6, 1) and xd6 is not xl6)
t('F6b: x is kept in 256ths, the nearest with a half going up, and held '
  'within 4,095 of them',
  K.keep(0.0) == 0 and K.keep(1.0) == 256 and K.keep(-1.0) == -256 and
  K.keep(1.5 / 256) == 2 and K.keep(-1.5 / 256) == -1 and
  K.keep(2.5 / 256) == 3 and K.keep(-2.5 / 256) == -2 and
  K.keep(2.49 / 256) == 2 and K.keep(-2.51 / 256) == -3 and
  K.keep(100.0) == 4095 and K.keep(-100.0) == -4095 and
  K.keep(4095.4 / 256) == 4095)

# ---------------------------------------------------------------------
# F7: the bit planes, the rotations and the level
# ---------------------------------------------------------------------
rng7 = random.Random(7)
N7 = 300


def rand_x(sd=120):
    return [None if rng7.random() < 0.1 else
            max(-4095, min(4095, int(rng7.gauss(0, sd)))) for _ in range(N7)]


def rand_mask(p=0.5):
    return sum(1 << i for i in range(N7) if rng7.random() < p)


def naive(m, vals, shift=0):
    v = [vals[(i - shift) % N7] for i in range(N7) if m >> i & 1]
    v = [x for x in v if x is not None]
    return len(v), sum(v), sum(x * x for x in v)


x7 = [rand_x(sd_) for sd_ in (120, 30, 600, 2500)]
x7[1] = [None if x is None else x + 10 for x in x7[1]]   # one that leans
x7.append([4095, -4095, None] * 100)
m7 = [rand_mask(p_) for p_ in (0.5, 0.8, 0.2, 0.5, 0.05)] + [0, (1 << N7) - 1]
ok7a = all(K.sums(m, K.planes_of(v)) == naive(m, v)
           for m in m7 for v in x7)
t('F7a: a rule\'s count, sum and sum of squares from the bit planes are '
  'the plain sums over its days, to the unit; t is the mean over its '
  'standard error and needs two trades and some spread',
  ok7a and near(K.t_of(4, 10, 30), 2.5 / math.sqrt((30 - 25.0) / 3 / 4))
  and K.t_of(1, 5, 25) is None and K.t_of(3, 6, 12) is None and
  K.t_of(0, 0, 0) is None and near(K.t_of(2, 0, 2), 0.0))
x7.append([10] * 60 + [-10] * 40 + [None] * 200)    # every day: t 2.03
vals7 = [(x7[k_], [None if x is None else max(-4095, -x - 3)
                   for x in x7[k_]]) for k_ in (0, 1, 2, 3, 5)]
planes7 = []
for k_ in range(5):
    sides_ = tuple(K.planes_of(v) for v in vals7[k_])
    planes7.append((sides_[0][0], tuple(pl[1:] for pl in sides_)))
elig7 = [list(range(len(m7))) for _ in range(5)]


def naive_sweep(shift, thr=None):
    best, counts, above = float('-inf'), [0] * 7, []
    for si in range(5):
        for ci, m in enumerate(m7):
            for sd in (0, 1):
                tt = K.t_of(*naive(m, vals7[si][sd], shift))
                if tt is None:
                    continue
                best = max(best, tt)
                for z, c in enumerate((2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0)):
                    if tt > c:
                        counts[z] += 1
                if thr is not None and tt > thr:
                    above.append((tt, ci, si, sd))
    return best, counts, sorted(above, reverse=True)


rot7 = K.rotate(planes7, 37, N7)
sw0 = K.sweep(m7, elig7, planes7)
sw37 = K.sweep(m7, elig7, rot7)
swk = K.sweep(m7, elig7, planes7, 1.0)
nv0, nv37, nvk = naive_sweep(0), naive_sweep(37), naive_sweep(0, 1.0)
old_top = K.TOP_N
K.TOP_N = 5
swt = K.sweep(m7, elig7, planes7, 99.0)
K.TOP_N = old_top
allt = sorted((K.t_of(*naive(m, vals7[si][sd])), ci, si, sd)
              for si in range(5) for ci, m in enumerate(m7) for sd in (0, 1)
              if K.t_of(*naive(m, vals7[si][sd])) is not None)
t('F7b: a rotation by k pairs each day\'s condition with the results of '
  'k days before, round from the last day to the first; a sweep gives the '
  'largest t of the eligible rules and counts those above 2.0, 2.5 and so '
  'on to 5.0, a t of 2.03 among them, as worked out rule by rule; a rule '
  'that trades every day shows the same under any rotation',
  near(sw0[0], nv0[0]) and sw0[1] == nv0[1] and
  near(sw37[0], nv37[0]) and sw37[1] == nv37[1] and
  nv0[1] != nv37[1] and sw0[2] == [] and sw0[3] == [] and
  nv0[1][0] > nv0[1][3] > 0 and nv0[1] == sorted(nv0[1], reverse=True) and
  2.0 < K.t_of(*naive(m7[-1], x7[5])) < 2.1 and
  K.sums(m7[-1], K.planes_of(x7[0])) ==
  K.sums(m7[-1], (rot7[0][0],) + rot7[0][1][0]))
t('F7c: with a level, a sweep names every rule above it and the best of '
  'all, in order',
  len(swk[2]) == len(nvk[2]) > 3 and
  all(near(a[0], b[0]) and a[1:] == b[1:]
      for a, b in zip(sorted(swk[2], reverse=True), nvk[2])) and
  [x[1:] for x in swt[3]] == [x[1:] for x in sorted(allt, reverse=True)[:5]]
  and swt[2] == [])
t('F7d: the rotations are spread over the days, none nearer than 20 to '
  'no rotation at all',
  [K.offset(j, 2726) for j in (0, 1, 150, 299)] ==
  [20, 20 + 2686 // 300, 20 + 150 * 2686 // 300, 20 + 299 * 2686 // 300]
  and K.offset(299, 2726) <= 2726 - 21 and
  len({K.offset(j, 2726) for j in range(300)}) == 300)

DRIVER = os.path.join(WORK, 'pool_driver.py')
with open(DRIVER, 'w') as fh_:
    fh_.write('''import json, random, sys
sys.path.insert(0, sys.argv[1])
import mrofyt_million44 as K


def world():
    rng = random.Random(5)
    n = 300
    masks = [sum(1 << i for i in range(n) if rng.random() < 0.5)
             for _ in range(12)]
    planes = []
    for _s in range(5):
        xl = [None if rng.random() < 0.1 else
              max(-4095, min(4095, int(rng.gauss(0, 300))))
              for _ in range(n)]
        sides = tuple(K.planes_of(v) for v in (
            xl, [None if x is None else max(-4095, -x - 3) for x in xl]))
        planes.append((sides[0][0], tuple(p[1:] for p in sides)))
    return masks, [list(range(12)) for _ in planes], planes, n


def gives_up(k):
    if k > 150:
        raise RuntimeError('a worker gave up')
    return K._pool_rot(k)


if __name__ == '__main__':
    K.N_ROT = 24
    if sys.argv[3] == 'broken':
        K._pool_rot = lambda k: None      # cannot be sent to a worker
    if sys.argv[3] == 'half':
        K._pool_rot = gives_up            # the first rotations only
    seen = []
    out = K.luck_bests(*world(), progress=seen.append,
                       workers=int(sys.argv[2]))
    print(json.dumps([out, seen]))
''')


def driver(workers, mode='whole'):
    p_ = subprocess.run([sys.executable, '-B', DRIVER, HERE, str(workers),
                         mode], capture_output=True, text=True, timeout=300)
    try:
        return json.loads(p_.stdout), p_.stderr
    except ValueError:
        return None, p_.stderr


alone7, err1 = driver(1)
shared7, err3 = driver(3)
broken7, errb = driver(2, 'broken')
half7, errh = driver(2, 'half')
t('F7e: shared among three processes the rotations give what one process '
  'gives, in the same order; when the workers cannot be used, or stop '
  'half way, the rest is done in one process and says so, each rotation '
  'once; by default half the processors work, eight at most',
  alone7 is not None and len(alone7[0]) == 24 and
  alone7 == shared7 == broken7 == half7 and
  alone7[1] == list(range(24)) and
  len({b for b, _c in alone7[0]}) > 12 and
  err1 == '' and err3 == '' and 'going on in one process' in errb and
  'a worker gave up' in errh and 'going on in one process' in errh and
  [K.default_workers(c) for c in (None, 1, 2, 3, 4, 8, 12, 16, 64)] ==
  [1, 1, 1, 1, 2, 4, 6, 8, 8])


# ---------------------------------------------------------------------
# F8: finding, on a small menu and a made-up board
# ---------------------------------------------------------------------
class FakeCtx(object):
    def __init__(self, ses):
        self.ses = ses


class FakeBoard(object):
    """Conditions and results from tables, for find and detail."""

    def __init__(self, ses, masks, outs):
        self.ctx, self.n = FakeCtx(ses), len(ses)
        self._m, self._o = masks, outs

    def mask(self, cond):
        return self._m[cond]

    def outcome(self, stretch, side, times=1):
        return self._o[(stretch, side, times)]


SES8 = wd(D(2020, 6, 1), 320)
rng8 = random.Random(8)
C8 = [((nm, 'A'),) for nm in ('r1', 'r5', 'night', 'm1200', 'h1400')] + \
     [(('notMon', ''),)]
ST8 = ((570, 600), (720, 750), (840, 900), (EVE, 570))
M8 = {c: sum(1 << i for i in range(320) if rng8.random() < 0.6)
      for c in C8}
O8 = {}
for st_ in ST8:
    xl = [None if rng8.random() < 0.05 else int(rng8.gauss(0, 200))
          for _ in range(320)]
    if st_ == (840, 900):                         # the planted one
        xl = [None if x is None else
              x + (200 if M8[C8[4]] >> i & 1 else -300)
              for i, x in enumerate(xl)]
    O8[(st_, 1, 1)] = xl
    O8[(st_, -1, 1)] = [None if x is None else -x - 4 for x in xl]
    O8[(st_, 1, 2)] = [None if x is None else x - 2 for x in xl]
    O8[(st_, -1, 2)] = [None if x is None else -x - 6 for x in xl]
M8[C8[1]] = sum(1 << i for i in [                # r5.A: exactly 150 trades
    i for i in range(320) if O8[((570, 600), 1, 1)][i] is not None][:150])
fb8 = FakeBoard(SES8, M8, O8)                    # from 09:30, fewer after
save8 = (K.conditions, K.STRETCHES, K.MIN_TRADES, K.N_ROT, K.BEAT, K.YEARS,
         K.YEARS_UP)
K.conditions = lambda: list(C8)
K.STRETCHES = ST8
K.MIN_TRADES, K.N_ROT, K.BEAT = 150, 40, 3
K.YEARS, K.YEARS_UP = ('2020', '2021'), 2
seen8 = []
f8 = K.find(fb8, seen8.append)
allow8 = [(c, st_) for st_ in ST8 for c in C8 if K.known(c) <= st_[0]]
elig8 = [(c, st_) for c, st_ in allow8
         if sum(1 for i in range(320) if M8[c] >> i & 1 and
                O8[(st_, 1, 1)][i] is not None) >= 150]


def t8(c, st_, sd, shift=0):
    xs = O8[(st_, sd, 1)]
    v = [xs[(i - shift) % 320] for i in range(320) if M8[c] >> i & 1]
    v = [x for x in v if x is not None]
    return K.t_of(len(v), sum(v), sum(x * x for x in v))


bests8 = [max(t8(c, st_, sd, K.offset(j, 320)) for c, st_ in elig8
              for sd in (1, -1)) for j in range(40)]
lvl8 = sorted(bests8, reverse=True)[2]
obs8 = sorted(((t8(c, st_, sd), K.rule_id(c, st_, sd)) for c, st_ in elig8
               for sd in (1, -1)), reverse=True)
luck8 = [[sum(1 for c, st_ in elig8 for sd in (1, -1)
              if t8(c, st_, sd, K.offset(j, 320)) > thr)
          for thr in K.CENSUS] for j in range(40)]
t('F8a: finding counts the rules a condition may be used for and the '
  'eligible among them, makes every rotation over the eligible rules '
  'only, and sets the level at the 3rd best of luck when fewer than 3 '
  'may stand at or above a rule',
  f8['menu'] == dict(quantities=67, conditions=6, rules=2 * len(allow8),
                     eligible=2 * len(elig8)) and
  len(allow8) == 6 + 4 + 5 + 3 and 0 < len(elig8) < len(allow8) and
  (C8[1], (570, 600)) in elig8 and
  [st_ for c, st_ in elig8 if c == C8[1]] == [(570, 600)] and
  seen8 == list(range(40)) and f8['luck']['rotations'] == 40 and
  f8['luck']['offsets'] == [K.offset(j, 320) for j in range(40)] and
  all(near(a, b, 1e-5) for a, b in zip(f8['luck']['bests'], bests8)) and
  near(f8['luck']['level'], lvl8, 1e-5) and
  near(f8['best_t'], obs8[0][0], 1e-5))
t('F8b: the rules above the level are named, the planted one first, and '
  'the best of all in order; the census counts the eligible rules above '
  'each t beside what the rotations showed',
  [d['rule'] for d in f8['beats']] ==
  [r for tt, r in obs8 if tt > lvl8] and
  f8['beats'][0]['rule'] == 'h1400.A@1400-1500:L' and
  [d['rule'] for d in f8['top']] == [r for _t, r in obs8[:50]] and
  near(f8['beats'][0]['t'], obs8[0][0]) and
  [c['t'] for c in f8['census']] == list(K.CENSUS) and
  [c['rules'] for c in f8['census']] ==
  [sum(1 for tt, _r in obs8 if tt > thr) for thr in K.CENSUS] and
  [c['luck_max'] for c in f8['census']] ==
  [max(row[z] for row in luck8) for z in range(len(K.CENSUS))] and
  all(near(c['luck_mean'], sum(row[z] for row in luck8) / 40.0, 1e-3)
      for z, c in enumerate(f8['census'])) and
  f8['census'][0]['luck_max'] > 0 and f8['census'][0]['rules'] >= 1)
K.BEAT = save8[4]                                # as registered
f8r = K.find(fb8)
K.BEAT = 3
lvl15 = sorted(bests8, reverse=True)[14]
t('F8b2: with the registered count, the level is the 15th largest of '
  'luck\'s bests: a rule stands above luck when fewer than 15 rotations '
  'show a best at or above its own t',
  near(f8r['luck']['level'], lvl15, 1e-5) and lvl15 < lvl8 and
  [d['rule'] for d in f8r['beats']] == [r for tt, r in obs8 if tt > lvl15]
  and all(sum(1 for b in bests8 if b >= d['t']) < 15
          for d in f8r['beats']) and
  all(sum(1 for b in bests8 if b >= tt) >= 15
      for tt, r in obs8 if r not in [d['rule'] for d in f8r['beats']]) and
  len(f8r['beats']) >= len(f8['beats']) > 0 and
  not near(lvl15, sorted(bests8, reverse=True)[15], 1e-5) and
  not near(lvl15, sorted(bests8, reverse=True)[13], 1e-5))


def runs_mask(rng, n, flip=0.1):
    """A condition that comes in runs of about ten days."""
    on, m = rng.random() < 0.5, 0
    for i in range(n):
        if rng.random() < flip:
            on = not on
        if on:
            m |= 1 << i
    return m


def runs_x(rng, n, phi=0.5, sd=150.0):
    """Results that lean on the day before."""
    v, out = 0.0, []
    for _ in range(n):
        v = phi * v + rng.gauss(0, sd)
        out.append(max(-4095, min(4095, int(v))))
    return out


rng8c = random.Random(88)
K.MIN_TRADES = 60
TRIALS, through, looked_good = 150, 0, 0
for _trial in range(TRIALS):
    Mn = {c: runs_mask(rng8c, 320) for c in C8}
    On = {}
    for st_ in ST8:
        xl = runs_x(rng8c, 320)
        On[(st_, 1, 1)] = xl
        On[(st_, -1, 1)] = [max(-4095, -x - 4) for x in xl]
        On[(st_, 1, 2)] = [max(-4095, x - 2) for x in xl]
        On[(st_, -1, 2)] = [max(-4095, -x - 6) for x in xl]
    fn = K.find(FakeBoard(SES8, Mn, On))
    through += bool(fn['beats'])
    looked_good += fn['best_t'] > 2.0
t('F8c: in 150 made-up worlds with nothing real in them, where the '
  'conditions come in runs and the results lean on the day before, a '
  'rule with a t above 2 turns up in most; a rule above luck in about '
  '3 of 41, as the count of rotations says, and not more',
  looked_good > 100 and 2 <= through <= 24)
print('       (nothing real: a t above 2 in %d of %d worlds; a rule above '
      'luck in %d)' % (looked_good, TRIALS, through))
C8d = (('notMon', ''),)
K.conditions = lambda: [C8d]
K.STRETCHES, K.BEAT = ((570, 600),), 1
xa = [None if i % 9 == 0 else 29 + (i * 37) % 23 for i in range(320)]
f_all = K.find(FakeBoard(SES8, {C8d: (1 << 320) - 1}, {
    ((570, 600), 1, 1): xa, ((570, 600), 1, 2): xa,
    ((570, 600), -1, 1): [None if x is None else -x for x in xa],
    ((570, 600), -1, 2): [None if x is None else -x for x in xa]}))
t('F8d: a rule must stand above the level, not at it: one that trades '
  'every day shows the same under every rotation, so it is luck\'s best '
  'each time and never above luck',
  f_all['beats'] == [] and f_all['top'][0]['rule'] == 'notMon@0930-1000:L'
  and f_all['top'][0]['t'] > 20 and
  near(f_all['top'][0]['t'], f_all['luck']['level'], 1e-5) and
  len(set(f_all['luck']['bests'])) == 1 and
  near(f_all['best_t'], f_all['luck']['level'], 1e-5))
xb = [None if i % 9 == 0 else -30 + (i * 37) % 23 for i in range(320)]
half8 = sum(1 << i for i in range(320) if i % 2)
f_bad = K.find(FakeBoard(SES8, {C8d: half8}, {
    ((570, 600), 1, 1): xb, ((570, 600), 1, 2): xb,
    ((570, 600), -1, 1): [None if x is None else -x - 100 for x in xb],
    ((570, 600), -1, 2): [None if x is None else -x - 100 for x in xb]}))
t8b = [K.t_of(*naive8) for naive8 in (
    (len(v_), sum(v_), sum(x * x for x in v_)) for v_ in (
        [xb[i] for i in range(320) if i % 2 and xb[i] is not None],
        [-xb[i] - 100 for i in range(320) if i % 2 and xb[i] is not None]))]
t('F8e: when every rule loses, luck\'s best and the best on NQ are still '
  'the largest t there is, a number below zero',
  max(t8b) < 0 and near(f_bad['best_t'], max(t8b), 1e-5) and
  near(f_bad['top'][0]['t'], max(t8b)) and
  [d['t'] < 0 for d in f_bad['top']] == [True, True] and
  all(-1000 < b < 0 for b in f_bad['luck']['bests']) and
  f_bad['luck']['level'] < 0 and
  [c['rules'] for c in f_bad['census']] == [0] * len(K.CENSUS))
(K.conditions, K.STRETCHES, K.MIN_TRADES, K.N_ROT, K.BEAT, K.YEARS,
 K.YEARS_UP) = save8

# ---------------------------------------------------------------------
# F9: a rule's years, halves and costs
# ---------------------------------------------------------------------
SES9 = [ymd(d) for d in weekdays(D(2016, 6, 1), D(2026, 6, 30))]
N9 = len(SES9)
ST9 = (570, 600)
C9 = (('r1', 'A'),)


def board9(year_x, n_trades=None, cost=1, skip=None):
    """x for each year (in 256ths), the same on every trade of it;
    `skip`: a year without a trade."""
    xs = [year_x.get(d[:4], 3) for d in SES9]
    m = (1 << N9) - 1
    if n_trades is not None:
        m = (1 << n_trades) - 1
    if skip:
        m = sum(1 << i for i, d in enumerate(SES9) if d[:4] != skip)
    return FakeBoard(SES9, {C9: m}, {
        (ST9, 1, 1): xs, (ST9, 1, 2): [x - cost for x in xs]})


d9 = K.detail(board9({'2018': -2}), C9, ST9, 1)
d9b = K.detail(board9({'2018': -2, '2023': -1}), C9, ST9, 1)
d9c = K.detail(board9({'2016': -9, '2026': -9, '2017': -1}), C9, ST9, 1)
d9h = K.detail(board9({y: -1 for y in ('2016', '2017', '2018', '2019',
                                       '2020')}), C9, ST9, 1)
d9z = K.detail(board9({y: 0 for y in ('2016', '2017', '2018', '2019',
                                      '2020')}), C9, ST9, 1)
d9n = K.detail(board9({}, skip='2019'), C9, ST9, 1)
d9n2 = K.detail(board9({'2018': -2}, skip='2019'), C9, ST9, 1)
d9k = K.detail(board9({}, cost=3), C9, ST9, 1)
d9k4 = K.detail(board9({}, cost=2), C9, ST9, 1)
n17 = sum(1 for d in SES9 if d[:4] == '2017')
t('F9: a rule\'s years are the sums of its x by calendar year, eight of '
  'the nine from 2017 to 2025 needed above zero, 2016 and 2026 not '
  'counted and a year without a trade not above zero; its halves are '
  'means to 2020 and from 2021, each needed above zero and not at it; '
  'its mean with costs doubled; 1,000 trades make it eligible',
  d9['trades'] == N9 and d9['years_up'] == 8 and d9['years_ok'] and
  d9b['years_up'] == 7 and not d9b['years_ok'] and
  d9c['years_up'] == 8 and d9c['years_ok'] and
  near(d9['years']['2017'], 3 * n17 / 256.0, 1e-3) and
  list(d9['years']) == [str(y) for y in range(2016, 2027)] and
  d9['halves_ok'] and near(d9['halves']['H2'], 3 / 256.0) and
  not d9h['halves_ok'] and d9h['halves']['H1'] < 0 < d9h['halves']['H2']
  and not d9z['halves_ok'] and d9z['halves']['H1'] == 0.0 and
  d9z['years_up'] == 5 and
  d9n['years_up'] == 8 and d9n['years_ok'] and '2019' not in d9n['years']
  and d9n2['years_up'] == 7 and not d9n2['years_ok']
  and d9['doubled_ok'] and near(d9['mean_costs_doubled'], d9['mean'] -
                               1 / 256.0) and
  not d9k['doubled_ok'] and d9k4['doubled_ok'] and
  [K.detail(board9({}, n_), C9, ST9, 1)['eligible']
   for n_ in (999, 1000)] == [False, True] and
  d9['rule'] == 'r1.A@0930-1000:L' and
  near(d9['mean'], sum(d9['years'].values()) / N9, 1e-3))


# ---------------------------------------------------------------------
# F10: the decision, on fabricated reports
# ---------------------------------------------------------------------
def rule10(name, **kw):
    d = dict(rule=name, trades=1500, mean=0.05, t=6.0,
             halves={'H1': 0.04, 'H2': 0.06}, years={}, years_up=9,
             mean_costs_doubled=0.03, eligible=True, years_ok=True,
             halves_ok=True, doubled_ok=True)
    d.update(kw)
    return d


R10 = ['r1.A@0930-1000:L', 'r5.A@0930-1000:L', 'r20.A@0930-1000:L',
       'r60.A@0930-1000:L', 'dd.A@0930-1000:L', 'absr.A@0930-1000:L',
       's.A@0930-1000:L', 'day1.A@0930-1000:L']
found10 = dict(
    wave44=K.W44_VERSION, part='market', market='NQ',
    menu=dict(quantities=67, conditions=9924, rules=1074712,
              eligible=900000),
    luck=dict(rotations=300, bests=[4.0] * 300, level=4.6), best_t=6.0,
    census=[dict(t=c, rules=1, luck_mean=0.5, luck_max=2)
            for c in K.CENSUS],
    beats=[rule10(R10[0]), rule10(R10[1], years_ok=False, years_up=7),
           rule10(R10[2], halves_ok=False),
           rule10(R10[3], doubled_ok=False), rule10(R10[4]),
           rule10(R10[5]), rule10(R10[6], eligible=False)],
    top=[rule10(R10[0]), rule10(R10[7], t=3.0)])


def conf10(mk, means):
    return dict(wave44=K.W44_VERSION, part='market', market=mk,
                rules={r: dict(trades=900, mean=m, t=1.0)
                       for r, m in means.items()})


es10 = conf10('ES', {R10[0]: 0.01, R10[1]: 0.01, R10[2]: 0.01,
                     R10[3]: 0.01, R10[4]: -0.01, R10[5]: 0.01,
                     R10[6]: 0.01, R10[7]: 0.02})
rt10 = conf10('RTY', {R10[0]: 0.02, R10[1]: 0.01, R10[2]: 0.01,
                      R10[3]: 0.01, R10[4]: 0.01, R10[5]: None,
                      R10[6]: 0.01, R10[7]: 0.02})
dec = K.decide([found10, es10, rt10])
bd = {d['rule']: d for d in dec['beats']}
t('F10a: a rule passes when it stands above luck, is eligible, is above '
  'zero in eight years, in each half and with costs doubled on NQ, and '
  'above zero on ES and on RTY; each alone stops it; a rule among the '
  'best that is not above luck cannot pass',
  dec['passed'] == [R10[0]] and bd[R10[0]]['passes'] and
  not any(bd[r]['passes'] for r in R10[1:7]) and
  bd[R10[4]]['other'] == {'ES': -0.01, 'RTY': 0.01} and
  bd[R10[5]]['other']['RTY'] is None and
  [d['rule'] for d in dec['top']] == [R10[0], R10[7]] and
  dec['top'][0]['beats_luck'] and dec['top'][0]['passes'] and
  not dec['top'][1]['beats_luck'] and not dec['top'][1]['passes'] and
  dec['level'] == 4.6 and dec['menu']['rules'] == 1074712 and
  K.decide([found10, conf10('ES', {}), rt10])['passed'] == [] and
  K.decide([found10, es10, conf10('RTY', {R10[0]: 0.0})])['passed'] == [])
t('F10b: the decision needs the three markets, each once, and only this '
  'wave\'s market reports',
  'the three markets; RTY is not given' in (stopped_with(
      lambda: K.decide([found10, es10])) or '') and
  'two reports of ES' in (stopped_with(
      lambda: K.decide([found10, es10, es10])) or '') and
  'not a market report' in (stopped_with(lambda: K.decide(
      [dict(found10, part='prices'), es10, rt10])) or '') and
  'not a market report' in (stopped_with(lambda: K.decide(
      [found10, dict(es10, wave44=K43.W43_VERSION), rt10])) or ''))


# ---------------------------------------------------------------------
# synthetic exports
# ---------------------------------------------------------------------
def to_utc(local_epoch):
    y = _dt.datetime.fromtimestamp(local_epoch, _dt.timezone.utc).year
    for off in (4, 5):
        u_ = local_epoch + off * 3600
        w = CX._dst_window(y)
        if (off == 4) == (w[0] <= u_ < w[1]):
            return u_
    return local_epoch + 5 * 3600


def stamp(d, minute):
    loc = int((_dt.datetime(d.year, d.month, d.day, tzinfo=_dt.timezone.utc)
               - EPOCH).total_seconds()) + minute * 60
    return _dt.datetime.fromtimestamp(to_utc(loc) + 60,
                                      _dt.timezone.utc).strftime(
                                          '%Y%m%d %H%M%S')


SPAN = weekdays(D(2020, 9, 1), D(2021, 4, 30))
CLOSED = {D(2020, 9, 7), D(2020, 11, 26), D(2020, 12, 25), D(2021, 1, 1),
          D(2021, 4, 2)}
SHORT = {D(2021, 1, 18), D(2021, 2, 15)}
TICKS = {'NQ': 0.25, 'ES': 0.25, 'RTY': 0.10}
T_MIN = list(range(-360, -350)) + list(range(170, 185)) + \
    list(range(500, 1000))
O_MIN = list(range(-360, -350)) + list(range(480, 965))


def make(folder, mk, seed, px0, sd, days_=SPAN, skip=(), full_on=(),
         plant=0.0):
    """One contract file of market mk. A traded market has a bar every
    minute of the evening's first ten, around 03:00 and from 08:20 to
    16:39. `plant`: from 13:00 to 14:00 the price goes on the way it
    went from 09:30 to 13:00."""
    traded = mk in K.MARKETS
    tick = TICKS[mk] if traded else W28.MARKETS[mk].tick
    rng = random.Random(seed)
    px = px0
    os.makedirs(folder, exist_ok=True)

    def snap(x):
        return round(round(x / tick) * tick, 9)
    with open(os.path.join(folder, '%s 12-21.Last.txt' % mk), 'a') as fh:
        for d in days_:
            if (d in CLOSED and d not in full_on) or d in skip:
                continue
            short = d in SHORT and d not in full_on
            p930, side = None, 0
            for mm in (T_MIN if traded else O_MIN):
                if short and mm >= 780:
                    break
                step = rng.gauss(0, sd)
                if mm == 780 and p930 is not None:
                    side = (px > p930) - (px < p930)
                if 780 <= mm < 840:
                    step += plant * side * px
                o = px
                px = snap(px + step)
                if mm == 569:
                    p930 = px
                h, lo = snap(max(o, px) + tick), snap(min(o, px) - tick)
                vol = 50 if mm < 570 or mm >= 960 else (
                    3000 if mm == 570 else 900 + rng.randrange(300))
                fh.write('%s;%r;%r;%r;%r;%d\n' % (stamp(d, mm), o, h, lo,
                                                  px, vol))
    return folder


def write_series(path, name, seed, v0, sd, first=D(2020, 3, 2),
                 last=D(2026, 6, 30), mult=True):
    rng = random.Random(seed)
    v = v0
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as fh:
        fh.write('observation_date,%s\n' % name)
        for d in weekdays(first, last):
            v = max(0.3, v * math.exp(rng.gauss(0, sd)) if mult
                    else v + rng.gauss(0, sd))
            fh.write('%s,%s\n' % (d.isoformat(), '' if d in CLOSED
                                  else '%.2f' % v))
    return path


EVENTS = dict(
    CPI=[D(2020, 9, 11), D(2020, 10, 13), D(2020, 11, 12), D(2020, 12, 10),
         D(2021, 1, 13), D(2021, 2, 10), D(2021, 3, 10), D(2021, 4, 13),
         D(2026, 6, 10)],
    NFP=[D(2020, 9, 4), D(2020, 10, 2), D(2020, 11, 6), D(2020, 12, 4),
         D(2021, 1, 8), D(2021, 2, 5), D(2021, 3, 5), D(2021, 4, 2),
         D(2026, 6, 5)],
    FOMC=[D(2020, 9, 16), D(2020, 11, 5), D(2020, 12, 16), D(2021, 1, 27),
          D(2021, 3, 17), D(2021, 4, 28), D(2026, 6, 17)])


def write_events(path, events=EVENTS):
    with open(path, 'w') as fh:
        fh.write('date,kind,source\n')
        for kind, ds in events.items():
            for d in ds:
                fh.write('%s,%s,synthetic\n' % (d.isoformat(), kind))
    return path


K42.MIN_DAYS = 60
K.HIST, K.HALF_K, K.QUARTER_K = 40, 21, 31
K.MIN_TRADES, K.N_ROT, K.BEAT = 40, 6, 1
K.YEARS, K.YEARS_UP = ('2020', '2021'), 2
FOLD = {}
for k_, (mk_, px_, sd_) in enumerate((
        ('NQ', 12000.0, 2.0), ('ES', 3500.0, 0.6), ('RTY', 1800.0, 0.5),
        ('6E', 1.18, 0.00005), ('6J', 0.0095, 0.000002),
        ('GC', 1800.0, 0.25), ('HG', 3.5, 0.001), ('CL', 45.0, 0.02),
        ('BTC', 20000.0, 15.0))):
    FOLD[mk_] = make(
        os.path.join(WORK, mk_), mk_, 100 + k_, px_, sd_,
        skip={D(2020, 10, 14)} if mk_ == 'NQ' else (),
        plant=0.00006 if mk_ in K.MARKETS else 0.0)
FRED = os.path.join(WORK, 'fred')
for k_, nm_ in enumerate(('VXNCLS', 'VIXCLS', 'RVXCLS')):
    write_series(os.path.join(FRED, nm_ + '.csv'), nm_, 300 + k_, 25.0, 0.05)
YF = write_series(os.path.join(FRED, 'DGS10.csv'), 'DGS10', 7, 2.0, 0.04,
                  mult=False)
EVF = write_events(os.path.join(FRED, 'events.csv'))
OUT = os.path.join(WORK, 'out')
os.makedirs(OUT)
LEDGER = os.path.join(WORK, 'ledger.json')
OTHER_WAVES = [                                  # already on the ledger
    dict(version=K43.W43_VERSION, part='prices', market='GC', at='-'),
    dict(version=K43.W43_VERSION, part='market', market='NQ', at='-'),
    dict(version=K43.W43_VERSION, part='decide', at='-',
         markets=['ES', 'NQ', 'RTY'], passed=[]),
    dict(version=K42.W42_VERSION, part='market', market='ES', at='-')]
with open(LEDGER, 'w') as fh_:
    json.dump(dict(reads=OTHER_WAVES), fh_)


def run(*argv):
    return said_by(lambda: K.main(list(argv) + ['--quiet'], ledger=LEDGER))


def p_out(mk):
    return os.path.join(OUT, K.PRICES_FILE % mk.lower())


def m_out(mk):
    return os.path.join(OUT, 'w44_%s.json' % mk.lower())


def market_args(mk, *more, **kw):
    return (FOLD[mk], '--market', mk, '--iv-dir', FRED, '--events', EVF,
            '--yield', YF, '--prices-dir', OUT, '--out', m_out(mk),
            '--workers', kw.get('workers', '1')) + more


# ---------------------------------------------------------------------
# F11: the prices of the other markets
# ---------------------------------------------------------------------
rc_early, out_early = run(*market_args('NQ'))
rc_lw, out_lw = said_by(lambda: K.main(
    [FOLD['GC'], '--prices', 'GC', '--out', os.path.join(WORK, 'lw.json')],
    ledger=os.path.join(WORK, 'no', 'such', 'ledger.json')))
bad_ledger = os.path.join(WORK, 'bad_ledger.json')
with open(bad_ledger, 'w') as fh_:
    fh_.write('not a ledger')
rc_lb, out_lb = said_by(lambda: K.main(
    [FOLD['GC'], '--prices', 'GC', '--out', os.path.join(WORK, 'lb.json')],
    ledger=bad_ledger))
rc_no, out_no = run(FOLD['GC'], '--prices', 'GC')
n_none = len(K.reads(LEDGER))
rc_p, out_p = {}, {}
for mk_ in K.OTHERS:
    rc_p[mk_], out_p[mk_] = run(FOLD[mk_], '--prices', mk_, '--out',
                                p_out(mk_))
rc_p2, out_p2 = run(FOLD['GC'], '--prices', 'GC', '--out', p_out('GC'))
rc_p3, out_p3 = run(FOLD['ES'], '--prices', 'ES', '--out', p_out('ES'))
pj = jload(p_out('CL'))
with W28.setup('CL'):
    rdj = W28.read(FOLD['CL'], 'CL')
    _d, _o, chj = S.build(rdj)


def bar_close(rd, contract, session, minute):
    b = rd.days[(contract, session)]['bars']
    return next(b[k + 3] for k in range(0, len(b), 4)
                if b[k] == minute * 60.0)


ij = 60
dj, pvj, cj = chj[ij]['session'], chj[ij - 1]['session'], chj[ij]['contract']
recj = next(r for r in pj['days'] if r['d'] == dj)
t('F11: the six other markets\' prices are read once each and recorded '
  'on a ledger that holds other waves\' reads and a decision of theirs: '
  'a night from 16:00 of the day before to 09:25 and a daily return, from '
  'the bars themselves; no rule is computed; a market read before them '
  'reads nothing; a stock index is no prices read here; nothing is read '
  'when the ledger cannot be written or cannot be read, or without a '
  'file for the report',
  rc_early == 2 and 'no read of the prices of 6E, 6J, GC, HG, CL, BTC' in
  out_early and
  rc_lw == 2 and 'cannot be written: a read must be on record' in out_lw
  and rc_lb == 2 and 'cannot be read' in out_lb and
  not os.path.exists(os.path.join(WORK, 'lw.json')) and
  not os.path.exists(os.path.join(WORK, 'lb.json')) and
  not os.path.exists(os.path.join(WORK, 'no')) and
  rc_no == 2 and 'give --out' in out_no and n_none == 0 and
  all(rc_p[mk_] == 0 for mk_ in K.OTHERS) and
  'read recorded (10 entries' in out_p['BTC'] and
  'no rule was computed' in out_p['BTC'] and
  rc_p2 == 2 and 'REFUSED: this wave has read the prices of GC' in out_p2
  and rc_p3 == 2 and '--prices is one of 6E, 6J, GC, HG, CL, BTC' in out_p3
  and pj['part'] == 'prices' and pj['market'] == 'CL' and
  pj['wave44'] == K.W44_VERSION and pj['trading_days'] == len(chj) and
  recj['prev'] == pvj and
  near(recj['night'], bar_close(rdj, cj, dj, 564) /
       bar_close(rdj, cj, pvj, 959) - 1.0) and
  near(recj['ret'], chj[ij]['ret']) and 'rules' not in pj and
  [r['part'] for r in K.reads(LEDGER)] == ['prices'] * 6 and
  len(K43.reads(LEDGER)) == 3 and len(K42.reads(LEDGER)) == 1 and
  jload(LEDGER)['reads'][:4] == OTHER_WAVES)

# ---------------------------------------------------------------------
# F12: NQ, where the rules are found
# ---------------------------------------------------------------------
rc_c0, out_c0 = run(*market_args('ES', '--rules', m_out('NQ')))
rc_w0, out_w0 = run(*market_args('NQ', workers='0'))
rc_wx, out_wx = run(*market_args('NQ', workers='many'))
rc_n, out_n = run(*market_args('NQ'))
rc_n2, out_n2 = run(*market_args('NQ'))
nq = jload(m_out('NQ'))


def apart(folder, mk, rt):
    """The planted rule on a market's own bars, worked out apart: long
    from 13:00 to 14:00 on the full days whose morning is above the
    median of its last 40. -> (trading days, trades, mean x, t)."""
    rd, _chk = W25.read(folder, mk)
    _d, _o, ch = S.build(rd)
    vol = L27.daily_vol(ch)
    px = K40.Prices(rd)
    con = ch[0]['contract']
    ses = [r['session'] for r in ch]

    def P(d, T):
        return px.at(con, d, T)
    days, hist = [], []
    for d in ses:
        if not (P(d, 780) and P(d, 570)):
            continue
        v = P(d, 780) / P(d, 570) - 1.0
        if len(hist) >= 40 and sum(1 for u in hist[-40:] if v > u) >= 21 \
                and P(d, 960) and vol.get(d):
            days.append(d)
        hist.append(v)
    bench = {}
    for h in ('H1', 'H2'):
        vv = [(P(d, 840) / P(d, 780) - 1.0) / vol[d] for d in ses
              if S.half_of(d) == h and vol.get(d) and P(d, 780) and
              P(d, 840)]
        bench[h] = sum(vv) / len(vv)
    xs = [K.keep((P(d, 840) / P(d, 780) - 1.0 - rt / P(d, 780)) / vol[d] -
                 bench[S.half_of(d)]) for d in days]
    return (len(ch), len(xs), sum(xs) / 256.0 / len(xs),
            K.t_of(len(xs), sum(xs), sum(x * x for x in xs)))


PLANT = 'm1300.A@1300-1400:L'
beats_n = {d['rule']: d for d in nq['beats']}
pl = beats_n.get(PLANT, {})
ap_n = apart(FOLD['NQ'], 'NQ', 0.5)
t('F12a: NQ is read once, after the prices, and recorded; a confirming '
  'market is not read before it; its report gives the menu, the eligible '
  'rules, every rotation\'s best, the level, the census and the fifty best',
  rc_c0 == 2 and 'NQ is read first' in out_c0 and
  rc_w0 == 2 and rc_wx == 2 and '--workers is a whole number' in out_w0 and
  '--workers is a whole number' in out_wx and
  rc_n == 0 and 'read recorded (11 entries' in out_n and
  rc_n2 == 2 and 'REFUSED: this wave has read NQ' in out_n2 and
  nq['market'] == 'NQ' and nq['index'] == 'VXNCLS' and
  nq['menu']['quantities'] == 67 and nq['menu']['conditions'] == 9924 and
  nq['menu']['rules'] == 1074712 and
  0 < nq['menu']['eligible'] < 1074712 and
  nq['luck']['rotations'] == 6 and len(nq['luck']['bests']) == 6 and
  near(nq['luck']['level'], max(nq['luck']['bests'])) and
  nq['luck']['offsets'] == [K.offset(j, ap_n[0]) for j in range(6)] and
  len(nq['top']) == 50 and nq['top'][0]['t'] == nq['beats'][0]['t'] and
  near(nq['best_t'], nq['top'][0]['t'], 1e-5) and
  [c['t'] for c in nq['census']] == list(K.CENSUS) and
  nq['trading_days'] == ap_n[0] and
  nq['holidays']['unlisted_closed'] == ['20201014'] and
  near(nq['round_trip'], 0.5) and
  all(nq['with_state'][nm] > 60 for nm in ('r1', 'night', 'm1300', 'w1400',
                                           'ivx', 'oCL', 'nBTC', 'dy1',
                                           'part1', 'nrng')))
t('F12b: the planted rule stands above luck, and its trades, its mean and '
  'its t are the bars\' own closes worked out apart: long from 13:00 to '
  '14:00 on the full days whose morning is above the median of its last '
  '40',
  PLANT in beats_n and pl['trades'] == ap_n[1] > 40 and
  near(pl['mean'], ap_n[2], 1e-9) and near(pl['t'], ap_n[3], 1e-9) and
  pl['t'] > nq['luck']['level'] and
  pl['eligible'] and pl['halves_ok'] and pl['doubled_ok'] and
  pl['years_ok'] and 'm1300.B@1300-1400:S' in beats_n and
  all(d['t'] > nq['luck']['level'] - 1e-6 for d in nq['beats']) and
  all(d['t'] <= nq['luck']['level'] + 1e-6 or d['rule'] in beats_n
      for d in nq['top']) and
  [d['t'] for d in nq['beats']] ==
  sorted((d['t'] for d in nq['beats']), reverse=True) and
  all(st_[0] < 840 and st_[1] > 780 for st_ in (
      K.parse_rule(d['rule'])[1] for d in nq['top'][:10])))

print('       (made-up NQ: %d of the rules eligible; luck\'s bests %s; %d '
      'rules above the level; the planted rule\'s t %.2f)' % (
          nq['menu']['eligible'],
          ' '.join('%.2f' % b for b in nq['luck']['bests']),
          len(nq['beats']), pl.get('t') or 0.0))

# ---------------------------------------------------------------------
# F13: ES and RTY, the rules NQ's report names
# ---------------------------------------------------------------------
rc_e0, out_e0 = run(*market_args('ES'))
bad_rules = os.path.join(WORK, 'bad_rules.json')
with open(bad_rules, 'w') as fh_:
    json.dump(dict(nq, market='ES'), fh_)
rc_e1, out_e1 = run(*market_args('ES', '--rules', bad_rules))
with open(bad_rules, 'w') as fh_:
    json.dump(dict(nq, wave44=K43.W43_VERSION), fh_)
rc_e3, out_e3 = run(*market_args('ES', '--rules', bad_rules))
rc_e, out_e = run(*market_args('ES', '--rules', m_out('NQ')))
rc_r, out_r = run(*market_args('RTY', '--rules', m_out('NQ')))
es, rty = jload(m_out('ES')), jload(m_out('RTY'))
want_rules = [d['rule'] for d in nq['beats']] + [
    d['rule'] for d in nq['top'] if d['rule'] not in beats_n]
ap_e = apart(FOLD['ES'], 'ES', 0.35)
ap_r = apart(FOLD['RTY'], 'RTY', 0.20)
EVE_RULE = 'notMon+after.NH@eve-0930:S'
two13 = K.run_confirm(FOLD['ES'], 'ES', dict(
    nq, beats=[], top=[dict(rule=EVE_RULE), dict(rule=PLANT)]),
    FRED, EVF, YF, OUT)
t('F13: ES and RTY are each read once with NQ\'s report and compute only '
  'the rules it names (those above luck, then the rest of the fifty '
  'best), each on the market\'s own bars, index and costs, as worked out '
  'apart; the planted rule is above zero on both',
  rc_e0 == 2 and 'give --rules' in out_e0 and
  rc_e1 == 2 and '--rules must be the NQ report' in out_e1 and
  rc_e3 == 2 and '--rules must be the NQ report' in out_e3 and
  len(want_rules) >= len(nq['beats']) > 0 and
  K.named_rules(dict(beats=[dict(rule='a'), dict(rule='b')],
                     top=[dict(rule='b'), dict(rule='c')])) ==
  ['a', 'b', 'c'] and
  list(two13['rules']) == [EVE_RULE, PLANT] and two13['n_rules'] == 2 and
  two13['rules'][PLANT] == es['rules'][PLANT] and
  two13['rules'][EVE_RULE]['trades'] > 30 and
  es['trading_days'] == ap_e[0] and
  es['rules'][PLANT]['trades'] == ap_e[1] and
  near(es['rules'][PLANT]['mean'], ap_e[2], 1e-9) and
  near(es['rules'][PLANT]['t'], ap_e[3], 1e-9) and
  rty['rules'][PLANT]['trades'] == ap_r[1] and
  near(rty['rules'][PLANT]['mean'], ap_r[2], 1e-9) and
  near(rty['rules'][PLANT]['t'], ap_r[3], 1e-9) and
  rc_e == 0 and rc_r == 0 and 'read recorded (13 entries' in out_r and
  list(es['rules']) == want_rules == list(rty['rules']) and
  len(want_rules) == len(set(want_rules)) >= len(nq['beats']) and
  es['index'] == 'VIXCLS' and rty['index'] == 'RVXCLS' and
  es['n_rules'] == len(want_rules) and
  es['rules'][PLANT]['mean'] > 0 and rty['rules'][PLANT]['mean'] > 0 and
  es['rules'][PLANT]['trades'] > 30 and
  near(es['round_trip'], 0.35) and near(rty['round_trip'], 0.20) and
  'menu' not in es)

# ---------------------------------------------------------------------
# F14: the gates and the files beside
# ---------------------------------------------------------------------
f_hole = make(os.path.join(WORK, 'hole', 'GC'), 'GC', 5, 1800.0, 0.25,
              skip=set(weekdays(D(2020, 11, 2), D(2020, 11, 13))))
f_hol = make(os.path.join(WORK, 'hol', 'ES'), 'ES', 101, 3500.0, 0.6,
             full_on={D(2021, 1, 18)})
ev_short = write_events(os.path.join(WORK, 'events_short.csv'),
                        {k: [d for d in v if d.year < 2026]
                         for k, v in EVENTS.items()})
y_short = write_series(os.path.join(WORK, 'y_short.csv'), 'DGS10', 7, 2.0,
                       0.04, last=D(2026, 5, 29), mult=False)
y_late = write_series(os.path.join(WORK, 'y_late.csv'), 'DGS10', 7, 2.0,
                      0.04, first=D(2021, 1, 4), mult=False)
only_gc = os.path.join(WORK, 'only_gc')
os.makedirs(only_gc)
shutil.copy(p_out('GC'), only_gc)
w43_p = os.path.join(WORK, 'w43_p')
shutil.copytree(OUT, w43_p)
with open(os.path.join(w43_p, K.PRICES_FILE % 'btc'), 'w') as fh_:
    json.dump(dict(jload(p_out('BTC')), wave44=None,
                   wave43=K43.W43_VERSION), fh_)


swap_p = os.path.join(WORK, 'swap_p')
shutil.copytree(OUT, swap_p)
shutil.copy(p_out('GC'), os.path.join(swap_p, K.PRICES_FILE % 'hg'))
with open(os.path.join(swap_p, K.PRICES_FILE % 'cl'), 'w') as fh_:
    json.dump(dict(jload(p_out('CL')), part='market'), fh_)
y_edge = write_series(os.path.join(WORK, 'y_edge.csv'), 'DGS10', 7, 2.0,
                      0.04, last=D(2026, 6, 1), mult=False)
y_same = write_series(os.path.join(WORK, 'y_same.csv'), 'DGS10', 7, 2.0,
                      0.04, first=D(2020, 9, 1), mult=False)


def es_board(folder=None, iv=FRED, ev=EVF, y=YF, prices=OUT):
    return stopped_with(lambda: K.board_of(folder or FOLD['ES'], 'ES', iv,
                                           ev, y, prices))


K42.MIN_DAYS = 10 ** 6
few14 = es_board()
K42.MIN_DAYS = 60
t('F14: the gates are wave forty-two\'s and the files beside are checked '
  'first: a hole unless --gaps-ok, too few days, a listed holiday that is '
  'a full day, a missing index, events or yield file, one that ends '
  'before 2026-06-01 or holds nothing before the first trading day, or '
  'the prices of a market missing, another market\'s, another wave\'s or '
  'no prices report, each stop the read',
  'no day session between 20201030 and 20201116' in (stopped_with(
      lambda: K.run_prices(f_hole, 'GC')) or '') and
  K.run_prices(f_hole, 'GC', gaps_ok=True)['gaps'] ==
  [['20201030', '20201116']] and
  'trading days; 1000000 are needed' in (few14 or '') and
  'a full day on 20210118' in (es_board(f_hol) or '') and
  'the index file cannot be read' in (es_board(
      iv=os.path.join(WORK, 'nowhere')) or '') and
  'give --events' in (es_board(ev=None) or '') and
  'day from 2026-06 on' in (es_board(ev=ev_short) or '') and
  'give --yield' in (es_board(y=None) or '') and
  'does not reach 2026-06' in (es_board(y=y_short) or '') and
  K.load_beside(FRED, EVF, y_edge)[2][-1][0] == '20260601' and
  'starts on 20210104: it holds no value before the first ES trading day '
  '(20200901)' in (es_board(y=y_late) or '') and
  'starts on 20200901: it holds no value before the first ES trading day '
  '(20200901)' in (es_board(y=y_same) or '') and
  'the prices of HG, CL are needed first' in (
      es_board(prices=swap_p) or '') and
  'the prices of 6E, 6J, HG, CL, BTC are needed first' in
  (es_board(prices=only_gc) or '') and
  'the prices of BTC are needed first' in (es_board(prices=w43_p) or '') and
  'unknown market' in (stopped_with(
      lambda: K.run_prices(FOLD['GC'], 'ES')) or '') and
  'a confirming market is ES or RTY' in (stopped_with(
      lambda: K.run_confirm(FOLD['NQ'], 'NQ', nq, FRED, EVF, YF, OUT))
      or '') and CX.REFUSE_FROM == '20260701')



def file_values(path):
    """{YYYYMMDD: value} of a file as write_series wrote it."""
    out = {}
    with open(path) as fh:
        for ln in fh.read().split('\n')[1:]:
            d, _c, v = ln.partition(',')
            if v:
                out[d.replace('-', '')] = float(v)
    return out


b_es, h_es = K.board_of(FOLD['ES'], 'ES', FRED, EVF, YF, OUT)
ses_e = b_es.ctx.ses
ie = 100
d1e = ses_e[ie - 1]
vix, vxn = (file_values(os.path.join(FRED, nm_ + '.csv'))
            for nm_ in ('VIXCLS', 'VXNCLS'))
yv_e = file_values(YF)
cl_e = {r['d']: r for r in pj['days']}
ev_days = sorted(ymd(d) for ds in EVENTS.values() for d in ds
                 if ymd(d) in ses_e)
t('F14b: the files reach the quantities of the market they belong to: '
  'the market\'s own index, the yield, the other markets\' recorded '
  'prices and the events file\'s days',
  b_es.vals['iv'][ie] == vix[d1e] != vxn[d1e] and
  near(b_es.vals['dy1'][ie], yv_e[d1e] - yv_e[ses_e[ie - 2]]) and
  b_es.vals['oCL'][ie] == cl_e[d1e]['ret'] and
  b_es.vals['nCL'][ie] == cl_e[ses_e[ie]]['night'] and
  b_es.vals['nCL'][ie] != b_es.vals['oCL'][ie + 1] and
  [d for i, d in enumerate(ses_e) if not b_es.cal['notEvent'] >> i & 1]
  == ev_days and len(ev_days) > 15 and
  h_es['index'] == 'VIXCLS' and near(h_es['round_trip'], 0.35) and
  h_es['yield_span'][0] < ses_e[0] and
  h_es['full_days'] == sum(1 for i in range(b_es.n) if b_es.ctx.full(i))
  and 0 < h_es['full_days'] < b_es.n)

# ---------------------------------------------------------------------
# F15: the decision, once, through the command
# ---------------------------------------------------------------------
o_dec = os.path.join(OUT, 'w44.json')
rc_a, out_a = run('--decide', m_out('NQ'), m_out('ES'))
rc_a2, out_a2 = run('--decide', m_out('NQ'), m_out('ES'), m_out('RTY'),
                    m_out('RTY'), '--final')
rc_a3, out_a3 = run('--decide', m_out('NQ'), m_out('ES'), m_out('ES'))
rc_b, out_b = run('--decide', m_out('NQ'), m_out('ES'), m_out('RTY'))
n_shown = len(K.reads(LEDGER))
stray = os.path.join(WORK, 'stray.json')
with open(stray, 'w') as fh_:
    json.dump(dict(rty, market='YM'), fh_)
rc_c, out_c = run('--decide', m_out('NQ'), m_out('ES'), stray, '--final')
rc_d, out_d = run('--decide', m_out('NQ'), m_out('ES'), m_out('RTY'),
                  '--final', '--out', o_dec)
rc_e2, out_e2 = run('--decide', m_out('NQ'), m_out('ES'), m_out('RTY'),
                    '--final')
rc_f, out_f = run(FOLD['GC'], '--prices', 'GC', '--out',
                  os.path.join(WORK, 'again.json'))
rc_g, out_g = run(FOLD['NQ'], '--market', 'NQ', '--out',
                  os.path.join(WORK, 'no', 'such', 'w.json'))
led = K.reads(LEDGER)
decided = jload(o_dec)
db = {d['rule']: d for d in decided['beats']}
t('F15a: the decision is shown first and made once with --final, on the '
  'three markets and on no report without a read; after it nothing is '
  'read; the ledger holds six prices reads, three market reads, the '
  'decision and what passed',
  rc_a == 2 and 'needs the three market reports' in out_a and
  'RTY is not given' in out_a and
  rc_a2 == 2 and 'one of them is given twice' in out_a2 and
  rc_a3 == 2 and 'RTY is not given' in out_a3 and
  rc_b == 0 and 'would be made on: NQ, ES, RTY.' in out_b and
  n_shown == 9 and
  rc_c == 2 and 'the ledger has no read of YM' in out_c and
  rc_d == 0 and 'THE DECISION' in out_d and
  'decision recorded (14 entries' in out_d and
  rc_e2 == 2 and 'decision has been made' in out_e2 and
  rc_f == 2 and 'no market is read after it' in out_f and
  rc_g == 2 and 'cannot be written' in out_g and
  [x['part'] for x in led] == ['prices'] * 6 + ['market'] * 3 + ['decide']
  and [x['market'] for x in led[:9]] == list(K.OTHERS) + ['NQ', 'ES',
                                                          'RTY'] and
  jload(LEDGER)['reads'] == OTHER_WAVES + led and
  all(x['version'] == K.W44_VERSION for x in led) and
  led[6]['n'] == 1074712 and led[9]['passed'] == decided['passed'])
t('F15b: the decision made from the three reports: the planted rule '
  'passes, with what it showed on ES and RTY beside it; every rule that '
  'passed stood above luck and above zero on both',
  PLANT in decided['passed'] and db[PLANT]['passes'] and
  db[PLANT]['other']['ES'] == es['rules'][PLANT]['mean'] and
  db[PLANT]['other']['RTY'] == rty['rules'][PLANT]['mean'] and
  all(db[r]['other']['ES'] > 0 and db[r]['other']['RTY'] > 0 and
      db[r]['eligible'] and db[r]['years_ok'] and db[r]['halves_ok'] and
      db[r]['doubled_ok'] for r in decided['passed']) and
  len(decided['passed']) <= len(decided['beats']) == len(nq['beats']) and
  len(decided['top']) == 50 and decided['level'] == nq['luck']['level'])

# ---------------------------------------------------------------------
# F16: what is printed, and nothing left behind
# ---------------------------------------------------------------------
txt = K.text(nq)
txt_dec = K.text(decided)
lines_dec = txt_dec.split('\n')
lines10 = K.text(dec).split('\n')               # one passes, six do not
home_after = open(HOME_LEDGER, 'rb').read() \
    if os.path.exists(HOME_LEDGER) else None
t('F16: the texts say what the numbers are and that nothing was traded; '
  'the home ledger is untouched',
  'THE MENU: 67 quantities, 9924 conditions, 1074712 rules' in txt and
  'LUCK: 6 rotations.' in txt and 'A rule needs a t above' in txt and
  'THE CENSUS' in txt and nq['top'][0]['rule'] in txt and
  'No order was placed.' in txt and
  'THE DECISION' in txt_dec and 'ABOVE LUCK' in txt_dec and
  'PASSED: ' in txt_dec and decided['passed'][0] in txt_dec and
  all(any(ln.endswith('   %s   PASSED' % d['rule']) for ln in lines_dec)
      == d['passes'] for d in decided['beats'][:30]) and
  sum(1 for ln in lines_dec if ln.endswith('   PASSED')) ==
  sum(1 for d in decided['beats'][:30] if d['passes']) > 0 and
  [any(ln.endswith('   %s   PASSED' % r) for ln in lines10)
   for r in R10[:7]] == [True] + [False] * 6 and
  sum(1 for ln in lines10 if ln.endswith(R10[1])) == 1 and
  'No order was placed.' in txt_dec and
  'The rules NQ\'s report names, on ES\'s own bars' in K.text(es) and
  'Prices only: no rule was computed' in K.text(pj) and
  'PASSED: nothing' in K.text(K.decide([dict(found10, beats=[]), es10,
                                        rt10])) and
  home_after == home_before)

shutil.rmtree(WORK, ignore_errors=True)
n_ok = sum(1 for _n, ok in OK if ok)
print('%d/%d tests passed' % (n_ok, len(OK)))
sys.exit(0 if n_ok == len(OK) else 1)
