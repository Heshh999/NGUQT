#!/usr/bin/env python3
# MROF-YT-W38-NEXT-1.0 suite. Each forecast fitted once on the sessions
# before 2026-07-01 and set to the window, against least squares worked
# out apart; no session of the window in a fit; the losses, the mean
# error, the rank correlation, the level errors and the odds by hand;
# the three verdicts and what they lead to on fabricated reports; the
# events file's reach; the holes; the reader's refusal moved for the
# read and put back; and the reads and the ledger end to end on
# synthetic NinjaTrader-format exports. Synthetic data verifies CODE
# BEHAVIOR only, never market evidence. No order, fill or P&L exists.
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
import mrofyt_next38 as M            # noqa: E402
import mrofyt_range34 as W34         # noqa: E402
import mrofyt_range36 as W36         # noqa: E402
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


WORK = tempfile.mkdtemp(prefix='mrofyt_w38_')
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
    return S.Day(session, 'NQ 12-26', o, pc, c, list(c), list(c),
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


def text_file(name, lines):
    p = os.path.join(WORK, name)
    with open(p, 'w') as fh:
        fh.write('\n'.join(lines) + '\n')
    return p


def kth(e, p):
    return e[-(-p * len(e) // 100) - 1]


def spearman(a, b):
    n = len(a)
    ra = {i: k for k, i in enumerate(sorted(range(n), key=lambda i: a[i]))}
    rb = {i: k for k, i in enumerate(sorted(range(n), key=lambda i: b[i]))}
    return 1.0 - 6.0 * sum((ra[i] - rb[i]) ** 2 for i in range(n)) / \
        (n * (n * n - 1.0))


# ---------------------------------------------------------------------
# N1: a tape whose range follows the index, yesterday's move, the event
# days and the first minutes; every number of a market by hand
# ---------------------------------------------------------------------
def tape(seed, window_scale=1.0, last=D(2026, 11, 20)):
    """(days, order, chain, ivs, events) of weekdays 2024-01-01 to
    `last`. window_scale multiplies the ranges of the sessions from
    2026-07-01 on and nothing before them."""
    rng = random.Random(seed)
    wd = weekdays(D(2024, 1, 1), last)
    days, order, chain, ivs = {}, [], [], []
    ev = OD((('FOMC', set()), ('CPI', set()), ('NFP', set())))
    logiv, prev_iv, prev, ret = math.log(18.0), 18.0, None, 0.0
    for i, d in enumerate(wd):
        s = ymd(d)
        for kind, k in (('FOMC', 31), ('CPI', 21), ('NFP', 23)):
            if i % k == 7:
                ev[kind].add(s)
        bump = 1.5 if s in ev['FOMC'] else (1.15 if s in ev['CPI'] else 1.0)
        rv = prev_iv / 1600.0 * math.exp(
            rng.gauss(0, 0.15) + 8.0 * max(0.0, -ret)) * bump
        if s >= '20260701':
            rv *= window_scale
        f30 = 0.35 * rv * math.exp(rng.gauss(0, 0.05))
        f5 = 0.4 * f30 * math.exp(rng.gauss(0, 0.2))
        days[s] = day(s, 1000.0, 1000.0, {
            2: 1000.0 + 600.0 * f5, 4: 1000.0 - 400.0 * f5,
            12: 1000.0 + 600.0 * f30, 25: 1000.0 - 400.0 * f30,
            100: 1000.0 + 600.0 * rv,
            150: 1000.0 + 600.0 * rv * rng.uniform(0.1, 0.9),
            200: 1000.0 - 400.0 * rv, 300: 1000.0},
            vol=100.0 * math.exp(rng.gauss(0, 0.3)))
        order.append(s)
        ret = rng.gauss(0, 0.01)
        chain.append(dict(session=s, prev=prev, ret=ret))
        prev = s
        logiv = 0.97 * logiv + 0.03 * math.log(18.0) + rng.gauss(0, 0.06)
        prev_iv = math.exp(logiv)
        ivs.append((s, prev_iv))
    return days, order, chain, ivs, ev


T1 = tape(38)
res1 = M.evaluate(*T1)
use1 = W36.usable(W36.table(*T1))
past1 = [r for r in use1 if r['session'] < '20260701']
win1 = [r for r in use1 if '20260701' <= r['session'] <= '20261113']
late1 = [r for r in use1 if r['session'] > '20261113']


def by_hand(groups, key):
    """(coefficients, sorted fit errors, {session: forecast}) by the
    plain least squares with a column of ones."""
    x_of = W36.inputs(groups)
    b = W34.ols([[1.0] + x_of(r) for r in past1], [r[key] for r in past1])
    errs = sorted(r[key] - W34.predict(b, [1.0] + x_of(r)) for r in past1)
    return b, errs, {r['session']: W34.predict(b, [1.0] + x_of(r))
                     for r in win1}


H1 = OD((name, by_hand(g, key)) for name, (key, g) in M.FORECASTS.items())


def sq(name, r):
    key = M.FORECASTS[name][0]
    return (r[key] - H1[name][2][r['session']]) ** 2


ok_fit = all(
    all(near(a, b, 2e-6) for a, b in
        zip(res1['fits'][name]['coefficients'], H1[name][0])) and
    len(res1['fits'][name]['coefficients']) == len(H1[name][0]) and
    res1['fits'][name]['rows'] == len(past1) and
    all(near(res1['fits'][name]['levels'][str(p)], kth(H1[name][1], p),
             2e-6) for p in M.LEVELS) and
    near(res1['fits'][name]['error_sd'], S.stdev(H1[name][1]), 1e-5)
    for name in M.FORECASTS)
ok_model = all(
    near(res1['models'][name]['loss'],
         S.mean([sq(name, r) for r in win1]), 2e-7) and
    near(res1['models'][name]['error'], S.mean(
        [r[M.FORECASTS[name][0]] - H1[name][2][r['session']]
         for r in win1]), 1e-5) and
    near(res1['models'][name]['rank'], spearman(
        [H1[name][2][r['session']] for r in win1],
        [r[M.FORECASTS[name][0]] for r in win1]), 1e-4) and
    res1['models'][name]['n'] == len(win1) and
    res1['models'][name]['inputs'] == len(H1[name][0]) - 1
    for name in M.FORECASTS)
ok_d = all(
    all(near(res1['statements'][k]['series'][r['session']],
             sq(a, r) - sq(b, r), 1e-9) for r in win1) and
    list(res1['statements'][k]['series']) == [r['session'] for r in win1]
    and near(res1['statements'][k]['mean'], S.mean(
        [sq(a, r) - sq(b, r) for r in win1]), 1e-7) and
    near(res1['statements'][k]['t'], W28.stats(
        [(r['session'], sq(a, r) - sq(b, r)) for r in win1])['t'], 1e-3)
    for k, (a, b) in M.STATEMENTS.items())
ok_odds = all(
    res1['odds'][name]['hits'][str(p)] == sum(
        1 for r in win1 if r[M.FORECASTS[name][0]] <=
        H1[name][2][r['session']] + kth(H1[name][1], p)) and
    res1['odds'][name]['n'] == len(win1)
    for name in M.ODDS_OF for p in M.LEVELS)
t('N1: each forecast is the least squares with a constant on every '
  'compared session before 2026-07-01, and its numbers over the window '
  '(the loss, the mean error, the rank correlation, each d, the level '
  'errors of the fit and the calls that came true) are those worked out '
  'apart',
  ok_fit and ok_model and ok_d and ok_odds and len(win1) == 98 and
  len(past1) > 500 and len(late1) == 5 and
  list(res1['models']) == list(M.FORECASTS) and
  list(res1['odds']) == list(M.ODDS_OF) and
  res1['statements']['THE 10:00 UPDATE']['mean'] > 0 and
  res1['statements']['NEXT BEATS HAR']['mean'] > 0 and
  res1['fits']['NEXT']['coefficients'][9] > 0.2 and
  res1['models']['NEXT']['of'] == 'R' and
  res1['models']['NEXT5']['of'] == 'R after 09:35' and
  res1['models']['NEXT30']['of'] == 'R after 10:00' and
  [res1['models'][k]['inputs'] for k in M.FORECASTS] ==
  [3, 4, 11, 11, 13, 11, 13])

# ---------------------------------------------------------------------
# N2: nothing of the window, and nothing after it, is in a fit
# ---------------------------------------------------------------------
T2 = tape(38, window_scale=3.0)
res2 = M.evaluate(*T2)
T2b = tape(38, last=D(2026, 11, 13))
res2b = M.evaluate(*T2b)
t('N2: the window\'s sessions change no coefficient and no level error: '
  'a window three times as wide gives the same fits and other losses; '
  'sessions after 2026-11-13 change nothing at all; the fit ends before '
  '2026-07-01 and the window starts on it',
  res2['fits'] == res1['fits'] and
  res2['models']['NEXT']['loss'] > 5 * res1['models']['NEXT']['loss'] and
  res2['models']['NEXT']['error'] > 0.9 and
  res2['odds']['NEXT']['hits']['50'] < res1['odds']['NEXT']['hits']['50']
  and res2b == res1 and
  res1['fitted'] == len(past1) and res1['compared'] == len(win1) and
  res1['sessions'] == 98 and
  res1['last_fitted'] == '20260630' and
  res1['first_session'] == '20260701' and
  res1['last_session'] == '20261113' and
  res1['first_fitted'] == past1[0]['session'] and
  M.FIT_BEFORE == '20260701' and M.WINDOW == ('20260701', '20261113') and
  M.REFUSE == '20261114')

# ---------------------------------------------------------------------
# N3: too few sessions to compare, or to fit
# ---------------------------------------------------------------------
d3, o3, c3, iv3, ev3 = T1
iv_short = [x for x in iv3 if x[0] < '20260815']
few = stopped(lambda: M.evaluate(d3, o3, c3, iv_short, ev3))
o_late = [s for s in o3 if s >= '20260415']
c_late = [r for r in c3 if r['session'] >= '20260415']
nofit = stopped(lambda: M.evaluate(d3, o_late, c_late, iv3, ev3))
o79 = [s for s in o3 if s <= win1[78]['session']]
c79 = [r for r in c3 if r['session'] <= win1[78]['session']]
o80 = [s for s in o3 if s <= win1[79]['session']]
c80 = [r for r in c3 if r['session'] <= win1[79]['session']]
t('N3: fewer than 80 compared sessions in the window stop the run and '
  'say the read is not used up, 80 are enough; fewer than 60 sessions '
  'before 2026-07-01 stop it too',
  few is not None and 'can be compared; 80 are needed' in few and
  'not used up' in few and nofit is not None and
  'at least 60 are needed' in nofit and
  stopped(lambda: M.evaluate(d3, o79, c79, iv3, ev3)) is not None and
  M.evaluate(d3, o80, c80, iv3, ev3)['compared'] == 80 and
  M.MIN_WINDOW == 80)

# ---------------------------------------------------------------------
# N4: the verdicts and what they lead to
# ---------------------------------------------------------------------
MON = [ymd(D(2026, 7, 6) + _dt.timedelta(days=7 * i)) for i in range(8)]
UP = [0.02, 0.03, -0.01, 0.04, 0.02, 0.03, 0.02, 0.03]
DOWN = [-0.05, 0.01, -0.06, -0.05, -0.05, -0.04, -0.06, -0.05]
ZERO = [0.0] * 8
TINY = [1e-9, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]


def rep4(market, vals, version=None, part='market'):
    sts = OD()
    for k in M.STATEMENTS:
        ser = OD(zip(MON, vals.get(k, vals['*'])))
        st = W34.paired(list(ser.items()))
        st['series'] = ser
        sts[k] = st
    return dict(
        wave38=version or M.W38_VERSION, part=part, market=market,
        statements=sts, compared=90 + len(market),
        fits=OD((f, dict(rows=1000, coefficients=[float(len(f))],
                         levels={'50': 0.0}, error_sd=0.3))
                for f in M.FORECASTS),
        odds=OD((f, dict(n=90, hits={'50': 45}, share={'50': 0.5}))
                for f in M.ODDS_OF))


def dec4(nq, es, rty):
    return M.decide([rep4('NQ', nq), rep4('ES', es), rep4('RTY', rty)])


v_up = dec4({'*': DOWN}, {'*': UP}, {'*': UP})
v_ag = dec4({'*': UP}, {'*': DOWN}, {'*': DOWN})
v_mx = dec4({'*': UP}, {'*': UP}, {'*': DOWN})
v_u5 = dec4({'*': UP}, {'*': UP, 'THE 09:35 UPDATE': DOWN},
            {'*': UP, 'THE 09:35 UPDATE': ZERO})
v_u30 = dec4({'*': UP}, {'*': UP, 'THE 10:00 UPDATE': DOWN},
             {'*': UP, 'THE 10:00 UPDATE': DOWN, 'NEXT BEATS BASE': DOWN})
v_z = dec4({'*': UP}, {'*': ZERO}, {'*': ZERO})
v_tiny = dec4({'*': UP}, {'*': TINY}, {'*': TINY})
v_half = dec4({'*': UP}, {'*': TINY}, {'*': ZERO})
both4 = W34.paired([(s, (a + b) / 2.0) for s, a, b in zip(MON, UP, DOWN)])
t('N4: HOLDS UP when d is above 0 on ES and on RTY, AGAINST when it is at '
  'or below 0 on both, MIXED otherwise, before any rounding and whatever '
  'NQ shows; NEXT is used unless NEXT BEATS HAR is AGAINST, then HAR and '
  'no update; an update is dropped only by its own AGAINST; NEXT BEATS '
  'BASE leads to nothing',
  M.verdict(0.1, 0.2) == 'HOLDS UP' and M.verdict(-0.1, -0.2) == 'AGAINST'
  and M.verdict(0.0, 0.0) == 'AGAINST' and M.verdict(0.0, -1.0) == 'AGAINST'
  and M.verdict(0.1, 0.0) == 'MIXED' and M.verdict(0.0, 0.1) == 'MIXED' and
  M.verdict(0.1, -0.1) == 'MIXED' and M.verdict(-0.1, 0.1) == 'MIXED' and
  all(v['status'] == 'HOLDS UP' for v in v_up['statements'].values()) and
  v_up['before_the_open'] == 'NEXT' and
  v_up['updates'] == OD((('09:35', True), ('10:00', True))) and
  list(v_up['starts_from']['NQ']) == ['NEXT', 'NEXT5', 'NEXT30'] and
  v_up['starts_from']['ES']['NEXT5']['coefficients'] == [5.0] and
  all(v['status'] == 'AGAINST' for v in v_ag['statements'].values()) and
  v_ag['before_the_open'] == 'HAR' and
  v_ag['updates'] == OD((('09:35', False), ('10:00', False))) and
  list(v_ag['starts_from']['RTY']) == ['HAR'] and
  all(v['status'] == 'MIXED' for v in v_mx['statements'].values()) and
  v_mx['before_the_open'] == 'NEXT' and
  v_mx['updates'] == OD((('09:35', True), ('10:00', True))) and
  v_mx['statements']['NEXT BEATS HAR']['pooled'] == both4 and
  v_u5['statements']['THE 09:35 UPDATE']['status'] == 'AGAINST' and
  v_u5['before_the_open'] == 'NEXT' and
  v_u5['updates'] == OD((('09:35', False), ('10:00', True))) and
  list(v_u5['starts_from']['NQ']) == ['NEXT', 'NEXT30'] and
  v_u30['updates'] == OD((('09:35', True), ('10:00', False))) and
  v_u30['statements']['NEXT BEATS BASE']['status'] == 'MIXED' and
  v_u30['before_the_open'] == 'NEXT' and
  v_z['before_the_open'] == 'HAR' and
  v_tiny['statements']['NEXT BEATS HAR']['status'] == 'HOLDS UP' and
  v_tiny['statements']['NEXT BEATS HAR']['means']['ES'] == 0.0 and
  v_half['statements']['NEXT BEATS HAR']['status'] == 'MIXED' and
  v_up['compared'] == OD((('NQ', 92), ('ES', 92), ('RTY', 93))) and
  v_up['odds']['ES']['NEXT30'] == {'50': 0.5})

# ---------------------------------------------------------------------
# N5: reports that are not this wave's, or not all three
# ---------------------------------------------------------------------
t('N5: the verdict needs the reports of NQ, ES and RTY, each once and '
  'each this wave\'s own',
  'are needed, each once' in (stopped(lambda: M.decide(
      [rep4('ES', {'*': UP}), rep4('RTY', {'*': UP})])) or '') and
  'are needed, each once' in (stopped(lambda: M.decide(
      [rep4('ES', {'*': UP}), rep4('ES', {'*': UP}),
       rep4('RTY', {'*': UP})])) or '') and
  'is not one of' in (stopped(lambda: M.decide(
      [rep4('NQ', {'*': UP}, version='MROF-YT-W36-RANGE2-1.0'),
       rep4('ES', {'*': UP}), rep4('RTY', {'*': UP})])) or '') and
  'is not one of' in (stopped(lambda: M.decide(
      [rep4('NQ', {'*': UP}, part='decide'), rep4('ES', {'*': UP}),
       rep4('RTY', {'*': UP})])) or ''))

# ---------------------------------------------------------------------
# N6: the events file must reach the window's end; the holes
# ---------------------------------------------------------------------
E_OK = OD((('FOMC', {'20260915'}), ('CPI', {'20261015'}),
           ('NFP', {'20261113'})))
t('N6: an events file is too short when it has no FOMC date in the last '
  '60 days of the window or after it, or no CPI or NFP date in its last '
  '30; a hole reaches into the window when it ends after 2026-07-01',
  M.events_short(E_OK) == [] and
  M.events_short(OD((('FOMC', {'20260914'}), ('CPI', {'20261015'}),
                     ('NFP', {'20261113'})))) == ['FOMC'] and
  M.events_short(OD((('FOMC', {'20261209'}), ('CPI', {'20261014'}),
                     ('NFP', {'20261014', '20250101'})))) ==
  ['CPI', 'NFP'] and
  M.events_short(OD((('FOMC', {'20261028'}),))) == ['CPI', 'NFP'] and
  M.events_short({}) == ['FOMC', 'CPI', 'NFP'] and
  M.EVENTS_REACH == OD((('FOMC', 60), ('CPI', 30), ('NFP', 30))) and
  M.window_holes([('20230405', '20230417'), ('20260620', '20260701')])
  == [] and
  M.window_holes([('20230405', '20230417'), ('20260626', '20260706'),
                  ('20260904', '20260916')]) ==
  [('20260626', '20260706'), ('20260904', '20260916')])

# ---------------------------------------------------------------------
# N7 to N9: the reads and the ledger, on synthetic exports
# ---------------------------------------------------------------------
FIRST, LAST = D(2025, 3, 3), D(2026, 11, 20)
R_N = make_rows(FIRST, LAST, 11)
FN = write(os.path.join(WORK, 'nq'), 'NQ 12-26.Last.txt', R_N)
R_E = make_rows(FIRST, LAST, 12)
FE = write(os.path.join(WORK, 'es'), 'ES 12-26.Last.txt', R_E)
R_R = [x for x in make_rows(FIRST, LAST, 7, tick=0.1, px0=2000.0, sd=0.4)
       if not D(2025, 9, 8) <= x[0] <= D(2025, 9, 16)]
FR = write(os.path.join(WORK, 'rty'), 'RTY 12-26.Last.txt', R_R)
FH = write(os.path.join(WORK, 'es_hole'), 'ES 12-26.Last.txt',
           [x for x in R_E if not D(2026, 9, 7) <= x[0] <= D(2026, 9, 15)])
rng = random.Random(8)
vals = [(d.strftime('%Y-%m-%d'), '.' if i % 61 == 60 else
         '%.2f' % (18.0 + 6.0 * math.sin(i / 9.0) + rng.random()))
        for i, d in enumerate(weekdays(D(2024, 1, 1), D(2026, 11, 25)))]
IVF = {m: text_file('%s.csv' % W34.SERIES[m],
                    ['observation_date,%s' % W34.SERIES[m]] +
                    ['%s,%s' % x for x in vals]) for m in M.MARKETS}
IV_END = text_file('VIX_short.csv', ['observation_date,VIXCLS'] + [
    '%s,%s' % x for x in vals if x[0] < '2026-08-15'])
EV_LINES = ['date,kind,source'] + [
    '%s,%s,test' % x for x in (
        ('2025-06-18', 'FOMC'), ('2025-12-10', 'FOMC'),
        ('2026-03-18', 'FOMC'), ('2026-09-16', 'FOMC'),
        ('2026-10-28', 'FOMC'), ('2025-07-15', 'CPI'),
        ('2026-02-11', 'CPI'), ('2026-11-10', 'CPI'),
        ('2025-08-01', 'NFP'), ('2026-04-03', 'NFP'),
        ('2026-11-06', 'NFP'))]
PE = text_file('events.csv', EV_LINES)
PE_SHORT = text_file('events_short.csv',
                     [x for x in EV_LINES if not x.startswith('2026-11')])
led = os.path.join(WORK, 'ledger.json')
outs = {m: os.path.join(WORK, 'w38_%s.json' % m) for m in M.MARKETS}


def run(folder, market, *more, **kw):
    return said_by(lambda: M.main(
        [folder, '--market', market] + list(more),
        ledger=kw.get('ledger', led)))


rcI, saidI = run(FE, 'ES', '--events', PE)
rcV, saidV = run(FE, 'ES', '--iv', IVF['ES'])
rcX, saidX = run(FE, 'ES', '--iv', IVF['NQ'], '--events', PE)
rcS, saidS = run(FE, 'ES', '--iv', IVF['ES'], '--events', PE_SHORT)
rcM, saidM = run(FN, 'YM', '--iv', IVF['NQ'], '--events', PE)
rcW, saidW = run(FN, 'NQ', '--iv', IVF['NQ'], '--events', PE, '--out',
                 os.path.join(WORK, 'no', 'x.json'))
rcH, saidH = run(FH, 'ES', '--iv', IVF['ES'], '--events', PE, '--gaps-ok')
rcF, saidF = run(FE, 'ES', '--iv', IV_END, '--events', PE)
rcG, saidG = run(FR, 'RTY', '--iv', IVF['RTY'], '--events', PE)
none_yet = not os.path.exists(led)
gate_mid = CX.REFUSE_FROM
rcN, saidN = run(FN, 'NQ', '--iv', IVF['NQ'], '--events', PE, '--out',
                 outs['NQ'])
rcE, saidE = run(FE, 'ES', '--iv', IVF['ES'], '--events', PE, '--out',
                 outs['ES'])
rcR, saidR = run(FR, 'RTY', '--iv', IVF['RTY'], '--events', PE, '--out',
                 outs['RTY'], '--gaps-ok')
rcE2, saidE2 = run(FE, 'ES', '--iv', IVF['ES'], '--events', PE)
files = [outs[m] for m in M.MARKETS]
rcD, saidD = said_by(lambda: M.main(['--decide'] + files))
rcD1, saidD1 = said_by(lambda: M.main(['--decide', outs['ES']]))
rcD0, saidD0 = said_by(lambda: M.main(
    ['--decide', os.path.join(WORK, 'none.json')]))
reps = {m: json.load(open(outs[m])) for m in M.MARKETS}
ledr = json.load(open(led))['reads']
rdE, _chk = M.read(FE, 'ES')
gate_after = CX.REFUSE_FROM
bad_path = stopped(lambda: M.read(os.path.join(WORK, 'nowhere'), 'ES'))
gate_err = CX.REFUSE_FROM
dE, oE, cE = S.build(rdE)
ownE = M.evaluate(dE, oE, cE, W34.read_iv(IVF['ES'], 'ES'),
                  W34.read_events(PE))
rdOld, _c = W25.read(FE, 'ES')
dec = M.decide([reps[m] for m in M.MARKETS])
t('N7: for the read the reader\'s refusal stands at 2026-11-14 and is put '
  'back whatever happens; no session from 2026-11-14 on is read, and '
  'the ones refused are counted; an ordinary read still stops at '
  '2026-07-01',
  gate_mid == gate_after == gate_err == CX.REFUSE_FROM == '20260701' and
  bad_path is not None and
  max(s for (_c, s) in rdE.days) == '20261113' and
  min(rdE.refused_sessions) >= '20261114' and
  len(rdE.refused_sessions) >= 5 and
  max(s for (_c, s) in rdOld.days) == '20260630' and
  reps['ES']['last_session_read'] == '20261113' and
  reps['ES']['refused'] == len(rdE.refused_sessions) and
  reps['ES']['last_session'] == '20261113' and
  reps['ES']['first_session'] == '20260701' and
  reps['ES']['last_fitted'] == '20260630' and
  reps['ES']['trading_days'] == 98 and reps['ES']['sessions'] == 98 and
  reps['ES']['compared'] == 98 and reps['ES']['fitted'] > 250)
t('N8: NQ, ES and RTY are each read once and recorded before anything is '
  'shown, and the report from the command is the pieces\' own; no index '
  'file, no events file, the wrong index, an events file that ends too '
  'early or an output that cannot be written stop with nothing read; a '
  'hole in the window stops even with --gaps-ok, a hole before it only '
  'without; a window that cannot be compared uses nothing up',
  rcI == 2 and 'give --iv' in saidI and rcV == 2 and
  'give --events' in saidV and rcX == 2 and 'needs VIXCLS' in saidX and
  rcS == 2 and 'ends before the window does' in saidS and
  'CPI, NFP' in saidS and rcM == 2 and rcW == 2 and
  'cannot be written' in saidW and
  rcH == 2 and 'no cash session between 20260904 and 20260916' in saidH and
  'add --gaps-ok' not in saidH and 'not used up' in saidH and
  rcF == 2 and 'can be compared; 80 are needed' in saidF and
  rcG == 2 and 'no cash session between 20250905 and 20250917' in saidG and
  'add --gaps-ok' in saidG and none_yet and
  rcN == rcE == rcR == 0 and rcE2 == 2 and 'REFUSED' in saidE2 and
  all(reps['ES'][k] == json.loads(json.dumps(ownE[k]))
      for k in ('models', 'statements', 'odds', 'fits', 'compared',
                'fitted')) and
  reps['RTY']['gaps'] == [['20250905', '20250917']] and
  reps['NQ']['gaps'] == [] and
  reps['ES']['index'] == dict(series='VIXCLS', last_used='20261112') and
  reps['ES']['events_given'] == ['CPI', 'FOMC', 'NFP'] and
  reps['ES']['window'] == ['20260701', '20261113'] and
  'read recorded (1 read(s)' in saidN and
  'read recorded (3 read(s)' in saidR and
  [(r['version'], r['part'], r['market'], r['first'], r['last'], r['n'])
   for r in ledr] ==
  [(M.W38_VERSION, 'market', m, '20260701', '20261113', 98)
   for m in M.MARKETS] and
  rcD == 0 and M.text(dec) + '\n' == saidD and
  rcD1 == 2 and 'are needed, each once' in saidD1 and
  rcD0 == 2 and 'cannot read the reports' in saidD0 and
  dec['before_the_open'] in ('NEXT', 'HAR') and
  dec['starts_from']['NQ'][dec['before_the_open']] ==
  reps['NQ']['fits'][dec['before_the_open']] and
  M.HISTORY_LEDGER == W25.HISTORY_LEDGER)

# ---------------------------------------------------------------------
# N9: what is printed
# ---------------------------------------------------------------------
shown = (saidN, saidE, saidR, saidD, M.text(v_ag), M.text(v_u5))
t('N9: everything printed is plain ASCII, no line longer than 104, and '
  'says what it is: a forecast of the range, not of direction, nothing '
  'trades, no order placed; the verdicts print what the describing tool '
  'starts from',
  all(max(s.encode('utf-8')) < 128 for s in shown) and
  all(len(ln) <= 104 for s in shown for ln in s.splitlines()) and
  all('No order was placed.' in s and 'not of direction' in s
      for s in shown) and
  'is fitted once, on the sessions before 2026-07-01' in saidN and
  'were refused unread' in saidN and 'mean squared error' in saidN and
  'reported, not judged' in saidN and
  'what the describing tool starts from' in saidN and
  'the level errors of each fit' in saidN and
  'wave-thirty-eight report -> ' in saidN and
  'NEXT BEATS HAR: ' in saidD and 'THE 10:00 UPDATE: ' in saidD and
  "THE DESCRIBING TOOL'S EXPECTED RANGE" in saidD and
  'Only AGAINST counts against a forecast' in saidD and
  'before the open: HAR (the three past ranges)' in M.text(v_ag) and
  'the update at 09:35: not shown' in M.text(v_ag) and
  'before the open: NEXT (HAR, the index' in M.text(v_u5) and
  'the update at 09:35: not shown' in M.text(v_u5) and
  'the update at 10:00: shown' in M.text(v_u5))

# ---------------------------------------------------------------------
# N10: the registration's rules are the code's
# ---------------------------------------------------------------------
t('N10: the forecasts, the statements, the window, the three verdicts, '
  'what they lead to and the stops are the frozen registration\'s',
  M.MARKETS == ('NQ', 'ES', 'RTY') and M.JUDGED_ON == ('ES', 'RTY') and
  all('| **%s** | %s | %s |' % (k, W36.QUANTITIES[q], ', '.join(g)) in REG
      for k, (q, g) in M.FORECASTS.items()) and
  all('| **%s** | %s | %s |' % (k, a, b) in REG
      for k, (a, b) in M.STATEMENTS.items()) and
  all(x in REG for x in (
      'FROZEN on 2026-12-02',
      'on every compared session of the market dated before 2026-07-01',
      'Nothing is fitted again',
      'The sessions from **2026-07-01 to 2026-11-13** of NQ, ES and RTY',
      "the reader's refusal moves from 2026-07-01 to 2026-11-14",
      'Sessions from 2026-11-16 stay unread',
      '| **HOLDS UP** | the mean of d is above 0 on ES and above 0 on RTY |',
      '| **AGAINST** | the mean of d is at or below 0 on ES and on RTY |',
      '| **MIXED** | anything else |',
      'NQ is reported, never judged',
      'unless NEXT BEATS HAR is AGAINST; then it is **HAR**, and no update '
      'is shown',
      'The update at 09:35 is shown unless THE 09:35 UPDATE is AGAINST',
      'NEXT BEATS BASE leads to nothing by itself',
      'at 50 %, 80 %, 90 % and 95 % came true',
      'when fewer than 80 sessions of the window can be compared',
      'or when the events file ends before the window does',
      'each read by this wave\'s own command **once**')) and
  M.LEVELS == (50, 80, 90, 95) and
  M.UPDATES == OD((('09:35', ('THE 09:35 UPDATE', 'NEXT5')),
                   ('10:00', ('THE 10:00 UPDATE', 'NEXT30')))))

shutil.rmtree(WORK, ignore_errors=True)
print('\n%d/%d tests passed' % (sum(1 for _n, ok in OK if ok), len(OK)))
sys.exit(0 if all(ok for _n, ok in OK) else 1)
