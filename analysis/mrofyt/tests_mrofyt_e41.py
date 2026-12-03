#!/usr/bin/env python3
# MROF-YT-W41-E-1.0 suite. The markets and constants against the
# registration, E on a hand-built chain worked out apart, a market from
# synthetic NinjaTrader-format exports against wave twenty-four's own
# functions, the gates, the reader's refusal, the pooled and class
# verdicts on fabricated reports, and the once-only reads and decision
# through the command. Synthetic data verifies CODE BEHAVIOR only, never
# market evidence. No order, fill or P&L exists.
import datetime as _dt
import io
import json
import os
import random
import shutil
import sys
import tempfile
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import mrofyt_context as CX          # noqa: E402
import mrofyt_e41 as M               # noqa: E402
import mrofyt_markets28 as W28       # noqa: E402
import mrofyt_screen15 as S          # noqa: E402
import mrofyt_levels27 as L27        # noqa: E402

OK = []


def t(name, cond):
    OK.append((name, bool(cond)))
    print('  %-72s %s' % (name[:72], 'PASS' if cond else 'FAIL'))


def near(a, b, tol=1e-9):
    return a is not None and b is not None and \
        abs(a - b) <= tol * max(1.0, abs(a), abs(b))


WORK = tempfile.mkdtemp(prefix='mrofyt_w41_')
D = _dt.date
REG = ' '.join(open(os.path.join(HERE, M.REGISTRATION),
                    encoding='utf-8').read().split())
HOME_LEDGER = os.path.join(HERE, M.HISTORY_LEDGER)
home_before = open(HOME_LEDGER, 'rb').read() \
    if os.path.exists(HOME_LEDGER) else None
EPOCH = _dt.datetime(1970, 1, 1, tzinfo=_dt.timezone.utc)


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


def state():
    return tuple(getattr(CX, k) for k in W28._CX_NAMES) + \
        tuple(getattr(S, k) for k in W28._S_NAMES)


# ---------------------------------------------------------------------
# X1: the markets and the numbers are the registration's
# ---------------------------------------------------------------------
def fmt(x):
    return ('%.7f' % x).rstrip('0').rstrip('.')


def market_row(mk):
    m = W28.MARKETS[mk]
    rt = W28.market_costs(mk)['rt']
    return '| %s | %s | %02d:%02d–%02d:%02d | %s | %s | %s | %s |' % (
        mk, m.cls, m.open[0], m.open[1], m.close[0], m.close[1],
        '%.2f' % m.tick if m.tick >= 0.1 else fmt(m.tick),
        '{:,}'.format(int(m.point)),
        '1 tick' if m.spread == 1 else '%d ticks' % m.spread,
        '%.2f' % rt if mk == 'BTC' else fmt(rt))


t('X1: the eight markets with their classes, day sessions and costs, the '
  'gates, the pooled bar and the class rule are the registration\'s; the '
  'rule is wave twenty-four\'s own',
  M.MARKETS == ('CL', 'NG', 'GC', 'SI', 'HG', '6E', '6J', 'BTC') and
  all(market_row(mk) in REG for mk in M.MARKETS) and
  M.CLASSES == ('energy', 'metals', 'currencies', 'crypto') and
  (M.BREAK_SHARE, M.MIN_DAYS, M.POOL_T, M.BH_Q, M.MIN_MARKETS,
   M.MIN_CLASSES) == (0.001, 750, 2.5, 0.10, 4, 2) and
  (S.E_BUY, S.E_SELL) == (0.1, 0.9) and
  all(x in REG for x in (
      'FROZEN on 2026-12-03, before its tool was written',
      '`rule_e`, `nets`, `judge`, `session_returns`',
      'where the close lies in the bottom tenth of the day\'s range, buy at '
      'the close; sell at the first later close in the top tenth',
      '**x = (g − c − b) ÷ s**',
      'times the days held',
      'A trade bought before s exists is left out',
      'A week without a trade is left out',
      'the plain mean of x over the trades bought in it',
      'Among the bars of the sessions to 2020-12-31, fewer than 1 in 1,000',
      'more than 5 calendar days apart', '750 trading days or more',
      '**t of 2.5 or more**', 'Over the four, Benjamini and Hochberg at 10 %',
      'a class with no market read counts among the four and is not kept',
      'at least four markets from at least two classes',
      'A market that was read cannot be left out of it',
      'sessions from 2026-07-01 are never read by this wave',
      'There is no cost gate here',
      'Explicitly NOT registered', 'Expected beforehand')))

# ---------------------------------------------------------------------
# X2: E on a hand-built chain
# ---------------------------------------------------------------------
def link(rows):
    """rows: [(session, low, high, close)] -> a chain, each return from
    the close before."""
    out, prev, pc = [], None, None
    for s, lo, hi, c in rows:
        out.append(dict(session=s, contract='X', close=c, high=hi, low=lo,
                        ret=None if pc is None else c / pc - 1.0, prev=prev))
        prev, pc = s, c
    return out


ch2 = link([('20210104', 99.0, 101.0, 100.0),      # middle
            ('20210105', 98.0, 100.5, 98.2),       # bottom tenth: bought
            ('20210106', 97.5, 99.5, 98.6),        # middle: held
            ('20210107', 98.5, 100.0, 99.9),       # top tenth: sold
            ('20210108', 99.0, 100.2, 99.05),      # bottom tenth: bought
            ('20210111', 99.0, 101.0, 100.9)])     # top tenth: sold
own2 = state()
tr2, notes2, pairs2 = M.e_trades('GC', None, ch2)
tr2x, _n, pairs2x = M.e_trades('GC', None, ch2, 2.0)
back2 = state()
rets2 = [r['ret'] for r in ch2 if r['ret'] is not None]
bench2 = sum(rets2) / len(rets2)
g_a, g_b = 99.9 / 98.2 - 1.0, 100.9 / 99.05 - 1.0
net_a = g_a - 0.15 / 98.2 - bench2 * 2
net_b = g_b - 0.15 / 99.05 - bench2 * 1
ser2, left2 = M.series_e(pairs2, {'20210108': 0.02})
t('X2: E buys a close in the bottom tenth of the day\'s range and sells '
  'the first close in the top tenth; a trade pays one round trip over '
  'the close it was bought at and is judged over being long anyway for '
  'the days held; x is that over s, and a trade without s is left out',
  [(x['session'], x['units']) for x in tr2] == [('20210105', 2),
                                                ('20210108', 1)] and
  near(tr2[0]['gross'], g_a) and near(tr2[0]['cost'], 0.15 / 98.2) and
  near(tr2x[0]['cost'], 0.30 / 98.2) and
  near(pairs2[0][1], 1e4 * net_a) and near(pairs2[1][1], 1e4 * net_b) and
  near(pairs2x[1][1], 1e4 * (net_b - 0.15 / 99.05)) and
  ser2 == [('20210108', pairs2[1][1] / 1e4 / 0.02)] and left2 == 1 and
  near(ser2[0][1], net_b / 0.02) and own2 == back2)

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


def weekdays(a, b):
    d, out = a, []
    while d <= b:
        if d.weekday() < 5:
            out.append(d)
        d += _dt.timedelta(days=1)
    return out


def make(folder, mk, days_, seed, px0, sd, bounce=0.0, in_break=0,
         skip=()):
    """One contract file of market mk: bars from an hour before the day
    session to ten minutes after it, a random walk on the tick. The day
    after a close in the bottom tenth of the session's range, `bounce`
    is added to every minute of the session. `in_break` bars are written
    from 17:00 ET."""
    m = W28.MARKETS[mk]
    tick = m.tick
    o_min = m.open[0] * 60 + m.open[1]
    c_min = m.close[0] * 60 + m.close[1]
    rng = random.Random(seed)
    px, up = px0, False
    os.makedirs(folder, exist_ok=True)

    def snap(x):
        return round(round(x / tick) * tick, 9)
    with open(os.path.join(folder, '%s 12-21.Last.txt' % mk), 'a') as fh:
        for d in days_:
            if d in skip:
                continue
            hi = lo_ = None
            mins = list(range(o_min - 60, c_min + 10)) + \
                list(range(1020, 1020 + in_break))
            for mm in mins:
                step = rng.gauss(0, sd)
                inside = o_min <= mm < c_min
                if inside and up:
                    step += bounce
                o = px
                px = snap(px + step)
                h, lo = snap(max(o, px) + tick), snap(min(o, px) - tick)
                fh.write('%s;%r;%r;%r;%r;%d\n' % (stamp(d, mm), o, h, lo,
                                                  px, 80))
                if inside:
                    hi = h if hi is None else max(hi, h)
                    lo_ = lo if lo_ is None else min(lo_, lo)
                    last = px
            up = (last - lo_) / (hi - lo_) < 0.1
    return folder


SPAN = weekdays(D(2019, 9, 2), D(2022, 4, 29))          # both halves
M.MIN_DAYS = 100

# ---------------------------------------------------------------------
# X3: one market from its exports
# ---------------------------------------------------------------------
f_gc = make(os.path.join(WORK, 'GC'), 'GC', SPAN, 3, 1800.0, 0.5,
            bounce=0.06)
rep_gc = M.run_market(f_gc, 'GC')
with W28.setup('GC'):
    rd3 = W28.read(f_gc, 'GC')
    _d3, _o3, chain3 = S.build(rd3)
    tr3, _notes3 = S.rule_e(chain3)
    sess3 = S.session_returns(chain3)
    nets3 = S.nets('E', tr3, sess3)
    bar3 = S.judge(nets3)
vol3 = L27.daily_vol(chain3)
k3 = next(i for i, x in enumerate(tr3) if vol3.get(x['session']))
tk = tr3[k3 + 5]
x3 = (tk['gross'] - 0.15 / next(r['close'] for r in chain3
                                if r['session'] == tk['session'])
      - sess3[S.half_of(tk['session'])] * tk['units']) / vol3[tk['session']]
ser3 = dict((s, x) for s, x in rep_gc['series'])
e3 = rep_gc['e']
close3 = {r['session']: r['close'] for r in chain3}
cost_bp3 = 1e4 * sum(0.15 / close3[x['session']] for x in tr3) / len(tr3)
with W28.setup('GC', None, 2.0):
    bar3x = S.judge(S.nets('E', S.rule_e(chain3)[0], sess3))
st3 = W28.stats([tuple(x) for x in rep_gc['series']])
t('X3a: gold from its exports: the trades are wave twenty-four\'s own '
  'under gold\'s day session and costs; a trade\'s x is its closes '
  'worked out apart; the bar beside is wave twenty-four\'s',
  rep_gc['market'] == 'GC' and rep_gc['cls'] == 'metals' and
  rep_gc['day_session'] == '08:20-13:30 ET' and
  rep_gc['trading_days'] == len(SPAN) and rep_gc['n_trades'] == len(tr3)
  and len(rep_gc['series']) == len(tr3) - e3['before_s'] and
  [s for s, _x in rep_gc['series']] ==
  [x['session'] for x in tr3 if vol3.get(x['session'])] and
  near(ser3[tk['session']], x3, 1e-5) and
  e3['bar']['status'] == bar3['status'] and
  e3['bar']['n'] == bar3['both']['n'] and
  near(rep_gc['round_trip'], 0.15) and rep_gc['gaps'] == [] and
  rep_gc['break_share'] == 0.0 and
  e3['bar_costs_doubled'] == bar3x['status'] and cost_bp3 > 0.5 and
  near(e3['costs_doubled_bp'], e3['over_long_anyway_bp'] - cost_bp3, 2e-3)
  and
  near(e3['days_held'], sum(x['units'] for x in tr3) / len(tr3), 1e-3))
t('X3b: the planted bounce after a weak close shows: E\'s mean x is '
  'above zero in both halves with a weekly t above 2.5; the report\'s '
  'statistic is the series\' own',
  e3['mean'] > 0 and e3['t'] > 2.5 and e3['positive_halves'] and
  near(e3['t'], st3['t'], 1e-6) and e3['n'] == len(rep_gc['series']) and
  e3['before_costs_bp'] > e3['after_costs_bp'] and
  e3['bar_costs_doubled'] in ('PASS', 'FAIL'))

# ---------------------------------------------------------------------
# X4: the gates
# ---------------------------------------------------------------------
def stopped_with(fn):
    try:
        fn()
    except CX.ContextDataError as exc:
        return str(exc)
    return None


f_brk = make(os.path.join(WORK, 'brk', 'GC'), 'GC', SPAN[:150], 3, 1800.0,
             0.5, in_break=2)
f_hole = make(os.path.join(WORK, 'hole', 'GC'), 'GC', SPAN, 3, 1800.0, 0.5,
              skip=set(weekdays(D(2020, 11, 2), D(2020, 11, 13))))
rep_hole = M.run_market(f_hole, 'GC', gaps_ok=True)
M.MIN_DAYS = 10 ** 6
few = stopped_with(lambda: M.run_market(f_gc, 'GC'))
M.MIN_DAYS = 100
t('X4: the gates: bars in the daily break stop the read; a hole stops '
  'it unless --gaps-ok; too few trading days stop it; an unknown market '
  'is refused',
  'between 17:00 and 18:00 ET' in (stopped_with(
      lambda: M.run_market(f_brk, 'GC')) or '') and
  'no day session between 20201030 and 20201116' in (stopped_with(
      lambda: M.run_market(f_hole, 'GC')) or '') and
  rep_hole['gaps'] == [['20201030', '20201116']] and
  'trading days; 1000000 are needed' in (few or '') and
  'unknown market' in (stopped_with(
      lambda: M.run_market(f_gc, 'NQ')) or ''))

# ---------------------------------------------------------------------
# X5: the reader's refusal
# ---------------------------------------------------------------------
gate_days = weekdays(D(2026, 1, 5), D(2026, 7, 10))
f_gate = make(os.path.join(WORK, 'gate', 'CL'), 'CL', gate_days, 5, 70.0,
              0.03)
rep_gate = M.run_market(f_gate, 'CL')
t('X5: sessions from 2026-07-01 are never read: the chain ends on '
  '2026-06-30, no trade is bought or sold after it, and the reader\'s '
  'gate is where it was',
  rep_gate['last_day'] == '20260630' and
  rep_gate['refused_from_gate'] == len(weekdays(D(2026, 7, 1),
                                                D(2026, 7, 10))) and
  all(s <= '20260630' for s, _x in rep_gate['series']) and
  rep_gate['cls'] == 'energy' and CX.REFUSE_FROM == '20260701')

# ---------------------------------------------------------------------
# X6: the decision
# ---------------------------------------------------------------------
def bh(ps):
    m = len(ps)
    live = sorted((p, i) for i, p in enumerate(ps) if p is not None)
    q, prev = [None] * m, 1.0
    for rank in range(len(live), 0, -1):
        p, i = live[rank - 1]
        prev = min(prev, p * m / rank)
        q[i] = prev
    return q


FAB_DAYS = [ymd(d) for d in weekdays(D(2018, 1, 1), D(2023, 12, 29))]


def fab(mk, mean1, mean2, seed, sd=0.8, every=9):
    """A market report with one fabricated trade every `every` days."""
    rng = random.Random(seed)
    ser = [[d, round((mean1 if d < '20210101' else mean2) + rng.gauss(0, sd),
                     6)] for d in FAB_DAYS[seed % every::every]]
    return dict(wave41=M.W41_VERSION, part='market', market=mk,
                cls=W28.MARKETS[mk].cls, series=ser)


def pooled(reps):
    return W28.stats([tuple(x) for r in reps for x in r['series']])


good = [fab('CL', 0.45, 0.40, 1), fab('NG', 0.40, 0.45, 2),
        fab('GC', 0.50, 0.40, 3), fab('SI', 0.45, 0.50, 4),
        fab('6E', -0.30, 0.35, 5), fab('BTC', 0.0, 0.0, 6)]
dec = M.decide(good)
ct = {c['cls']: c for c in dec['class_tests']}
flat = [fab('CL', 0.0, 0.0, 1), fab('NG', 0.0, 0.0, 2),
        fab('GC', 0.75, 0.70, 3), fab('SI', 0.80, 0.75, 4),
        fab('HG', 0.70, 0.75, 7), fab('6E', -1.5, -1.5, 5),
        fab('6J', -1.5, -1.5, 8)]
dec2 = M.decide(flat)
ct2 = {c['cls']: c for c in dec2['class_tests']}
p2 = pooled(flat)
t('X6a: E holds outside stock indices when the pooled weekly t is 2.5 or '
  'more and each half is above zero; then every class above zero in '
  'each half goes on, and a class with one half below does not',
  dec['decided'] and dec['holds'] and
  near(dec['pooled']['t'], pooled(good)['t']) and
  dec['pooled']['t'] >= 2.5 and dec['pooled']['positive_halves'] and
  dec['pooled']['n'] == sum(len(r['series']) for r in good) and
  ct['energy']['positive_halves'] and ct['metals']['positive_halves'] and
  not ct['currencies']['positive_halves'] and
  dec['goes_on'] == [c for c in ('energy', 'metals', 'crypto')
                     if ct[c]['positive_halves']] and
  'energy' in dec['goes_on'] and 'metals' in dec['goes_on'] and
  'currencies' not in dec['goes_on'] and
  set(dec['goes_on_markets']) >= {'CL', 'NG', 'GC', 'SI'} and
  '6E' not in dec['goes_on_markets'] and
  ct['energy']['markets'] == ['CL', 'NG'] and
  near(ct['metals']['t'], pooled(good[2:4])['t']))
t('X6b: when it does not hold, only a class that passes its own test '
  'goes on: Benjamini and Hochberg over the four, a class without a '
  'market counted and not kept',
  dec2['decided'] and not dec2['holds'] and
  (p2['t'] < 2.5 or not p2['positive_halves']) and
  [c['cls'] for c in dec2['class_tests']] == list(M.CLASSES) and
  ct2['crypto']['markets'] == [] and ct2['crypto']['p'] is None and
  not ct2['crypto']['kept'] and
  all((a is None and b is None) or near(a, b) for a, b in zip(
      [c['q'] for c in dec2['class_tests']],
      bh([c['p'] for c in dec2['class_tests']]))) and
  ct2['metals']['passes'] and not ct2['energy']['passes'] and
  not ct2['currencies']['passes'] and dec2['goes_on'] == ['metals'] and
  dec2['goes_on_markets'] == ['GC', 'SI', 'HG'])
lop = [fab('CL', -0.15, 0.9, 1), fab('NG', -0.15, 0.9, 2),
       fab('GC', -0.15, 0.9, 3), fab('6E', -0.15, 0.9, 5)]
dec3 = M.decide(lop)
t('X6d: a pooled t of 2.5 or more is not enough: with one half at or '
  'below zero E does not hold, and a class with one half below does not '
  'pass either, so nothing goes on',
  dec3['decided'] and dec3['pooled']['t'] >= 2.5 and
  dec3['pooled']['halves']['H1'] < 0 < dec3['pooled']['halves']['H2'] and
  not dec3['pooled']['positive_halves'] and not dec3['holds'] and
  all(c['kept'] and not c['passes'] for c in dec3['class_tests']
      if c['markets']) and
  dec3['goes_on'] == [] and dec3['goes_on_markets'] == [])
three = M.decide(good[:3])
one_class = M.decide([fab('GC', 0, 0, 1), fab('SI', 0, 0, 2),
                      fab('HG', 0, 0, 3), dict(fab('GC', 0, 0, 4),
                                               market='XX')])
t('X6c: fewer than four markets, or one class only, is no decision; a '
  'report of another tool, or two of one market, stops it',
  not three['decided'] and '3 markets from 2 classes' in three['why'] and
  not one_class['decided'] and 'from 1 classes' in one_class['why'] and
  'not a market report' in (stopped_with(lambda: M.decide(
      [dict(good[0], wave41='MROF-YT-W28-MARKETS-1.0')])) or '') and
  'two reports of CL' in (stopped_with(lambda: M.decide(
      [good[0], good[0]])) or ''))

# ---------------------------------------------------------------------
# X7: once, through the command
# ---------------------------------------------------------------------
LEDGER = os.path.join(WORK, 'ledger.json')


def run(*argv):
    return said_by(lambda: M.main(list(argv), ledger=LEDGER))


f = {}
for mk, px0, sd, seed in (('GC', 1800.0, 0.5, 3), ('SI', 25.0, 0.01, 4),
                          ('CL', 70.0, 0.03, 5), ('6E', 1.2, 0.0002, 6)):
    f[mk] = f_gc if mk == 'GC' else make(
        os.path.join(WORK, mk), mk, SPAN[:260], seed, px0, sd, bounce=0.0)
o = {mk: os.path.join(WORK, 'w41_%s.json' % mk.lower()) for mk in f}
o_dec = os.path.join(WORK, 'w41.json')
rc_a, out_a = run(f['GC'], '--market', 'GC', '--out', o['GC'])
rc_b, out_b = run(f['GC'], '--market', 'GC', '--out', o['GC'])
rc_c, out_c = run(f['SI'], '--market', 'SI')
rc_d, out_d = run(f['SI'], '--market', 'NQ', '--out', o['SI'])
rc_e, out_e = run(f['GC'], '--market', 'SI', '--out', o['SI'])   # no files
n_e = len(M.reads(LEDGER))
rc_f, out_f = run(f['SI'], '--market', 'SI', '--out', o['SI'])
rc_g, out_g = run('--decide', o['GC'], o['SI'], '--final')       # too few
n_g = len(M.reads(LEDGER))
rc_h, out_h = run(f['CL'], '--market', 'CL', '--out', o['CL'])
rc_i, out_i = run(f['6E'], '--market', '6E', '--out', o['6E'])
rc_j, out_j = run('--decide', o['GC'], o['SI'], o['CL'])         # 6E missing
rc_k, out_k = run('--decide', o['GC'], o['SI'], o['CL'], o['6E'])
n_k = len(M.reads(LEDGER))
rc_l, out_l = run('--decide', o['GC'], o['SI'], o['CL'], o['6E'], '--final',
                  '--out', o_dec)
rc_m, out_m = run('--decide', o['GC'], o['SI'], o['CL'], o['6E'], '--final')
rc_n, out_n = run(f['GC'], '--market', 'HG', '--out',
                  os.path.join(WORK, 'w41_hg.json'))
led = jload(LEDGER)['reads']
t('X7a: a market is read once and recorded before anything is shown; a '
  'second read is refused; a read needs --market and --out; a stop uses '
  'nothing up',
  rc_a == 0 and 'read recorded (1 entries' in out_a and
  rc_b == 2 and 'REFUSED: this wave has read GC' in out_b and
  rc_c == 2 and 'give --out' in out_c and
  rc_d == 2 and '--market is one of CL, NG, GC, SI, HG, 6E, 6J, BTC'
  in out_d and
  rc_e == 2 and out_e.startswith('STOPPED') and n_e == 1 and
  rc_f == 0 and 'read recorded (2 entries' in out_f)
t('X7b: the decision needs four markets from two classes and every '
  'market that was read; it is shown first, made once with --final and '
  'recorded with what goes on; after it nothing is read',
  rc_g == 2 and 'no decision: 2 markets from 1 classes' in out_g and
  n_g == 2 and rc_h == 0 and rc_i == 0 and
  rc_j == 2 and '6E was read by this wave and its report is not given'
  in out_j and
  rc_k == 0 and 'would be made on: 6E, CL, GC, SI.' in out_k and
  'left out for good: NG, HG, 6J, BTC' in out_k and n_k == 4 and
  rc_l == 0 and 'THE DECISION' in out_l and
  'decision recorded (5 entries' in out_l and
  jload(o_dec)['part'] == 'decide' and
  rc_m == 2 and 'decision has been made' in out_m and
  rc_n == 2 and 'no market is read after it' in out_n and
  [x['part'] for x in led] == ['market'] * 4 + ['decide'] and
  led[4]['markets'] == ['6E', 'CL', 'GC', 'SI'] and
  led[4]['version'] == M.W41_VERSION and
  led[4]['holds'] == jload(o_dec)['holds'] and
  led[4]['goes_on'] == jload(o_dec)['goes_on_markets'])

# ---------------------------------------------------------------------
# X8: what is printed, and nothing left behind
# ---------------------------------------------------------------------
txt, txt_d, txt_d2 = M.text(rep_gc), M.text(dec), M.text(dec2)
home_after = open(HOME_LEDGER, 'rb').read() \
    if os.path.exists(HOME_LEDGER) else None
t('X8: the texts say what the numbers are and that nothing was traded; '
  'the home ledger is untouched and wave twenty-four\'s settings are as '
  'they were',
  'One market alone is reported, never judged' in txt and
  'E, buy weakness at the close' in txt and
  'over being long anyway' in txt and 'No order was placed.' in txt and
  'E HOLDS outside stock indices' in txt_d and
  'E goes on to a forward record on: CL, NG, GC, SI' in txt_d and
  'E does not hold outside stock indices' in txt_d2 and
  'crypto       no market read: counted, not kept' in txt_d2 and
  'E goes on to a forward record on: GC, SI, HG' in txt_d2 and
  'It stays a rule for the index futures.' in M.text(M.decide(
      [fab('CL', 0, 0, 1), fab('NG', 0, 0, 2), fab('GC', 0, 0, 3),
       fab('6E', 0, 0, 4)])) and
  home_after == home_before and state() == own2)

shutil.rmtree(WORK, ignore_errors=True)
n_ok = sum(1 for _n, ok in OK if ok)
print('%d/%d tests passed' % (n_ok, len(OK)))
sys.exit(0 if n_ok == len(OK) else 1)
