#!/usr/bin/env python3
# MROF-YT-W37-USE-1.0 suite. The usual by hand, the forecasts against
# wave thirty-six's own walk, BIG and the ratio by hand, the three
# changes against wave twenty-four's own A and B, a market's numbers
# against independent sums, the verdict on fabricated reports, and the
# reads and the ledger end to end on synthetic NinjaTrader-format
# exports. Synthetic data verifies CODE BEHAVIOR only, never market
# evidence. No order, fill or P&L exists.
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
import mrofyt_dealer33 as W33        # noqa: E402
import mrofyt_improve26 as W26       # noqa: E402
import mrofyt_lateday32 as Y         # noqa: E402
import mrofyt_range34 as W34         # noqa: E402
import mrofyt_range36 as W36         # noqa: E402
import mrofyt_screen15 as S          # noqa: E402
import mrofyt_use37 as U             # noqa: E402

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


WORK = tempfile.mkdtemp(prefix='mrofyt_w37_')
N = S.N_MIN
D = _dt.date
OD = collections.OrderedDict
REG = ' '.join(open(os.path.join(HERE, U.REGISTRATION),
                    encoding='utf-8').read().split())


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
# U1: the usual
# ---------------------------------------------------------------------
rows1 = [dict(session='s%02d' % i, y=float(i), y5=None if i == 20 else 2.0 * i)
         for i in range(40)]
u1, u1b = U.usual(rows1, 'y'), U.usual(rows1, 'y5')
t('U1: the usual is the mean over the 14 sessions before, never the '
  'session itself; with fewer than 14, or one of them without the '
  'quantity, there is none',
  u1['s13'] is None and near(u1['s14'], 6.5, 1e-12) and
  near(u1['s30'], 22.5, 1e-12) and u1['s00'] is None and
  near(u1b['s20'], 2.0 * 12.5, 1e-12) and u1b['s21'] is None and
  u1b['s34'] is None and near(u1b['s35'], 2.0 * 27.5, 1e-12) and
  U.USUAL_N == 14)

# ---------------------------------------------------------------------
# a tape with moves inside the day, for U2 to U4
# ---------------------------------------------------------------------
rng = random.Random(37)
WD = weekdays(D(2019, 1, 1), D(2021, 12, 31))
days, order, chain, ivs = {}, [], [], []
logiv, prev_iv, prev, pc = math.log(18.0), 18.0, None, 10000.0
for d in WD:
    s = ymd(d)
    wild = prev_iv / 9.0 * math.exp(rng.gauss(0, 0.25))
    o = snap(pc + rng.gauss(0, 12.0), 0.25)
    px, c, h, lo, v = o, [], [], [], []
    drift = rng.gauss(0, 0.25) * wild
    busy = math.exp(rng.gauss(0, 0.3))
    for j in range(N):
        a = px
        px = snap(px + drift + rng.gauss(0, wild), 0.25)
        c.append(px), h.append(max(a, px) + 0.25)
        lo.append(min(a, px) - 0.25), v.append(900.0 * busy)
    days[s] = S.Day(s, 'NQ 12-21', o, pc, c, h, lo, v)
    order.append(s)
    chain.append(dict(session=s, prev=prev, ret=px / pc - 1.0))
    prev, pc = s, px
    logiv = 0.97 * logiv + 0.03 * math.log(18.0) + rng.gauss(0, 0.06)
    prev_iv = math.exp(logiv)
    ivs.append((s, prev_iv))

# ---------------------------------------------------------------------
# U2: the forecast at the decision
# ---------------------------------------------------------------------
rd = U.readings(days, order, chain, ivs)
tab = W36.table(days, order, chain, ivs)
use = W36.usable(tab)
yrs = W34.forecast_years(order)
own = {k: W36.walk(use, yrs, W36.inputs(W36.FORECASTS[f][1]), key, f)[0]
       for k, (f, key) in U.READINGS.items()}
pos = {r['session']: i for i, r in enumerate(tab)}
s2 = list(rd)[40]
fake = OD((('a', OD((('five', (1.0, 1.0)), ('thirty', (0.5, 0.2)),
                     ('before', (0.0, 0.1))))),
           ('b', OD((('five', (1.0 + 1e-9, 1.0)), ('thirty', (0.2, 0.5)),
                     ('before', (0.3, 0.1)))))))
t('U2: this file\'s sessions are wave thirty-six\'s scored sessions; the '
  '09:35, 10:00 and before-the-open forecasts are its FIVE, THIRTY and '
  'BASE from its own walk; the usual is the mean of the quantity over '
  'the 14 sessions before; BIG is strictly above it, and q is the 10:00 '
  'forecast over the usual',
  yrs == ['2021'] and list(rd) == list(own['five']) and
  all(s[:4] == '2021' for s in rd) and
  all(rd[s][k][0] == own[k][s] for s in rd for k in U.READINGS) and
  all(near(rd[s2][k][1], S.mean(
      [tab[i][key] for i in range(pos[s2] - 14, pos[s2])]), 1e-12)
      for k, (_f, key) in U.READINGS.items()) and
  list(U.READINGS.items()) == [('five', ('FIVE', 'y5')),
                               ('thirty', ('THIRTY', 'y30')),
                               ('before', ('BASE', 'y'))] and
  not U.big(fake, 'a', 'five') and U.big(fake, 'b', 'five') and
  U.big(fake, 'a', 'thirty') and not U.big(fake, 'b', 'thirty') and
  near(U.ratio(fake, 'a'), math.exp(0.3), 1e-12) and
  near(U.ratio(fake, 'b'), math.exp(-0.3), 1e-12) and
  'fewer than three calendar years' in stopped(lambda: U.readings(
      days, [s for s in order if s >= '20200101'], chain, ivs)))

# ---------------------------------------------------------------------
# U3: the three changes
# ---------------------------------------------------------------------
bi = W26.b_inputs(days, order, chain)
rs = U.rules(days, rd, bi)
ses = list(rd)
ses_b = [s for s in ses if s in bi]
a24 = [x for x in (S.trade_a(days[s]) for s in ses) if x]
b24 = [x for x in S.rule_b(days, order, chain)[0] if x['session'] in rd]
big5 = {s for s in ses if rd[s]['five'][0] > rd[s]['five'][1]}
big30 = {s for s in ses if rd[s]['thirty'][0] > rd[s]['thirty'][1]}
capped = [x for x in rs['BSIZE'] if x['lev'] == S.B_MAX_LEV]
t('U3: A and B over this file\'s sessions are wave twenty-four\'s own '
  'trades; ABIG is A\'s trades on BIG5 sessions and BBIG is B\'s on '
  'BIG30 sessions, unchanged; BSIZE is B\'s trades with the leverage '
  '2 % over (B\'s volatility times q), at most 4',
  [(x['session'], x['gross'], x['cost'], x['lev']) for x in rs['A']] ==
  [(x['session'], x['gross'], x['cost'], x['lev']) for x in a24] and
  [(x['session'], x['gross'], x['cost'], x['lev']) for x in rs['B']] ==
  [(x['session'], x['gross'], x['cost'], x['lev']) for x in b24] and
  len(rs['A']) > 150 and len(rs['B']) > 100 and
  rs['ABIG'] == [x for x in rs['A'] if x['session'] in big5] and
  rs['BBIG'] == [x for x in rs['B'] if x['session'] in big30] and
  0 < len(rs['ABIG']) < len(rs['A']) and
  0 < len(rs['BBIG']) < len(rs['B']) and
  [(x['session'], x['gross'], x['cost'], x['changes'])
   for x in rs['BSIZE']] ==
  [(x['session'], x['gross'], x['cost'], x['changes'])
   for x in rs['B']] and
  all(near(x['lev'], min(0.02 / (bi[x['session']][1] * math.exp(
      rd[x['session']]['thirty'][0] - rd[x['session']]['thirty'][1])), 4.0),
      1e-12) for x in rs['BSIZE']) and
  any(abs(x['lev'] - y['lev']) > 1e-6
      for x, y in zip(rs['BSIZE'], rs['B'])) and
  list(rs) == ['A', 'ABIG', 'B', 'BBIG', 'BSIZE'] and
  list(U.CHANGES.items()) == [('ABIG', 'A'), ('BBIG', 'B'),
                              ('BSIZE', 'B')] and len(capped) >= 0)

# ---------------------------------------------------------------------
# U4: one market's numbers against independent sums
# ---------------------------------------------------------------------
res = U.judge_all(days, order, chain, ivs)


def xs_of(kind, sessions, trades):
    by = {x['session']: 1e4 * x['lev'] * (x['gross'] - x['cost'])
          for x in trades}
    return [(s, by.get(s, 0.0)) for s in sessions]


xa, xb = xs_of('A', ses, rs['A']), xs_of('B', ses_b, rs['B'])
xbb = xs_of('B', ses_b, rs['BBIG'])
ya = [x for s, x in xa if s in big5]
na = [x for s, x in xa if s not in big5]
before = {s for s in ses if rd[s]['before'][0] > rd[s]['before'][1]}
ranked = sorted(xb, key=lambda p: (U.ratio(rd, p[0]), p[0]))
q1 = ranked[:len(ranked) // 4 + (1 if len(ranked) % 4 else 0)]
qsz = [sum(1 for i in range(len(ranked)) if i * 4 // len(ranked) == k)
       for k in range(4)]
t('U4: a rule\'s result a session is its net over all of its sessions, 0 '
  'without a trade; its Sharpe and fall ratio are wave thirty-two\'s on '
  'those; the big days are set against the others by wave thirty-three\'s '
  'comparison, with the share and the years; B is told by quarter of q',
  res['sessions'] == len(ses) and res['sessions_b'] == len(ses_b) and
  res['first_scored'] == ses[0] and res['last_scored'] == ses[-1] and
  list(res['rules']) == ['A', 'ABIG', 'B', 'BBIG', 'BSIZE'] and
  near(res['rules']['A']['per_session'],
       sum(x for _s, x in xa) / len(ses), 1e-4) and
  near(res['rules']['BBIG']['per_session'],
       sum(x for _s, x in xbb) / len(ses_b), 1e-4) and
  res['rules']['ABIG']['trades'] == len(rs['ABIG']) and
  res['rules']['B']['status'] == S.judge(S.nets('B', rs['B'], {}))['status']
  and res['perf']['A'] == Y.perf(xa) and res['perf']['BBIG'] == Y.perf(xbb)
  and res['perf']['B']['sessions'] == len(ses_b) and
  list(res['big']) == ['A five', 'A before', 'B thirty', 'B before'] and
  {k: res['big']['A five'][k] for k in W33.compare(ya, na)} ==
  W33.compare(ya, na) and
  near(res['big']['A five']['share'], len(ya) / float(len(xa)), 1e-4) and
  res['big']['A before']['n_yes'] == len(before) and
  res['big']['B thirty']['n_yes'] + res['big']['B thirty']['n_no'] ==
  len(ses_b) and
  list(res['big']['A five']['years']) == ['2021'] and
  res['big']['A five']['years']['2021']['sessions'] == len(ses) and
  near(res['big']['A five']['years']['2021']['big'], S.mean(ya), 1e-5) and
  [q['n'] for q in res['quarters']] == qsz and sum(qsz) == len(ses_b) and
  near(res['quarters'][0]['mean'],
       S.mean([x for _s, x in ranked[:qsz[0]]]), 1e-5) and
  res['quarters'][0]['q_high'] <= res['quarters'][1]['q_low'] and
  near(res['leverage']['B'], S.mean([x['lev'] for x in rs['B']]), 1e-5) and
  near(res['leverage']['BSIZE'],
       S.mean([x['lev'] for x in rs['BSIZE']]), 1e-5) and
  res['n_trades'] == sum(len(v) for v in rs.values()) and len(q1) > 0)


# ---------------------------------------------------------------------
# U5: the verdict
# ---------------------------------------------------------------------
def rep5(market, perf, fails=(), version=None):
    base = dict(A=(0.05, 40.0), ABIG=(0.06, 30.0), B=(0.04, 50.0),
                BBIG=(0.05, 40.0), BSIZE=(0.05, 45.0))
    base.update(perf)
    return dict(
        wave37=version or U.W37_VERSION, part='market', market=market,
        rules=OD((k, dict(status='FAIL' if k in fails else 'PASS'))
                 for k in base),
        perf=OD((k, dict(sharpe=v[0], fall_ratio=v[1]))
                for k, v in base.items()))


v1 = U.decide([rep5('NQ', {}), rep5('ES', {}), rep5('RTY', {})])
v2 = U.decide([
    rep5('NQ', dict(ABIG=(0.01, 99.0)), fails=('BBIG',)),
    rep5('ES', dict(BSIZE=(0.04 * 1.05 - 1e-9, 45.0))),
    rep5('RTY', {})])
v3 = U.decide([
    rep5('NQ', {}),
    rep5('ES', dict(ABIG=(0.06, 40.0), BBIG=(0.05, None))),
    rep5('RTY', dict(B=(-0.01, None), BSIZE=(0.05, 45.0)))])
v4 = U.decide([rep5('NQ', {}), rep5('ES', dict(BSIZE=(0.04 * 1.05, 49.9))),
               rep5('RTY', dict(A=(0.0, None)))])
c1, c2, c3, c4 = (v['changes'] for v in (v1, v2, v3, v4))
t('U5: a change is BETTER THAN its rule when it passes the bar on NQ, ES '
  'and RTY and, on ES and on RTY, the rule\'s Sharpe is above 0, the '
  'change\'s is at least 1.05 times it and its fall ratio is lower; '
  'NQ\'s Sharpe is told and never judged; a missing, doubled or foreign '
  'report stops',
  [c1[k]['status'] for k in U.CHANGES] ==
  ['BETTER THAN A', 'BETTER THAN B', 'BETTER THAN B'] and
  c1['ABIG']['rule'] == 'A' and c1['BSIZE']['rule'] == 'B' and
  [c2[k]['status'] for k in U.CHANGES] ==
  ['BETTER THAN A', 'NOT BETTER', 'NOT BETTER'] and
  c2['BBIG']['passes'] == OD((('NQ', False), ('ES', True), ('RTY', True)))
  and c2['BSIZE']['gains'] == OD((('ES', False), ('RTY', True))) and
  [c3[k]['status'] for k in U.CHANGES] ==
  ['NOT BETTER', 'NOT BETTER', 'NOT BETTER'] and
  c3['ABIG']['gains']['ES'] is False and
  c3['BSIZE']['gains']['RTY'] is False and
  [c4[k]['status'] for k in U.CHANGES] ==
  ['NOT BETTER', 'BETTER THAN B', 'BETTER THAN B'] and
  len(v1['notes']) == 2 and v3['notes'] == [] and
  'are needed' in stopped(lambda: U.decide(
      [rep5('ES', {}), rep5('RTY', {})])) and
  'are needed' in stopped(lambda: U.decide(
      [rep5('NQ', {}), rep5('ES', {}), rep5('RTY', {}), rep5('ES', {})]))
  and 'not one of' in stopped(lambda: U.decide(
      [rep5('NQ', {}, version='x'), rep5('ES', {}), rep5('RTY', {})])) and
  'ABIG, A on the big days: BETTER THAN A' in U.text(v1) and
  'BBIG, B on the big days: NOT BETTER' in U.text(v2) and
  'only after a later' in U.text(v1) and
  'only after a later' not in U.text(v3) and
  U.SHARPE_GAIN == 1.05 and U.JUDGED_ON == ('ES', 'RTY'))

# ---------------------------------------------------------------------
# U6: the reads and the ledger
# ---------------------------------------------------------------------
R1 = make_rows(D(2019, 6, 3), D(2021, 10, 22), 11)
FN = write(os.path.join(WORK, 'nq'), 'NQ 12-21.Last.txt', R1)
R2 = make_rows(D(2019, 6, 3), D(2021, 10, 22), 12)
FE = write(os.path.join(WORK, 'es'), 'ES 12-21.Last.txt', R2)
R5 = make_rows(D(2019, 6, 3), D(2021, 10, 22), 7, tick=0.1, px0=2000.0,
               sd=0.4)
FR = write(os.path.join(WORK, 'rty'), 'RTY 12-21.Last.txt', R5)
rng = random.Random(8)
vals6 = [(d.strftime('%Y-%m-%d'), '.' if i % 61 == 60 else
          '%.2f' % (18.0 + 6.0 * math.sin(i / 9.0) + rng.random()))
         for i, d in enumerate(weekdays(D(2019, 1, 1), D(2026, 11, 25)))]
IVF = {m: iv_file('%s.csv' % W34.SERIES[m], W34.SERIES[m], vals6)
       for m in U.MARKETS}
led = os.path.join(WORK, 'ledger.json')
outs = {m: os.path.join(WORK, 'w37_%s.json' % m) for m in U.MARKETS}
rcX, saidX = said_by(lambda: U.main(
    [FE, '--market', 'ES', '--iv', IVF['NQ']], ledger=led))
rcI, saidI = said_by(lambda: U.main([FE, '--market', 'ES'], ledger=led))
none_yet = not os.path.exists(led)
rcN, saidN = said_by(lambda: U.main(
    [FN, '--market', 'NQ', '--iv', IVF['NQ'], '--out', outs['NQ']],
    ledger=led))
rcE, saidE = said_by(lambda: U.main(
    [FE, '--market', 'ES', '--iv', IVF['ES'], '--out', outs['ES']],
    ledger=led))
rcR, saidR = said_by(lambda: U.main(
    [FR, '--market', 'RTY', '--iv', IVF['RTY'], '--out', outs['RTY']],
    ledger=led))
rcE2, saidE2 = said_by(lambda: U.main(
    [FE, '--market', 'ES', '--iv', IVF['ES']], ledger=led))
files = [outs[m] for m in U.MARKETS]
rcD, saidD = said_by(lambda: U.main(['--decide'] + files))
rcD3, saidD3 = said_by(lambda: U.main(['--decide', outs['ES']]))
rcM, saidM = said_by(lambda: U.main(
    [FN, '--market', 'YM', '--iv', IVF['NQ']], ledger=led))
rcW, saidW = said_by(lambda: U.main(
    [FN, '--market', 'NQ', '--iv', IVF['NQ'], '--out',
     os.path.join(WORK, 'no', 'x.json')],
    ledger=os.path.join(WORK, 'ledger3.json')))
reps6 = {m: json.load(open(outs[m])) for m in U.MARKETS}
ledr = json.load(open(led))['reads']
rdE, _chk = W25.read(FE, 'ES', 'UTC', 'end')
dE, oE, cE = S.build(rdE)
with W25.costs('ES') as cES:
    ownE = U.judge_all(dE, oE, cE, W34.read_iv(IVF['ES'], 'ES'))
with W25.costs('NQ'):
    asNQ = U.judge_all(dE, oE, cE, W34.read_iv(IVF['ES'], 'ES'))
dec6 = U.decide([reps6[m] for m in U.MARKETS])
t('U6: NQ, ES and RTY are each read once and recorded before anything '
  'is shown; the report from the command is the pieces\' own under the '
  'market\'s costs; the wrong index file or none stops with nothing '
  'read and nothing recorded; the verdict needs all three markets',
  rcX == 2 and 'needs VIXCLS' in saidX and rcI == 2 and
  'give --iv' in saidI and none_yet and rcN == rcE == rcR == 0 and
  rcE2 == 2 and 'REFUSED' in saidE2 and
  reps6['ES']['rules'] == json.loads(json.dumps(ownE['rules'])) and
  reps6['ES']['perf'] == json.loads(json.dumps(ownE['perf'])) and
  reps6['ES']['big'] == json.loads(json.dumps(ownE['big'])) and
  reps6['ES']['costs'] == dict(tick=cES['tick'], round_trip=cES['rt'],
                               stop=cES['stop']) and
  asNQ['perf']['A'] != ownE['perf']['A'] and
  reps6['ES']['index'] == 'VIXCLS' and reps6['NQ']['sessions'] > 150 and
  reps6['NQ']['first_scored'][:4] == '2021' and
  'read recorded (1 read(s)' in saidN and
  rcD == 0 and U.text(dec6) + '\n' == saidD and
  rcD3 == 2 and 'are needed' in saidD3 and rcM == 2 and rcW == 2 and
  'cannot be written' in saidW and
  not os.path.exists(os.path.join(WORK, 'ledger3.json')) and
  [(r['version'], r['part'], r['market']) for r in ledr] ==
  [(U.W37_VERSION, 'market', m) for m in U.MARKETS] and
  all(r['n'] == reps6[r['market']]['n_trades'] for r in ledr) and
  CX.REFUSE_FROM == '20260701' and
  (S.RT, S.RT_STOP, S.SIDE) == (0.5, 0.75, 0.25))

# ---------------------------------------------------------------------
# U7: what is printed
# ---------------------------------------------------------------------
t('U7: everything printed is plain ASCII and says what it is: minute '
  'bars, costs charged, not P&L, no order placed',
  all(max(s.encode('utf-8')) < 128 for s in (saidN, saidE, saidD)) and
  all('No order was placed.' in s and 'not P&L' in s
      for s in (saidN, saidE, saidD)) and
  'A and B with the forecast' in saidN and
  'B when the 10:00 forecast is above the usual' in saidN and
  'A when the forecast before the open is above the usual' in saidN and
  'B by quarter of the 10:00 forecast over the usual' in saidN and
  'mean leverage: B ' in saidN and
  'BSIZE, B sized by the forecast: ' in saidD and
  all(len(ln) <= 104 for s in (saidN, saidE, saidD, U.text(v1))
      for ln in s.splitlines()))

# ---------------------------------------------------------------------
# U8: the registration's rules are the code's
# ---------------------------------------------------------------------
t('U8: the 14 sessions, the two forecasts, the three changes, the 1.05 '
  'and the markets judged are the frozen registration\'s',
  U.MARKETS == ('NQ', 'ES', 'RTY') and U.QUARTERS == 4 and
  all(x in REG for x in (
      'FROZEN on 2026-11-30',
      'f5 = wave thirty-six\'s FIVE, its forecast of the log of R after '
      '09:35',
      'u5 = the mean of the log of R after 09:35 over the 14 previous '
      'eligible sessions',
      '**BIG5** when f5 is above u5',
      'f30 = wave thirty-six\'s THIRTY, its forecast of the log of R '
      'after 10:00',
      '**BIG30** when f30 is above u30',
      '**q** = exp(f30 \u2212 u30)',
      'A\'s trade, unchanged, on BIG5 sessions only',
      'B\'s day, unchanged, on BIG30 sessions only',
      'leverage min(2 % \u00f7 (\u03c3 \u00d7 q), 4) in place of '
      'min(2 % \u00f7 \u03c3, 4)',
      'X passes wave twenty-four\'s bar on NQ, on ES and on RTY',
      'Y\'s Sharpe is above 0, X\'s Sharpe is at least **1.05 times** '
      'Y\'s, and X\'s fall ratio is lower than Y\'s',
      '0 on a session without a trade',
      'wave thirty-six\'s BASE against the mean of log R over the 14 '
      'previous eligible sessions',
      'B\'s mean result in each quarter of the market\'s sessions by q',
      'Sessions from 2026-07-01 are never read')))

shutil.rmtree(WORK, ignore_errors=True)
print('\n%d/%d tests passed' % (sum(1 for _n, ok in OK if ok), len(OK)))
sys.exit(0 if all(ok for _n, ok in OK) else 1)
