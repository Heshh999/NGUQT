#!/usr/bin/env python3
# MROF-YT-W42-FIFTY1-1.0 suite. The lines and numbers against the
# registration, the calendar, the forecast against least squares worked
# out apart, a piece and its x on hand-built days, every one of the
# twenty-five lines on hand-built days, then eight markets from
# synthetic NinjaTrader-format exports with two planted effects: the
# prices reads, the three market reads, the gates, the reader's
# refusal, the decision over twenty-five with its four conditions, and
# the once-only reads through the command.
# Synthetic data verifies CODE BEHAVIOR only, never market evidence. No
# order, fill or P&L exists.
import array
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

import mrofyt_context as CX          # noqa: E402
import mrofyt_fifty42 as K           # noqa: E402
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


WORK = tempfile.mkdtemp(prefix='mrofyt_w42_')
D = _dt.date
REG = ' '.join(open(os.path.join(HERE, K.REGISTRATION),
                    encoding='utf-8').read().split())
HOME_LEDGER = os.path.join(HERE, K.HISTORY_LEDGER)
home_before = open(HOME_LEDGER, 'rb').read() \
    if os.path.exists(HOME_LEDGER) else None
EPOCH = _dt.datetime(1970, 1, 1, tzinfo=_dt.timezone.utc)
C, X, DP, OP = K.clock, K.across, K.D_PIECE, K.O_PIECE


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
    """n weekdays from a, as sessions."""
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
# F1: the lines and the numbers are the registration's
# ---------------------------------------------------------------------
REG_L = REG.lower()
NAMED = all('**%d. %s' % (k + 1, ln.name.lower()) in REG_L
            for k, ln in enumerate(K.LINES.values()))
t('F1a: twenty-five lines, numbered and named as the registration names '
  'them; three run on fewer markets, as it says; the vote\'s sides, the '
  'markets read for their prices and the costs are its own',
  list(K.LINES) == ['L%02d' % k for k in range(1, 26)] and NAMED and
  list(K.LINE_FN) == list(K.LINES) and
  {k: v.markets for k, v in K.LINES.items() if v.markets != K.MARKETS} ==
  {'L03': ('NQ', 'ES'), 'L09': ('NQ', 'RTY'), 'L11': ('NQ',)} and
  '*On NQ and on ES.*' in REG and
  '*On NQ and on RTY, each against ES.*' in REG and
  '*On NQ alone.*' in REG and
  K.MARKETS == ('NQ', 'ES', 'RTY') and
  K.INDEX == {'NQ': 'VXNCLS', 'ES': 'VIXCLS', 'RTY': 'RVXCLS'} and
  'The index** of NQ is VXN, of ES VIX, of RTY RVX' in REG and
  K.OTHERS == ('6J', 'GC', 'HG', 'CL', 'BTC') and
  'the yen (6J), gold (GC), copper (HG), crude oil (CL) and bitcoin '
  '(BTC)' in REG and
  K.PRICE_MARKETS == ('ES', 'RTY', '6J', 'GC', 'HG', 'CL', 'BTC') and
  'ES, RTY, 6J, GC, HG, CL and BTC are each read once' in REG and
  K.VOTE == {'HG': 1, 'CL': 1, 'BTC': 1, '6J': -1, 'GC': -1} and
  'Copper, crude oil and bitcoin vote risk-on with a night above 0 and '
  'risk-off below it; the yen and gold the other way' in REG and
  K.needs('NQ') == ('ES', 'RTY', '6J', 'GC', 'HG', 'CL', 'BTC') and
  K.needs('ES') == ('RTY', '6J', 'GC', 'HG', 'CL', 'BTC') and
  K.needs('RTY') == ('ES', '6J', 'GC', 'HG', 'CL', 'BTC') and
  all(near(W25.market_costs(mk)['rt'], rt) and row in REG
      for mk, rt, row in (('NQ', 0.50, '| NQ | 0.25 | 5.00 | 0.50 |'),
                          ('ES', 0.35, '| ES | 0.25 | 12.50 | 0.35 |'),
                          ('RTY', 0.20, '| RTY | 0.10 | 5.00 | 0.20 |'))))
t('F1b: the clock times, the sizes, the counts of days, the dates, the '
  'gates and the rule of the decision are the registration\'s',
  (K.EVE_1805, K.T_0830, K.T_0835, K.T_0925, K.T_0930, K.T_1030, K.T_1100,
   K.T_1400, K.T_1430, K.T_1500, K.T_1550, K.T_1552, K.T_1600, K.T_1615,
   K.T_1635) == (-355, 510, 515, 565, 570, 630, 660, 840, 870, 900, 950,
                 952, 960, 975, 995) and
  set(K.MINUTES) >= {-355, 510, 515, 565, 570, 630, 660, 840, 870, 900,
                     950, 952, 960, 975, 995} and
  K.BEFORE == (960, 995) and
  (K.NORMAL_N, K.RANK_N, K.RANK_K, K.MEDIAN_N, K.HAR_N, K.FIT_MIN,
   K.IV_MAX_AGE) == (20, 250, 200, 60, (1, 5, 22), 200, 5) and
  (K.QUARTER, K.TWICE, K.THRICE, K.HALF, K.HIGH_N, K.DROP_22) ==
  (0.25, 2.0, 3.0, 0.5, 20, 0.9) and
  (K.HOLD_11, K.HOLD_16, K.HOLD_22) == (5, 5, 3) and
  (K.QUIET_FROM, K.PRESS_FROM, K.PRESS_MONTHS) ==
  ('20170315', '20190130', ('03', '06', '09', '12')) and
  (K.WINDOW_FIRST, K.WINDOW_BEFORE_END, K.JUNETEENTH_FROM, K.MOURNING) ==
  (36, 14, 2022, ('20181205', '20250109')) and
  (K.BREAK_SHARE, K.MIN_DAYS, K.MIN_TRADES, K.BH_Q, K.EVENTS_TO) ==
  (0.001, 750, 40, 0.10, '20260601') and
  K40.TOL == 5 and all(x in REG for x in (
      'FROZEN on 2026-12-03, before its tool was written',
      'starts before T and no more than five minutes before it',
      '"18:05 of the evening before t" lies in t\'s session',
      'taken on the front contract of the day the piece ends',
      'over the 20 earlier days on which it exists',
      'greater than at least 200 of the 250 values before it',
      'smaller than at least 200 of them',
      'dated no more than 5 calendar days earlier',
      'the mean R of the 1, 5 and 22 eligible sessions before it',
      'A calendar year has forecasts when 200 or more',
      'Juneteenth (19 June, from 2022)',
      'except New Year\'s Day, which is then not kept',
      '2018-12-05 and 2025-01-09',
      'its Friday dated the 15th to the 21st',
      'from P(16:35) on t to P(16:35) on t+1',
      'P(09:25) over P(16:00) of t−1',
      'from P(09:30) to P(11:00)', 'long from P(11:00) to P(16:00)',
      'below the median of the 60 forecasts before it',
      '|r(t)| is a quarter of s(t) or more',
      'a quarter of its normal size or more',
      'trade its way from P(09:30) to P(10:30)',
      'more than twice its normal size',
      'the way of P(08:35) less P(08:30), from P(08:35) to P(10:30)',
      'long for the five trading days after it',
      'more than three times its normal size',
      'from P(16:35) on t to P(09:30) on t+1',
      'smaller than half its own normal size',
      'P(18:05 of the evening before t) to P(09:30)',
      'when ln R(d) is at or below F(d−1)',
      'each stand above the 19 values before them',
      'the way of P(15:52) less P(15:50), from P(15:52) to P(16:00)',
      'against it, from P(16:00) to P(16:15)',
      'from 2017-03-15', 'second Saturday before d',
      'against the way of P(16:00) less P(14:00) on d',
      'r(t) below minus twice s(t)',
      'short from P(09:30) to P(10:30), then long from P(10:30) to '
      'P(16:00)',
      'I(t) below nine tenths of the value before it',
      'three trading days after it',
      'each one from 2019-01-30; before that, those of March, June, '
      'September and December',
      'against the way of P(14:30) less P(14:00), from P(14:30) to '
      'P(16:00)',
      'from its 36th day to the day 14 days before its last',
      'short on e from P(15:00) to P(16:00)',
      '**x = (σ·g − c) ÷ s − σ·b**',
      'on the first piece of its trade that has a return',
      'the mean of g ÷ s over every trading day of the piece\'s half',
      'Pieces of one line that join, the one ending where the next '
      'begins, on the same side, are one trade',
      'Among the bars of the sessions to 2020-12-31, fewer than 1 in 1,000',
      'more than 5 calendar days apart', '750 trading days or more',
      'None of the ten holidays of §2 is a full day in the files',
      'the events file reaching to 2026-06 or later',
      'fewer than 40 trades in either half',
      'Benjamini and Hochberg at 10 %',
      'counts among the twenty-five and is not kept',
      'its pooled mean is above 0 in each half',
      'its pooled mean is above 0 with every cost doubled',
      'its mean is above 0 on each market it runs on, taken alone',
      'It needs all three',
      'sessions from 2026-07-01 are not read by this wave',
      'Explicitly NOT registered', 'Expected beforehand')))

# ---------------------------------------------------------------------
# F2: the calendar
# ---------------------------------------------------------------------
EASTER = {2016: (3, 27), 2017: (4, 16), 2018: (4, 1), 2019: (4, 21),
          2020: (4, 12), 2021: (4, 4), 2022: (4, 17), 2023: (4, 9),
          2024: (3, 31), 2025: (4, 20), 2026: (4, 5)}
HOL = {
    2016: ['20160101', '20160118', '20160215', '20160325', '20160530',
           '20160704', '20160905', '20161124', '20161226'],
    2020: ['20200101', '20200120', '20200217', '20200410', '20200525',
           '20200703', '20200907', '20201126', '20201225'],
    2021: ['20210101', '20210118', '20210215', '20210402', '20210531',
           '20210705', '20210906', '20211125', '20211224'],
    2022: ['20220117', '20220221', '20220415', '20220530', '20220620',
           '20220704', '20220905', '20221124', '20221226'],
    2023: ['20230102', '20230116', '20230220', '20230407', '20230529',
           '20230619', '20230704', '20230904', '20231123', '20231225'],
    2026: ['20260101', '20260119', '20260216', '20260403', '20260525',
           '20260619', '20260703', '20260907', '20261126', '20261225']}
t('F2a: the ten holidays as the exchange keeps them: a Sunday\'s on the '
  'Monday, a Saturday\'s on the Friday before, New Year\'s Day on a '
  'Saturday not at all, Juneteenth from 2022, Good Friday from Easter; '
  'the two days of mourning are added',
  all(K.easter(y) == D(y, *md) for y, md in EASTER.items()) and
  all(K.holidays(y) == v for y, v in HOL.items()) and
  K.listed_holidays('20181101', '20181231') ==
  ['20181122', '20181205', '20181225'] and
  K.listed_holidays('20250101', '20250120') ==
  ['20250101', '20250109', '20250120'] and
  K.listed_holidays('20211227', '20220103') == [] and
  K.listed_holidays('20210601', '20210630') == [])
t('F2b: the third Friday, the second Saturday before a decision, and the '
  'window of a quarter from its 36th day to 14 days before its last',
  K.third_friday(2024, 1) == D(2024, 1, 19) and
  K.third_friday(2019, 4) == D(2019, 4, 19) and
  K.third_friday(2024, 3) == D(2024, 3, 15) and
  K.third_friday(2025, 2) == D(2025, 2, 21) and
  K.second_saturday_before(D(2024, 1, 31)) == D(2024, 1, 20) and
  K.second_saturday_before(D(2018, 11, 8)) == D(2018, 10, 27) and
  K.second_saturday_before(D(2024, 1, 27)) == D(2024, 1, 13) and
  K.quarter_window(2024, 1) == (D(2024, 2, 5), D(2024, 3, 17)) and
  K.quarter_window(2024, 2) == (D(2024, 5, 6), D(2024, 6, 16)) and
  K.quarter_window(2023, 3) == (D(2023, 8, 5), D(2023, 9, 16)) and
  K.quarter_window(2023, 4) == (D(2023, 11, 5), D(2023, 12, 17)))

# ---------------------------------------------------------------------
# F3: sizes, ranks, the index and the forecast
# ---------------------------------------------------------------------
ns = K.normal_sizes([1.0] * 19 + [None, -3.0, 5.0, None, 7.0])
h250 = [k / 1000.0 for k in range(250)]
ivl = [('20210104', 20.0), ('20210105', 22.0), ('20210106', 19.8),
       ('20210112', 21.0), ('20210113', 18.9), ('20210114', 17.0)]
mv, _nm = K.iv_moves(ivl)
flat = [(ymd(d), 20.0) for d in weekdays(D(2021, 1, 4), D(2021, 2, 12))]
hi = list(flat)
hi[19] = (hi[19][0], 20.0)                       # equal: not above
hi[22] = (hi[22][0], 20.5)
hi[23] = (hi[23][0], 20.5)                       # equal to the day before
hi[24] = (hi[24][0], 20.6)
old = list(flat)
old[3] = (old[3][0], 25.0)                       # 19 days before old[22]
old[22] = (old[22][0], 21.0)
old[23] = (old[23][0], 21.5)                     # 25.0 is 20 days back now
t('F3a: a normal size is the mean of the 20 earlier sizes that exist; '
  'the top and the bottom fifth of the last 250 need 200; an index\'s '
  'change needs a value no more than 5 days old; a high stands above '
  'the 19 before it',
  ns[:21] == [None] * 21 and near(ns[21], (19 + 3.0) / 20.0) and
  near(ns[22], (18 + 8.0) / 20.0) and near(ns[23], (18 + 8.0) / 20.0) and
  K.fifth(h250[:249], 9.0) == 0 and K.fifth(h250, 0.1995) == 1 and
  K.fifth(h250, 0.1990) == 0 and K.fifth(h250, 0.0495) == -1 and
  K.fifth(h250, 0.0500) == 0 and K.fifth(h250, 0.1) == 0 and
  K.fifth([9.0] + h250, 0.1995) == 1 and
  K.median([3, 1, 2]) == 2 and K.median([4, 1, 2, 3]) == 2.5 and
  K.iv_before(ivl) == {'20210105': 20.0, '20210106': 22.0,
                       '20210113': 21.0, '20210114': 18.9} and
  near(mv['20210105'], math.log(1.1)) and '20210112' not in mv and
  K.iv_highs(flat) == set() and
  K.iv_highs(hi) == {hi[22][0], hi[24][0]} and
  K.iv_highs(old) == {old[23][0]})


class FakeDay(object):
    def __init__(self, o, h, lo):
        self.o, self.h, self.l = o, [h], [lo]


def lstsq(rows, ys):
    """Least squares by Gaussian elimination, written apart."""
    k = len(rows[0])
    A = [[sum(r[i] * r[j] for r in rows) for j in range(k)] +
         [sum(r[i] * y for r, y in zip(rows, ys))] for i in range(k)]
    for c in range(k):
        p = max(range(c, k), key=lambda r: abs(A[r][c]))
        A[c], A[p] = A[p], A[c]
        for r in range(k):
            if r != c:
                f = A[r][c] / A[c][c]
                A[r] = [a - f * b for a, b in zip(A[r], A[c])]
    return [A[i][k] / A[i][i] for i in range(k)]


rng3 = random.Random(11)
ord3 = [ymd(d) for d in weekdays(D(2018, 1, 1), D(2020, 3, 31))]
lv, R3 = 0.0, []
for _ in ord3:
    lv = 0.9 * lv + rng3.gauss(0, 0.2)
    R3.append(0.01 * math.exp(lv + rng3.gauss(0, 0.3)))
days3 = {s: FakeDay(100.0, 100.0 * (1 + r), 100.0) for s, r in zip(ord3, R3)}
F3, lnR3 = K.forecasts(days3, ord3)


def har(i):                                   # the means of the i before
    return [1.0] + [math.log(sum(R3[i - n:i]) / n) for n in (1, 5, 22)]


def fit_before(year):
    idx = [i for i, s in enumerate(ord3) if i >= 22 and s[:4] < year]
    return lstsq([har(i) for i in idx], [math.log(R3[i]) for i in idx]), \
        len(idx)


b19, n19 = fit_before('2019')
b20, n20 = fit_before('2020')
i19 = ord3.index('20190315')
i20 = ord3.index('20200214')
want19 = sum(p * q for p, q in zip(b19, har(i19 + 1)))
want20 = sum(p * q for p, q in zip(b20, har(i20 + 1)))
days3b = dict(days3)
nxt = ord3[i19 + 1]
days3b[nxt] = FakeDay(100.0, 150.0, 100.0)       # the day AFTER, changed
F3b, _l = K.forecasts(days3b, ord3)
fit_min = K.FIT_MIN                              # the tool's own, kept
K.FIT_MIN = 10 ** 6
F3none, _l = K.forecasts(days3, ord3)
K.FIT_MIN = fit_min
short3 = ord3[:230]                              # one year: no year has 200
F3short, _l = K.forecasts({s: days3[s] for s in short3}, short3)
late3 = ord3[130:]                               # 2019 has 109 before it
F3late, _l = K.forecasts({s: days3[s] for s in late3}, late3)
t('F3b: the forecast made at a close is least squares on the three past '
  'ranges, fitted on the sessions before its calendar year and applied '
  'to the ranges up to that close; a year without 200 sessions before '
  'it has none; a later session changes nothing of it',
  n19 >= 200 and min(F3) == '20190101' and
  near(F3['20190315'], want19, 1e-7) and
  near(F3['20200214'], want20, 1e-7) and
  near(lnR3['20190315'], math.log(R3[i19])) and
  near(F3b['20190315'], F3['20190315']) and
  not near(F3b[nxt], F3[nxt], 1e-6) and
  F3none == {} and F3short == {} and
  sum(1 for s in late3[22:] if s[:4] < '2019') == 109 and
  min(F3late) == '20200101' and
  set(F3) == {s for s in ord3 if s[:4] >= '2019'})

# ---------------------------------------------------------------------
# hand-built days
# ---------------------------------------------------------------------
class Rd(object):
    def __init__(self):
        self.days = {}

    def put(self, session, minute, close, contract='X'):
        st = self.days.setdefault((contract, session),
                                  {'bars': array.array('d')})
        st['bars'].extend((minute * 60.0, close + 1.0, close - 1.0, close))
        return self

    def at(self, session, T, price, contract='X'):
        """Make P(T) of the session `price`: the bar a minute before."""
        return self.put(session, T - 1, price, contract)


def chain_of(sessions, rets=None, closes=None, contract='X'):
    out, prev = [], None
    for k, s in enumerate(sessions):
        out.append(dict(session=s, contract=contract,
                        close=closes[k] if closes else 100.0, high=1.0,
                        low=1.0, ret=rets[k] if rets else 0.0, prev=prev))
        prev = s
    return out


def ctx_of(market, sessions, rd=None, rets=None, closes=None, s=0.01,
           rt=0.5, iv=None, events=None, sig=None, F=None, lnR=None,
           full=None):
    rd = rd or Rd()
    for d in (sessions if full is None else full):
        if K.T_1600 - 1 not in {int(b // 60) for b in rd.days.get(
                ('X', d), {'bars': []})['bars'][0::4]}:
            rd.at(d, K.T_1600, 100.0)
    vol = s if isinstance(s, dict) else {d: s for d in sessions}
    c = K.Ctx(market, chain_of(sessions, rets, closes), vol,
              K40.Prices(rd), rt, None, None, iv, events, sig)
    if F is not None:
        c.F = F
    if lnR is not None:
        c.lnR = lnR
    return c


def recs(sessions, **cols):
    """Another market's records: prev is the session before."""
    out = []
    for k, d in enumerate(sessions):
        r = dict(d=d, prev=sessions[k - 1] if k else None, night=None,
                 weekend=None, morning=None, ret=None)
        for name, v in cols.items():
            r[name] = v[k] if isinstance(v, (list, tuple)) else v.get(d)
        out.append(r)
    return out


# ---------------------------------------------------------------------
# F4: a piece, its return and its x
# ---------------------------------------------------------------------
s4 = wd(D(2021, 1, 4), 6)                        # Mon .. Mon
r4 = Rd()
r4.at(s4[1], K.T_0930, 200.0).at(s4[1], K.T_1100, 202.0)
r4.at(s4[2], K.T_0930, 100.0).at(s4[2], K.T_1100, 101.0)
r4.at(s4[3], K.T_0930, 100.0).at(s4[3], K.T_1100, 99.0)
r4.at(s4[1], K.T_1635, 300.0).at(s4[2], K.T_1635, 303.0)
r4.at(s4[3], K.EVE_1805, 400.0).at(s4[3], K.T_1030, 404.0)
rets4 = [None, 0.02, -0.01, 0.03, None, 0.01]
cl4 = [100.0, 102.0, 100.98, 104.0, 105.0, 106.0]
vol4 = {s4[1]: 0.01, s4[2]: 0.02, s4[3]: 0.01, s4[5]: 0.01}   # none on [4]
c4 = ctx_of('NQ', s4, r4, rets4, cl4, vol4, rt=0.5, full=[])
kc = C(K.T_0930, K.T_1100)
b_c = ((202.0 / 200.0 - 1) / 0.01 + 0.01 / 0.02 + (-0.01) / 0.01) / 3.0
b_d = (0.02 / 0.01 + (-0.01) / 0.02 + 0.03 / 0.01 + 0.01 / 0.01) / 4.0
rows4, tr4, miss4 = K.measure(c4, [(kc, 1, 1), (kc, 2, -1), (kc, 3, 1),
                                   (kc, 4, 1)])
x41 = (0.01 - 0.5 / 200.0) / 0.01 - b_c
x42 = (-0.01 - 0.5 / 100.0) / 0.02 + b_c
rowsd, trd, missd = K.measure(c4, [(DP, 1, 1), (DP, 2, 1), (DP, 3, 1),
                                   (DP, 4, 1), (DP, 5, 1)])
rowso, tro, misso = K.measure(c4, [(OP, 1, -1), (DP, 2, -1), (DP, 3, 1)])
g_o = 102.0 / 200.0 - 1.0
t('F4a: a clock piece is its two prices on the day\'s contract, a daily '
  'piece the chain\'s return over the close before, an opening piece '
  'from 09:30 to the close; a piece from the day before takes that '
  'day\'s price; without a price there is no return',
  near(c4.ret(kc, 1)[0], 0.01) and c4.ret(kc, 1)[1] == 200.0 and
  c4.ret(kc, 4) is None and c4.ret(kc, 0) is None and
  near(c4.ret(DP, 1)[0], 0.02) and near(c4.ret(DP, 1)[1], 100.0) and
  c4.ret(DP, 4) is None and
  near(c4.ret(OP, 1)[0], g_o) and c4.ret(OP, 1)[1] == 200.0 and
  near(c4.ret(X(K.T_1635, K.T_1635), 2)[0], 0.01) and
  c4.ret(X(K.T_1635, K.T_1635), 2)[1] == 300.0 and
  c4.ret(X(K.T_1635, K.T_1635), 3) is None and
  near(c4.ret(C(K.EVE_1805, K.T_1030), 3)[0], 0.01) and
  not c4.full(1) and not c4.full(9))
t('F4b: x is the return with the side, less the round trip over the '
  'first price, over the day\'s own s, less holding that same piece on '
  'every day of the half at the same risk; clock pieces on other days '
  'are trades of their own, each paying its round trip, also doubled',
  near(c4.bench(kc)['H2'], b_c) and near(c4.bench(DP)['H2'], b_d) and
  len(rows4) == 3 and miss4 == 1 and len(tr4) == 3 and
  rows4[0][0] == s4[1] and near(rows4[0][1], x41) and
  near(rows4[0][2], x41 - (0.5 / 200.0) / 0.01) and
  near(rows4[1][1], x42) and
  near(rows4[1][2], x42 - (0.5 / 100.0) / 0.02) and
  near(tr4[0]['gross'], 0.01) and near(tr4[0]['cost'], 0.5 / 200.0) and
  near(tr4[1]['gross'], -0.01) and tr4[1]['side'] == -1 and
  tr4[0]['half'] == 'H2' and tr4[0]['day'] == s4[1])
t('F4c: daily pieces that follow one another on one side are one trade '
  'and pay once, on the first piece that has a return; a day without a '
  'return or without s is left out and counted; a change of side is a '
  'new trade',
  len(rowsd) == 4 and missd == 1 and len(trd) == 1 and
  trd[0]['pieces'] == 4 and
  near(rowsd[0][1], (0.02 - 0.5 / 100.0) / 0.01 - b_d) and
  near(rowsd[1][1], -0.01 / 0.02 - b_d) and
  near(rowsd[1][2], rowsd[1][1]) and
  near(rowsd[3][1], 0.01 / 0.01 - b_d) and
  near(trd[0]['cost'], 0.5 / 100.0) and
  near(trd[0]['gross'], 0.02 - 0.01 + 0.03 + 0.01) and
  len(tro) == 2 and tro[0]['pieces'] == 2 and tro[1]['pieces'] == 1 and
  near(rowso[0][1], (-g_o - 0.5 / 200.0) / 0.01 +
       c4.bench(OP)['H2']) and
  near(rowso[1][1], 0.01 / 0.02 + b_d) and
  near(rowso[2][1], (0.03 - 0.5 / (104.0 / 1.03)) / 0.01 - b_d) and
  misso == 0)
mis4 = K.measure(c4, [(DP, 4, 1), (DP, 5, 1)])
two4 = K.measure(c4, [(C(K.T_0930, K.T_1100), 2, -1),
                      (C(K.T_1100, K.T_1600), 2, 1)])
t('F4d: the round trip falls on the first piece that has a return, even '
  'when the trade\'s first piece has none; two pieces that meet at one '
  'time on opposite sides are two trades',
  len(mis4[0]) == 1 and mis4[2] == 1 and len(mis4[1]) == 1 and
  near(mis4[1][0]['cost'], 0.5 / (106.0 / 1.01)) and
  mis4[1][0]['day'] == s4[4] and len(two4[1]) == 1 and two4[2] == 1)

# ---------------------------------------------------------------------
# F5: the forecast lines (1, 4, 15)
# ---------------------------------------------------------------------
s5 = wd(D(2021, 1, 4), 256)
F5 = {d: 0.0 for d in s5}
iv5 = [(d, math.exp(0.001 * k)) for k, d in enumerate(s5[:250])]
iv5 += [(s5[250], math.exp(1.0)), (s5[251], math.exp(1.1)),
        (s5[253], math.exp(2.0)), (s5[254], math.exp(0.01))]
del F5[s5[253]]                                   # no forecast that day
c5 = ctx_of('NQ', s5, iv={'VXNCLS': iv5}, F=F5)
p01 = K.line01(c5)
c5es = ctx_of('ES', s5, iv={'VXNCLS': iv5}, F=F5)   # ES looks at VIX
F5b = {d: 1.0 + 0.01 * k for k, d in enumerate(s5[:66])}
F5b[s5[59]] = 0.0                                 # low, but only 59 before
F5b[s5[60]] = 1.2                                 # below the median
F5b[s5[61]] = 2.0
F5b[s5[62]] = 1.25                                # below
del F5b[s5[63]]
F5b[s5[64]] = 0.5                                 # below, after a gap
F5b[s5[65]] = 9.0
F5b[s5[66]] = K.median([F5b[d] for d in s5[5:63] + s5[64:66]])   # AT it
med60 = K.median([F5b[d] for d in s5[0:60]])
c5b = ctx_of('NQ', s5[:70], F=F5b)
ev5 = {'CPI': {s5[5], s5[10], s5[12], s5[14]}, 'NFP': {s5[8]},
       'FOMC': {s5[20]}}
ln5 = {s5[5]: -4.0, s5[8]: -3.0, s5[10]: -3.5, s5[14]: -9.0, s5[20]: -9.0}
F5c = {s5[4]: -3.9, s5[7]: -3.5, s5[9]: -3.5, s5[11]: 0.0, s5[19]: 0.0}
c5c = ctx_of('NQ', s5[:30], events=ev5, F=F5c, lnR=ln5)
t('F5: line 1 goes long from 16:35 on the day the index stands far above '
  'the forecast, in the top fifth of the last 250 such gaps; line 4 from '
  'the close when the forecast is below the median of the 60 before it; '
  'line 15 after a CPI or payroll day no wider than forecast',
  p01 == [(X(K.T_1635, K.T_1635), 251, 1), (X(K.T_1635, K.T_1635), 252, 1)]
  and K.line01(c5es) == [] and
  med60 > 1.2 and K.line04(c5b) == [(DP, 61, 1), (DP, 63, 1), (DP, 65, 1)]
  and K.line15(c5c) == [(DP, 6, 1), (DP, 11, 1)])

# ---------------------------------------------------------------------
# F6: the other markets' nights and weekends (2, 7, 13)
# ---------------------------------------------------------------------
s6 = wd(D(2021, 1, 4), 12)
r6 = Rd()
own6 = {1: -0.001, 2: 0.001, 3: 0.0, 4: 0.002, 5: -0.001, 6: -0.001,
        7: -0.001, 9: -0.001}
for i in range(1, 12):
    if i != 8:                                   # day 7 is not a full day
        r6.at(s6[i - 1], K.T_1600, 1000.0)
    if i in own6:
        r6.at(s6[i], K.T_0925, 1000.0 * (1 + own6[i]))
r6.at(s6[11], K.T_1600, 1000.0)
votes6 = {                     # HG, CL, BTC, 6J, GC
    1: (1, 1, 1, -1, 1), 2: (1, 1, 1, -1, 1), 3: (1, 1, 1, -1, 1),
    4: (-1, -1, -1, 1, 0), 5: (1, 1, 1, 1, 1), 6: (1, 1, 1, -1, 1),
    7: (1, 1, 1, -1, 1), 8: (1, 1, 1, -1, 1), 9: (1, 1, 1, -1, None)}
sig6 = {}
for k, mk in enumerate(('HG', 'CL', 'BTC', '6J', 'GC')):
    sig6[mk] = recs(s6, night=[None] + [
        None if votes6.get(i, (0,) * 5)[k] is None
        else 0.004 * votes6.get(i, (0,) * 5)[k] for i in range(1, 12)])
sig6['CL'][6]['prev'] = '20201231'               # another day before
full6 = [d for i, d in enumerate(s6) if i != 7]
c6 = ctx_of('NQ', s6, r6, sig=sig6, full=full6)
p02 = K.line02(c6)
s7 = wd(D(2021, 1, 4), 27)
n7 = [None] + [0.01 * (-1) ** i for i in range(1, 21)] + \
    [0.02, -0.005, -0.03, -0.03, -0.03, 0.0109]
sig7 = {'BTC': recs(s7, night=n7)}
sig7['BTC'][23]['prev'] = '20201231'
c7 = ctx_of('ES', s7, sig=sig7, full=[d for i, d in enumerate(s7)
                                      if i != 25])
p07 = K.line07(c7)
nrm24 = (0.01 * 17 + 0.02 + 0.005 + 0.03) / 20.0
t('F6a: line 2 needs four of the five to vote one way and the market\'s '
  'own night at 0 or on the other side: a market whose day before is '
  'another day, a silent one, a market that went along, a day that is '
  'not full or has no night of its own make no trade',
  p02 == [(C(K.T_0930, K.T_1100), 1, 1), (C(K.T_0930, K.T_1100), 3, 1),
          (C(K.T_0930, K.T_1100), 4, -1), (C(K.T_0930, K.T_1100), 9, 1)])
t('F6b: line 7 follows bitcoin\'s night when it is larger than the mean '
  'of bitcoin\'s own 20 earlier nights, on a full day, when bitcoin\'s '
  'day before is the market\'s too',
  p07 == [(C(K.T_0930, K.T_1030), 21, 1), (C(K.T_0930, K.T_1030), 24, -1)]
  and nrm24 < 0.03 and 0.0109 < (0.01 * 15 + 0.02 + 0.005 + 0.03 * 3) / 20)

s13 = [ymd(d) for d in weekdays(D(2021, 1, 4), D(2021, 7, 2))]
s13.remove('20210402')                           # no Friday: no weekend
mon = [i for i, d in enumerate(s13) if K._after_weekend(d, s13[i - 1])
       and i]
own13 = [0.002] * 20 + [0.0005, 0.0015, 0.0001, 0.0001]
btc13 = [0.01 * (-1) ** k for k in range(20)] + [0.03, 0.03, 0.005, -0.03]
r13 = Rd()
w13 = {}
for k, i in enumerate(mon):
    r13.at(s13[i - 1], K.T_1600, 1000.0)
    r13.at(s13[i], K.EVE_1805, 1000.0 * (1 + own13[k]))
    w13[s13[i]] = btc13[k]
sig13 = {'BTC': recs(s13, weekend=w13)}
c13 = ctx_of('RTY', s13, r13, sig=sig13,
             full=[d for d in s13 if d != s13[mon[23]]])
p13 = K.line13(c13)
t('F6c: line 13 trades a Monday after a Friday: bitcoin\'s weekend above '
  'its normal size, the market\'s own below half of its own, from 18:05 '
  'of the Sunday to 09:30, bitcoin\'s way; a week without its Friday has '
  'no weekend',
  len(mon) == 24 and '20210405' not in [s13[i] for i in mon] and
  p13 == [(C(K.EVE_1805, K.T_0930), mon[20], 1)])

# ---------------------------------------------------------------------
# F7: the neighbours (3, 9)
# ---------------------------------------------------------------------
s9 = wd(D(2021, 1, 4), 25)
own3 = [0.001] * 20 + [0.002, -0.001, -0.001, 0.002, 0.002]
rty3 = [0.002] * 20 + [0.005, -0.001, -0.004, 0.001, 0.009]
r3 = Rd()
for i, d in enumerate(s9):
    r3.at(d, K.T_0930, 1000.0).at(d, K.T_1100, 1000.0 * (1 + own3[i]))
c3 = ctx_of('NQ', s9, r3, sig={'RTY': recs(s9, morning=rty3)},
            full=s9[:24])
p03 = K.line03(c3)
s9b = wd(D(2021, 1, 4), 29)
rn9 = [0.002] * 21 + [0.005, -0.003, 0.001, 0.009, 0.001, 0.02, 0.001, 0.0]
re9 = [0.001] * 29
re9[24] = None                                   # ES has no return
sig9 = {'ES': recs(s9b, ret=re9)}
sig9['ES'][26]['prev'] = '20201231'              # ES's day before is another
c9 = ctx_of('RTY', s9b, rets=rn9, sig=sig9)
p09 = K.line09(c9)
t('F7: line 3 goes with the morning when RTY has moved further the same '
  'way, each against its own normal morning, on a full day; line 9 goes '
  'against a day that broke away from ES by more than twice the normal '
  'size of that difference, both returns from the same day before',
  p03 == [(C(K.T_1100, K.T_1600), 20, 1), (C(K.T_1100, K.T_1600), 22, -1)]
  and p09 == [(DP, 22, -1), (DP, 23, 1)])

# ---------------------------------------------------------------------
# F8: the index lines (6, 11, 16, 22)
# ---------------------------------------------------------------------
s8 = wd(D(2021, 1, 4), 29)
lv8 = [0.0] + [0.02 * (-1) ** k for k in range(1, 21)] + \
    [0.03, -0.004, -0.03, -0.03, -0.03, 0.03, 0.03, 0.0]
val8, acc = [], math.log(20.0)
for x in lv8:
    acc += x
    val8.append(math.exp(acc))
iv8 = list(zip(s8, val8))
rets8 = [0.0] * 21 + [0.01, -0.005, -0.0027, -0.01, 0.01, 0.002, 0.01,
                        0.0]
c8 = ctx_of('RTY', s8, rets=rets8, iv={'RVXCLS': iv8},
            full=[d for i, d in enumerate(s8) if i != 28])
p06 = K.line06(c8)
t('F8a: line 6 trades the day after the market and its own index moved '
  'the same way, each by a quarter of its normal size or more: short '
  'after both rose, long after both fell',
  p06 == [(C(K.T_0930, K.T_1600), 22, -1), (C(K.T_0930, K.T_1600), 24, 1),
          (C(K.T_0930, K.T_1600), 25, 1)])

d11 = wd(D(2020, 1, 1), 262)
q11 = [1.0 + 0.0001 * k for k in range(250)] + \
    [2.0, 1.0100, 0.5, 1.01, 1.01, 1.01, 1.01, 1.01, 1.01, 1.01, 1.01, 1.01]
vix11 = [(d, 20.0) for d in d11]
vxn11 = [(d, 20.0 * q) for d, q in zip(d11, q11)]
c11 = ctx_of('NQ', d11[245:], iv={'VXNCLS': vxn11, 'VIXCLS': vix11})
p11 = K.line11(c11)
o11 = 250 - 245
t('F8b: line 11 is long for five trading days after a day in the top '
  'fifth of the spread of VXN over VIX, short after one in the bottom '
  'fifth; a later such day starts the count again with its own side; a '
  'stretch opens at 09:30 and runs on from close to close',
  p11 == [(OP, o11 + 1, 1), (DP, o11 + 2, 1), (OP, o11 + 3, -1),
          (DP, o11 + 4, -1), (DP, o11 + 5, -1), (DP, o11 + 6, -1),
          (DP, o11 + 7, -1)])

d16 = wd(D(2021, 1, 4), 36)


def series16(jumps):
    v, out = 20.0, []
    for k, d in enumerate(d16):
        v = jumps.get(k, v)
        out.append((d, v))
    return out


iv16 = {'VIXCLS': series16({20: 25.0, 25: 30.0, 27: 30.5, 28: 31.0}),
        'VXNCLS': series16({20: 25.0, 25: 30.0, 27: 30.5, 28: 31.0}),
        'RVXCLS': series16({25: 30.0, 28: 31.0})}   # not on day 20 or 27
c16 = ctx_of('ES', d16, iv=iv16)
p16 = K.line16(c16)
iv22 = [(d16[0], 20.0), (d16[1], 20.0), (d16[2], 17.9), (d16[3], 17.9),
        (d16[4], 20.0), (d16[5], 20.0), (d16[6], 18.0), (d16[7], 18.0),
        (d16[20], 10.0), (d16[21], 8.0), (d16[22], 7.0), (d16[23], 7.0)]
c22 = ctx_of('NQ', d16, iv={'VXNCLS': iv22})
p22 = K.line22(c22)
t('F8c: line 16 needs the three indices each above the 19 values before '
  'it on one day and holds five trading days, a later such day starting '
  'the count again; line 22 holds three after the market\'s own index '
  'fell by more than a tenth, against a value no more than 5 days old',
  p16 == [(OP, 26, 1)] + [(DP, i, 1) for i in range(27, 34)] and
  p22 == [(OP, 3, 1), (DP, 4, 1), (DP, 5, 1),
          (OP, 22, 1), (DP, 23, 1), (DP, 24, 1), (DP, 25, 1)])

# ---------------------------------------------------------------------
# F9: the announcements (5, 10, 19, 20, 23, 25)
# ---------------------------------------------------------------------
s10 = wd(D(2021, 3, 1), 12)
ev10 = {'CPI': {s10[0], s10[2], s10[5], s10[6]}, 'NFP': {s10[3]},
        'FOMC': {s10[4], s10[8], s10[10]},
        'FOMC_UNSCHEDULED': {s10[9]}}
r10 = Rd()
for i, (a, b) in {2: (100.0, 101.0), 3: (100.0, 99.5), 4: (100.0, 103.0),
                  5: (100.0, 101.0), 6: (100.0, 100.0)}.items():
    r10.put(s10[i], 509, a).put(s10[i], 514, b)   # the 08:29 and 08:34 bars
for i, (a, b) in {4: (100.0, 102.0), 8: (100.0, 98.0), 9: (100.0, 90.0),
                  10: (100.0, 101.0)}.items():
    r10.at(s10[i], K.T_1400, a).at(s10[i], K.T_1600, b)
c10 = ctx_of('NQ', s10, r10, events=ev10,
             full=[d for i, d in enumerate(s10) if i != 5])
t('F9a: line 5 holds each event day from the close before; line 10 '
  'follows the first five minutes after CPI and payrolls on a full day; '
  'line 20 goes against the Fed day\'s last two hours on the next full '
  'day; line 25 is short the last hour of the last trading day before '
  'an event; an unscheduled decision is no event',
  K.line05(c10) == [(DP, i, 1) for i in (2, 3, 4, 5, 6, 8, 10)] and
  K.line10(c10) == [(C(K.T_0835, K.T_1030), 2, 1),
                    (C(K.T_0835, K.T_1030), 3, -1)] and
  K.line20(c10) == [(C(K.T_0930, K.T_1600), 9, 1),
                    (C(K.T_0930, K.T_1600), 11, -1)] and
  K.line25(c10) == [(C(K.T_1500, K.T_1600), i, -1)
                    for i in (1, 2, 3, 4, 7, 9)])

s19 = [ymd(d) for d in weekdays(D(2024, 1, 15), D(2024, 2, 2))]
c19 = ctx_of('NQ', s19, events={'FOMC': {'20240131', '20240320'}})
s19b = [ymd(d) for d in weekdays(D(2017, 1, 16), D(2017, 3, 16))]
c19b = ctx_of('ES', s19b, events={'FOMC': {'20170201', '20170315'}})
s23 = ['20180320', '20180321', '20180501', '20180502', '20190129',
       '20190130', '20190430', '20190501', '20190502']
r23 = Rd()
for d, (a, b) in {'20180321': (100.0, 101.0), '20180502': (100.0, 101.0),
                  '20190130': (100.0, 99.0), '20190501': (100.0, 100.0),
                  '20190502': (100.0, 105.0)}.items():
    r23.put(d, 839, a).put(d, 869, b)             # the 13:59 and 14:29 bars
c23 = ctx_of('RTY', s23, r23, events={'FOMC': {
    '20180321', '20180502', '20190130', '20190501', '20190601'},
    'CPI': {'20190131'}}, full=[d for d in s23 if d != '20190430'])
t('F9b: line 19 holds from the close before the second Saturday before '
  'a decision to the close before the decision, for decisions from '
  '2017-03-15; line 23 goes against the half hour after the statement '
  'on the decisions with a press conference; an event after the last '
  'day read is not used',
  K.line19(c19) == [(DP, s19.index(d), 1) for d in (
      '20240122', '20240123', '20240124', '20240125', '20240126',
      '20240129', '20240130')] and
  K.line19(c19b) == [(DP, s19b.index(d), 1) for d in (
      '20170306', '20170307', '20170308', '20170309', '20170310',
      '20170313', '20170314')] and
  K.line23(c23) == [(C(K.T_1430, K.T_1600), 1, -1),
                    (C(K.T_1430, K.T_1600), 5, 1)] and
  K.line25(c23) == [(C(K.T_1500, K.T_1600), i, -1) for i in (0, 2, 4, 5)])

# ---------------------------------------------------------------------
# F10: the calendar lines (8, 14, 24)
# ---------------------------------------------------------------------
s8w = [ymd(d) for d in weekdays(D(2024, 1, 8), D(2024, 2, 2))]
c8w = ctx_of('NQ', s8w)
s8g = [ymd(d) for d in weekdays(D(2019, 4, 8), D(2019, 4, 30))
       if ymd(d) != '20190419']                  # Good Friday, a third Friday
c8g = ctx_of('NQ', s8g)
s14 = [ymd(d) for d in weekdays(D(2023, 12, 18), D(2024, 1, 22))
       if ymd(d) not in ('20231225', '20240101')]
c14 = ctx_of('ES', s14)
s24 = [ymd(d) for d in weekdays(D(2024, 1, 29), D(2024, 3, 22))]
c24 = ctx_of('RTY', s24)


def ix(seq, *days_):
    return [seq.index(d) for d in days_]


t('F10: line 8 is long from the Monday of the week of the third Friday '
  'to the close before that Friday, short the whole week after; line 14 '
  'holds the last trading day before each holiday, whether or not the '
  'futures traded on the holiday; line 24 holds a quarter\'s window',
  K.line08(c8w) ==
  [(OP, s8w.index('20240115'), 1)] +
  [(DP, i, 1) for i in ix(s8w, '20240116', '20240117', '20240118')] +
  [(OP, s8w.index('20240122'), -1)] +
  [(DP, i, -1) for i in ix(s8w, '20240123', '20240124', '20240125',
                           '20240126')] and
  K.line08(c8g) ==
  [(OP, s8g.index('20190415'), 1)] +
  [(DP, i, 1) for i in ix(s8g, '20190416', '20190417', '20190418')] +
  [(OP, s8g.index('20190422'), -1)] +
  [(DP, i, -1) for i in ix(s8g, '20190423', '20190424', '20190425',
                           '20190426')] and
  K.line14(c14) == [(DP, i, 1) for i in ix(s14, '20231222', '20231229',
                                           '20240112')] and
  K.line24(c24) == [(DP, i, 1) for i, d in enumerate(s24)
                    if '20240205' <= d <= '20240317'] and
  len(K.line24(c24)) == 30)

# ---------------------------------------------------------------------
# F11: the price-only lines (12, 17, 18, 21)
# ---------------------------------------------------------------------
s12 = wd(D(2021, 1, 4), 23)
a12 = [0.001] * 20 + [0.0031, -0.0029, -0.004]
c18v = [0.001] * 20 + [0.002, -0.00102, -0.003]
r12 = Rd()
for i, d in enumerate(s12):
    r12.at(d, K.T_1550, 1000.0).at(d, K.T_1600, 1000.0 * (1 + c18v[i]))
    r12.put(d, 994, 1000.0 * (1 + c18v[i]) * (1 + a12[i]))   # 16:34's bar
c12 = ctx_of('NQ', s12, r12, full=[])
s17 = wd(D(2021, 1, 4), 5)
r17 = Rd()
r17.put(s17[0], 949, 100.0).put(s17[0], 951, 101.0)   # not a full day
for i, (a, b) in {1: (100.0, 101.0), 2: (100.0, 99.0),
                  3: (100.0, 100.0)}.items():
    r17.put(s17[i], 949, a).put(s17[i], 951, b)   # the 15:49 and 15:51 bars
    r17.put(s17[i], 953, a)                       # back again by 15:54
    r17.put(s17[i], 959, 103.0)
r17.put(s17[4], 951, 99.0).put(s17[4], 959, 98.0)
r17.put(s17[4], 944, 100.0)                      # 15:44: too old for 15:50
c17 = ctx_of('RTY', s17, r17, full=[])
s21 = wd(D(2021, 1, 4), 8)
c21 = ctx_of('ES', s21, rets=[0.0, -0.03, 0.0, -0.02, 0.0, -0.05, -0.025,
                              -0.05], full=[d for i, d in enumerate(s21)
                                            if i != 6])
t('F11: line 12 follows a move from 16:00 to 16:35 of more than three '
  'times its normal size into the next 09:30; line 17 follows the two '
  'minutes after 15:50 to 16:00 on a full day; line 18 goes against a '
  'last ten minutes larger than normal; line 21 is short the first hour '
  'and long the rest after a fall of more than twice s',
  K.line12(c12) == [(X(K.T_1635, K.T_0930), 21, 1)] and
  K.line17(c17) == [(C(K.T_1552, K.T_1600), 1, 1),
                    (C(K.T_1552, K.T_1600), 2, -1)] and
  K.line18(c12) == [(C(K.T_1600, K.T_1615), 20, -1),
                    (C(K.T_1600, K.T_1615), 22, 1)] and
  K.line21(c21) == [(C(K.T_0930, K.T_1030), 2, -1),
                    (C(K.T_1030, K.T_1600), 2, 1),
                    (C(K.T_0930, K.T_1030), 7, -1),
                    (C(K.T_1030, K.T_1600), 7, 1)])

# ---------------------------------------------------------------------
# F12: the decision, on fabricated reports
# ---------------------------------------------------------------------
def bh(ps):
    """Benjamini and Hochberg q's over every entry, None counted."""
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
    """The three market reports. spec: {(line, market): (mean of the
    first half, of the second, the cost in x, trades in each half)}."""
    out = []
    for mk in K.MARKETS:
        rep = dict(wave42=K.W42_VERSION, part='market', market=mk,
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


spec12 = {
    'L02': (0.12, 0.10, 0.02, 500),                # real: passes
    'L05': (0.30, -0.03, 0.02, 500),               # one half only
    'L07': (0.09, 0.08, 0.30, 500),                # dies at twice the cost
    'L10': (0.12, 0.10, 0.0, 13),                  # too few trades
    'L11': (0.12, 0.10, 0.0, 500),                 # NQ alone: passes
    ('L12', 'NQ'): (0.25, 0.25, 0.0, 500),         # strong on two markets,
    ('L12', 'ES'): (0.25, 0.25, 0.0, 500),
    ('L12', 'RTY'): (-0.03, -0.03, 0.0, 500),      # below 0 on the third
    'L17': (-0.2, -0.2, 0.0, 500)}
reps12 = fab(spec12)
dec = K.decide(reps12)
byl = {x['line']: x for x in dec['lines']}
q12 = bh([x['p'] for x in dec['lines']])


def pooled(lid):
    pairs = [tuple(x) for r in reps12 if lid in r['series']
             for x in r['series'][lid]]
    return W28.stats(pairs)


one12 = [None]
for sd_ in range(1, 300):
    r_ = fab({}, default=(-0.2, -0.2, 0.0, 500))
    for rep_ in r_:
        if 'L11' in rep_['series']:
            rep_['series']['L11'] = fab_series(0.04, 0.04, sd_)
            rep_['series_costs_doubled']['L11'] = rep_['series']['L11']
    o_ = K.decide(r_)
    p_ = next(x for x in o_['lines'] if x['line'] == 'L11')
    if 0.0045 < p_['p'] < 0.0075 and all(
            x['p'] > 0.3 for x in o_['lines'] if x['line'] != 'L11'):
        one12 = [o_, p_]
        break
t('F12a: the twenty-five are judged together: a line\'s p is the weekly '
  't of its pooled series over the markets it runs on, one-sided; the '
  'q\'s are Benjamini and Hochberg over twenty-five; a line with fewer '
  'than 40 trades in a half counts and is not kept',
  dec['judged_together'] == 25 and
  [x['line'] for x in dec['lines']] == list(K.LINES) and
  all(near(byl[k]['t'], pooled(k)['t']) and near(byl[k]['mean'],
                                                 pooled(k)['mean'])
      for k in ('L02', 'L11', 'L12', 'L03')) and
  byl['L02']['n'] == 3 * len(FAB_DAYS) and
  byl['L03']['n'] == 2 * len(FAB_DAYS) and
  byl['L11']['n'] == len(FAB_DAYS) and
  byl['L10']['too_few'] and byl['L10']['p'] is None and
  byl['L10']['q'] is None and not byl['L10']['kept'] and
  byl['L10']['trades_by_half'] == {'H1': 39, 'H2': 39} and
  not byl['L02']['too_few'] and
  [K.decide(fab({'L11': (0.12, 0.10, 0.0, n_)}))['lines'][10]['too_few']
   for n_ in (39, 40)] == [True, False] and
  K.decide(fab({'L10': (0.12, 0.10, 0.0, 14)}))['lines'][9]['kept'] and
  all((a is None and b is None) or near(a, b)
      for a, b in zip([x['q'] for x in dec['lines']], q12)) and
  len(one12) == 2 and not one12[1]['kept'] and
  near(one12[1]['q'], min(1.0, one12[1]['p'] * 25)))
t('F12b: a line passes when it is kept, above zero in each half, above '
  'zero with every cost doubled and above zero on each of its markets '
  'alone; each of the four alone stops it; line 11 rests on NQ alone',
  dec['passed'] == ['L02', 'L11'] and
  byl['L02']['kept'] and byl['L02']['positive_halves'] and
  byl['L02']['each_market'] and byl['L02']['mean_costs_doubled'] > 0 and
  byl['L05']['kept'] and not byl['L05']['positive_halves'] and
  not byl['L05']['passes'] and
  byl['L07']['kept'] and byl['L07']['positive_halves'] and
  byl['L07']['mean_costs_doubled'] < 0 and not byl['L07']['passes'] and
  byl['L12']['kept'] and byl['L12']['positive_halves'] and
  byl['L12']['mean_costs_doubled'] > 0 and
  not byl['L12']['each_market'] and not byl['L12']['passes'] and
  byl['L12']['alone']['RTY'] < 0 < byl['L12']['alone']['ES'] and
  list(byl['L11']['alone']) == ['NQ'] and
  list(byl['L09']['alone']) == ['NQ', 'RTY'] and
  not byl['L17']['kept'] and
  near(byl['L07']['mean_costs_doubled'], byl['L07']['mean'] - 0.30, 1e-6))
t('F12c: the decision needs the three markets, each once, and only this '
  'wave\'s market reports',
  'the three markets; RTY is not given' in (stopped_with(
      lambda: K.decide(reps12[:2])) or '') and
  'two reports of NQ' in (stopped_with(
      lambda: K.decide([reps12[0]] + reps12)) or '') and
  'not a market report' in (stopped_with(lambda: K.decide(
      [dict(reps12[0], part='prices')] + reps12[1:])) or '') and
  'not a market report' in (stopped_with(lambda: K.decide(
      [dict(reps12[0], wave42='MROF-YT-W40-CLOCK-1.0')] + reps12[1:]))
      or ''))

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
    """The UTC end-of-bar stamp of the bar that starts `minute` minutes
    after midnight ET of d (negative: the evening before)."""
    loc = int((_dt.datetime(d.year, d.month, d.day, tzinfo=_dt.timezone.utc)
               - EPOCH).total_seconds()) + minute * 60
    return _dt.datetime.fromtimestamp(to_utc(loc) + 60,
                                      _dt.timezone.utc).strftime(
                                          '%Y%m%d %H%M%S')


SPAN = weekdays(D(2020, 9, 1), D(2021, 4, 30))          # both halves
CLOSED = {D(2020, 9, 7), D(2020, 11, 26), D(2020, 12, 25), D(2021, 1, 1),
          D(2021, 4, 2)}                                # no session at all
SHORT = {D(2021, 1, 18), D(2021, 2, 15)}                # to 13:00 only


def mood(d):
    return random.Random(d.toordinal()).choice((-1, 1))


EVENING = list(range(-360, -350))
TICKS = {'NQ': 0.25, 'ES': 0.25, 'RTY': 0.10}


def make(folder, mk, seed, px0, sd, days_=SPAN, skip=(), full_on=(),
         in_break=0, auction=0.0, follow=0.0, jump=0.0):
    """One contract file of market mk. A traded market has a bar every
    minute from 08:20 to 16:39 and from 18:00 to 18:09 of the evening
    before; another market from 08:00 to 16:04 and the same evening.
    `auction`: after 15:52 the price goes on the way it went from 15:50
    to 15:52. `follow`: from 09:30 to 10:30 it drifts with the day's
    mood. `jump`: the evening opens with the mood, as bitcoin's night
    does here."""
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
            side, p50 = 0, None
            mins = EVENING + list(range(lo_m, end)) + [
                1020 + k for k in range(in_break)]
            for mm in mins:
                step = rng.gauss(0, sd)
                if mm == -360:
                    step += jump * mood(d) * px
                if 570 <= mm < 630:
                    step += follow * mood(d) * px
                if mm == 949:
                    p50 = None
                if mm == 952 and p50 is not None:
                    side = (px > p50) - (px < p50)
                if 952 <= mm < 960:
                    step += auction * side * px
                o = px
                px = snap(px + step)
                if mm == 949:
                    p50 = px
                h, lo = snap(max(o, px) + tick), snap(min(o, px) - tick)
                vol = 50 if mm < 570 or mm >= 960 else (
                    3000 if mm == 570 else 900)
                fh.write('%s;%r;%r;%r;%r;%d\n' % (stamp(d, mm), o, h, lo,
                                                  px, vol))
    return folder


def write_iv(folder, name, seed):
    rng = random.Random(seed)
    v = 25.0
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, name + '.csv'), 'w') as fh:
        fh.write('observation_date,%s\n' % name)
        for d in weekdays(D(2020, 6, 1), D(2021, 5, 14)):
            v = max(9.0, v * math.exp(rng.gauss(0, 0.05)))
            fh.write('%s,%s\n' % (d.isoformat(), '.' if d in CLOSED
                                  else '%.2f' % v))


EVENTS = dict(
    CPI=[D(2020, 9, 11), D(2020, 10, 13), D(2020, 11, 12), D(2020, 12, 10),
         D(2021, 1, 13), D(2021, 2, 10), D(2021, 3, 10), D(2021, 4, 13),
         D(2026, 6, 10)],
    NFP=[D(2020, 9, 4), D(2020, 10, 2), D(2020, 11, 6), D(2020, 12, 4),
         D(2021, 1, 8), D(2021, 2, 5), D(2021, 3, 5), D(2021, 4, 2),
         D(2026, 6, 5)],
    FOMC=[D(2020, 9, 16), D(2020, 11, 5), D(2020, 12, 16), D(2021, 1, 27),
          D(2021, 3, 17), D(2021, 4, 28), D(2026, 6, 17)],
    FOMC_UNSCHEDULED=[D(2020, 10, 20)])


def write_events(path, events=EVENTS):
    with open(path, 'w') as fh:
        fh.write('date,kind,source\n')
        for kind, ds in events.items():
            for d in ds:
                fh.write('%s,%s,synthetic\n' % (d.isoformat(), kind))
    return path


K.MIN_DAYS, K.FIT_MIN, K.MIN_TRADES = 60, 40, 5
K.RANK_N, K.RANK_K, K.MEDIAN_N = 40, 32, 20
FOLD = {}
for k_, (mk_, px_, sd_) in enumerate((
        ('NQ', 12000.0, 2.0), ('ES', 3500.0, 0.6), ('RTY', 1800.0, 0.5),
        ('6J', 0.0095, 0.000002), ('GC', 1800.0, 0.25), ('HG', 3.5, 0.001),
        ('CL', 45.0, 0.02), ('BTC', 20000.0, 15.0))):
    FOLD[mk_] = make(
        os.path.join(WORK, mk_), mk_, 100 + k_, px_, sd_,
        skip={D(2020, 10, 14)} if mk_ == 'NQ' else (),
        auction=0.00012 if mk_ in K.MARKETS else 0.0,
        follow=0.00002 if mk_ in K.MARKETS else 0.0,
        jump=0.01 if mk_ == 'BTC' else 0.0)
IVDIR = os.path.join(WORK, 'fred')
for k_, nm_ in enumerate(('VXNCLS', 'VIXCLS', 'RVXCLS')):
    write_iv(IVDIR, nm_, 300 + k_)
EVF = write_events(os.path.join(WORK, 'events.csv'))
OUT = os.path.join(WORK, 'out')
os.makedirs(OUT)
LEDGER = os.path.join(WORK, 'ledger.json')


def run(*argv):
    return said_by(lambda: K.main(list(argv), ledger=LEDGER))


def p_out(mk):
    return os.path.join(OUT, K.PRICES_FILE % mk.lower())


def m_out(mk):
    return os.path.join(OUT, 'w42_%s.json' % mk.lower())


def market_args(mk, *more):
    return (FOLD[mk], '--market', mk, '--iv-dir', IVDIR, '--events', EVF,
            '--prices-dir', OUT, '--out', m_out(mk)) + more


# ---------------------------------------------------------------------
# F13: the prices of the other markets
# ---------------------------------------------------------------------
rc_early, out_early = run(*market_args('NQ'))       # before any prices
rc_p, out_p = {}, {}
for mk_ in K.PRICE_MARKETS:
    rc_p[mk_], out_p[mk_] = run(FOLD[mk_], '--prices', mk_, '--out',
                                p_out(mk_))
n_prices = len(K.reads(LEDGER))
rc_p2, out_p2 = run(FOLD['GC'], '--prices', 'GC', '--out', p_out('GC'))
rc_p3, out_p3 = run(FOLD['NQ'], '--prices', 'NQ', '--out', p_out('NQ'))
rc_p4, out_p4 = run(FOLD['GC'], '--prices', 'GC')
pb = jload(p_out('BTC'))
with W28.setup('BTC'):
    rdb = W28.read(FOLD['BTC'], 'BTC')
    _d, _o, chb = S.build(rdb)


def bar_close(rd, contract, session, minute):
    b = rd.days[(contract, session)]['bars']
    return next(b[k + 3] for k in range(0, len(b), 4)
                if b[k] == minute * 60.0)


ib = 60
db, pvb, cb = chb[ib]['session'], chb[ib - 1]['session'], chb[ib]['contract']
recb = next(r for r in pb['days'] if r['d'] == db)
nights = [r['night'] for r in pb['days'] if r['night'] is not None]
pes = jload(p_out('ES'))
rde, _chk = W25.read(FOLD['ES'], 'ES')
_d, _o, che = S.build(rde)
rece = next(r for r in pes['days'] if r['d'] == che[ib]['session'])
t('F13: a market\'s prices are read once and recorded: its night from '
  '16:00 of the day before to 09:25, its weekend to 18:05, its morning '
  'and its daily return, each from the bars themselves; no line is '
  'computed; a market read before the prices exist reads nothing',
  rc_early == 2 and 'no read of the prices of ES, RTY, 6J, GC, HG, CL, '
  'BTC' in out_early and
  all(rc_p[mk_] == 0 for mk_ in K.PRICE_MARKETS) and n_prices == 7 and
  'read recorded (7 entries' in out_p['BTC'] and
  'no line was computed' in out_p['BTC'] and
  rc_p2 == 2 and 'REFUSED: this wave has read the prices of GC' in out_p2
  and rc_p3 == 2 and '--prices is one of ES, RTY, 6J, GC, HG, CL, BTC'
  in out_p3 and rc_p4 == 2 and
  pb['part'] == 'prices' and pb['market'] == 'BTC' and
  pb['trading_days'] == len(chb) == len(SPAN) - len(CLOSED) and
  recb['prev'] == pvb and
  near(recb['night'], bar_close(rdb, cb, db, 564) /
       bar_close(rdb, cb, pvb, 959) - 1.0) and
  near(recb['weekend'], bar_close(rdb, cb, db, -356) /
       bar_close(rdb, cb, pvb, 959) - 1.0) and
  near(recb['morning'], bar_close(rdb, cb, db, 659) /
       bar_close(rdb, cb, db, 569) - 1.0) and
  near(rece['ret'], che[ib]['ret']) and 'lines' not in pb and
  sum(1 for x in nights if abs(x) > 0.005) > 0.6 * len(nights) and
  [r['part'] for r in K.reads(LEDGER)] == ['prices'] * 7)

# ---------------------------------------------------------------------
# F14: the three markets from their exports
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


def bench_of(a, b):
    v = {'H1': [], 'H2': []}
    for r in chn:
        s_, pa, pb_ = voln.get(r['session']), P(r['session'], a), \
            P(r['session'], b)
        if s_ and pa and pb_:
            v[S.half_of(r['session'])].append((pb_ / pa - 1.0) / s_)
    return {h: sum(x) / len(x) for h, x in v.items() if x}


b17 = bench_of(K.T_1552, K.T_1600)
ser17 = dict((d, x) for d, x in nq['series']['L17'])
ser17b = dict((d, x) for d, x in nq['series_costs_doubled']['L17'])
d17 = chn[70]['session']
sg17 = S.sign(P(d17, K.T_1552) - P(d17, K.T_1550))
g17 = P(d17, K.T_1600) / P(d17, K.T_1552) - 1.0
x17 = (sg17 * g17 - 0.5 / P(d17, K.T_1552)) / voln[d17] - \
    sg17 * b17[S.half_of(d17)]
vd = {'H1': [], 'H2': []}
for r in chn:
    if r['ret'] is not None and voln.get(r['session']):
        vd[S.half_of(r['session'])].append(r['ret'] / voln[r['session']])
ev_days = {ymd(d) for k in ('CPI', 'NFP', 'FOMC') for d in EVENTS[k]}
ser05 = dict((d, x) for d, x in nq['series']['L05'])
i05 = next(i for i, r in enumerate(chn) if r['session'] == '20210113')
r05 = chn[i05]
x05 = (r05['ret'] - 0.5 / (r05['close'] / (1 + r05['ret']))) / \
    voln[r05['session']] - sum(vd['H2']) / len(vd['H2'])
l17 = nq['lines']['L17']
full_n = sum(1 for r in chn if P(r['session'], K.T_1600))
t('F14a: NQ from its exports: read once and recorded; its trading days, '
  'its full days, the holidays, the weekday without a session and the '
  'round trip are reported; lines 3, 9 and 11 are NQ\'s too, and only '
  'lines 3 and 9 are left off a market',
  rc_m['NQ'] == 0 and 'read recorded (8 entries' in out_m['NQ'] and
  rc_m2 == 2 and 'REFUSED: this wave has read NQ' in out_m2 and
  rc_m['ES'] == 0 and rc_m['RTY'] == 0 and
  nq['market'] == 'NQ' and nq['index'] == 'VXNCLS' and
  nq['trading_days'] == len(chn) == len(SPAN) - len(CLOSED) - 1 and
  nq['full_days'] == full_n == nq['trading_days'] - len(SHORT) and
  nq['holidays']['listed'] == 7 and
  nq['holidays']['unlisted_closed'] == ['20201014'] and
  nq['holidays']['mourning_full'] == [] and
  near(nq['round_trip'], 0.5) and near(REP['ES']['round_trip'], 0.35) and
  near(REP['RTY']['round_trip'], 0.20) and
  list(nq['lines']) == list(K.LINES) and
  [k for k in K.LINES if k not in REP['ES']['lines']] == ['L09', 'L11']
  and [k for k in K.LINES if k not in REP['RTY']['lines']] ==
  ['L03', 'L11'] and
  nq['prices_of'] == sorted(K.needs('NQ')) and
  nq['forecast']['n'] > 50 and nq['forecast']['first'][:4] == '2021' and
  nq['n_pieces'] == sum(v['pieces'] for v in nq['lines'].values()))
t('F14b: a day\'s x in the report is the bars\' own closes worked out '
  'apart: line 17 from 15:52 to 16:00 over holding those minutes on '
  'every day, line 5 from close to close over holding every day; costs '
  'once and twice',
  near(ser17[d17], x17, 1e-5) and
  near(ser17b[d17], x17 - (0.5 / P(d17, K.T_1552)) / voln[d17], 1e-5) and
  l17['trades'] == l17['pieces'] and l17['pieces'] <= full_n and
  l17['pieces'] > full_n - 25 and
  near(ser05['20210113'], x05, 1e-5) and
  set(ser05) <= ev_days and len(ser05) >= 15 and
  nq['lines']['L05']['trades'] <= nq['lines']['L05']['pieces'])
l07 = nq['lines']['L07']
t('F14c: the two planted effects show and nothing else is asked to: '
  'line 17 after the planted push into the close, line 7 after '
  'bitcoin\'s planted night; the short holiday sessions are trading '
  'days and no clock line trades on them',
  l17['t'] > 2.5 and l17['positive_halves'] and
  l17['mean_costs_doubled'] > 0 and
  l07['t'] > 2.5 and l07['trades'] > 40 and
  '20210118' in {r['session'] for r in chn} and
  '20210118' not in ser17 and '20210215' not in ser17 and
  all(v['pieces'] + v['no_return'] >= v['trades']
      for v in nq['lines'].values()) and
  all(v['trades_by_half']['H1'] + v['trades_by_half']['H2'] == v['trades']
      for v in nq['lines'].values()))

# ---------------------------------------------------------------------
# F15: the gates
# ---------------------------------------------------------------------
f_brk = make(os.path.join(WORK, 'brk', 'GC'), 'GC', 5, 1800.0, 0.25,
             days_=SPAN[:70], in_break=3)
f_hole = make(os.path.join(WORK, 'hole', 'GC'), 'GC', 5, 1800.0, 0.25,
              skip=set(weekdays(D(2020, 11, 2), D(2020, 11, 13))))
rep_hole = K.run_prices(f_hole, 'GC', gaps_ok=True)
K.MIN_DAYS = 10 ** 6
few = stopped_with(lambda: K.run_prices(FOLD['GC'], 'GC'))
K.MIN_DAYS = 60
f_hol = make(os.path.join(WORK, 'hol', 'ES'), 'ES', 101, 3500.0, 0.6,
             full_on={D(2021, 1, 18)})
f_mou = make(os.path.join(WORK, 'mou', 'ES'), 'ES', 101, 3500.0, 0.6,
             days_=weekdays(D(2018, 9, 3), D(2019, 2, 28)),
             skip={D(2018, 9, 3), D(2018, 11, 22), D(2018, 12, 25),
                   D(2019, 1, 1), D(2019, 1, 21), D(2019, 2, 18)})
ev_short = write_events(os.path.join(WORK, 'events_short.csv'),
                        {k: [d for d in v if d.year < 2026]
                         for k, v in EVENTS.items()})
only_gc = os.path.join(WORK, 'only_gc')
os.makedirs(only_gc)
shutil.copy(p_out('GC'), only_gc)
bad_p = os.path.join(WORK, 'bad_p')
shutil.copytree(OUT, bad_p)
with open(os.path.join(bad_p, K.PRICES_FILE % 'cl'), 'w') as fh_:
    json.dump(dict(jload(p_out('CL')), market='GC'), fh_)


def es_read(folder=None, iv=IVDIR, ev=EVF, prices=OUT):
    return stopped_with(lambda: K.run_market(folder or FOLD['ES'], 'ES',
                                             iv, ev, prices))


hol_msg = es_read(f_hol)
K.MIN_DAYS = 10
rep_mou = K.run_market(f_mou, 'ES', IVDIR, EVF, OUT)
K.MIN_DAYS = 60
t('F15a: the gates of the bars: bars in the daily break among the '
  'sessions to 2020, a hole unless --gaps-ok, too few trading days, and '
  'a listed holiday that is a full day in the files each stop the read; '
  'a day of mourning that is a full day is reported and stops nothing',
  'between 17:00 and 18:00 ET' in (stopped_with(
      lambda: K.run_prices(f_brk, 'GC')) or '') and
  'no day session between 20201030 and 20201116' in (stopped_with(
      lambda: K.run_prices(f_hole, 'GC')) or '') and
  rep_hole['gaps'] == [['20201030', '20201116']] and
  'trading days; 1000000 are needed' in (few or '') and
  'a full day on 20210118' in (hol_msg or '') and
  'the list would be wrong' in (hol_msg or '') and
  rep_mou['holidays']['mourning_full'] == ['20181205'] and
  rep_mou['holidays']['listed'] == 6 and
  'unknown market' in (stopped_with(
      lambda: K.run_prices(FOLD['GC'], 'NG')) or ''))
t('F15b: the files beside: without an index file, without the events '
  'file, with one that ends before the bars do, or without the prices of '
  'a market the lines draw on, nothing is read',
  'the index file cannot be read' in (es_read(iv=os.path.join(
      WORK, 'nowhere')) or '') and
  'give --events' in (es_read(ev=None) or '') and
  'holds no CPI, NFP day from 2026-06 on' in (es_read(ev=ev_short) or '')
  .replace('FOMC, ', '') and
  'the prices of RTY, 6J, HG, CL, BTC are needed first' in
  (es_read(prices=only_gc) or '') and
  'the prices of CL are needed first' in (es_read(prices=bad_p) or ''))

# ---------------------------------------------------------------------
# F16: the reader's refusal
# ---------------------------------------------------------------------
f_gate = make(os.path.join(WORK, 'gate', 'GC'), 'GC', 5, 1800.0, 0.25,
              days_=weekdays(D(2026, 3, 2), D(2026, 7, 10)))
rep_gate = K.run_prices(f_gate, 'GC')
t('F16: sessions from 2026-07-01 are not read, and the reader\'s gate is '
  'where it was',
  rep_gate['last_day'] == '20260630' and
  rep_gate['refused_from_gate'] == len(weekdays(D(2026, 7, 1),
                                                D(2026, 7, 10))) and
  rep_gate['days'][-1]['d'] == '20260630' and
  CX.REFUSE_FROM == '20260701')

# ---------------------------------------------------------------------
# F17: the decision, once, through the command
# ---------------------------------------------------------------------
o_dec = os.path.join(OUT, 'w42.json')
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
want17 = W28.stats([tuple(x) for mk_ in K.MARKETS
                    for x in REP[mk_]['series']['L17']])
t('F17a: the decision is shown first and made once with --final, on the '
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
  all(x['version'] == K.W42_VERSION for x in led) and
  led[10]['markets'] == ['ES', 'NQ', 'RTY'] and
  led[10]['passed'] == decided['passed'])
t('F17b: the decision made from the three reports is the pooled series\' '
  'own: the planted lines pass over twenty-five, on each market alone, '
  'and the report says so',
  decided['part'] == 'decide' and decided['judged_together'] == 25 and
  'L17' in decided['passed'] and 'L07' in decided['passed'] and
  near(dl['L17']['t'], want17['t'], 1e-6) and
  dl['L17']['n'] == sum(len(REP[mk_]['series']['L17'])
                        for mk_ in K.MARKETS) and
  dl['L17']['each_market'] and dl['L17']['kept'] and
  list(dl['L11']['alone']) == ['NQ'] and
  dl['L03']['markets'] == ['NQ', 'ES'] and
  len(decided['passed']) <= 5)

# ---------------------------------------------------------------------
# F18: what is printed, and nothing left behind
# ---------------------------------------------------------------------
txt = K.text(nq)
txt_dec = K.text(dec)
home_after = open(HOME_LEDGER, 'rb').read() \
    if os.path.exists(HOME_LEDGER) else None
t('F18: the texts say what the numbers are and that nothing was traded; '
  'a line that is too few is named so; the home ledger is untouched',
  'One market alone is reported, never judged' in txt and
  'x is in hundredths of the day\'s own s' in txt and
  'weekdays without a trading day that are no listed holiday' in txt and
  '20201014' in txt and 'the closing auction' in txt and
  'No order was placed.' in txt and
  'THE TWENTY-FIVE LINES, JUDGED TOGETHER (Benjamini-Hochberg at 10 % '
  'over 25)' in txt_dec and 'PASSED: L02, L11' in txt_dec and
  'TOO FEW' in txt_dec and 'No order was placed.' in txt_dec and
  'a day of mourning on which the futures traded a full day: 20181205'
  in K.text(rep_mou) and
  'Prices at clock times only' in K.text(pb) and
  home_after == home_before)

shutil.rmtree(WORK, ignore_errors=True)
n_ok = sum(1 for _n, ok in OK if ok)
print('%d/%d tests passed' % (n_ok, len(OK)))
sys.exit(0 if n_ok == len(OK) else 1)
