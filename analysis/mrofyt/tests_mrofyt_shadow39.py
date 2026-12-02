#!/usr/bin/env python3
# MROF-YT-W39-SHADOW-1.0 suite. The verdict of a series at its edges;
# what is tracked after a rule is dropped; E over three markets as one
# number a week and B on two markets together, by hand; the verdicts of
# a read on fabricated reports; a window's numbers against wave
# twenty-five's own later months and against wave twenty-four's trades;
# the stops that use nothing up; the reader's refusal moved for a read
# and put back; and the reads, their order and the ledger end to end on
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
import mrofyt_range34 as W34         # noqa: E402
import mrofyt_screen15 as S          # noqa: E402
import mrofyt_shadow39 as M          # noqa: E402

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


WORK = tempfile.mkdtemp(prefix='mrofyt_w39_')
D = _dt.date
OD = collections.OrderedDict
REG = ' '.join(open(os.path.join(HERE, M.REGISTRATION),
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


def write(name, fname, rows):
    folder = os.path.join(WORK, name)
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, fname), 'w') as fh:
        fh.write('\n'.join(r for _d, r in rows) + '\n')
    return folder


# ---------------------------------------------------------------------
# K1: the verdict of a series
# ---------------------------------------------------------------------
def spread(n, m, d):
    """n values (n even) with the mean m: half at m + d, half at m - d.
    Their plain standard error is d over the root of n - 1."""
    return [m + d] * (n // 2) + [m - d] * (n // 2)


SE36 = 7.0 / math.sqrt(35.0)
v_in = M.verdict(spread(36, 0.5, 7.0), 30, 2.5)
v_zero = M.verdict(spread(36, 0.0, 7.0), 30, 2.5)
v_weak = M.verdict(spread(36, -2.5 * SE36 * (1 - 1e-9), 7.0), 30, 2.5)
v_coll = M.verdict(spread(36, -2.5 * SE36 * (1 + 1e-9), 7.0), 30, 2.5)
v_two = M.verdict(spread(36, -2.2 * SE36, 7.0), 30, 2.0)
v_few = M.verdict(spread(28, -90.0, 7.0), 30, 2.5)
same25 = all(
    M.verdict(v, 30, 2.0)['status'] == W25.window_verdict(v)['status'] and
    M.verdict(v, 30, 2.0)['net'] == W25.window_verdict(v)['net'] and
    M.verdict(v, 30, 2.0)['won'] == W25.window_verdict(v)['won']
    for v in (spread(36, 0.5, 7.0), spread(36, -2.2 * SE36, 7.0),
              spread(36, -1.9 * SE36, 7.0), spread(28, 1.0, 2.0),
              spread(30, -0.1, 9.0)))
t('K1: IN LINE above 0; WEAK at or below 0 and within the standard '
  'errors given; COLLAPSED beyond them; TOO FEW under the count; two and '
  'a half standard errors for the forward record, and with two the '
  'verdict is wave twenty-five\'s own',
  v_in['status'] == 'IN LINE' and v_in['n'] == 36 and
  near(v_in['net'], 0.5, 1e-9) and v_in['won'] == 0.5 and
  near(v_in['standard_error'], round(SE36, 3), 1e-9) and
  v_zero['status'] == 'WEAK' and v_weak['status'] == 'WEAK' and
  v_coll['status'] == 'COLLAPSED' and v_two['status'] == 'COLLAPSED' and
  M.verdict(spread(36, -2.2 * SE36, 7.0), 30, 2.5)['status'] == 'WEAK' and
  v_few['status'] == 'TOO FEW' and v_few['n'] == 28 and
  M.verdict(spread(30, -90.0, 7.0), 30, 2.5)['status'] == 'COLLAPSED' and
  M.verdict([], 12, 2.5) == dict(n=0, status='TOO FEW') and
  M.verdict([3.0], 0, 2.5)['status'] == 'TOO FEW' and
  'standard_error' not in M.verdict([3.0], 0, 2.5) and
  M.verdict([3.0, 5.0], 0, 2.5)['standard_error'] == 1.0 and same25 and
  M.SE_LATER == 2.0 and M.SE_FORWARD == 2.5 and M.MIN_DAYS == 30 and
  M.MIN_WEEKS == 12)

# ---------------------------------------------------------------------
# K2: the windows, the dates and what is tracked
# ---------------------------------------------------------------------
t('K2: part one is 2026-07-01 to 2026-11-13; the forward record starts '
  'on 2026-11-16 and is read to four Fridays; the refusal of a read is '
  'the day after its last session; E is tracked on three markets, B on '
  'NQ and ES, A beside on NQ, and a dropped rule no further',
  M.LATER == ('20260701', '20261113') and M.FORWARD_FROM == '20261116' and
  M.READS == OD(((1, '20270212'), (2, '20270514'), (3, '20270813'),
                 (4, '20271112'))) and
  all(M._date(s).weekday() == 4 for s in M.READS.values()) and
  M._date(M.FORWARD_FROM).weekday() == 0 and
  M.next_day('20270212') == '20270213' and
  M.next_day('20261231') == '20270101' and
  M.next_day('20261113') == W25.LATER_REFUSE_FROM and
  M.weekdays_in('20260701', '20261113') == 98 and
  M.weekdays_in('20261116', '20270212') == 65 and
  M.weekdays_in('20261116', '20261116') == 1 and
  M.tracked('NQ', set()) == ('E', 'B', 'A') and
  M.tracked('ES', set()) == ('E', 'B') and
  M.tracked('RTY', set()) == ('E',) and
  M.tracked('NQ', {'B'}) == ('E', 'A') and
  M.tracked('ES', {'B'}) == ('E',) and
  M.tracked('NQ', {'E'}) == ('B', 'A') and
  M.tracked('ES', {'E'}) == ('B',) and M.tracked('RTY', {'E'}) == () and
  M.tracked('NQ', {'E', 'B'}) == () and
  M.MARKETS == ('NQ', 'ES', 'RTY') and M.B_MARKETS == ('NQ', 'ES') and
  M.LATER_MARKET == 'ES' and M.A_MARKET == 'NQ' and M.MIN_SHARE == 85)

# ---------------------------------------------------------------------
# K3: E as one number a week, B on two markets together
# ---------------------------------------------------------------------
MON = [ymd(D(2026, 11, 16) + _dt.timedelta(days=7 * i)) for i in range(14)]
TUE = [ymd(D(2026, 11, 17) + _dt.timedelta(days=7 * i)) for i in range(14)]
ws = M.weekly_sums([
    [(MON[0], 10.0), (TUE[0], -4.0), (MON[2], 5.0)],
    [(TUE[0], 1.5), (MON[3], -7.0)],
    [(TUE[2], 2.0)]])


def fw(market, k, rules, sessions=()):
    """A forward report holding only what the verdicts read."""
    out = OD()
    for rule, pairs in rules.items():
        v = M.verdict([x for _s, x in pairs], 0, 2.5)
        v.pop('status', None)
        v['series'] = [[s, x] for s, x in pairs]
        out[rule] = v
    return dict(wave39=M.W39_VERSION, part='forward', read=k, market=market,
                rules=out, sessions_list=list(sessions))


tog = M.together([
    fw('NQ', 1, OD((('B', [(MON[0], 6.0), (MON[1], -2.0)]),)),
       [MON[0], MON[1], MON[2]]),
    fw('ES', 1, OD((('B', [(MON[0], 2.0), (TUE[1], 8.0)]),)),
       [MON[0], TUE[1], MON[3]])])
t('K3: E over the three markets is the sum of the trades entered in each '
  'ISO week, a week without a trade left out; B together is the average '
  'of the two markets a session, a market without a trade counting 0, '
  'over every session eligible on one of them',
  ws == [7.5, 7.0, -7.0] and M.weekly_sums([[], []]) == [] and
  tog == [(MON[0], 4.0), (MON[1], -1.0), (TUE[1], 4.0), (MON[2], 0.0),
          (MON[3], 0.0)])

# ---------------------------------------------------------------------
# K4: the verdicts of a read, on fabricated reports
# ---------------------------------------------------------------------
B_UP = list(zip(MON + TUE + [ymd(M._date(s) + _dt.timedelta(days=2))
                             for s in MON[:8]], spread(36, 3.0, 40.0)))
B_DOWN = [(s, x - 3.0 - 2.6 * 40.0 / math.sqrt(35.0)) for s, x in B_UP]
B_LOW = [(s, x - 3.0 - 2.4 * 40.0 / math.sqrt(35.0)) for s, x in B_UP]
E_FEW = [(MON[0], 80.0), (MON[4], -20.0)]
E_13 = [(s, 30.0 if i % 2 else -10.0) for i, s in enumerate(MON[:13])]
E_BAD = [(s, -60.0 + (4.0 if i % 2 else -4.0))
         for i, s in enumerate(MON[:13])]
A_ANY = [(MON[0], 5.0), (MON[1], -9.0), (MON[2], 7.0)]
SES = MON + TUE


def three(k, e_nq, e_es, e_rty, b_nq, b_es, drop=()):
    out = []
    for m, e, b in (('NQ', e_nq, b_nq), ('ES', e_es, b_es),
                    ('RTY', e_rty, None)):
        rules = OD()
        for rule in M.tracked(m, set(drop)):
            rules[rule] = e if rule == 'E' else (b if rule == 'B' else A_ANY)
        if rules:
            out.append(fw(m, k, rules, SES))
    return out


d_ok = M.decide(three(1, E_FEW, [], [(TUE[0], 5.0)], B_UP, B_LOW))
d_e13 = M.decide(three(2, E_13, [], [], B_UP, B_UP))
d_ebad = M.decide(three(2, E_BAD[:5], E_BAD[5:9], E_BAD[9:], B_UP, B_UP))
d_bbad = M.decide(three(3, E_13, [], [], B_UP, B_DOWN))
d_noe = M.decide(three(3, None, None, None, B_UP, B_LOW, drop={'E'}),
                 {'E'})
d_nob = M.decide(three(4, E_13, [], [], None, None, drop={'B'}), {'B'})
both4 = W34.paired(M.together([fw('NQ', 1, OD((('B', B_UP),)), SES),
                               fw('ES', 1, OD((('B', B_LOW),)), SES)]))
bad_sets = [
    three(1, E_FEW, [], [], B_UP, B_UP)[:2],
    three(1, E_FEW, [], [], B_UP, B_UP)[:2] +
    three(2, E_FEW, [], [], B_UP, B_UP)[2:],
    three(1, E_FEW, [], [], B_UP, B_UP)[:2] * 2,
    three(3, None, None, None, B_UP, B_UP, drop={'E'}) +
    [fw('RTY', 3, OD((('E', E_FEW),)), SES)]]
t('K4: at a read E is judged on the three markets together and needs 12 '
  'weeks with a trade; B is judged on NQ and on ES; a COLLAPSED E drops '
  'E, a COLLAPSED B on either market ends the claim; a rule dropped '
  'before is neither expected nor judged; A is reported; the reports '
  'must be one read\'s, each market once',
  d_ok['read'] == 1 and d_ok['window'] == ['20261116', '20270212'] and
  d_ok['e']['status'] == 'TOO FEW' and d_ok['e']['n'] == 2 and
  d_ok['e']['trades'] == 3 and near(d_ok['e']['net'], 32.5) and
  d_ok['e']['alone']['NQ']['n'] == 2 and
  d_ok['e']['alone']['ES']['n'] == 0 and
  d_ok['e']['alone']['RTY']['net'] == 5.0 and
  d_ok['b']['NQ']['status'] == 'IN LINE' and
  d_ok['b']['ES']['status'] == 'WEAK' and d_ok['b_together'] == both4 and
  d_ok['a']['n'] == 3 and near(d_ok['a']['net'], 1.0) and
  d_ok['dropped_now'] == [] and d_ok['dropped_before'] == [] and
  d_e13['e']['status'] == 'IN LINE' and d_e13['e']['n'] == 13 and
  d_ebad['e']['status'] == 'COLLAPSED' and d_ebad['e']['n'] == 13 and
  d_ebad['dropped_now'] == ['E'] and
  d_bbad['b']['ES']['status'] == 'COLLAPSED' and
  d_bbad['b']['NQ']['status'] == 'IN LINE' and
  d_bbad['dropped_now'] == ['B'] and
  d_noe['e'] is None and d_noe['b']['NQ']['status'] == 'IN LINE' and
  d_noe['dropped_before'] == ['E'] and d_noe['a']['n'] == 3 and
  d_nob['b'] is None and d_nob['b_together'] is None and
  d_nob['e']['status'] == 'IN LINE' and d_nob['a']['n'] == 3 and
  all('are needed, each once' in (stopped(lambda x=x: M.decide(x)) or '')
      for x in bad_sets[:3]) and
  'are needed, each once: NQ, ES' in (
      stopped(lambda: M.decide(bad_sets[3], {'E'})) or '') and
  'does not hold the rules tracked there' in (stopped(lambda: M.decide(
      three(1, E_FEW, [], [], B_UP, B_UP, drop={'B'}))) or '') and
  'is not a forward read' in (stopped(lambda: M.decide(
      [dict(wave39=M.W39_VERSION, part='later', read=None,
            market='ES')])) or ''))

# ---------------------------------------------------------------------
# K5 to K8: the reads, on synthetic exports to 2027-02-19
# ---------------------------------------------------------------------
FIRST, LAST = D(2025, 3, 3), D(2027, 2, 19)
R_N = make_rows(FIRST, LAST, 11)
R_E = make_rows(FIRST, LAST, 12)
R_R = [x for x in make_rows(FIRST, LAST, 7, tick=0.1, px0=2000.0, sd=0.4)
       if not D(2025, 9, 8) <= x[0] <= D(2025, 9, 16)]
FN = write('nq', 'NQ 03-27.Last.txt', R_N)
FE = write('es', 'ES 03-27.Last.txt', R_E)
FR = write('rty', 'RTY 03-27.Last.txt', R_R)
F_END = write('es_end', 'ES 03-27.Last.txt',
              [x for x in R_E if x[0] <= D(2027, 2, 12)])
F_HOLE = write('es_hole', 'ES 03-27.Last.txt', [
    x for x in R_E if not D(2026, 12, 7) <= x[0] <= D(2026, 12, 15)])
F_THIN = write('es_thin', 'ES 03-27.Last.txt', [
    x for x in R_E if x[0] < D(2026, 11, 16) or x[0] > D(2027, 2, 12) or
    x[0].weekday() not in (1, 3)])
F_NEW = write('es_new', 'ES 03-27.Last.txt',
              [x for x in R_E if x[0] >= D(2026, 3, 2)])

# K5: a window's numbers
gate0 = CX.REFUSE_FROM
p1 = M.run_window(FE, 'ES', 'later', None, ('B',))
gate1 = CX.REFUSE_FROM
rdE, _chk = M.read(FE, 'ES', '20261114')
dE, oE, cE = S.build(rdE)
with W25.costs('ES'):
    trE = S.rule_b(dE, oE, cE)[0]
    winE = S.nets('B', [x for x in trE
                        if '20260701' <= x['session'] <= '20261113'], {})
    oldE = [x for _s, x in S.nets(
        'B', [x for x in trE if x['session'] < '20260701'], {})]
w25n = W25.run_later(FN)
all3 = M.run_window(FN, 'NQ', 'later', None, ('E', 'B', 'A'))
b1 = p1['rules']['B']
t('K5: a window\'s B is wave twenty-four\'s own trades entered in it, '
  'under wave twenty-five\'s costs for the market; on NQ the three rules '
  'give wave twenty-five\'s own later months, E with its bench; only B is '
  'judged; the mean before 2026-07-01 is beside it',
  list(p1['rules']) == ['B'] and
  b1['series'] == [[s, round(x, 4)] for s, x in winE] and
  b1['n'] == len(winE) > 30 and
  b1['status'] == W25.window_verdict([x for _s, x in winE])['status'] and
  near(b1['net'], round(S.mean([x for _s, x in winE]), 3)) and
  b1['history'] == dict(n=len(oldE), net=round(S.mean(oldE), 3)) and
  sum(v['n'] for v in b1['by_month'].values()) == b1['n'] and
  list(b1['by_month']) == sorted(b1['by_month']) and
  min(b1['by_month']) >= '202607' and max(b1['by_month']) <= '202611' and
  p1['costs'] == dict(tick=0.25, round_trip=0.35, stop=0.6) and
  p1['window'] == ['20260701', '20261113'] and p1['weekdays'] == 98 and
  p1['trading_days'] == 98 and p1['sessions'] == 98 and
  p1['sessions_list'] == [s for s in oE
                          if '20260701' <= s <= '20261113'] and
  p1['first_session'] == '20260701' and
  p1['last_session'] == '20261113' and
  p1['last_session_read'] == '20261113' and p1['refused'] > 60 and
  p1['part'] == 'later' and p1['read'] is None and
  sum(p1['days_by_month'].values()) == 98 and
  all(all3['rules'][r][q] == w25n['rules'][r][q]
      for r in ('A', 'B', 'E') for q in ('n', 'net', 'won')
      if q in w25n['rules'][r]) and
  all3['rules']['B']['status'] == w25n['rules']['B']['status'] and
  'status' not in all3['rules']['E'] and
  'status' not in all3['rules']['A'] and
  all3['rules']['E']['n'] > 0 and all3['rules']['A']['n'] > 80 and
  all3['rules']['E']['notes'] == w25n['rules']['E']['notes'] and
  all3['costs']['round_trip'] == 0.5 and
  gate0 == gate1 == CX.REFUSE_FROM == '20260701')

# K6: a forward read, and the stops that use nothing up
f1 = M.run_window(FN, 'NQ', 'forward', 1, ('E', 'B', 'A'))
rdF, _c = M.read(FN, 'NQ', '20270213')
dF, oF, cF = S.build(rdF)
insF = [r for r in cF if '20261116' <= r['session'] <= '20270212']
benchF = dict.fromkeys(S.HALVES, S.mean(
    [r['ret'] for r in insF if r['ret'] is not None]))
with W25.costs('NQ'):
    eF = S.nets('E', [x for x in S.rule_e(cF)[0]
                      if '20261116' <= x['session'] <= '20270212'], benchF)
    aF = S.nets('A', [x for x in S.rule_a(dF, oF)[0]
                      if '20261116' <= x['session'] <= '20270212'], {})
s_end = stopped(lambda: M.run_window(F_END, 'ES', 'forward', 1, ('E',)))
s_hole = stopped(lambda: M.run_window(F_HOLE, 'ES', 'forward', 1, ('E',),
                                      gaps_ok=True))
s_thin = stopped(lambda: M.run_window(F_THIN, 'ES', 'forward', 1, ('E',)))
s_new = stopped(lambda: M.run_window(F_NEW, 'ES', 'later', None, ('B',)))
s_gap = stopped(lambda: M.run_window(FR, 'RTY', 'forward', 1, ('E',)))
r_gap = M.run_window(FR, 'RTY', 'forward', 1, ('E',), gaps_ok=True)
s_r2 = stopped(lambda: M.run_window(FN, 'NQ', 'forward', 2, ('E',)))
t('K6: read 1 takes the sessions from 2026-11-16 to 2027-02-12 with the '
  'refusal at 2027-02-13, put back after; exports that do not go past '
  'the last session, too few trading days, a hole in the window or too '
  'little history stop it with the read not used up; a hole before the '
  'window needs --gaps-ok',
  f1['window'] == ['20261116', '20270212'] and f1['weekdays'] == 65 and
  f1['trading_days'] == 65 and f1['first_session'] == '20261116' and
  f1['last_session'] == f1['last_session_read'] == '20270212' and
  f1['refused'] >= 5 and f1['read'] == 1 and f1['part'] == 'forward' and
  list(f1['rules']) == ['E', 'B', 'A'] and
  f1['rules']['E']['series'] == [[s, round(x, 4)] for s, x in eF] and
  f1['rules']['A']['series'] == [[s, round(x, 4)] for s, x in aF] and
  f1['rules']['B']['status'] in ('IN LINE', 'WEAK', 'COLLAPSED',
                                 'TOO FEW') and
  max(s for (_c, s) in rdF.days) == '20270212' and
  CX.REFUSE_FROM == '20260701' and
  s_end is not None and 'do not go past 20270212' in s_end and
  'not used up' in s_end and
  s_hole is not None and
  'no cash session between 20261204 and 20261216' in s_hole and
  '--gaps-ok' not in s_hole and
  s_thin is not None and 'hold only 39 trading days of the 65' in s_thin
  and s_new is not None and 'trading days before 20260701' in s_new and
  s_gap is not None and 'add --gaps-ok' in s_gap and
  r_gap['gaps'] == [['20250905', '20250917']] and
  list(r_gap['rules']) == ['E'] and
  s_r2 is not None and 'do not go past 20270514' in s_r2)

# K7: the command, the order of the reads and the ledger
led = os.path.join(WORK, 'ledger.json')


def out(name):
    return os.path.join(WORK, name)


def run(*argv, **kw):
    return said_by(lambda: M.main(list(argv), ledger=kw.get('ledger', led)))


rc_a, said_a = run(FN, '--market', 'NQ', '--read', '1')
rc_b, said_b = run(FN, '--market', 'NQ', '--later-months')
rc_c, said_c = run(FE, '--market', 'ES')
rc_d, said_d = run(FE, '--market', 'ES', '--later-months', '--read', '1')
rc_e, said_e = run(FE, '--market', 'ES', '--read', '5')
rc_f, said_f = run(FE, '--market', 'YM', '--later-months')
rc_g, said_g = run(FE, '--market', 'ES', '--later-months', '--out',
                   out(os.path.join('no', 'x.json')))
none_yet = not os.path.exists(led)
rc1, said1 = run(FE, '--market', 'ES', '--later-months', '--out',
                 out('later.json'))
rc1b, said1b = run(FE, '--market', 'ES', '--later-months')
rcN, saidN = run(FN, '--market', 'NQ', '--read', '1', '--out',
                 out('nq1.json'))
rcN2, saidN2 = run(FN, '--market', 'NQ', '--read', '1')
rcE, saidE = run(FE, '--market', 'ES', '--read', '1', '--out',
                 out('es1.json'))
rcR0, saidR0 = run(FR, '--market', 'RTY', '--read', '1')
rcD0, saidD0 = run('--decide', out('nq1.json'), out('es1.json'))
rcR, saidR = run(FR, '--market', 'RTY', '--read', '1', '--gaps-ok',
                 '--out', out('rty1.json'))
rcW, saidW = run(FN, '--market', 'NQ', '--read', '2')
n_before = len(json.load(open(led))['reads'])
trio = [out('nq1.json'), out('es1.json'), out('rty1.json')]
rcD, saidD = run('--decide', *trio)
rcD2, saidD2 = run('--decide', *trio)
ledr = json.load(open(led))['reads']
rc2, said2 = run(FN, '--market', 'NQ', '--read', '2')
rcX, saidX = run('--decide', *trio, ledger=out('other.json'))
reps = [json.load(open(p)) for p in trio]
dec = M.decide(reps)
later = json.load(open(out('later.json')))


def ledger_with(name, entries):
    p = out(name)
    with open(p, 'w') as fh:
        json.dump(dict(reads=[dict(e, version=M.W39_VERSION)
                              for e in entries]), fh)
    return p


L_COLL = ledger_with('coll.json', [dict(part='later', read=None,
                                        market='ES', status='COLLAPSED')])
rcC, saidC = run(FE, '--market', 'ES', '--read', '1', '--out',
                 out('es1c.json'), ledger=L_COLL)
L_NOE = ledger_with('noe.json', [
    dict(part='later', read=None, market='ES', status='IN LINE'),
    dict(part='forward', read=1, market='NQ'),
    dict(part='forward', read=1, market='ES'),
    dict(part='forward', read=1, market='RTY'),
    dict(part='decide', read=1, statuses={'E': 'COLLAPSED'},
         dropped=['E'])])
rcO, saidO = run(FR, '--market', 'RTY', '--read', '2', ledger=L_NOE)
es_c = json.load(open(out('es1c.json')))
t('K7: part one comes first and reads ES only; every read is made once '
  'and recorded before anything is shown; a read waits for the verdicts '
  'of the read before it; the verdicts are recorded once; a stop uses '
  'nothing up; after a COLLAPSED the rule is tracked no further',
  rc_a == 2 and 'has not been read: it comes first' in said_a and
  rc_b == 2 and 'part one reads ES only' in said_b and
  rc_c == 2 and 'give either --later-months' in said_c and
  rc_d == 2 and rc_e == 2 and 'give either' in said_e and rc_f == 2 and
  rc_g == 2 and 'cannot be written' in said_g and none_yet and
  rc1 == 0 and 'read recorded (1 read(s)' in said1 and
  rc1b == 2 and 'REFUSED' in said1b and
  rcN == rcE == rcR == 0 and rcN2 == 2 and 'REFUSED' in saidN2 and
  rcR0 == 2 and 'add --gaps-ok' in saidR0 and
  rcD0 == 2 and 'are needed, each once: NQ, ES, RTY' in saidD0 and
  rcW == 2 and 'read 1 has reports and no verdicts yet' in saidW and
  n_before == 4 and rcD == 0 and 'verdicts recorded' in saidD and
  rcD2 == 0 and 'verdicts already on record' in saidD2 and
  saidD.replace('verdicts recorded', 'x') ==
  saidD2.replace('verdicts already on record', 'x') and
  M.text(dec) + '\n' in saidD and len(ledr) == 5 and
  [(r['part'], r.get('read'), r.get('market')) for r in ledr] ==
  [('later', None, 'ES'), ('forward', 1, 'NQ'), ('forward', 1, 'ES'),
   ('forward', 1, 'RTY'), ('decide', 1, None)] and
  all(r['version'] == M.W39_VERSION for r in ledr) and
  ledr[0]['status'] == later['rules']['B']['status'] and
  ledr[0]['first'] == '20260701' and ledr[0]['last'] == '20261113' and
  ledr[1]['first'] == '20261116' and ledr[1]['last'] == '20270212' and
  ledr[1]['n'] == reps[0]['n_trades'] and
  ledr[4]['dropped'] == dec['dropped_now'] and
  ledr[4]['statuses'] == OD(
      [('E', dec['e']['status'])] +
      [('B %s' % m, v['status']) for m, v in dec['b'].items()]) and
  list(reps[0]['rules']) == ['E', 'B', 'A'] and
  list(reps[1]['rules']) == ['E', 'B'] and
  list(reps[2]['rules']) == ['E'] and
  later == json.loads(json.dumps(p1)) and
  rc2 == 2 and 'do not go past 20270514' in said2 and
  len(json.load(open(led))['reads']) == 5 and
  rcX == 2 and 'the ledger has no read 1 of' in saidX and
  not os.path.exists(out('other.json')) and
  rcC == 0 and list(es_c['rules']) == ['E'] and
  rcO == 2 and 'nothing is tracked on RTY any more' in saidO and
  CX.REFUSE_FROM == '20260701' and
  M.HISTORY_LEDGER == W25.HISTORY_LEDGER)

# K8: what is printed
shown = (said1, saidN, saidE, saidR, saidD, M.text(d_ebad), M.text(d_noe),
         M.text(d_nob), M.text(d_bbad))
t('K8: everything printed is plain ASCII, no line longer than 104, and '
  'says that no order was placed; part one says whether the claim '
  'stands; a read\'s verdicts say what was dropped and that no verdict '
  'authorizes an order',
  all(max(s.encode('utf-8')) < 128 for s in shown) and
  all(len(ln) <= 104 for s in shown for ln in s.splitlines()) and
  all('No order was placed.' in s for s in shown) and
  '*** PART ONE: ES sessions 2026-07-01 to 2026-11-13, once. ***' in said1
  and 'only COLLAPSED counts against the claim' in said1 and
  ('THE CLAIM (B on NQ and ES): STANDS for part two' in said1 or
   'THE CLAIM (B on NQ and ES): ENDED' in said1) and
  'over the sessions before 2026-07-01: n ' in said1 and
  'by month of entry:' in said1 and
  'wave-thirty-nine report -> ' in said1 and
  '*** THE FORWARD RECORD, READ 1 OF 4: NQ sessions 2026-11-16 to '
  '2027-02-12, once. ***' in saidN and
  'Sessions after 20270212 were refused unread' in saidN and
  'come from its reports: --decide' in saidN and
  'the forward record, read 1 of 4: sessions 2026-11-16 to 2027-02-12'
  in saidD and 'E  on NQ, ES and RTY together' in saidD and
  'B  on NQ and ES together (reported)' in saidD and
  'A  on NQ (reported, never judged)' in saidD and
  'DROPPED AT THIS READ: ' in saidD and
  'No verdict here authorizes an order.' in saidD and
  'DROPPED AT THIS READ: E' in M.text(d_ebad) and
  'DROPPED AT THIS READ: B' in M.text(d_bbad) and
  'E  dropped at an earlier read; not tracked.' in M.text(d_noe) and
  'B  the claim ended earlier; not tracked.' in M.text(d_nob))

# ---------------------------------------------------------------------
# K9: the registration's rules are the code's
# ---------------------------------------------------------------------
t('K9: the windows, the four dates, the series judged, the counts, the '
  'standard errors, what the verdicts lead to and the stops are the '
  'frozen registration\'s',
  all('| %d | %s-%s-%s |' % (k, s[:4], s[4:6], s[6:]) in REG
      for k, s in M.READS.items()) and
  all(x in REG for x in (
      'FROZEN on 2026-12-02',
      'ES, sessions **2026-07-01 to 2026-11-13**',
      '| COLLAPSED | 30 or more, mean net below 0 by more than two '
      'standard errors |',
      'the reader\'s refusal moves to 2026-11-14',
      'Only B is computed',
      '**COLLAPSED ends the claim:**',
      '**The sessions:** from **2026-11-16** on',
      '**E** on NQ, on ES and on RTY',
      '**B** on NQ and on ES (the claim of',
      'beside, reported and never judged: **A** on NQ',
      'A read is made only from exports that go past its last session',
      'the reader\'s refusal stands at the day after the last session',
      'one number a week, the sum of the net results (over being long '
      'anyway) of the trades of NQ, ES and RTY entered in that ISO week',
      'A week without a trade is left out',
      '| COLLAPSED | enough, mean below 0 by more than two and a half '
      'standard errors |',
      'Enough is 30 days for B and 12 weeks with a trade for E',
      'COLLAPSED at any read drops E',
      'COLLAPSED on NQ or on ES, at any read, ends the claim on both '
      'markets',
      'a market without a trade counting 0',
      'when fewer than 85 in 100 of the window\'s weekdays are trading '
      'days',
      'when they do not go past its last session',
      'no verdict of this file authorizes one')))

shutil.rmtree(WORK, ignore_errors=True)
print('\n%d/%d tests passed' % (sum(1 for _n, ok in OK if ok), len(OK)))
sys.exit(0 if all(ok for _n, ok in OK) else 1)
