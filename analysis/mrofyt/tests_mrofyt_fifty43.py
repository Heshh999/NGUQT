#!/usr/bin/env python3
# MROF-YT-W43-FIFTY2-1.0 suite. The lines and numbers against the
# registration, the words this wave adds (summer time, London's close,
# the ten-year yield's file, levels and 5-day returns, a day's volume),
# every one of the nineteen lines on hand-built days, the decision over
# nineteen on fabricated reports, then eight markets from synthetic
# NinjaTrader-format exports with one planted effect: the prices reads,
# the three market reads, the gates, the files beside, the decision
# with its four conditions, and the once-only reads through the command.
# Synthetic data verifies CODE BEHAVIOR only, never market evidence. No
# order, fill or P&L exists.
import array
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
import mrofyt_fifty43 as K           # noqa: E402
import mrofyt_fifty42 as K42         # noqa: E402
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
    return a is not None and b is not None and \
        abs(a - b) <= tol * max(1.0, abs(a), abs(b))


WORK = tempfile.mkdtemp(prefix='mrofyt_w43_')
D = _dt.date
REG = ' '.join(open(os.path.join(HERE, K.REGISTRATION),
                    encoding='utf-8').read().split())
HOME_LEDGER = os.path.join(HERE, K.HISTORY_LEDGER)
home_before = open(HOME_LEDGER, 'rb').read() \
    if os.path.exists(HOME_LEDGER) else None
EPOCH = _dt.datetime(1970, 1, 1, tzinfo=_dt.timezone.utc)
C, DP, OP = K.clock, K.D_PIECE, K.O_PIECE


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


def wd(a, n, skip=()):
    """n weekdays from a, as sessions, leaving out the dates of skip."""
    out, d = [], a
    while len(out) < n:
        if d.weekday() < 5 and d not in skip:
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
# F1: the lines and the numbers are the registration's
# ---------------------------------------------------------------------
REG_L = REG.lower().replace('–', '-')
NUMS = [int(k[1:]) for k in K.LINES]
NAMED = all('**%d. %s.**' % (n, ln.name.lower()) in REG_L
            for n, ln in zip(NUMS, K.LINES.values()))
t('F1a: nineteen lines, numbered and named as the registration names '
  'them; four run on fewer markets, as it says; the six left out are '
  'not here; the markets read for their prices and the costs are its '
  'own',
  NUMS == [27, 30, 31, 32, 33] + list(range(37, 51)) and NAMED and
  not ({26, 28, 29, 34, 35, 36} & set(NUMS)) and
  list(K.LINE_FN) == list(K.LINES) and
  {k: v.markets for k, v in K.LINES.items() if v.markets != K.MARKETS} ==
  {'L30': ('NQ',), 'L45': ('NQ',), 'L46': ('NQ', 'ES')} and
  '**30. The megacap fortnight.** *On NQ alone.*' in REG and
  '*On NQ alone, against ES and RTY.*' in REG and
  '*On NQ and on ES, each against RTY.*' in REG and
  K.MARKETS == ('NQ', 'ES', 'RTY') and
  K.OTHERS == ('6E', '6J', 'GC', 'HG', 'BTC') and
  K.PRICE_MARKETS == ('ES', 'RTY', '6E', '6J', 'GC', 'HG', 'BTC') and
  'ES, RTY, 6E, 6J, GC, HG and BTC are each read once' in REG and
  K.needs('NQ') == ('ES', 'RTY', '6E', '6J', 'GC', 'HG', 'BTC') and
  K.needs('ES') == ('RTY', '6E', '6J', 'GC', 'HG', 'BTC') and
  K.needs('RTY') == ('6E', '6J', 'GC', 'HG', 'BTC') and
  K.YIELD == 'DGS10' and '(`DGS10`)' in REG and
  'a round trip of 0.50 points on NQ, 0.35 on ES and 0.20 on RTY' in REG
  and all(near(W25.market_costs(mk)['rt'], rt)
          for mk, rt in (('NQ', 0.50), ('ES', 0.35), ('RTY', 0.20))))
NUM_OK = (
    (K.T_0830, K.T_0835, K.T_0915, K.T_0925, K.T_0930) ==
    (510, 515, 555, 565, 570) and
    (K.T_0935, K.T_1000, K.T_1030, K.T_1130, K.T_1200) ==
    (575, 600, 630, 690, 720) and
    (K.T_1230, K.T_1300, K.T_1500, K.T_1600, K.EVE_1805) ==
    (750, 780, 900, 960, -355) and
    K.RALLY == tuple(range(605, 901, 5)) and
    (K.DAY_FROM, K.DAY_TO, K.FRIDAY_TO) == (570, 960, 900) and
    (K.RANK_N, K.TENTH_K, K.QUARTER_N, K.QUARTER_K) == (250, 225, 52, 39)
    and (K42.RANK_N, K42.RANK_K, K42.NORMAL_N) == (250, 200, 20) and
    K.YIELD_MAX_AGE == 5 and (K.HOLD_27, K.HOLD_5) == (2, 5) and
    (K.MEGA_MONTHS, K.MEGA_N) == ((1, 4, 7, 10), 10) and
    (K.RET_N, K.BTC_LAG, K.TWICE_37) == (5, 20, 2.0) and
    (K.ECHO_LAG, K.ECHO_N, K.SHOCK_38) == (21, 3, 3.0) and
    (K.BIG_41, K.HALF_44, K.DRESS_N) == (1.5, 0.5, 3) and
    (K.LOW_N, K.NEAR_46, K.RUN_50) == (20, 0.97, 3) and
    K.EVENTS_41 == ('CPI', 'NFP') and
    (K.EVENTS_TO, K.YIELD_TO) == ('20260601', '20260601') and
    (K42.MIN_DAYS, K.MIN_TRADES, K.BH_Q) == (750, 40, 0.10))
PHRASES = (
    'greater than at least 225 of the 250 values before it',
    'greater than at least 39 of the 52 values before it',
    'which must be dated no more than 5 calendar days earlier',
    'below minus s(t) and the yield\'s change on t is in the top tenth of '
    'the last 250 changes: short, held for 2 days after t',
    'For each January, April, July and October, with M its fourth Monday: '
    'long over the ten trading days dated from M on',
    'held for 5 days after t; in the bottom fifth: short, held for 5 days',
    'each one\'s 5-day return is below minus its normal size',
    'above its level 20 of its trading days before b',
    'its P(09:25) over its P(16:00) of its trading day before',
    'above twice its normal size',
    'P(10:05), P(10:10), … P(15:00), every five minutes, that is above '
    'P(10:00), to P(16:00)',
    'above three times s(k): long over the trading days k+21, k+22 and '
    'k+23',
    'bars that start from 09:30 to 15:59 on the week\'s trading days '
    'before f and from 09:30 to 14:59 on f',
    'short from P(15:00) to P(16:00) on f',
    'against the way of P(09:35) less P(09:15), from P(09:35) to P(10:30)',
    'above one and a half times s(d)',
    'f(t) is P(10:00) over P(09:30), less one; l(t) is P(16:00) over '
    'P(15:00)',
    'E(t) is 12:30 on a day when the United States is on summer time and '
    'the United Kingdom is not, and 11:30 on every other day',
    'from P(E(t)) to P(13:00)',
    'above half of s(t)',
    'with q1, q2 and q3 NQ\'s last three trading days',
    'below each of its 19 values before it',
    'at least 0.97 times its highest over its 20 trading days',
    'from P(10:00) to P(12:00) on A',
    'P(08:35) is below P(08:30) and P(10:30) is above P(08:30), long from '
    'P(10:30) to P(16:00)',
    'from 09:30 to 15:59 on t',
    'in the top fifth of the last 250 values of V',
    'On CPI and payroll days that are full days',
    'On a CPI or payroll day d'.replace('On a', 'For a'),
    'on t−2, t−1 and t, three trading days in a row',
    'from the second Sunday of March to the day before the first Sunday '
    'of November',
    'from the last Sunday of March to the day before the last Sunday of '
    'October',
    'fewer than 40 trades in either half',
    'Benjamini and Hochberg at 10 %',
    'a value dated 2026-06-01 or later',
    'the events file reaching to 2026-06 or later')
t('F1b: the clock times, the sizes, the counts of days, the thresholds and '
  'the dates are the registration\'s, each written there',
  NUM_OK and all(p in REG for p in PHRASES))

# ---------------------------------------------------------------------
# F2: the words this wave adds
# ---------------------------------------------------------------------
lc = {d: K.london_close(d) for d in (
    '20210312', '20210315', '20210326', '20210329', '20211022',
    '20211025', '20211029', '20211101', '20210701', '20210105')}
t('F2a: summer time and London\'s close: 12:30 New York time only while '
  'the United States is on summer time and the United Kingdom is not '
  '(2021: 14 to 27 March, 31 October), else 11:30',
  lc == {'20210312': 690, '20210315': 750, '20210326': 750,
         '20210329': 690, '20211022': 690, '20211025': 690,
         '20211029': 690, '20211101': 750, '20210701': 690,
         '20210105': 690} and
  K.us_summer(D(2021, 3, 14)) and not K.us_summer(D(2021, 3, 13)) and
  K.us_summer(D(2021, 11, 6)) and not K.us_summer(D(2021, 11, 7)) and
  K.uk_summer(D(2021, 3, 28)) and not K.uk_summer(D(2021, 3, 27)) and
  K.uk_summer(D(2021, 10, 30)) and not K.uk_summer(D(2021, 10, 31)) and
  [K.london_close(d) for d in ('20180312', '20180326', '20181029',
                               '20181105')] == [750, 690, 750, 690] and
  K.quarter_end(2021, 1) == D(2021, 3, 31) and
  K.quarter_end(2020, 4) == D(2020, 12, 31) and
  K.quarter_end(2021, 2) == D(2021, 6, 30))


def write_yield(path, rows, head='observation_date,DGS10'):
    with open(path, 'w') as fh:
        fh.write(head + '\n')
        for d, v in rows:
            fh.write('%s,%s\n' % (d, v))
    return path


y_ok = K.read_yield(write_yield(os.path.join(WORK, 'y1.csv'), [
    ('2021-01-04', '0.93'), ('2021-01-05', ''), ('2021-01-06', '.'),
    ('2021-01-07', '1.08'), ('2021-01-15', '1.10'), ('2021-01-18', '1.12')]))
y_old = K.read_yield(write_yield(os.path.join(WORK, 'y2.csv'), [
    ('2021-01-04', '0.93')], head='DATE,DGS10'))
ych = K.yield_changes(y_ok)
t('F2b: FRED\'s ten-year file under either first line; a day without a '
  'value is no value; a change is from the value before, dated no more '
  'than five calendar days earlier (five is enough, six is not); another '
  'series or a broken line stops the read',
  y_ok == [('20210104', 0.93), ('20210107', 1.08), ('20210115', 1.10),
           ('20210118', 1.12)] and y_old == [('20210104', 0.93)] and
  [d for d, _c in ych] == ['20210107', '20210118'] and
  near(ych[0][1], 0.15) and near(ych[1][1], 0.02) and
  [d for d, _c in K.yield_changes([('20210104', 1.0), ('20210109', 1.1),
                                   ('20210115', 1.3)])] == ['20210109'] and
  'not FRED\'s DGS10' in (stopped_with(lambda: K.read_yield(write_yield(
      os.path.join(WORK, 'y3.csv'), [('2021-01-04', '1')],
      head='observation_date,VIXCLS'))) or '') and
  'is not "date,value"' in (stopped_with(lambda: K.read_yield(write_yield(
      os.path.join(WORK, 'y4.csv'), [('2021-01-04', 'x')]))) or '') and
  'cannot be read' in (stopped_with(lambda: K.read_yield(
      os.path.join(WORK, 'none.csv'))) or ''))
lv2 = K.levels([dict(ret=None), dict(ret=0.1), dict(ret=None),
                dict(ret=-0.5)])
rn2 = K.returns_n([dict(d='d%d' % k, ret=r) for k, r in enumerate(
    [None, 0.1, 0.0, 0.0, 0.0, 0.0, -0.5, 0.2])])
t('F2c: a level is the product of one plus each return, a day without '
  'one keeping it; a 5-day return is a level over the level five of the '
  'market\'s own days before; the top of the last n is strictly greater '
  'than k of them',
  [round(x, 9) for x in lv2] == [1.0, 1.1, 1.1, 0.55] and
  sorted(rn2) == ['d5', 'd6', 'd7'] and near(rn2['d5'], 0.1) and
  near(rn2['d6'], 0.5 - 1.0) and near(rn2['d7'], 0.6 - 1.0) and
  K.top_of(list(range(10)), 9.5, 10, 10) and
  not K.top_of(list(range(10)), 9, 10, 10) and
  not K.top_of(list(range(9)), 99, 10, 1))


class Rd(object):
    def __init__(self):
        self.days = {}

    def put(self, session, minute, close, contract='X', vol=None):
        st = self.days.setdefault((contract, session),
                                  {'bars': array.array('d'), 'vols': []})
        st['bars'].extend((minute * 60.0, close + 1.0, close - 1.0, close))
        st['vols'].append(vol or 0)
        return self

    def at(self, session, T, price, contract='X'):
        """Make P(T) of the session `price`: the bar a minute before."""
        return self.put(session, T - 1, price, contract)


rv = Rd()
for m_, c_, v_ in ((569, 50.0, 1000), (570, 100.0, 10), (700, 110.0, 30),
                   (959, 200.0, 60), (960, 300.0, 1000)):
    rv.put('20210104', m_, c_, vol=v_)
dv = K.day_volume(rv, 'X', '20210104')
rv.put('20210105', 600, 100.0, vol=0)
t('F2d: a day\'s volume is that of the bars that start from 09:30 to '
  '15:59, and its average price their closes weighted by their volumes',
  dv[0] == 100 and near(dv[1], (10 * 100.0 + 30 * 110.0 + 60 * 200.0) /
                        100.0) and
  K.day_volume(rv, 'X', '20210105') is None and
  K.day_volume(rv, 'X', '20210106') is None)


# ---------------------------------------------------------------------
# hand-built days
# ---------------------------------------------------------------------
def chain_of(sessions, rets=None, contract='X'):
    out, prev = [], None
    for k, s in enumerate(sessions):
        out.append(dict(session=s, contract=contract, close=100.0,
                        high=1.0, low=1.0,
                        ret=rets[k] if rets else 0.0, prev=prev))
        prev = s
    return out


def ctx_of(market, sessions, rd=None, rets=None, s=0.01, rt=0.5,
           events=None, sig=None, yld=None, vv=None, full=None):
    rd = rd or Rd()
    for d in (sessions if full is None else full):
        if 959 not in {int(b // 60) for b in rd.days.get(
                ('X', d), {'bars': []})['bars'][0::4]}:
            rd.put(d, 959, 100.0)
    vol = s if isinstance(s, dict) else {d: s for d in sessions}
    return K.Ctx(market, chain_of(sessions, rets), vol, K40.Prices(rd), rt,
                 events, sig, yld, vv)


def recs(sessions, prev=None, **cols):
    """Another market's records: prev is the session before."""
    out = []
    for k, d in enumerate(sessions):
        r = dict(d=d, prev=sessions[k - 1] if k else None, night=None,
                 ret=None)
        for name, v in cols.items():
            r[name] = v[k] if isinstance(v, (list, tuple)) else v.get(d)
        out.append(r)
    for d, p in (prev or {}).items():
        next(r for r in out if r['d'] == d)['prev'] = p
    return out


def stretch(side, first, last):
    return [(OP, first, side)] + [(DP, u, side)
                                  for u in range(first + 1, last + 1)]


LONG = wd(D(2020, 1, 1), 330)                   # to 2021-04 or so

# ---------------------------------------------------------------------
# F3: line 27, stocks and bonds fall together
# ---------------------------------------------------------------------
chg = [0.001 * (((k * 7) % 11) - 5) for k in range(len(LONG))]
BIG = 0.05
mon27 = next(i for i in range(305, 320)
             if _dt.datetime.strptime(LONG[i], '%Y%m%d').weekday() == 0)
for i_ in (270, 290, 300, 301, mon27):
    chg[i_] = BIG
chg[280] = 0.0035
y27, v_ = [], 1.0
for i_, d_ in enumerate(LONG):
    v_ += chg[i_]
    if mon27 - 4 <= i_ < mon27:
        continue                               # no value for four days
    y27.append((d_, round(v_, 6)))
rets27 = [0.0] * len(LONG)
for i_, r_ in ((270, -0.015), (280, -0.02), (290, -0.009), (300, -0.02),
               (301, -0.02), (mon27, -0.03)):
    rets27[i_] = r_
c27 = ctx_of('NQ', LONG, rets=rets27, yld=y27, full=[])
hist280 = [c for _d, c in K.yield_changes(y27) if _d < LONG[280]][-250:]
t('F3: line 27 shorts the two days after a day that fell more than its '
  's while the ten-year yield rose by a change in the top tenth of the '
  'last 250; a later such day starts the count again; a change in the '
  'top fifth only, a smaller fall, or a value too old to give a change '
  'is nothing',
  200 <= sum(1 for c in hist280 if 0.0035 > c) < 225 and
  K.line27(c27) == stretch(-1, 271, 272) + stretch(-1, 301, 303))

s27b = wd(D(2020, 1, 1), 260)
v27b, y27b = 1.0, []
for i_, d_ in enumerate(s27b):
    if 1 <= i_ <= 250:
        v27b += -1.0 if i_ <= 225 else 1.0     # 225 falls, then 25 rises
    y27b.append((d_, round(v27b, 6)))
rets27b = [0.0] * 260
rets27b[251] = -0.02
c27b = ctx_of('NQ', s27b, rets=rets27b, yld=y27b, full=[])
t('F3b: the top tenth is over the last 250 changes: a change greater than '
  '225 of them is in it, the oldest of the 250 counting',
  K.line27(c27b) == stretch(-1, 252, 253))

# ---------------------------------------------------------------------
# F4: line 30, the megacap fortnight
# ---------------------------------------------------------------------
HOL = {D(2020, 11, 26), D(2020, 12, 25), D(2021, 1, 1), D(2021, 1, 18),
       D(2021, 2, 15), D(2021, 4, 2)}
s30 = wd(D(2020, 10, 1), 140, HOL)
c30 = ctx_of('NQ', s30, full=[])
i30 = {d: s30.index(d) for d in ('20201026', '20201106', '20210125',
                                 '20210205')}
c30b = ctx_of('NQ', s30[s30.index('20201027'):], full=[])
t('F4: line 30 holds the ten trading days from the fourth Monday of '
  'January, April, July and October; one whose ten days pass the end of '
  'the files, or whose Monday comes before them, is not held',
  s30[-1] < '20210507' and
  K.line30(c30) == stretch(1, i30['20201026'], i30['20201106']) +
  stretch(1, i30['20210125'], i30['20210205']) and
  K.line30(c30b) == stretch(1, s30.index('20210125') - s30.index(
      '20201027'), s30.index('20210205') - s30.index('20201027')))

# ---------------------------------------------------------------------
# F5: line 31, the copper-gold tilt
# ---------------------------------------------------------------------
hg_r = [0.0] * len(LONG)
gc_r = [0.0] * len(LONG)
hg_r[270] = 0.05
gc_r[300] = 0.05
sig31 = {'HG': recs(LONG, ret=hg_r), 'GC': recs(LONG, ret=gc_r)}
c31 = ctx_of('ES', LONG, sig=sig31, full=[])
miss31 = [d for k, d in enumerate(LONG) if k != 272]
c31b = ctx_of('ES', miss31, sig=sig31, full=[])
t('F5: line 31 is long the five days after each of the five days on '
  'which copper\'s 5-day return less gold\'s is in the top fifth, and '
  'short after the bottom fifth; a day that is no trading day of the '
  'market starts nothing',
  K.line31(c31) == stretch(1, 271, 279) + stretch(-1, 301, 309) and
  K.line31(c31b) == stretch(1, 271, 278) + stretch(-1, 300, 308))

# ---------------------------------------------------------------------
# F6: line 32, the dollar's week
# ---------------------------------------------------------------------
e_r = [0.001] * len(LONG)                      # the euro drifts up
j_r = [0.0] * len(LONG)                        # the yen is flat
for i_, (a_, b_) in {100: (-0.02, -0.02), 150: (-0.02, 0.0),
                     200: (0.02, 0.02), 250: (-0.0125, -0.0125)}.items():
    e_r[i_], j_r[i_] = a_, b_
sig32 = {'6E': recs(LONG, ret=e_r), '6J': recs(LONG, ret=j_r)}
c32 = ctx_of('RTY', LONG, sig=sig32, full=[])
e5, en = K._returns_and_normal(sig32['6E'])
t('F32'.replace('32', '6') + ': line 32 shorts the five days after each '
  'day on which the euro and the yen each fell by more than its own '
  'normal 5-day size, and is long after both rose; one alone is nothing',
  en[LONG[250]] < -e5[LONG[250]] < 2 * en[LONG[250]] and
  K.line32(c32) == stretch(-1, 101, 109) + stretch(1, 201, 209) +
  stretch(-1, 251, 259))

# ---------------------------------------------------------------------
# F7: line 33, bitcoin's month
# ---------------------------------------------------------------------
btc_days = [d for k, d in enumerate(LONG) if k != 50]
mkt33 = [d for k, d in enumerate(LONG) if k != 60]
b_r = [0.01 if k < 80 else (-0.3 if k == 80 else 0.001)
       for k in range(len(btc_days))]
c33 = ctx_of('NQ', mkt33, sig={'BTC': recs(btc_days, ret=b_r)}, full=[])
got33 = K.line33(c33)
held33 = {i for _k, i, _s in got33}


def btc_up(day):
    k = sum(1 for d in btc_days if d <= day) - 1
    return k >= 20 and (k < 80 or k >= 100)


t('F7: line 33 is long over a day when bitcoin\'s level on its last '
  'trading day up to the day before stands above its level twenty of its '
  'trading days earlier; daily pieces, long only',
  all(k == DP and s == 1 for k, _i, s in got33) and
  held33 == {t_ for t_ in range(1, len(mkt33)) if btc_up(mkt33[t_ - 1])}
  and (mkt33.index(btc_days[80]) + 1) not in held33 and
  mkt33.index(btc_days[80]) in held33 and
  mkt33.index(LONG[51]) in held33 and 21 in held33 and 20 not in held33)

# ---------------------------------------------------------------------
# F8: line 37, the yen alarm
# ---------------------------------------------------------------------
s37 = wd(D(2021, 1, 4), 32)
n37 = [0.001] * len(s37)
r37 = Rd()
case37 = {22: 0.0025, 23: 0.0015, 24: -0.003, 25: 0.006, 26: 0.006,
          27: 0.006, 28: 0.006, 29: 0.006, 30: 0.006}
for i_, x_ in case37.items():
    n37[i_] = x_
    r37.at(s37[i_], 600, 100.0)
for i_ in (23, 24, 25, 27):
    r37.at(s37[i_], 605, 100.5)                # a rally at 10:05
r37.at(s37[22], 605, 100.0).at(s37[22], 610, 100.1)
r37.at(s37[26], 905, 100.5)                    # only at 15:05
r37.at(s37[28], 900, 100.2)                    # first at 15:00
r37.at(s37[29], 605, 100.3).put(s37[29], 700, 100.5)   # and again later
r37.put(s37[30], 601, 100.4)                   # a rally at 10:01
sig37 = {'6J': recs(s37, prev={s37[25]: s37[23]}, night=n37)}
c37 = ctx_of('ES', s37, r37, sig=sig37,
             full=[d for k, d in enumerate(s37) if k != 27])
t('F8: line 37 shorts from the first five-minute price after 10:00 that '
  'is above 10:00\'s, to 16:00, on a full day after the yen rose by more '
  'than twice its normal night; not after a smaller or a falling night, '
  'nor when the yen\'s day before is another, nor without such a price; '
  'a rally at 10:01 is first seen at 10:05',
  K.line37(c37) == [(C(610, 960), 22, -1), (C(900, 960), 28, -1),
                    (C(605, 960), 29, -1), (C(605, 960), 30, -1)])

# ---------------------------------------------------------------------
# F9: line 38, the volatility echo
# ---------------------------------------------------------------------
s38 = wd(D(2021, 1, 4), 63)
rets38 = [0.0] * 63
for i_, r_ in ((3, 0.035), (10, -0.031), (15, 0.029), (40, 0.04)):
    rets38[i_] = r_
c38 = ctx_of('NQ', s38, rets=rets38, full=[])
t('F9: line 38 holds long the 21st, 22nd and 23rd trading days after a '
  'day that moved more than three times its s, either way; only what '
  'the files hold',
  K.line38(c38) == stretch(1, 24, 26) + stretch(1, 31, 33) +
  stretch(1, 61, 62))

# ---------------------------------------------------------------------
# F10: line 39, weekend risk
# ---------------------------------------------------------------------
r39 = Rd()
fri39 = [i for i, d in enumerate(LONG)
         if _dt.datetime.strptime(d, '%Y%m%d').weekday() == 4]
week_of39 = {}
for w_, fi in enumerate(fri39):
    for i_ in range(max(0, fi - 4), fi + 1):
        week_of39[i_] = w_
tue65 = fri39[65] - 3                           # no bars on its contract
for i_, d_ in enumerate(LONG):
    if i_ == tue65:
        continue
    r39.put(d_, 569, 100.0)
    wk = _dt.datetime.strptime(d_, '%Y%m%d').weekday()
    if wk == 2:
        hi = 105.0 if week_of39.get(i_) in (56, 65) else 100.5
        r39.put(d_, 700, hi).put(d_, 701, 99.5)
    if wk == 4:
        r39.put(d_, 899, 100.0)
w58, w60, w62 = fri39[58], fri39[60], fri39[62]
r39.put(LONG[w58], 905, 110.0)                 # Friday after 15:00
r39.put(LONG[w60 - 1], 959, 106.0)             # Thursday's last bar
r39.put(LONG[fri39[62] - 2], 569, 80.0)        # Wednesday before 09:30
r39.put(LONG[fri39[63]], 569, 50.0)            # Friday's own 09:30
r39.put(LONG[fri39[64] - 4], 700, 105.0)       # Monday's high
c39 = ctx_of('ES', LONG, r39, full=[d for k, d in enumerate(LONG)
                                   if k != tue65])
t('F39'.replace('39', '10') + ': line 39 shorts the last hour of a '
  'Friday when the week\'s range to 15:00, over its first 09:30, is in '
  'the top quarter of the last 52; a bar after 15:00 on the Friday or '
  'before 09:30 is not in the range, the last bar of a day is, and so is '
  'Monday; the Friday\'s own 09:30 is not the measure; a week with a '
  'day without bars has no range',
  len(fri39) > 65 and
  _dt.datetime.strptime(LONG[tue65], '%Y%m%d').weekday() == 1 and
  _dt.datetime.strptime(LONG[fri39[64] - 4], '%Y%m%d').weekday() == 0 and
  K.line39(c39) == [(C(900, 960), fri39[56], -1),
                    (C(900, 960), w60, -1),
                    (C(900, 960), fri39[64], -1)])

def quarter_case(n_small):
    """Fridays 0 to 51 of LONG with W of 0.01 (the first n_small) or
    0.03; Friday 52 with 0.02."""
    rq = Rd()
    for i_, d_ in enumerate(LONG):
        rq.put(d_, 569, 100.0)
    for w_, fi in enumerate(fri39[:53]):
        hi = 101.5 if w_ == 52 else (100.5 if w_ < n_small else 102.5)
        rq.put(LONG[fi], 700, hi).put(LONG[fi], 701, 99.5)
        rq.put(LONG[fi], 899, 100.0)
    return [i for _k, i, _s in K.line39(ctx_of('NQ', LONG, rq, full=None))]


q39a, q39b = quarter_case(39), quarter_case(37)
t('F10b: the top quarter is over the last 52 Fridays: greater than 39 of '
  'them, the oldest counting, is in it; greater than 37 is not',
  fri39[52] in q39a and fri39[52] not in q39b)

# ---------------------------------------------------------------------
# F11: line 40, after the expiry print
# ---------------------------------------------------------------------
s40 = wd(D(2021, 1, 4), 75, HOL)
r40 = Rd()
for d_, (a_, m_, b_) in {'20210115': (100.0, 102.0, 101.0),
                         '20210219': (100.0, 100.0, 99.0),
                         '20210319': (100.0, 100.0, 100.0),
                         '20210416': (100.0, 100.0, 101.0),
                         '20210122': (100.0, 100.0, 101.0),
                         '20210108': (100.0, 100.0, 101.0)}.items():
    r40.at(d_, 555, a_).at(d_, 570, m_).at(d_, 575, b_)
c40 = ctx_of('RTY', s40, r40, full=[d for d in s40 if d != '20210416'])
t('F11: line 40 trades against the move from 09:15 to 09:35 on a third '
  'Friday that is a full day, from 09:35 to 10:30; no other Friday',
  K.line40(c40) == [(C(575, 630), s40.index('20210115'), -1),
                    (C(575, 630), s40.index('20210219'), 1)])

# ---------------------------------------------------------------------
# F12: line 41, the week after a big number
# ---------------------------------------------------------------------
s41 = wd(D(2021, 1, 4), 40)
rets41 = [0.0] * 40
for i_, r_ in ((5, 0.016), (15, -0.02), (25, 0.014), (30, 0.03),
               (32, 0.02), (34, -0.02)):
    rets41[i_] = r_
ev41 = {'CPI': {s41[5], s41[25], s41[32]}, 'NFP': {s41[15], s41[34]},
        'FOMC': {s41[30]}}
c41 = ctx_of('NQ', s41, rets=rets41, events=ev41, full=[])
t('F12: line 41 holds the way of a CPI or payroll day\'s move of more '
  'than one and a half s for the five days after; a later one restarts '
  'with its own side; a Fed day or a smaller move is nothing',
  K.line41(c41) == stretch(1, 6, 10) + stretch(-1, 16, 20) +
  stretch(1, 33, 34) + stretch(-1, 35, 39))

# ---------------------------------------------------------------------
# F13: line 42, smart money flow
# ---------------------------------------------------------------------
s42 = wd(D(2021, 1, 4), 10)
r42 = Rd()
for i_, (o_, a_, b_, c_, l30) in {
        1: (100.0, 100.2, 100.0, 99.7, 100.0),
        3: (100.0, 100.2, 100.0, 99.9, 100.0),
        5: (100.0, 99.8, 100.0, 100.3, 100.0),
        7: (100.0, 100.2, 100.0, 100.4, 100.0),
        8: (100.0, 100.2, 100.0, 99.7, 100.0)}.items():
    r42.at(s42[i_], 570, o_).at(s42[i_], 600, a_).at(s42[i_], 900, b_)
    r42.at(s42[i_], 960, c_).at(s42[i_], 630, l30).at(s42[i_], 930, c_)
c42 = ctx_of('ES', s42, r42, full=[d for k, d in enumerate(s42) if k != 9])
t('F13: line 42 takes the last hour\'s way for the next session when it '
  'is opposite to the first half hour\'s and larger; not when smaller, '
  'nor the same way, nor before a day that is not full',
  K.line42(c42) == [(C(570, 960), 2, -1), (C(570, 960), 6, 1)])

# ---------------------------------------------------------------------
# F14: line 43, the European close turn
# ---------------------------------------------------------------------
s43 = wd(D(2021, 2, 1), 45, HOL)
r43 = Rd()
for i_, d_ in enumerate(s43):
    r43.at(d_, 570, 100.0).at(d_, 690, 100.1).at(d_, 750, 100.1)
r43.at(s43[21], 690, 100.15)                    # once and a half normal
r43.at(s43[22], 690, 100.6)                     # a big morning
r43.at(s43[24], 690, 99.4)                      # a big fall
i_mar15 = s43.index('20210315')
r43.at('20210315', 750, 100.6)                  # big by 12:30 only
i_mar29 = s43.index('20210329')
r43.at('20210329', 750, 100.6)                  # big by 12:30 only
c43 = ctx_of('NQ', s43, r43, full=None)
t('F14: line 43 trades against a morning larger than its normal size, '
  'from London\'s close to 13:00: 11:30, or 12:30 while only the United '
  'States is on summer time',
  K.line43(c43) == [(C(690, 780), 21, -1), (C(690, 780), 22, -1),
                    (C(690, 780), 24, 1), (C(750, 780), i_mar15, -1)] and
  i_mar29 > i_mar15 > 24)

# ---------------------------------------------------------------------
# F15: line 44, the Sunday gap
# ---------------------------------------------------------------------
s44 = wd(D(2021, 1, 4), 25, {D(2021, 1, 15)})
r44 = Rd()
mons = [k for k, d in enumerate(s44)
        if _dt.datetime.strptime(d, '%Y%m%d').weekday() == 0]
for k_, g_ in zip(mons, (0.0, 0.006, 0.009, -0.008, 0.004)):
    r44.put(s44[k_], -356, 100.0 * (1 + g_))
c44 = ctx_of('RTY', s44, r44, full=None)
t('F15: line 44 trades against a gap from Friday\'s 16:00 to Sunday\'s '
  '18:05 larger than half the day\'s s, to 09:30; not after a Friday '
  'without a session',
  K.line44(c44) == [(C(-355, 570), mons[1], -1),
                    (C(-355, 570), mons[3], 1)] and
  s44[mons[2] - 1] == '20210114')

# ---------------------------------------------------------------------
# F16: line 45, window dressing
# ---------------------------------------------------------------------
s45 = wd(D(2020, 12, 1), 85, HOL)
s45 = [d for d in s45 if d <= '20210401']
n45 = [0.0] * len(s45)
n45[s45.index('20210104')] = 0.03
n45[s45.index('20210329')] = 0.05               # after e: not counted
es45 = [0.0] * len(s45)
es45[s45.index('20210105')] = 0.02
rt45 = [0.0] * len(s45)
rt45[s45.index('20210106')] = 0.029
rt45b = [0.0] * len(s45)
rt45b[s45.index('20210106')] = 0.031


def c45_with(rty, es_days=s45, days=s45):
    return ctx_of('NQ', days, rets=n45[:len(days)], full=[], sig={
        'ES': recs(es_days, ret=[es45[s45.index(d)] for d in es_days]),
        'RTY': recs(s45, ret=rty)})


idx45 = [s45.index(d) for d in ('20210329', '20210330', '20210331')]
t('F16: line 45 holds NQ over a quarter\'s last three days, from the '
  'close before them, when NQ beat ES and RTY from the quarter before\'s '
  'last close; not when RTY did better, nor without ES\'s days, nor for '
  'a quarter the files do not hold whole',
  K.line45(c45_with(rt45)) == [(DP, i, 1) for i in idx45] and
  K.line45(c45_with(rt45b)) == [] and
  K.line45(c45_with(rt45, [d for d in s45 if d != '20210326'])) == [] and
  K.line45(c45_with(rt45, days=[d for d in s45 if d <= '20210326'])) == [])

# ---------------------------------------------------------------------
# F17: line 46, the narrow market
# ---------------------------------------------------------------------
s46 = wd(D(2021, 1, 4), 40)


def c46(nq_drop, rty_drop, early=None):
    nq = [0.001] * 40
    nq[24] = nq_drop
    rt = [0.001] * 40
    rt[25] = rty_drop
    if early:
        rt[5], rt[6] = early, -early / (1.0 + early)
    return ctx_of('NQ', s46, rets=nq, full=[],
                  sig={'RTY': recs(s46, ret=rt)})


t('F17: line 46 shorts the five days after RTY closed below each of its '
  '19 days before while the market stood within three in a hundred of '
  'its 20-day high; a lower close 20 days before does not count, nor '
  'does a close equal to the lowest; the market\'s 20 days end with t',
  K.line46(c46(-0.025, -0.05)) == stretch(-1, 26, 30) and
  K.line46(c46(-0.04, -0.05)) == [] and
  K.line46(c46(-0.025, -0.0005)) == [] and
  K.line46(c46(-0.025, -0.0025)) == [] and
  K.line46(c46(-0.025, -0.03, early=-0.06)) == stretch(-1, 26, 30) and
  K.line46(ctx_of('NQ', s46, rets=[0.001] * 40, full=[], sig={
      'RTY': recs(s46, ret=[0.0] * 40)})) == [] and
  K.line46(ctx_of('NQ', s46, rets=[0.001] * 5 + [0.10, -0.10 / 1.10] +
                  [0.001] * 33, full=[], sig={'RTY': recs(s46, ret=[
                      0.001] * 25 + [-0.05] + [0.001] * 14)})) ==
  stretch(-1, 26, 30))

# ---------------------------------------------------------------------
# F18: line 47, after a holiday
# ---------------------------------------------------------------------
s47 = wd(D(2021, 1, 4), 40, HOL)
r47 = Rd()
for d_, b_ in (('20210119', 100.5), ('20210216', 99.5),
               ('20210105', 100.5), ('20210104', 100.5)):
    r47.at(d_, 570, 100.0).at(d_, 600, b_).at(d_, 585, 100.0)
c47 = ctx_of('ES', s47, r47, full=None)
t('F18: line 47 takes the way of the first half hour, from 10:00 to '
  'noon, on the first trading day after a holiday',
  K.line47(c47) == [(C(600, 720), s47.index('20210119'), 1),
                    (C(600, 720), s47.index('20210216'), -1)])

# ---------------------------------------------------------------------
# F19: line 48, shrugged off
# ---------------------------------------------------------------------
s48 = wd(D(2021, 1, 4), 12)
r48 = Rd()
for i_, (a_, b_, c_) in {2: (100.0, 99.8, 100.2), 4: (100.0, 100.2, 99.9),
                         6: (100.0, 99.8, 99.9), 8: (100.0, 99.8, 100.2),
                         10: (100.0, 99.8, 100.2)}.items():
    r48.at(s48[i_], 510, a_).at(s48[i_], 515, b_).at(s48[i_], 630, c_)
ev48 = {'CPI': {s48[2], s48[6], s48[10]}, 'NFP': {s48[4]},
        'FOMC': {s48[8]}}
c48 = ctx_of('NQ', s48, r48, events=ev48,
             full=[d for k, d in enumerate(s48) if k != 10])
t('F19: line 48 is long from 10:30 to the close on a number day that '
  'fell in its first five minutes and stands above 08:30 at 10:30, short '
  'in the mirror; not on a Fed day, nor on a day not full',
  K.line48(c48) == [(C(630, 960), 2, 1), (C(630, 960), 4, -1)])

# ---------------------------------------------------------------------
# F20: line 49, absorption days
# ---------------------------------------------------------------------
vv49 = [(1000.0, 100.0)] * len(LONG)
r49 = Rd()
rets49 = [0.0] * len(LONG)
for i_, (r_, c_, v_) in {270: (-0.01, 100.5, 5000.0),
                         280: (0.01, 99.5, 5000.0),
                         290: (-0.01, 99.5, 5000.0),
                         300: (-0.01, 100.5, 5000.0),
                         310: (-0.01, 100.5, 1000.0),
                         320: (-0.01, 100.5, 100.0)}.items():
    rets49[i_] = r_
    vv49[i_] = (v_, 100.0)
    r49.at(LONG[i_], 960, c_)
c49 = ctx_of('ES', LONG, r49, rets=rets49, vv=vv49,
             full=[d for k, d in enumerate(LONG) if k != 301])
t('F20: line 49 follows a day of top-fifth volume that closed against '
  'its own move and beyond its average price: long the next session '
  'after such a fall, short after such a rise; not otherwise, nor after '
  'a day of bottom-fifth volume',
  K.line49(c49) == [(C(570, 960), 271, 1), (C(570, 960), 281, -1)])

# ---------------------------------------------------------------------
# F21: line 50, the night against the day
# ---------------------------------------------------------------------
s50 = wd(D(2021, 1, 4), 18)
r50 = Rd()
pat = {1: (100.2, 100.0), 2: (100.2, 100.0), 3: (100.2, 100.0),
       5: (100.2, 100.0), 6: (100.2, 100.0),
       8: (99.8, 100.0), 9: (99.8, 100.0), 10: (99.8, 100.0),
       13: (100.2, 100.2), 14: (100.4, 100.4), 15: (100.6, 100.6),
       16: (100.6, 100.6)}
for i_, d_ in enumerate(s50):
    o_, c_ = pat.get(i_, (100.0, 100.0))
    r50.at(d_, 570, o_).at(d_, 960, c_)
c50 = ctx_of('NQ', s50, r50, full=None)
t('F21: line 50 shorts the day session after three running in which the '
  'night rose and the day fell, and is long after three of the opposite; '
  'nights that rose before flat days are not enough',
  K.line50(c50) == [(C(570, 960), 4, -1), (C(570, 960), 11, 1)])


# ---------------------------------------------------------------------
# F22: the decision, on fabricated reports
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


FAB_DAYS = [ymd(d) for d in weekdays(D(2019, 1, 1), D(2022, 12, 30))]


def fab_series(m1, m2, seed, sd=0.5):
    rng = random.Random(seed)
    return [[d, round((m1 if d < '20210101' else m2) + rng.gauss(0, sd),
                      6)] for d in FAB_DAYS]


def fab(spec, default=(0.0, 0.0, 0.0, 500)):
    out = []
    for mk in K.MARKETS:
        rep = dict(wave43=K.W43_VERSION, part='market', market=mk,
                   lines={}, series={}, series_costs_doubled={})
        for lid, ln in K.LINES.items():
            if mk not in ln.markets:
                continue
            m1, m2, cost, n = spec.get((lid, mk), spec.get(lid, default))
            ser = fab_series(m1, m2, sum(ord(ch) for ch in lid + mk))
            rep['lines'][lid] = dict(trades_by_half={'H1': n, 'H2': n})
            rep['series'][lid] = ser
            rep['series_costs_doubled'][lid] = [[d, round(x - cost, 6)]
                                                for d, x in ser]
        out.append(rep)
    return out


spec22 = {
    'L32': (0.12, 0.10, 0.02, 500),                # real: passes
    'L40': (0.30, -0.03, 0.02, 500),               # one half only
    'L42': (0.09, 0.08, 0.30, 500),                # dies at twice the cost
    'L47': (0.12, 0.10, 0.0, 13),                  # too few trades
    'L30': (0.12, 0.10, 0.0, 500),                 # NQ alone: passes
    ('L49', 'NQ'): (0.25, 0.25, 0.0, 500),
    ('L49', 'ES'): (0.25, 0.25, 0.0, 500),
    ('L49', 'RTY'): (-0.03, -0.03, 0.0, 500),      # below 0 on the third
    'L50': (-0.2, -0.2, 0.0, 500)}
reps22 = fab(spec22)
dec = K.decide(reps22)
byl = {x['line']: x for x in dec['lines']}
q22 = bh([x['p'] for x in dec['lines']])


def pooled(lid):
    pairs = [tuple(x) for r in reps22 if lid in r['series']
             for x in r['series'][lid]]
    return W28.stats(pairs)


one22 = [None]
for sd_ in range(1, 400):
    r_ = fab({}, default=(-0.2, -0.2, 0.0, 500))
    for rep_ in r_:
        if 'L30' in rep_['series']:
            rep_['series']['L30'] = fab_series(0.04, 0.04, sd_)
            rep_['series_costs_doubled']['L30'] = rep_['series']['L30']
    o_ = K.decide(r_)
    p_ = next(x for x in o_['lines'] if x['line'] == 'L30')
    if 0.0055 < p_['p'] < 0.0095 and all(
            x['p'] > 0.3 for x in o_['lines'] if x['line'] != 'L30'):
        one22 = [o_, p_]
        break
t('F22a: the nineteen are judged together: a line\'s p is the weekly t '
  'of its pooled series over the markets it runs on, one-sided; the q\'s '
  'are Benjamini and Hochberg over nineteen; a line with fewer than 40 '
  'trades in a half counts and is not kept',
  dec['judged_together'] == 19 and
  [x['line'] for x in dec['lines']] == list(K.LINES) and
  all(near(byl[k]['t'], pooled(k)['t']) and near(byl[k]['mean'],
                                                 pooled(k)['mean'])
      for k in ('L32', 'L30', 'L46', 'L49')) and
  byl['L32']['n'] == 3 * len(FAB_DAYS) and
  byl['L46']['n'] == 2 * len(FAB_DAYS) and
  byl['L30']['n'] == len(FAB_DAYS) and byl['L45']['n'] == len(FAB_DAYS)
  and byl['L47']['too_few'] and byl['L47']['p'] is None and
  byl['L47']['q'] is None and not byl['L47']['kept'] and
  byl['L47']['trades_by_half'] == {'H1': 39, 'H2': 39} and
  [K.decide(fab({'L30': (0.12, 0.10, 0.0, n_)}))['lines'][1]['too_few']
   for n_ in (39, 40)] == [True, False] and
  K.decide(fab({'L47': (0.12, 0.10, 0.0, 14)}))['lines'][15]['kept'] and
  all((a is None and b is None) or near(a, b)
      for a, b in zip([x['q'] for x in dec['lines']], q22)) and
  len(one22) == 2 and not one22[1]['kept'] and
  near(one22[1]['q'], min(1.0, one22[1]['p'] * 19)))
t('F22b: a line passes when it is kept, above zero in each half, above '
  'zero with every cost doubled and above zero on each of its markets '
  'alone; each of the four alone stops it; lines 30 and 45 rest on NQ',
  dec['passed'] == ['L30', 'L32'] and
  byl['L40']['kept'] and not byl['L40']['positive_halves'] and
  not byl['L40']['passes'] and
  byl['L42']['kept'] and byl['L42']['positive_halves'] and
  byl['L42']['mean_costs_doubled'] < 0 and not byl['L42']['passes'] and
  byl['L49']['kept'] and byl['L49']['positive_halves'] and
  not byl['L49']['each_market'] and not byl['L49']['passes'] and
  list(byl['L30']['alone']) == ['NQ'] and
  list(byl['L45']['alone']) == ['NQ'] and
  list(byl['L46']['alone']) == ['NQ', 'ES'] and
  not byl['L50']['kept'] and
  near(byl['L42']['mean_costs_doubled'], byl['L42']['mean'] - 0.30, 1e-6))
t('F22c: the decision needs the three markets, each once, and only this '
  'wave\'s market reports',
  'the three markets; RTY is not given' in (stopped_with(
      lambda: K.decide(reps22[:2])) or '') and
  'two reports of NQ' in (stopped_with(
      lambda: K.decide([reps22[0]] + reps22)) or '') and
  'not a market report' in (stopped_with(lambda: K.decide(
      [dict(reps22[0], part='prices')] + reps22[1:])) or '') and
  'not a market report' in (stopped_with(lambda: K.decide(
      [dict(reps22[0], wave43=K42.W42_VERSION)] + reps22[1:])) or ''))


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
EVENING = list(range(-360, -350))
TICKS = {'NQ': 0.25, 'ES': 0.25, 'RTY': 0.10}


def make(folder, mk, seed, px0, sd, days_=SPAN, skip=(), full_on=(),
         in_break=0, turn=0.0):
    """One contract file of market mk. A traded market has a bar every
    minute from 08:20 to 16:39 and from 18:00 to 18:09 of the evening
    before; another market from 08:00 to 16:04 and the same evening.
    `turn`: from London's close to 13:00 the price is pulled back toward
    09:30's by that share of the gap each minute."""
    traded = mk in K.MARKETS
    tick = TICKS[mk] if traded else W28.MARKETS[mk].tick
    lo_m, hi_m = (500, 1000) if traded else (480, 965)
    rng = random.Random(seed)
    px = px0
    os.makedirs(folder, exist_ok=True)

    def snap(x):
        return round(round(x / tick) * tick, 9)
    with open(os.path.join(folder, '%s 12-21.Last.txt' % mk), 'a') as fh:
        for d in days_:
            if (d in CLOSED and d not in full_on) or d in skip:
                continue
            end = 780 if d in SHORT and d not in full_on else hi_m
            lc_ = K.london_close(ymd(d))
            p930 = None
            mins = EVENING + list(range(lo_m, end)) + [
                1020 + k for k in range(in_break)]
            for mm in mins:
                step = rng.gauss(0, sd)
                if turn and p930 is not None and lc_ <= mm < 780:
                    step -= turn * (px - p930)
                o = px
                px = snap(px + step)
                if mm == 569:
                    p930 = px
                h, lo = snap(max(o, px) + tick), snap(min(o, px) - tick)
                vol = 50 if mm < 570 or mm >= 960 else (
                    3000 if mm == 570 else 900 + (mm % 7))
                fh.write('%s;%r;%r;%r;%r;%d\n' % (stamp(d, mm), o, h, lo,
                                                  px, vol))
    return folder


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


def write_dgs10(path, first=D(2019, 1, 2), last=D(2026, 6, 30), seed=7):
    rng = random.Random(seed)
    v, rows = 2.0, []
    for d in weekdays(first, last):
        v = max(0.3, v + rng.gauss(0, 0.04))
        rows.append((d.isoformat(), '' if d in CLOSED else '%.2f' % v))
    return write_yield(path, rows)


K42.MIN_DAYS, K.MIN_TRADES = 60, 5
K42.RANK_N, K42.RANK_K = 40, 32
K.RANK_N, K.TENTH_K, K.QUARTER_N, K.QUARTER_K = 40, 36, 10, 8
FOLD = {}
for k_, (mk_, px_, sd_) in enumerate((
        ('NQ', 12000.0, 2.0), ('ES', 3500.0, 0.6), ('RTY', 1800.0, 0.5),
        ('6E', 1.18, 0.00005), ('6J', 0.0095, 0.000002),
        ('GC', 1800.0, 0.25), ('HG', 3.5, 0.001),
        ('BTC', 20000.0, 15.0))):
    FOLD[mk_] = make(
        os.path.join(WORK, mk_), mk_, 100 + k_, px_, sd_,
        skip={D(2020, 10, 14)} if mk_ == 'NQ' else (),
        turn=0.04 if mk_ in K.MARKETS else 0.0)
FRED = os.path.join(WORK, 'fred')
os.makedirs(FRED)
YF = write_dgs10(os.path.join(FRED, 'DGS10.csv'))
EVF = write_events(os.path.join(FRED, 'events.csv'))
OUT = os.path.join(WORK, 'out')
os.makedirs(OUT)
LEDGER = os.path.join(WORK, 'ledger.json')


def run(*argv):
    return said_by(lambda: K.main(list(argv), ledger=LEDGER))


def p_out(mk):
    return os.path.join(OUT, K.PRICES_FILE % mk.lower())


def m_out(mk):
    return os.path.join(OUT, 'w43_%s.json' % mk.lower())


def market_args(mk, *more):
    return (FOLD[mk], '--market', mk, '--events', EVF, '--yield', YF,
            '--prices-dir', OUT, '--out', m_out(mk)) + more


# ---------------------------------------------------------------------
# F23: the prices of the other markets
# ---------------------------------------------------------------------
rc_early, out_early = run(*market_args('NQ'))
rc_p, out_p = {}, {}
for mk_ in K.PRICE_MARKETS:
    rc_p[mk_], out_p[mk_] = run(FOLD[mk_], '--prices', mk_, '--out',
                                p_out(mk_))
n_prices = len(K.reads(LEDGER))
rc_p2, out_p2 = run(FOLD['GC'], '--prices', 'GC', '--out', p_out('GC'))
rc_p3, out_p3 = run(FOLD['NQ'], '--prices', 'NQ', '--out', p_out('NQ'))
pj = jload(p_out('6J'))
with W28.setup('6J'):
    rdj = W28.read(FOLD['6J'], '6J')
    _d, _o, chj = S.build(rdj)


def bar_close(rd, contract, session, minute):
    b = rd.days[(contract, session)]['bars']
    return next(b[k + 3] for k in range(0, len(b), 4)
                if b[k] == minute * 60.0)


ij = 60
dj, pvj, cj = chj[ij]['session'], chj[ij - 1]['session'], chj[ij]['contract']
recj = next(r for r in pj['days'] if r['d'] == dj)
pe = jload(p_out('6E'))
t('F23: a market\'s prices are read once and recorded: its night from '
  '16:00 of the day before to 09:25 and its daily return, from the bars '
  'themselves; the euro among them; no line is computed; a market read '
  'before the prices exist reads nothing',
  rc_early == 2 and 'no read of the prices of ES, RTY, 6E, 6J, GC, HG, '
  'BTC' in out_early and
  all(rc_p[mk_] == 0 for mk_ in K.PRICE_MARKETS) and n_prices == 7 and
  'read recorded (7 entries' in out_p['BTC'] and
  'no line was computed' in out_p['BTC'] and
  rc_p2 == 2 and 'REFUSED: this wave has read the prices of GC' in out_p2
  and rc_p3 == 2 and '--prices is one of ES, RTY, 6E, 6J, GC, HG, BTC'
  in out_p3 and
  pj['part'] == 'prices' and pj['market'] == '6J' and
  pj['wave43'] == K.W43_VERSION and
  pj['trading_days'] == len(chj) and recj['prev'] == pvj and
  near(recj['night'], bar_close(rdj, cj, dj, 564) /
       bar_close(rdj, cj, pvj, 959) - 1.0) and
  near(recj['ret'], chj[ij]['ret']) and
  pe['market'] == '6E' and pe['trading_days'] > 150 and
  'lines' not in pj and
  [r['part'] for r in K.reads(LEDGER)] == ['prices'] * 7 and
  K42.reads(LEDGER) == [])

# ---------------------------------------------------------------------
# F24: the three markets from their exports
# ---------------------------------------------------------------------
rc_m, out_m = {}, {}
rc_m['NQ'], out_m['NQ'] = run(*market_args('NQ'))
rc_m2, out_m2 = run(*market_args('NQ'))
rc_m['ES'], out_m['ES'] = run(*market_args('ES'))
rc_m['RTY'], out_m['RTY'] = run(*market_args('RTY'))
REP = {mk_: jload(m_out(mk_)) for mk_ in K.MARKETS}
nq = REP['NQ']
rdn, _chk = W25.read(FOLD['NQ'], 'NQ')
dn, on, chn = S.build(rdn)
voln = L27.daily_vol(chn)
pxn = K40.Prices(rdn)
cn = chn[0]['contract']


def P(session, T):
    return pxn.at(cn, session, T)


i43 = [r['session'] for r in chn]
ser43 = dict((d, x) for d, x in nq['series']['L43'])
d43 = next(d for d in sorted(ser43) if d >= '20210301')
e43 = K.london_close(d43)
m43 = P(d43, e43) / P(d43, 570) - 1.0
g43 = P(d43, 780) / P(d43, e43) - 1.0


def bench43(day):
    v = []
    for r in chn:
        if S.half_of(r['session']) != S.half_of(day):
            continue
        s_, a_, b_ = voln.get(r['session']), P(r['session'], e43), \
            P(r['session'], 780)
        if s_ and a_ and b_:
            v.append((b_ / a_ - 1.0) / s_)
    return sum(v) / len(v)


x43 = (-S.sign(m43) * g43 - 0.5 / P(d43, e43)) / voln[d43] + \
    S.sign(m43) * bench43(d43)
vn = K.day_volume(rdn, cn, i43[40])
l43 = nq['lines']['L43']
full_n = sum(1 for r in chn if P(r['session'], 960))
t('F24a: NQ from its exports: read once and recorded; its trading days, '
  'full days, days with volume, the yield\'s span, the holidays and the '
  'round trip are reported; lines 30 and 45 are NQ\'s alone, line 46 '
  'NQ\'s and ES\'s',
  rc_m['NQ'] == 0 and 'read recorded (8 entries' in out_m['NQ'] and
  rc_m2 == 2 and 'REFUSED: this wave has read NQ' in out_m2 and
  rc_m['ES'] == 0 and rc_m['RTY'] == 0 and
  nq['market'] == 'NQ' and nq['wave43'] == K.W43_VERSION and
  nq['trading_days'] == len(chn) == len(SPAN) - len(CLOSED) - 1 and
  nq['full_days'] == full_n == nq['trading_days'] - len(SHORT) and
  nq['with_volume'] == len(chn) and
  nq['yield_span'] == ['20190102', '20260630'] and
  nq['holidays']['listed'] == 7 and
  nq['holidays']['unlisted_closed'] == ['20201014'] and
  near(nq['round_trip'], 0.5) and near(REP['ES']['round_trip'], 0.35) and
  near(REP['RTY']['round_trip'], 0.20) and
  list(nq['lines']) == list(K.LINES) and
  [k for k in K.LINES if k not in REP['ES']['lines']] == ['L30', 'L45']
  and [k for k in K.LINES if k not in REP['RTY']['lines']] ==
  ['L30', 'L45', 'L46'] and
  nq['prices_of'] == sorted(K.needs('NQ')) and
  vn[0] == sum(3000 if m == 570 else 900 + (m % 7)
               for m in range(570, 960)) and
  nq['n_pieces'] == sum(v['pieces'] for v in nq['lines'].values()))
t('F24b: a day\'s x in the report is the bars\' own closes worked out '
  'apart: line 43 against the morning from London\'s close to 13:00, '
  'over holding those same minutes on every day of the half',
  d43 in ser43 and near(ser43[d43], x43, 1e-5) and
  abs(m43) > 0 and l43['trades'] == l43['pieces'] and
  l43['pieces'] < full_n)
t('F24c: the planted turn shows on line 43 and the short holiday '
  'sessions are trading days on which no clock line trades',
  l43['t'] > 2.5 and l43['positive_halves'] and
  l43['mean_costs_doubled'] > 0 and
  '20210118' in i43 and '20210118' not in ser43 and
  all(v['pieces'] + v['no_return'] >= v['trades']
      for v in nq['lines'].values()) and
  all(v['trades_by_half']['H1'] + v['trades_by_half']['H2'] == v['trades']
      for v in nq['lines'].values()))

# ---------------------------------------------------------------------
# F25: the gates and the files beside
# ---------------------------------------------------------------------
f_hole = make(os.path.join(WORK, 'hole', 'GC'), 'GC', 5, 1800.0, 0.25,
              skip=set(weekdays(D(2020, 11, 2), D(2020, 11, 13))))
f_hol = make(os.path.join(WORK, 'hol', 'ES'), 'ES', 101, 3500.0, 0.6,
             full_on={D(2021, 1, 18)})
ev_short = write_events(os.path.join(WORK, 'events_short.csv'),
                        {k: [d for d in v if d.year < 2026]
                         for k, v in EVENTS.items()})
ev_2025 = write_events(os.path.join(WORK, 'events_2025.csv'),
                       {k: [d.replace(year=2025, month=12) if d.year == 2026
                            else d for d in v] for k, v in EVENTS.items()})
ev_nofomc = write_events(os.path.join(WORK, 'events_nofomc.csv'),
                         {k: v for k, v in EVENTS.items() if k != 'FOMC'})
y_short = write_dgs10(os.path.join(WORK, 'DGS10_short.csv'),
                      last=D(2026, 5, 29))
y_late = write_dgs10(os.path.join(WORK, 'DGS10_late.csv'),
                     first=D(2021, 1, 4))
only_gc = os.path.join(WORK, 'only_gc')
os.makedirs(only_gc)
shutil.copy(p_out('GC'), only_gc)
w42_p = os.path.join(WORK, 'w42_p')
shutil.copytree(OUT, w42_p)
with open(os.path.join(w42_p, K.PRICES_FILE % 'btc'), 'w') as fh_:
    json.dump(dict(jload(p_out('BTC')), wave43=None,
                   wave42=K42.W42_VERSION), fh_)


def es_read(folder=None, ev=EVF, y=YF, prices=OUT):
    return stopped_with(lambda: K.run_market(folder or FOLD['ES'], 'ES',
                                             ev, y, prices))


hol_msg = es_read(f_hol)
rep_nofomc = K.run_market(FOLD['RTY'], 'RTY', ev_nofomc, YF, OUT)
t('F25a: the gates of the bars are wave forty-two\'s: a hole unless '
  '--gaps-ok, and a listed holiday that is a full day, each stop the '
  'read; an unknown market stops it',
  'no day session between 20201030 and 20201116' in (stopped_with(
      lambda: K.run_prices(f_hole, 'GC')) or '') and
  K.run_prices(f_hole, 'GC', gaps_ok=True)['gaps'] ==
  [['20201030', '20201116']] and
  'a full day on 20210118' in (hol_msg or '') and
  'unknown market' in (stopped_with(
      lambda: K.run_prices(FOLD['GC'], 'CL')) or ''))
t('F25b: the files beside: without the events file, with one whose CPI '
  'or payroll days end before 2026-06, without the yield\'s file, with '
  'one that ends before 2026-06 or starts after the first trading day, or '
  'without the prices of a market drawn on (or with wave forty-two\'s), '
  'nothing is read; the Fed\'s days are not needed',
  'give --events' in (es_read(ev=None) or '') and
  'holds no CPI, NFP day from 2026-06 on' in (es_read(ev=ev_short) or '')
  and 'holds no CPI, NFP day from 2026-06 on' in (es_read(ev=ev_2025) or '')
  and 'give --yield' in (es_read(y=None) or '') and
  'does not reach 2026-06' in (es_read(y=y_short) or '') and
  'starts on 20210104, after the first ES trading day' in (
      es_read(y=y_late) or '') and
  'the prices of RTY, 6E, 6J, HG, BTC are needed first' in
  (es_read(prices=only_gc) or '') and
  'the prices of BTC are needed first' in (es_read(prices=w42_p) or '') and
  rep_nofomc['market'] == 'RTY')

# ---------------------------------------------------------------------
# F26: the decision, once, through the command
# ---------------------------------------------------------------------
o_dec = os.path.join(OUT, 'w43.json')
rc_a, out_a = run('--decide', m_out('NQ'), m_out('ES'))
rc_b, out_b = run('--decide', m_out('NQ'), m_out('ES'), m_out('RTY'))
n_shown = len(K.reads(LEDGER))
stray = os.path.join(WORK, 'stray.json')
with open(stray, 'w') as fh_:
    json.dump(dict(REP['RTY'], market='YM'), fh_)
rc_c, out_c = run('--decide', m_out('NQ'), m_out('ES'), stray, '--final')
rc_d, out_d = run('--decide', m_out('NQ'), m_out('ES'), m_out('RTY'),
                  '--final', '--out', o_dec)
rc_e, out_e = run('--decide', m_out('NQ'), m_out('ES'), m_out('RTY'),
                  '--final')
rc_f, out_f = run(FOLD['GC'], '--prices', 'GC', '--out',
                  os.path.join(WORK, 'again.json'))
rc_g, out_g = run(FOLD['NQ'], '--market', 'NQ', '--out',
                  os.path.join(WORK, 'no', 'such', 'w.json'))
led = jload(LEDGER)['reads']
decided = jload(o_dec)
dl = {x['line']: x for x in decided['lines']}
want43 = W28.stats([tuple(x) for mk_ in K.MARKETS
                    for x in REP[mk_]['series']['L43']])
t('F26a: the decision is shown first and made once with --final, on the '
  'three markets and on no report without a read; after it nothing is '
  'read; the ledger holds seven prices reads, three market reads, the '
  'decision and what passed',
  rc_a == 2 and 'needs the three market reports' in out_a and
  'RTY is not given' in out_a and
  rc_b == 0 and 'would be made on: NQ, ES, RTY.' in out_b and
  n_shown == 10 and
  rc_c == 2 and 'the ledger has no read of YM' in out_c and
  rc_d == 0 and 'THE DECISION' in out_d and
  'decision recorded (11 entries' in out_d and
  rc_e == 2 and 'decision has been made' in out_e and
  rc_f == 2 and 'no market is read after it' in out_f and
  rc_g == 2 and 'cannot be written' in out_g and
  [x['part'] for x in led] == ['prices'] * 7 + ['market'] * 3 + ['decide']
  and [x['market'] for x in led[:10]] == list(K.PRICE_MARKETS) +
  ['NQ', 'ES', 'RTY'] and
  all(x['version'] == K.W43_VERSION for x in led) and
  led[10]['markets'] == ['ES', 'NQ', 'RTY'] and
  led[10]['passed'] == decided['passed'])
t('F26b: the decision made from the three reports is the pooled series\' '
  'own: the planted line passes over nineteen, on each market alone',
  decided['part'] == 'decide' and decided['judged_together'] == 19 and
  'L43' in decided['passed'] and
  near(dl['L43']['t'], want43['t'], 1e-6) and
  dl['L43']['n'] == sum(len(REP[mk_]['series']['L43'])
                        for mk_ in K.MARKETS) and
  dl['L43']['each_market'] and dl['L43']['kept'] and
  list(dl['L30']['alone']) == ['NQ'] and
  dl['L46']['markets'] == ['NQ', 'ES'] and
  len(decided['passed']) <= 4)

# ---------------------------------------------------------------------
# F27: what is printed, and nothing left behind
# ---------------------------------------------------------------------
txt = K.text(nq)
txt_dec = K.text(dec)
home_after = open(HOME_LEDGER, 'rb').read() \
    if os.path.exists(HOME_LEDGER) else None
t('F27: the texts say what the numbers are and that nothing was traded; '
  'a line that is too few is named so; the home ledger is untouched',
  'One market alone is reported, never judged' in txt and
  'x is in hundredths of the day\'s own s' in txt and
  'ten-year yield 20190102 to 20260630' in txt and
  'weekdays without a trading day that are no listed holiday' in txt and
  '20201014' in txt and 'the European close turn' in txt and
  'No order was placed.' in txt and
  'THE NINETEEN LINES, JUDGED TOGETHER (Benjamini-Hochberg at 10 % '
  'over 19)' in txt_dec and 'PASSED: L30, L32' in txt_dec and
  'TOO FEW' in txt_dec and 'No order was placed.' in txt_dec and
  'Prices only: no line was computed' in K.text(pj) and
  home_after == home_before)

shutil.rmtree(WORK, ignore_errors=True)
n_ok = sum(1 for _n, ok in OK if ok)
print('%d/%d tests passed' % (n_ok, len(OK)))
sys.exit(0 if n_ok == len(OK) else 1)
