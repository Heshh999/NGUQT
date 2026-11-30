#!/usr/bin/env python3
# MROF-YT-W36-RANGE2-1.0 suite. The three quantities and every input by
# hand, least squares with a constant on exact data, the walk forward
# without a look ahead, the level errors and the odds by hand, a
# market's numbers against independent sums on a tape whose range
# follows the gap and the first minutes, the events as inputs, the rank
# correlation with ties, the pooled fit against a fit with one level a
# market, the verdicts on fabricated reports, and the reads and the
# ledger end to end on synthetic NinjaTrader-format exports. Synthetic
# data verifies CODE BEHAVIOR only, never market evidence. No order,
# fill or P&L exists.
import collections
import datetime as _dt
import io
import json
import math
import os
import random
import shutil
import sys
import tempfile
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import mrofyt_confirm25 as W25       # noqa: E402
import mrofyt_context as CX          # noqa: E402
import mrofyt_markets28 as W28       # noqa: E402
import mrofyt_range34 as W34         # noqa: E402
import mrofyt_range36 as M           # noqa: E402
import mrofyt_screen15 as S          # noqa: E402

OK = []


def t(name, cond):
    OK.append((name, bool(cond)))
    print('  %-72s %s' % (name[:72], 'PASS' if cond else 'FAIL'))


def near(a, b, tol=1e-9):
    return a is not None and abs(a - b) <= tol


def said_by(fn):
    buf = io.StringIO()
    with redirect_stdout(buf):
        rc = fn()
    return rc, buf.getvalue()


def stopped(fn):
    try:
        fn()
    except CX.ContextDataError as exc:
        return str(exc)
    return None


WORK = tempfile.mkdtemp(prefix='mrofyt_w36_')
N = S.N_MIN
D = _dt.date
OD = collections.OrderedDict
REG = ' '.join(open(os.path.join(HERE, M.REGISTRATION),
                    encoding='utf-8').read().split())


def day(session, o, pc, marks, vol=1.0):
    c, last = [], o
    for j in range(1, N + 1):
        last = marks.get(j, last)
        c.append(last)
    return S.Day(session, 'NQ 12-21', o, pc, c, list(c), list(c),
                 [vol] * N)


def weekdays(first, last):
    out, d = [], first
    while d <= last:
        if d.weekday() < 5:
            out.append(d)
        d += _dt.timedelta(days=1)
    return out


def ymd(d):
    return d.strftime('%Y%m%d')


EPOCH = _dt.datetime(1970, 1, 1, tzinfo=_dt.timezone.utc)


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
    return _dt.datetime.fromtimestamp(to_utc(loc) + 60, _dt.timezone.utc
                                      ).strftime('%Y%m%d %H%M%S')


def snap(x, tick):
    return round(round(x / tick) * tick, 2)


def make_rows(first, last, seed, tick=0.25, px0=10000.0, sd=2.0):
    """[(date, row)]: every weekday from `first` to `last` has bars
    08:30-16:14 ET, a random walk on the tick that opens a little back
    toward px0, wilder and busier on some days than on others; one stray
    bar on every Saturday and Sunday."""
    rng = random.Random(seed)
    px = pc = px0
    out, d = [], first
    while d <= last:
        if d.weekday() >= 5:
            out.append((d, '%s;%.2f;%.2f;%.2f;%.2f;1' % (
                stamp(d, 11 * 60), px, px, px, px)))
        else:
            px = snap(pc + 0.1 * (px0 - pc) + rng.gauss(0, 10.0 * sd), tick)
            wild = sd * rng.choice((0.6, 1.0, 1.0, 1.8))
            busy = rng.choice((1, 2, 3))
            for m in range(8 * 60 + 30, 16 * 60 + 15):
                o = px
                px = snap(px + rng.gauss(0, wild), tick)
                h, lo = max(o, px) + tick, min(o, px) - tick
                v = 50 if m < 9 * 60 + 30 else busy * (
                    3000 if m == 9 * 60 + 30 else 900)
                out.append((d, '%s;%.2f;%.2f;%.2f;%.2f;%d' % (
                    stamp(d, m), o, h, lo, px, v)))
                if m == 15 * 60 + 59:
                    pc = px
        d += _dt.timedelta(days=1)
    return out


def write(folder, name, rows):
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, name), 'w') as fh:
        fh.write('\n'.join(r for _d, r in rows) + '\n')
    return folder


def iv_file(name, series, values, head='observation_date'):
    p = os.path.join(WORK, name)
    with open(p, 'w') as fh:
        fh.write('%s,%s\n' % (head, series))
        for d, v in values:
            fh.write('%s,%s\n' % (d, v))
    return p


# ---------------------------------------------------------------------
# M1: the three quantities and the first minutes, by hand
# ---------------------------------------------------------------------
d1 = day('20210104', 1000.0, 1000.0, {3: 1004.0, 5: 998.0, 20: 1010.0,
                                      25: 1003.0, 100: 990.0, 300: 1000.0})
t('M1: R after 09:35 is the range of minutes 6 to 390 and R after 10:00 '
  'that of minutes 31 to 390, each over the open; the first minutes\' '
  'range is that of minutes 1 to 5 and of 1 to 30; none holds a minute '
  'of the other side',
  near(W34.cash_range(d1), 0.020, 1e-12) and
  near(M.rest_range(d1, 0), 0.020, 1e-12) and
  near(M.rest_range(d1, 5), 0.020, 1e-12) and
  near(M.rest_range(d1, 30), 0.013, 1e-12) and
  near(M.first_range(d1, 5), 0.006, 1e-12) and
  near(M.first_range(d1, 30), 0.012, 1e-12) and
  near(M.first_range(d1, 2), 0.0, 1e-12) and
  near(M.rest_range(d1, 300), 0.0, 1e-12) and
  M.REST == OD((('y5', 5), ('y30', 30))) and
  M.FIRST == OD((('five', 5), ('thirty', 30))) and
  list(M.QUANTITIES.values()) == ['R', 'R after 09:35', 'R after 10:00'])

# ---------------------------------------------------------------------
# M2: every input by hand
# ---------------------------------------------------------------------
WD2 = weekdays(D(2021, 1, 4), D(2021, 3, 5))          # 45 sessions


def u2(i):
    return 0.5 + 0.1 * i


def w2(i):
    return 0.25 + 0.05 * i


def ret2(i):
    return None if i == 35 else 0.001 * ((i % 5) - 2)


days2, order2, chain2, prev = {}, [], [], None
for i, d in enumerate(WD2):
    s = ymd(d)
    a, b = 0.6 * (10 + i), 0.4 * (10 + i)
    days2[s] = day(s, 1000.0, 990.0 if i % 2 == 0 else 1005.0, {
        2: 1000.0 + u2(i), 4: 1000.0 - w2(i), 10: 1000.0 + 2 * u2(i),
        100: 1000.0 + a, 200: 1000.0 - b, 300: 1000.0}, vol=10.0 + i)
    order2.append(s)
    if s == '20210208':            # a trading day that is not eligible
        chain2.append(dict(session='20210206', prev=prev, ret=0.05))
        prev = '20210206'
    chain2.append(dict(session=s, prev=prev, ret=ret2(i)))
    prev = s
R2_ = [(10 + i) / 1000.0 for i in range(45)]
iv2 = [(ymd(d), 15.0 + i) for i, d in enumerate(WD2)]
ev2 = OD((('FOMC', {order2[30]}), ('CPI', {order2[30], order2[31]})))
tab2 = M.table(days2, order2, chain2, iv2, ev2)
tab2n = M.table(days2, order2, chain2, iv2)
r30, r31 = tab2[30], tab2[31]
i25 = order2.index('20210208')


def wmean(i, c):
    lam = c / (1.0 + c)
    w = [lam ** (k - 1) for k in range(1, i + 1)]
    return sum(a * R2_[i - k] for k, a in zip(range(1, i + 1), w)) / sum(w)


t('M2: the index\'s last value, its last 5 and its last 22; yesterday\'s '
  'move and the gap as an up size and a down size; the event days as 1 '
  'or 0; the four weighted means of every previous range; the first '
  'minutes\' range and their volume over its mean of the 14 sessions '
  'before; an input that does not exist leaves the session out',
  len(tab2) == 45 and
  near(r30['y'], math.log(R2_[30]), 1e-12) and
  near(r30['y5'], math.log(R2_[30]), 1e-12) and
  near(r30['y30'], math.log(R2_[30]), 1e-12) and
  near(r30['iv3'][0], math.log(15.0 + 29), 1e-12) and
  r30['iv3'][0] == r30['iv'] and
  near(r30['iv3'][1], math.log(15.0 + 27), 1e-12) and
  near(r30['iv3'][2], math.log(15.0 + 18.5), 1e-12) and
  tab2[21]['iv3'] is None and tab2[22]['iv3'] is not None and
  near(r30['prev'][0], 0.2, 1e-12) and r30['prev'][1] == 0.0 and
  r31['prev'][0] == 0.0 and near(r31['prev'][1], 0.2, 1e-12) and
  tab2[33]['prev'] == (0.0, 0.0) and
  near(tab2[i25]['prev'][0], 5.0, 1e-12) and i25 == 25 and
  tab2[0]['prev'] is None and tab2[36]['prev'] is None and
  near(r30['gap'][0], 100.0 * math.log(1000.0 / 990.0), 1e-12) and
  r30['gap'][1] == 0.0 and r31['gap'][0] == 0.0 and
  near(r31['gap'][1], 100.0 * math.log(1005.0 / 1000.0), 1e-12) and
  r30['ev'] == (1.0, 1.0, 0.0) and r31['ev'] == (0.0, 1.0, 0.0) and
  tab2[32]['ev'] == (0.0, 0.0, 0.0) and tab2n[30]['ev'] is None and
  all(near(r30['exp'][j], math.log(wmean(30, c)), 1e-12)
      for j, c in enumerate((1, 5, 25, 125))) and
  all(near(tab2[22]['exp'][j], math.log(wmean(22, c)), 1e-12)
      for j, c in enumerate((1, 5, 25, 125))) and
  tab2[21]['exp'] is None and
  near(r30['five'][0], math.log((u2(30) + w2(30)) / 1000.0), 1e-12) and
  near(r30['five'][1], math.log(40.0 / 32.5), 1e-12) and
  near(r30['thirty'][0], math.log((2 * u2(30) + w2(30)) / 1000.0), 1e-12)
  and near(r30['thirty'][1], math.log(40.0 / 32.5), 1e-12) and
  tab2[13]['five'] is None and tab2[14]['five'] is not None and
  [r['session'] for r in M.usable(tab2)] ==
  [s for i, s in enumerate(order2) if i >= 22 and i != 36] and
  M.sizes(0.012) == (1.2, 0.0) and M.sizes(None) is None and
  near(M.sizes(-0.004)[1], 0.4, 1e-12) and M.sizes(-0.004)[0] == 0.0 and
  M.inputs(('H', 'I'))(r30) == list(r30['har']) + [r30['iv']] and
  M.inputs(('I3', 'G'))(r30) == list(r30['iv3']) + list(r30['gap']) and
  M.inputs(('F5R',))(r30) == [r30['five'][0]] and
  M.inputs(('F30V',))(r30) == [r30['thirty'][1]] and
  (M.IV_N, M.CENTRES, M.EXP_MIN, M.VOL_N) ==
  ((1, 5, 22), (1, 5, 25, 125), 22, 14) and
  M.EVENT_INPUTS == ('FOMC', 'CPI', 'NFP'))

# ---------------------------------------------------------------------
# M3: least squares with a constant
# ---------------------------------------------------------------------
rng = random.Random(3)
X3 = [[rng.gauss(0, 1), rng.gauss(5, 2)] for _k in range(40)]
y3 = [1.0 + 2.0 * a - 3.0 * b for a, b in X3]
b3 = M.solve(X3, y3)
y3n = [v + rng.gauss(0, 0.5) for v in y3]
b3n = M.solve(X3, y3n)
b3o = W34.ols([[1.0] + x for x in X3], y3n)
X3z = [[a, 0.0, b] for a, b in X3]
b3z = M.solve(X3z, y3n)
b3h = M.solve([[v] for v in (1.0, 2.0, 3.0, 4.0)], [2.0, 4.0, 5.0, 4.0])


def refused(X, y):
    try:
        M.solve(X, y)
    except ValueError:
        return True
    return False


rows3 = [dict(session='2020%04d' % k, y=v, har=tuple(x) + (0.0,), iv=0.0)
         for k, (x, v) in enumerate(zip(X3 * 2, y3n * 2))]
b3f = M.fit(rows3, M.inputs(('H', 'I')), 'y', 'X')
t('M3: least squares with a constant gives back 1, 2 and -3 on data '
  'built from them, is the plain least squares on noisy data, and by '
  'hand a slope of 0.7 from 2; an input that is 0 on every row gets 0 '
  'and changes nothing else; an input that never moves is refused, and '
  'fewer than 60 sessions stop a fit',
  all(near(g, w, 1e-9) for g, w in zip(b3, (1.0, 2.0, -3.0))) and
  all(near(g, w, 1e-9) for g, w in zip(b3n, b3o)) and
  b3z[2] == 0.0 and near(b3z[0], b3n[0], 1e-12) and
  near(b3z[1], b3n[1], 1e-12) and near(b3z[3], b3n[2], 1e-12) and
  near(b3h[1], 0.7, 1e-12) and near(b3h[0], 2.0, 1e-12) and
  near(M.predict(b3h, [10.0]), 9.0, 1e-12) and
  M.solve([[0.0], [0.0], [0.0]], [1.0, 2.0, 6.0]) == [3.0, 0.0] and
  refused([[a, 4.0] for a, _b in X3], y3) and
  refused([[a, 2.0 * a] for a, _b in X3], y3) and
  'do not determine a fit' in stopped(lambda: M.fit(
      rows3, lambda r: [r['har'][0], 7.0], 'y', 'X')) and
  'at least 60 are needed' in stopped(lambda: M.fit(
      rows3[:59], M.inputs(('H',)), 'y', 'X')) and
  len(b3f) == 5 and b3f[3:] == [0.0, 0.0] and
  all(near(a, b, 1e-9) for a, b in zip(b3f[:3], b3n)) and
  M.MIN_FIT == 60)


# ---------------------------------------------------------------------
# M4: the walk forward, the level errors and the odds
# ---------------------------------------------------------------------
def rows4(change=None):
    out = []
    for d in weekdays(D(2019, 1, 1), D(2022, 3, 31)):
        s = ymd(d)
        x = 1.0 + (d.toordinal() % 7) / 10.0 + (d.day % 5) / 7.0
        e = (d.toordinal() % 3 - 1) * 0.5
        y5 = (3.0 if s < '20210101' else 5.0) * x + e
        if change and s >= change:
            y5 += 100.0
        out.append(dict(session=s, y=-1.0, y5=y5, har=(x, 0.0, 0.0), iv=0.0))
    return out


R4 = rows4()
yrs4 = W34.forecast_years([r['session'] for r in R4])
x4of = M.inputs(('H', 'I'))
f4, c4 = M.walk(R4, yrs4, x4of, 'y5', 'T')
f4b, _c4b = M.walk(rows4(change='20210101'), yrs4, x4of, 'y5', 'T')
past21 = [r for r in R4 if r['session'] < '20210101']
past22 = [r for r in R4 if r['session'] < '20220101']
b21 = W34.ols([[1.0, r['har'][0]] for r in past21],
              [r['y5'] for r in past21])
b22 = W34.ols([[1.0, r['har'][0]] for r in past22],
              [r['y5'] for r in past22])
e21 = sorted(r['y5'] - b21[0] - b21[1] * r['har'][0] for r in past21)
e22 = sorted(r['y5'] - b22[0] - b22[1] * r['har'][0] for r in past22)


def kth(e, p):
    return e[-(-p * len(e) // 100) - 1]


sc4 = [dict(session='2021010%d' % (k + 1), q=v)
       for k, v in enumerate((0.7, 1.0, 1.2, 1.5))] + \
      [dict(session='2022010%d' % (k + 3), q=v)
       for k, v in enumerate((1.0, 1.0))]
fc4 = {r['session']: 1.0 for r in sc4}
cut4 = {'2021': {50: 0.0, 80: 0.2, 90: 0.4, 95: 0.6},
        '2022': {50: -0.1, 80: 0.0, 90: 0.0, 95: 0.0}}
o4 = M.odds(sc4, 'q', fc4, cut4)
t('M4: each year is forecast from the fit on the sessions before it, on '
  'the quantity asked for, whatever the year itself does; the level '
  'error is the k-th smallest error of that fit, k the smallest whole '
  'number at or above the level times their count; a call came true '
  'when the log is at or below the forecast plus it; 4 points is the '
  'tolerance',
  yrs4 == ['2021', '2022'] and list(c4) == ['2021', '2022'] and
  all(s[:4] in ('2021', '2022') for s in f4) and
  all(near(f4[r['session']], b21[0] + b21[1] * r['har'][0], 1e-9)
      for r in R4 if r['session'][:4] == '2021') and
  all(near(f4[r['session']], b22[0] + b22[1] * r['har'][0], 1e-9)
      for r in R4 if r['session'][:4] == '2022') and
  all(near(f4b[s], f4[s], 1e-12) for s in f4 if s[:4] == '2021') and
  any(abs(f4b[s] - f4[s]) > 1.0 for s in f4 if s[:4] == '2022') and
  all(near(c4['2021'][p], kth(e21, p), 1e-9) for p in M.LEVELS) and
  all(near(c4['2022'][p], kth(e22, p), 1e-9) for p in M.LEVELS) and
  M.level_errors(list(range(10, 0, -1))) ==
  OD(((50, 5), (80, 8), (90, 9), (95, 10))) and
  M.level_errors([7, 1, 5, 3, 2, 6, 4]) ==
  OD(((50, 4), (80, 6), (90, 7), (95, 7))) and
  M.level_errors([2.5]) == OD(((50, 2.5), (80, 2.5), (90, 2.5),
                               (95, 2.5))) and
  o4['n'] == 6 and
  o4['hits'] == OD((('50', 2), ('80', 5), ('90', 5), ('95', 6))) and
  o4['share'] == OD((('50', 0.3333), ('80', 0.8333), ('90', 0.8333),
                     ('95', 1.0))) and
  M.within(540, 1000, 50) and not M.within(541, 1000, 50) and
  M.within(460, 1000, 50) and not M.within(459, 1000, 50) and
  M.within(86, 100, 90) and not M.within(85, 100, 90) and
  not M.within(0, 0, 50) and
  (M.LEVELS, M.JUDGED_LEVELS, M.TOLERANCE) ==
  ((50, 80, 90, 95), (50, 80, 90), 4))

# ---------------------------------------------------------------------
# M5: one market's numbers, on a tape whose range follows the gap and
# the first minutes
# ---------------------------------------------------------------------
rng = random.Random(36)
WD5 = weekdays(D(2019, 1, 1), D(2022, 12, 30))
days5, order5, iv5, chain5, fomc5 = {}, [], [], [], set()
logiv, prev_iv, prev = math.log(18.0), 18.0, None
for i, d in enumerate(WD5):
    s = ymd(d)
    g = rng.gauss(0, 0.004)
    if i % 29 == 7:
        fomc5.add(s)
    Rv = prev_iv / 1600.0 * math.exp(rng.gauss(0, 0.15) + 40.0 * abs(g)) * \
        (1.6 if s in fomc5 else 1.0)
    f30 = 0.35 * Rv * math.exp(rng.gauss(0, 0.05))
    f5 = 0.4 * f30 * math.exp(rng.gauss(0, 0.2))
    days5[s] = day(s, 1000.0, 1000.0 * math.exp(-g), {
        2: 1000.0 + 600.0 * f5, 4: 1000.0 - 400.0 * f5,
        12: 1000.0 + 600.0 * f30, 25: 1000.0 - 400.0 * f30,
        100: 1000.0 + 600.0 * Rv,
        150: 1000.0 + 600.0 * Rv * rng.uniform(0.1, 0.9),
        200: 1000.0 - 400.0 * Rv, 300: 1000.0},
        vol=100.0 * math.exp(rng.gauss(0, 0.3)))
    order5.append(s)
    chain5.append(dict(session=s, prev=prev, ret=rng.gauss(0, 0.01)))
    prev = s
    logiv = 0.97 * logiv + 0.03 * math.log(18.0) + rng.gauss(0, 0.06)
    prev_iv = math.exp(logiv)
    iv5.append((s, prev_iv))
ev5 = OD((('FOMC', fomc5), ('CPI', {'19990101'})))
res5 = M.evaluate(days5, order5, chain5, iv5, ev5)
use5 = M.usable(M.table(days5, order5, chain5, iv5, ev5))
tst5 = [r for r in use5 if r['session'] >= '20210101']


def by_hand(groups, key):
    """{session: forecast} and {year: sorted fit errors}, by the plain
    least squares with a column of ones."""
    x_of = M.inputs(groups)
    fc, errs = {}, {}
    for y in ('2021', '2022'):
        past = [r for r in use5 if r['session'][:4] < y]
        b = W34.ols([[1.0] + x_of(r) for r in past], [r[key] for r in past])
        errs[y] = sorted(r[key] - W34.predict(b, [1.0] + x_of(r))
                         for r in past)
        for r in use5:
            if r['session'][:4] == y:
                fc[r['session']] = W34.predict(b, [1.0] + x_of(r))
    return fc, errs


hb, eb = by_hand(('H', 'I'), 'y')
hg, _eg = by_hand(('H', 'I', 'G'), 'y')
ho, _eo = by_hand(('H', 'I', 'L', 'G'), 'y30')
ht, _et = by_hand(('H', 'I', 'L', 'G', 'F30'), 'y30')
d_gap = [(r['session'], (r['y'] - hb[r['session']]) ** 2 -
          (r['y'] - hg[r['session']]) ** 2) for r in tst5]
d_30 = [(r['session'], (r['y30'] - ho[r['session']]) ** 2 -
         (r['y30'] - ht[r['session']]) ** 2) for r in tst5]
ybar = S.mean([r['y'] for r in tst5])
sst5 = sum((r['y'] - ybar) ** 2 for r in tst5)
sse_g = sum((r['y'] - hg[r['session']]) ** 2 for r in tst5)
hits5 = {p: sum(1 for r in tst5 if r['y'] <= hb[r['session']] +
                kth(eb[r['session'][:4]], p)) for p in M.LEVELS}
hits21 = {p: sum(1 for r in tst5 if r['session'][:4] == '2021' and
                 r['y'] <= hb[r['session']] + kth(eb['2021'], p))
          for p in M.LEVELS}
n21 = sum(1 for r in tst5 if r['session'][:4] == '2021')


def spearman(a, b):
    n = len(a)
    ra = {i: k for k, i in enumerate(sorted(range(n), key=lambda i: a[i]))}
    rb = {i: k for k, i in enumerate(sorted(range(n), key=lambda i: b[i]))}
    return 1.0 - 6.0 * sum((ra[i] - rb[i]) ** 2 for i in range(n)) / \
        (n * (n * n - 1.0))


x30 = [r['thirty'][0] for r in tst5]
b_all = W34.ols([[1.0] + M.inputs(('H', 'I'))(r) for r in use5],
                [r['y'] for r in use5])
m5, s5 = res5['models'], res5['statements']
t('M5: on a tape whose range follows the gap and the first minutes, each '
  'forecast\'s error is that of a least squares worked out apart, a '
  'statement\'s d is the first loss less the second session by session '
  'with its weekly t, the odds are counted against the year\'s own fit, '
  'and the gap and the first thirty minutes add',
  res5['sessions'] == len(order5) and res5['usable'] == len(use5) and
  res5['scored'] == len(tst5) and res5['years'] == ['2021', '2022'] and
  res5['first_scored'] == tst5[0]['session'] and
  list(m5) == list(M.FORECASTS) + list(M.BESIDE_FORECASTS) and
  [m5[k]['inputs'] for k in M.FORECASTS] ==
  [4, 6, 6, 7, 5, 6, 8, 8, 10, 8, 10] and
  [m5[k]['inputs'] for k in M.BESIDE_FORECASTS] == [9, 9, 9, 9] and
  [m5[k]['of'] for k in ('BASE', 'FIVE', 'THIRTY')] ==
  ['R', 'R after 09:35', 'R after 10:00'] and
  near(m5['GAP']['loss'], sse_g / len(tst5), 1e-6) and
  near(m5['GAP']['r2'], 1.0 - sse_g / sst5, 1e-5) and
  list(s5) == [k for k in M.STATEMENTS if k != 'POOLING HELPS'] and
  list(s5['GAP ADDS']['series']) == [s for s, _v in d_gap] and
  all(near(s5['GAP ADDS']['series'][s], v, 1e-7) for s, v in d_gap) and
  all(near(s5['THIRTY ADDS']['series'][s], v, 1e-7) for s, v in d_30) and
  near(s5['GAP ADDS']['mean'], S.mean([v for _s, v in d_gap]), 1e-6) and
  near(s5['GAP ADDS']['t'], W28.stats(d_gap)['t'], 2e-3) and
  s5['GAP ADDS']['mean'] > 0 and s5['GAP ADDS']['t'] > 2.5 and
  s5['THIRTY ADDS']['mean'] > 0 and s5['THIRTY ADDS']['t'] > 2.5 and
  s5['FIVE ADDS']['mean'] > 0 and s5['EVENTS ADD']['mean'] > 0 and
  m5['THIRTY']['r2'] > m5['OPEN30']['r2'] and
  m5['GAP']['r2'] > m5['BASE']['r2'] and
  list(res5['beside']) == list(M.BESIDE) and
  res5['beside']['THIRTY RANGE']['mean'] > 0 and
  res5['odds']['BASE']['n'] == len(tst5) and
  res5['odds']['BASE']['hits'] == OD(
      (str(p), hits5[p]) for p in M.LEVELS) and
  res5['odds_years']['2021'] == OD(
      (str(p), round(hits21[p] / float(n21), 4)) for p in M.LEVELS) and
  list(res5['odds']) == list(M.ODDS_OF) and
  near(res5['ranks']['thirty']['with_rest'],
       spearman(x30, [r['y30'] for r in tst5]), 1e-4) and
  near(res5['ranks']['thirty']['with_error'],
       spearman(x30, [r['y30'] - ho[r['session']] for r in tst5]), 1e-4)
  and res5['ranks']['thirty']['with_rest'] > 0.9 and
  list(res5['fit_all']) == list(M.FORECASTS) and
  all(near(a, b, 1e-6) for a, b in zip(
      res5['fit_all']['BASE']['coefficients'], b_all)) and
  res5['fit_all']['BASE']['rows'] == len(use5) and
  near(res5['fit_all']['BASE']['error_sd'], S.stdev(
      [r['y'] - hb[r['session']] for r in tst5]), 1e-5) and
  list(res5['rows']) == [r['session'] for r in use5] and
  all(near(a, b, 1e-9) for a, b in zip(
      res5['rows'][tst5[0]['session']],
      [tst5[0]['y']] + list(tst5[0]['har']) + [tst5[0]['iv']])))

# ---------------------------------------------------------------------
# M6: the rank correlation, ties included
# ---------------------------------------------------------------------
t('M6: ranks start at 1 and ties share the mean rank; the rank '
  'correlation is 1 for any rising pair, -1 for a falling one, 0.9487 by '
  'hand with a tie, and none without three pairs or without a spread',
  M.ranks([10.0, 20.0, 20.0, 5.0]) == [2.0, 3.5, 3.5, 1.0] and
  M.ranks([3.0, 3.0, 3.0]) == [2.0, 2.0, 2.0] and
  near(M.rank_corr([1, 2, 3, 4], [10, 20, 35, 900]), 1.0, 1e-12) and
  near(M.rank_corr([1, 2, 3, 4], [9, 7, 5, -3]), -1.0, 1e-12) and
  near(M.rank_corr([1, 2, 2, 3], [1, 3, 2, 4]), 4.5 / math.sqrt(22.5),
       1e-12) and
  M.rank_corr([1, 2], [1, 2]) is None and
  M.rank_corr([1, 1, 1], [1, 2, 3]) is None)

# ---------------------------------------------------------------------
# M7: the events as inputs
# ---------------------------------------------------------------------
res7n = M.evaluate(days5, order5, chain5, iv5)
late7 = OD((('FOMC', {s for s in fomc5 if s >= '20210101'}),))
res7l = M.evaluate(days5, order5, chain5, iv5, late7)
ser7 = res7l['statements']['EVENTS ADD']['series']
t('M7: without an events file EVENTS and its statement are left out and '
  'nothing else changes; an event kind with no day before a year gets '
  'the coefficient 0 in that year\'s fit, so that year is BASE\'s, and '
  'counts from the first year that has seen one',
  'EVENTS' not in res7n['models'] and
  'EVENTS ADD' not in res7n['statements'] and
  list(res7n['models']) == [k for k in list(M.FORECASTS) +
                            list(M.BESIDE_FORECASTS) if k != 'EVENTS'] and
  all(res7n['models'][k] == m5[k] for k in res7n['models']) and
  all(res7n['statements'][k] == s5[k] for k in res7n['statements']) and
  res7n['odds'] == res5['odds'] and 'EVENTS' not in res7n['fit_all'] and
  all(v == 0.0 for s, v in ser7.items() if s[:4] == '2021') and
  any(abs(v) > 1e-6 for s, v in ser7.items() if s[:4] == '2022') and
  res7l['fit_all']['EVENTS']['coefficients'][5] > 0.2 and
  res7l['fit_all']['EVENTS']['coefficients'][6:] == [0.0, 0.0] and
  res5['fit_all']['EVENTS']['coefficients'][5] > 0.2)


# ---------------------------------------------------------------------
# M8: POOLED, from the reports' rows
# ---------------------------------------------------------------------
def mrows(first, last, level, seed, noise, slope_iv=0.4, iv_sd=None):
    rng8, out = random.Random(seed), []
    for d in weekdays(first, last):
        s = ymd(d)
        h = (rng8.gauss(-4.5, 0.3), rng8.gauss(-4.5, 0.2),
             rng8.gauss(-4.5, 0.1))
        sd = 0.3 if iv_sd is None or s >= '20210101' else iv_sd
        iv = rng8.gauss(3.0, sd)
        y = level + 0.3 * h[0] + 0.2 * h[1] + 0.1 * h[2] + slope_iv * iv + \
            rng8.gauss(0, noise)
        out.append(dict(session=s, y=y, har=h, iv=iv))
    return out


X8 = M.inputs(('H', 'I'))


def rep8(market, rows, years, statements=None, hits=None, version=None,
         off=0.0):
    own, _c = M.walk(rows, years, X8, 'y', 'BASE')
    loss = S.mean([(r['y'] - own[r['session']]) ** 2 for r in rows
                   if r['session'] in own])
    hits = hits or (500, 800, 900, 950)
    return dict(
        wave36=version or M.W36_VERSION, part='market', market=market,
        years=years, statements=statements or OD(),
        rows=OD((r['session'], [r['y']] + list(r['har']) + [r['iv']])
                for r in rows),
        models=OD((k, dict(r2=0.1, loss=round(loss, 7) + off
                           if k == 'BASE' else 0.5)) for k in M.FORECASTS),
        odds=dict(BASE=dict(
            n=1000, hits=OD(zip(('50', '80', '90', '95'), hits)),
            share=OD((p, h / 1000.0)
                     for p, h in zip(('50', '80', '90', '95'), hits)))))


def sets8(noise, es_slope=0.4, rty_slope=0.4, iv_sd=None):
    return OD((
        ('NQ', (mrows(D(2019, 1, 1), D(2022, 12, 30), 0.5, 81, noise),
                ['2021', '2022'])),
        ('ES', (mrows(D(2019, 1, 1), D(2022, 12, 30), 0.2, 82, noise,
                      es_slope, iv_sd), ['2021', '2022'])),
        ('RTY', (mrows(D(2020, 1, 1), D(2022, 12, 30), 0.9, 83, noise,
                       rty_slope, iv_sd), ['2022']))))


exact8 = OD((m, v[0]) for m, v in sets8(0.0).items())
pf21 = M.pooled_fit(exact8, '2021')
pf20 = M.pooled_fit(exact8, '2020')
SAME = sets8(0.1, iv_sd=0.002)       # the same slopes; ES and RTY cannot
by8 = {m: rep8(m, *v) for m, v in SAME.items()}      # learn the index's
pool8 = M.pooling(by8)
ALL8 = OD((m, v[0]) for m, v in SAME.items())


def dummy_d(m, years):
    """own loss less pooled loss, the pooled fit by a column a market."""
    out = []
    for y in years:
        past = [(k, r) for k, rows in ALL8.items() for r in rows
                if r['session'][:4] < y]
        marks = [k for k in ALL8 if any(q == k for q, _r in past)]
        b = W34.ols([[1.0 if k == q else 0.0 for q in marks] + X8(r)
                     for k, r in past], [r['y'] for _k, r in past])
        mine = [r for r in ALL8[m] if r['session'][:4] < y]
        bo = W34.ols([[1.0] + X8(r) for r in mine], [r['y'] for r in mine])
        for r in ALL8[m]:
            if r['session'][:4] == y:
                fp = W34.predict(b, [1.0 if m == q else 0.0
                                     for q in marks] + X8(r))
                fo = W34.predict(bo, [1.0] + X8(r))
                out.append((r['session'],
                            (r['y'] - fo) ** 2 - (r['y'] - fp) ** 2))
    return out


dd8 = {m: dummy_d(m, v[1]) for m, v in SAME.items()}
DIFF = sets8(0.02, es_slope=0.9, rty_slope=-0.1)
pool8d = M.pooling({m: rep8(m, *v) for m, v in DIFF.items()})
t('M8: POOLED is one set of slopes with a level for each market that has '
  'sessions before the year: it gives back the slopes and the three '
  'levels data was built from, and is the fit with a column a market; '
  'its d is BASE\'s own loss less POOLED\'s over the market\'s own years; '
  'rows that do not give back the report\'s BASE stop',
  list(pf21) == ['NQ', 'ES', 'RTY'] and list(pf20) == ['NQ', 'ES'] and
  all(near(a, b, 1e-8) for m, lv in (('NQ', 0.5), ('ES', 0.2), ('RTY', 0.9))
      for a, b in zip(pf21[m], (lv, 0.3, 0.2, 0.1, 0.4))) and
  all(near(a, b, 1e-8) for a, b in zip(pf20['ES'],
                                       (0.2, 0.3, 0.2, 0.1, 0.4))) and
  list(pool8) == ['NQ', 'ES', 'RTY'] and
  all(list(pool8[m]['series']) == [s for s, _v in dd8[m]] for m in pool8)
  and all(near(pool8[m]['series'][s], v, 1e-7)
          for m in pool8 for s, v in dd8[m]) and
  all(s[:4] == '2022' for s in pool8['RTY']['series']) and
  pool8['ES']['mean'] > 0 and pool8['RTY']['mean'] > 0 and
  pool8['ES']['t'] > 2.5 and
  pool8d['ES']['mean'] < 0 and pool8d['RTY']['mean'] < 0 and
  'do not give back its own BASE' in stopped(lambda: M.pooling(
      {m: rep8(m, *v, off=0.01 if m == 'ES' else 0.0)
       for m, v in SAME.items()})) and
  'at least 60 are needed' in stopped(lambda: M.pooled_fit(
      OD((('NQ', exact8['NQ'][:30]),)), '2021')) and
  M.rows_of(by8['ES'])[0] == dict(
      session=SAME['ES'][0][0]['session'], y=SAME['ES'][0][0]['y'],
      har=SAME['ES'][0][0]['har'], iv=SAME['ES'][0][0]['iv']))

# ---------------------------------------------------------------------
# M9: the verdicts
# ---------------------------------------------------------------------
MON = [ymd(D(2022, 1, 3) + _dt.timedelta(days=7 * i)) for i in range(9)]
GOOD = [0.02, 0.03, 0.01, 0.04, 0.02, 0.03, 0.02, 0.03]
BAD = [-0.05, -0.04, -0.06, -0.05, -0.05, -0.04, -0.06, -0.05]
MIX = [0.30, -0.25, 0.28, -0.27, 0.31, -0.26, 0.29, -0.28]
NAMES9 = [k for k in M.STATEMENTS if k != 'POOLING HELPS']


def st9(values):
    ser = OD(zip(MON, values))
    st = W28.stats(list(ser.items()))
    return dict(n=st['n'], mean=st['mean'], t=st['t'], weeks=st['weeks'],
                series=ser)


def reps9(nq, es, rty, sets=SAME, hits_es=None, hits_rty=None, drop=None,
          version=None):
    out = []
    for m, vals, hits in (('NQ', nq, None), ('ES', es, hits_es),
                          ('RTY', rty, hits_rty)):
        sts = OD((k, st9(vals.get(k, vals['*']))) for k in NAMES9
                 if (m, k) != drop)
        out.append(rep8(m, sets[m][0], sets[m][1], sts, hits,
                        version if m == 'NQ' else None))
    return out


v1 = M.decide(reps9({'*': BAD}, {'*': GOOD}, {'*': GOOD}))
v2 = M.decide(reps9(
    {'*': GOOD},
    {'*': GOOD, 'GAP ADDS': MIX, 'FIVE ADDS': GOOD},
    {'*': GOOD, 'GAP ADDS': MIX, 'THREE ADDS': BAD,
     'FIVE ADDS': [-0.0001] * 8},
    sets=DIFF, hits_es=(540, 800, 900, 990), hits_rty=(541, 800, 900, 950),
    drop=('ES', 'EVENTS ADD')))
v3 = M.decide(reps9({'*': GOOD}, {'*': GOOD}, {'*': GOOD},
                    hits_es=(460, 840, 860, 500),
                    hits_rty=(540, 760, 940, 100)))
v4 = M.decide(reps9({'*': GOOD}, {'*': GOOD}, {'*': GOOD},
                    hits_rty=(500, 800, 859, 950)))
v0 = M.decide(reps9({'*': GOOD}, {'*': BAD}, {'*': BAD}, sets=DIFF))
LO = [1.0 + (1 if k % 2 == 0 else -1) * math.sqrt(7.0) / 2.4997
      for k in range(8)]             # a weekly t of 2.4997
HI = [1.0 + (1 if k % 2 == 0 else -1) * math.sqrt(7.0) / 2.5003
      for k in range(8)]             # and of 2.5003
EDGE = {'*': GOOD, 'GAP ADDS': LO, 'FIVE ADDS': HI}
ve = M.decide(reps9({'*': GOOD}, EDGE, EDGE))
s1, s2 = v1['statements'], v2['statements']
both9 = W34.paired([(s, (a + b) / 2.0) for s, a, b in zip(MON, GOOD, GOOD)])
t('M9: a statement is HELD when d is above 0 on ES and on RTY and, over '
  'both, above 0 with a weekly t of 2.5 or more before any rounding; '
  'without ES or RTY it is NOT TESTED; the odds are honest within 4 '
  'points at 50, 80 and 90 % on both; the next forecast is BASE with '
  'each held change; NQ is told and never judged; a missing, doubled or '
  'foreign report stops',
  all(s1[k]['status'] == 'HELD' for k in M.STATEMENTS) and
  s1[M.ODDS]['status'] == 'HELD' and v1['odds_shown'] is True and
  list(s1) == list(M.STATEMENTS) + [M.ODDS] and
  s1['GAP ADDS']['means']['NQ'] < 0 and
  s1['GAP ADDS']['pooled'] == both9 and
  v1['next_forecast'] == ['BASE'] + list(M.CHANGES.values()) and
  s2['GAP ADDS']['status'] == 'NOT HELD' and
  s2['GAP ADDS']['pooled']['mean'] > 0 and
  s2['GAP ADDS']['pooled']['t'] < 2.5 and
  s2['THREE ADDS']['status'] == 'NOT HELD' and
  s2['FIVE ADDS']['status'] == 'NOT HELD' and
  s2['FIVE ADDS']['pooled']['t'] >= 2.5 and
  s2['EVENTS ADD']['status'] == 'NOT TESTED' and
  s2['EVENTS ADD']['pooled'] is None and
  s2['EVENTS ADD']['means']['ES'] is None and
  s2['EVENTS ADD']['means']['RTY'] > 0 and
  s2['POOLING HELPS']['status'] == 'NOT HELD' and
  s2['YESTERDAY ADDS']['status'] == 'HELD' and
  s2[M.ODDS]['status'] == 'NOT HELD' and v2['odds_shown'] is False and
  s2[M.ODDS]['share']['RTY']['50'] == 0.541 and
  v2['next_forecast'] == ['BASE', M.CHANGES['YESTERDAY ADDS'],
                          M.CHANGES['SMOOTH BEATS HAR'],
                          M.CHANGES['THIRTY ADDS']] and
  v3['statements'][M.ODDS]['status'] == 'HELD' and
  v4['statements'][M.ODDS]['status'] == 'NOT HELD' and
  v0['next_forecast'] == ['BASE'] and
  ve['statements']['GAP ADDS']['status'] == 'NOT HELD' and
  ve['statements']['GAP ADDS']['pooled']['t'] == 2.5 and
  ve['statements']['FIVE ADDS']['status'] == 'HELD' and
  ve['statements']['FIVE ADDS']['pooled']['t'] == 2.5 and
  'THE NEXT FORECAST: BASE, unchanged\n' in M.text(v0) and
  'are needed' in stopped(lambda: M.decide(
      reps9({'*': GOOD}, {'*': GOOD}, {'*': GOOD})[1:])) and
  'are needed' in stopped(lambda: M.decide(
      reps9({'*': GOOD}, {'*': GOOD}, {'*': GOOD}) +
      reps9({'*': GOOD}, {'*': GOOD}, {'*': GOOD})[1:2])) and
  'not one of' in stopped(lambda: M.decide(
      reps9({'*': GOOD}, {'*': GOOD}, {'*': GOOD}, version='x'))) and
  'GAP ADDS: HELD' in M.text(v1) and
  'GAP ADDS: NOT HELD' in M.text(v2) and
  'EVENTS ADD: NOT TESTED' in M.text(v2) and
  'ODDS HONEST: NOT HELD' in M.text(v2) and
  'not shown until a later file repairs them' in M.text(v2) and
  'Odds are shown.' in M.text(v1) and
  'THE NEXT FORECAST: BASE, with\n  - the index' in M.text(v1) and
  '  - ' + M.CHANGES['THIRTY ADDS'] + '\n  Each change' in M.text(v2) and
  'NQ is reported, never judged' in M.text(v1) and
  M.T_BAR == 2.5 and M.JUDGED_ON == ('ES', 'RTY'))

# ---------------------------------------------------------------------
# M10: the reads and the ledger
# ---------------------------------------------------------------------
R1 = make_rows(D(2019, 6, 3), D(2021, 10, 22), 11)
FN = write(os.path.join(WORK, 'nq'), 'NQ 12-21.Last.txt', R1)
R2 = make_rows(D(2019, 6, 3), D(2021, 10, 22), 12)
FE = write(os.path.join(WORK, 'es'), 'ES 12-21.Last.txt', R2)
R5 = make_rows(D(2019, 6, 3), D(2021, 10, 22), 7, tick=0.1, px0=2000.0,
               sd=0.4)
FR = write(os.path.join(WORK, 'rty'), 'RTY 12-21.Last.txt', R5)
rng = random.Random(8)
vals10 = [(d.strftime('%Y-%m-%d'), '.' if i % 61 == 60 else
           '%.2f' % (18.0 + 6.0 * math.sin(i / 9.0) + rng.random()))
          for i, d in enumerate(weekdays(D(2019, 1, 1), D(2026, 11, 25)))]
IVF = {m: iv_file('%s.csv' % W34.SERIES[m], W34.SERIES[m], vals10)
       for m in M.MARKETS}
pe = os.path.join(WORK, 'events.csv')
with open(pe, 'w') as fh:
    fh.write('date,kind,source\n2020-01-29,FOMC,federalreserve.gov\n'
             '2020-03-18,FOMC,federalreserve.gov\n'
             '2021-01-27,FOMC,federalreserve.gov\n'
             '2020-03-15,FOMC_UNSCHEDULED,federalreserve.gov\n'
             '2021-02-10,CPI,bls.gov\n')
pe_bad = os.path.join(WORK, 'events_bad.csv')
with open(pe_bad, 'w') as fh:
    fh.write('date,kind,source\n2021-01-27,EARNINGS,x\n')
led = os.path.join(WORK, 'ledger.json')
outs = {m: os.path.join(WORK, 'w36_%s.json' % m) for m in M.MARKETS}
rcX, saidX = said_by(lambda: M.main(
    [FE, '--market', 'ES', '--iv', IVF['NQ']], ledger=led))
rcI, saidI = said_by(lambda: M.main([FE, '--market', 'ES'], ledger=led))
rcV, saidV = said_by(lambda: M.main(
    [FE, '--market', 'ES', '--iv', IVF['ES'], '--events', pe_bad],
    ledger=led))
none_yet = not os.path.exists(led)
rcN, saidN = said_by(lambda: M.main(
    [FN, '--market', 'NQ', '--iv', IVF['NQ'], '--out', outs['NQ']],
    ledger=led))
rcE, saidE = said_by(lambda: M.main(
    [FE, '--market', 'ES', '--iv', IVF['ES'], '--events', pe, '--out',
     outs['ES']], ledger=led))
rcR, saidR = said_by(lambda: M.main(
    [FR, '--market', 'RTY', '--iv', IVF['RTY'], '--events', pe, '--out',
     outs['RTY']], ledger=led))
rcE2, saidE2 = said_by(lambda: M.main(
    [FE, '--market', 'ES', '--iv', IVF['ES']], ledger=led))
files = [outs[m] for m in M.MARKETS]
rcD, saidD = said_by(lambda: M.main(['--decide'] + files))
rcD3, saidD3 = said_by(lambda: M.main(['--decide', outs['ES']]))
rcM, saidM = said_by(lambda: M.main(
    [FN, '--market', 'YM', '--iv', IVF['NQ']], ledger=led))
rcW, saidW = said_by(lambda: M.main(
    [FN, '--market', 'NQ', '--iv', IVF['NQ'], '--out',
     os.path.join(WORK, 'no', 'x.json')],
    ledger=os.path.join(WORK, 'ledger3.json')))
reps10 = {m: json.load(open(outs[m])) for m in M.MARKETS}
ledr = json.load(open(led))['reads']
rdE, _chk = W25.read(FE, 'ES', 'UTC', 'end')
dE, oE, cE = S.build(rdE)
ownE = M.evaluate(dE, oE, cE, W34.read_iv(IVF['ES'], 'ES'),
                  W34.read_events(pe))
dec10 = M.decide([reps10[m] for m in M.MARKETS])
t('M10: NQ, ES and RTY are each read once and recorded before anything '
  'is shown; the report from the command is the pieces\' own and comes '
  'back from its file fit for the verdict; the wrong index file, no '
  'index file or a bad events file stop with nothing read and nothing '
  'recorded; the verdict needs all three markets',
  rcX == 2 and 'needs VIXCLS' in saidX and rcI == 2 and
  'give --iv' in saidI and rcV == 2 and 'holds the kind' in saidV and
  none_yet and rcN == rcE == rcR == 0 and rcE2 == 2 and
  'REFUSED' in saidE2 and
  reps10['ES']['models'] == json.loads(json.dumps(ownE['models'])) and
  reps10['ES']['statements'] ==
  json.loads(json.dumps(ownE['statements'])) and
  reps10['ES']['odds'] == json.loads(json.dumps(ownE['odds'])) and
  reps10['ES']['years'] == ['2021'] and
  reps10['ES']['index']['series'] == 'VIXCLS' and
  reps10['ES']['index']['last_used'] < reps10['ES']['last_session'] and
  reps10['ES']['events_given'] == ['CPI', 'FOMC', 'FOMC_UNSCHEDULED'] and
  'EVENTS ADD' in reps10['ES']['statements'] and
  'EVENTS ADD' not in reps10['NQ']['statements'] and
  'POOLING HELPS' not in reps10['ES']['statements'] and
  'no events file was given' in saidN and
  'no events file was given' not in saidE and
  reps10['NQ']['scored'] > 150 and
  len(reps10['NQ']['rows']) == reps10['NQ']['usable'] and
  reps10['ES']['fit_all']['EVENTS']['coefficients'][5] != 0.0 and
  reps10['ES']['fit_all']['EVENTS']['coefficients'][7] == 0.0 and
  reps10['ES']['models']['FIVE VOLUME']['loss'] !=
  reps10['ES']['models']['OPEN5']['loss'] and
  'read recorded (1 read(s)' in saidN and
  rcD == 0 and 'THE NEXT FORECAST: BASE, ' in saidD and
  M.text(dec10) + '\n' == saidD and
  dec10['statements']['EVENTS ADD']['status'] in ('HELD', 'NOT HELD') and
  dec10['statements']['EVENTS ADD']['means']['NQ'] is None and
  dec10['statements']['POOLING HELPS']['pooled']['n'] ==
  reps10['ES']['scored'] and
  rcD3 == 2 and 'are needed' in saidD3 and rcM == 2 and rcW == 2 and
  'cannot be written' in saidW and
  not os.path.exists(os.path.join(WORK, 'ledger3.json')) and
  [(r['version'], r['part'], r['market']) for r in ledr] ==
  [(M.W36_VERSION, 'market', m) for m in M.MARKETS] and
  all(r['n'] == reps10[r['market']]['scored'] for r in ledr) and
  CX.REFUSE_FROM == '20260701' and M.HISTORY_LEDGER == W25.HISTORY_LEDGER)

# ---------------------------------------------------------------------
# M11: what is printed
# ---------------------------------------------------------------------
t('M11: everything printed is plain ASCII and says what it is: a '
  'forecast of the range, not of direction, nothing trades, no order '
  'placed',
  all(max(s.encode('utf-8')) < 128 for s in (saidN, saidE, saidD)) and
  all('No order was placed.' in s and 'not of direction' in s
      for s in (saidN, saidE, saidD)) and
  'R2 out of sample' in saidN and 'what each change adds' in saidN and
  'rank correlation of the first 30 minutes' in saidN and
  'how often a call at each level came true' in saidN and
  'BASE by year:' in saidN and 'fitted on all' in saidN and
  'POOLING HELPS is worked out by --decide' in saidN and
  'ODDS HONEST: ' in saidD and 'POOLING HELPS: ' in saidD and
  'A later file confirms' in saidD and
  all(len(ln) <= 104 for s in (saidN, saidE, saidD, M.text(v1))
      for ln in s.splitlines()))

# ---------------------------------------------------------------------
# M12: the registration's rules are the code's
# ---------------------------------------------------------------------
t('M12: the quantities, the inputs, the forecasts, the statements, the '
  '2.5, the levels and the 4 points are the frozen registration\'s',
  M.MARKETS == ('NQ', 'ES', 'RTY') and
  all('| **%s** | %s | %s' % (k, M.QUANTITIES[q], ', '.join(g)) in REG
      for k, (q, g) in M.FORECASTS.items()) and
  '| **POOLED** | R | H, I, with one set of slopes' in REG and
  all('| **%s** | %s | %s |' % (k, a, b) in REG
      for k, (a, b) in M.STATEMENTS.items()) and
  all(x in REG for x in (
      'FROZEN on 2026-11-30',
      '**R after 09:35**: the same over minutes 6 to 390',
      '**R after 10:00**: the same over minutes 31 to 390',
      'No forecast uses a bar of the minutes it forecasts',
      'the log of the mean of the index\'s last 5 values dated before the '
      'session; the log of the mean of its last 22',
      'as two sizes: max(r, 0) and max(\u2212r, 0)',
      'as two sizes: max(g, 0) and max(\u2212g, 0)',
      'the session\'s date is in the events file as FOMC, as CPI, as NFP',
      'every previous eligible session (at least 22), the i-th previous '
      'one weighted (c \u00f7 (1 + c))^(i \u2212 1), for c = 1, 5, 25 and '
      '125',
      'the lowest low of minutes 1 to 5) \u00f7 O)',
      'its mean on the 14 previous eligible sessions',
      'the same two over minutes 1 to 30',
      'An input that is 0 on every session of a fit gets the coefficient '
      '0 in that fit',
      'the first forecast year is the third calendar year',
      'a fit needs 60 sessions',
      'with a level for each market that has sessions among them and no '
      'other constant',
      'the mean of its d is above 0 on ES and above 0 on RTY',
      '**weekly t of 2.5 or more**',
      'NQ is reported, never judged',
      'the smallest whole number at or above q \u00d7 their count',
      'is within 4 points of the level at each of 50 %, 80 % and 90 %',
      'Spearman\'s, ties sharing the mean rank',
      'The level of 95 %'.lower(),
      'Sessions from 2026-07-01 are never read')))

shutil.rmtree(WORK, ignore_errors=True)
print('\n%d/%d tests passed' % (sum(1 for _n, ok in OK if ok), len(OK)))
sys.exit(0 if all(ok for _n, ok in OK) else 1)
