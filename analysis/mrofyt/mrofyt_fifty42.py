#!/usr/bin/env python3
"""mrofyt_fifty42.py - MROF-YT-W42-FIFTY1-1.0

MROF_YT_WAVE42_FIFTY1_REGISTRATION.md turned into running code: the
first twenty-five of the fifty strategies written for NQ, each run
unchanged on NQ, ES and RTY (three of them on fewer).

    a price       the close of the last one-minute bar that starts in
                  the five minutes before the time, on the front
                  contract of the day the piece ends
    a piece       one stretch of holding: between two clock times, from
                  close to close, or from the open to the close
    one number    a piece: its return with the trade's side, less the
                  cost (once a trade), over the day's own s, less
                  holding it anyway at the same risk
    the gates     before anything: the time stamps, no hole, 750
                  trading days, the holidays, the files beside
    the prices    of ES, RTY, the yen, gold, copper, crude oil and
                  bitcoin: one read each, no line computed
    one market    one read, once, on the ledger
    the decision  once, on the three markets: the twenty-five judged
                  together (Benjamini and Hochberg at 10 %), above zero
                  in each half, with every cost doubled, and on each
                  market alone

Sessions from 2026-07-01 are not read. Read-only; no order is placed.

    python mrofyt_fifty42.py "<GC minute exports>" --prices GC
        --out w42_p_gc.json          (add --gaps-ok only where the feed
                                      has no bars for the missing days)
    python mrofyt_fifty42.py "<NQ minute exports>" --market NQ
        --iv-dir <folder with VXNCLS.csv, VIXCLS.csv, RVXCLS.csv>
        --events events.csv --prices-dir <folder with the w42_p files>
        --out w42_nq.json
    python mrofyt_fifty42.py --decide w42_nq.json w42_es.json w42_rty.json
        shows what would be decided on; add --final to decide (once),
        and --out w42.json to keep the report
"""
import bisect
import collections
import datetime
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import mrofyt_context as CX          # noqa: E402
import mrofyt_discover as DI         # noqa: E402
import mrofyt_screen15 as S          # noqa: E402
import mrofyt_confirm25 as W25       # noqa: E402
import mrofyt_levels27 as L27        # noqa: E402
import mrofyt_markets28 as W28       # noqa: E402
import mrofyt_range34 as W34         # noqa: E402
import mrofyt_clock40 as K40         # noqa: E402

W42_VERSION = 'MROF-YT-W42-FIFTY1-1.0'
REGISTRATION = 'MROF_YT_WAVE42_FIFTY1_REGISTRATION.md'
HISTORY_LEDGER = W25.HISTORY_LEDGER

MARKETS = ('NQ', 'ES', 'RTY')
INDEX = W34.SERIES                    # NQ: VXNCLS, ES: VIXCLS, RTY: RVXCLS
OTHERS = ('6J', 'GC', 'HG', 'CL', 'BTC')
PRICE_MARKETS = ('ES', 'RTY') + OTHERS
VOTE = {'HG': 1, 'CL': 1, 'BTC': 1, '6J': -1, 'GC': -1}   # risk-on sign
PRICES_FILE = 'w42_p_%s.json'

Line = collections.namedtuple('Line', 'markets name')
LINES = collections.OrderedDict((     # the registration, section 3
    ('L01', Line(MARKETS, 'the fear premium')),
    ('L02', Line(MARKETS, 'the macro vote')),
    ('L03', Line(('NQ', 'ES'), 'small caps lead')),
    ('L04', Line(MARKETS, 'calm days only')),
    ('L05', Line(MARKETS, 'announcement days')),
    ('L06', Line(MARKETS, 'the options disagree')),
    ('L07', Line(MARKETS, 'bitcoin\'s night')),
    ('L08', Line(MARKETS, 'expiry week')),
    ('L09', Line(('NQ', 'RTY'), 'the index that broke away')),
    ('L10', Line(MARKETS, 'the first reaction')),
    ('L11', Line(('NQ',), 'the tech fear spread')),
    ('L12', Line(MARKETS, 'the after-hours shock')),
    ('L13', Line(MARKETS, 'bitcoin\'s weekend')),
    ('L14', Line(MARKETS, 'the day before a holiday')),
    ('L15', Line(MARKETS, 'relief after the number')),
    ('L16', Line(MARKETS, 'fear everywhere')),
    ('L17', Line(MARKETS, 'the closing auction')),
    ('L18', Line(MARKETS, 'after the cash close')),
    ('L19', Line(MARKETS, 'the Fed\'s quiet period')),
    ('L20', Line(MARKETS, 'the day after the Fed')),
    ('L21', Line(MARKETS, 'the margin-call hour')),
    ('L22', Line(MARKETS, 'the fear exit')),
    ('L23', Line(MARKETS, 'the press-conference turn')),
    ('L24', Line(MARKETS, 'the buyback window')),
    ('L25', Line(MARKETS, 'the eve\'s last hour'))))

# clock times, in minutes from midnight New York time of the session's
# day; negative on the evening before
EVE_1805 = -355
T_0830, T_0835, T_0925, T_0930 = 510, 515, 565, 570
T_1030, T_1100, T_1400, T_1430, T_1500 = 630, 660, 840, 870, 900
T_1550, T_1552, T_1600, T_1615, T_1635 = 950, 952, 960, 975, 995
MINUTES = (EVE_1805, T_0830, T_0835, T_0925, T_0930, T_1030, T_1100,
           T_1400, T_1430, T_1500, T_1550, T_1552, T_1600, T_1615, T_1635)
BEFORE = (T_1600, T_1635)             # of the trading day before

NORMAL_N = 20                         # days of a normal size
RANK_N, RANK_K = 250, 200             # the top or bottom fifth
MEDIAN_N = 60                         # line 4
HAR_N = W34.HAR_N                     # (1, 5, 22)
FIT_MIN = 200                         # sessions before a forecast year
IV_MAX_AGE = 5                        # calendar days, an index's change
QUARTER, TWICE, THRICE, HALF = 0.25, 2.0, 3.0, 0.5
HIGH_N = 20                           # line 16
HOLD_11, HOLD_16, HOLD_22 = 5, 5, 3   # trading days
DROP_22 = 0.9                         # line 22
QUIET_FROM = '20170315'               # line 19
PRESS_FROM = '20190130'               # line 23
PRESS_MONTHS = ('03', '06', '09', '12')
WINDOW_FIRST, WINDOW_BEFORE_END = 36, 14      # line 24
JUNETEENTH_FROM = 2022
MOURNING = ('20181205', '20250109')
EVENT_KINDS = ('FOMC', 'CPI', 'NFP')
EVENTS_TO = '20260601'                # gate 5

BREAK_SHARE = W28.BREAK_SHARE         # gate 1
MIN_DAYS = 750                        # gate 3
MIN_TRADES = 40                       # a half, section 6
BH_Q = 0.10

D_PIECE, O_PIECE = ('D',), ('O',)


def clock(a, b):
    """A piece between two clock times of one session."""
    return ('C', a, b)


def across(a, b):
    """A piece from a clock time of the trading day before to one of
    the day."""
    return ('X', a, b)


# ---------------------------------------------------------------------
# registration 2: the calendar
# ---------------------------------------------------------------------
_date = W25._date
_DAY = datetime.timedelta(days=1)


def _ymd(d):
    return d.strftime('%Y%m%d')


def easter(y):
    """Easter Sunday of the Gregorian calendar."""
    a = y % 19
    b, c = divmod(y, 100)
    d, e = divmod(b, 4)
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = divmod(c, 4)
    el = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * el) // 451
    n = h + el - 7 * m + 114
    return datetime.date(y, n // 31, n % 31 + 1)


def nth_weekday(y, m, wd, n):
    first = datetime.date(y, m, 1)
    return first + (((wd - first.weekday()) % 7) + 7 * (n - 1)) * _DAY


def last_weekday(y, m, wd):
    d = (datetime.date(y + (m == 12), m % 12 + 1, 1)) - _DAY
    return d - ((d.weekday() - wd) % 7) * _DAY


def _kept(d, new_year=False):
    """The day a holiday is kept on: a Sunday's on the Monday, a
    Saturday's on the Friday before; New Year's Day on a Saturday is
    not kept."""
    if d.weekday() == 6:
        return d + _DAY
    if d.weekday() == 5:
        return None if new_year else d - _DAY
    return d


def holidays(y):
    """The exchange's ten holidays of year y, as kept, in date order."""
    out = [_kept(datetime.date(y, 1, 1), True),
           nth_weekday(y, 1, 0, 3), nth_weekday(y, 2, 0, 3),
           easter(y) - 2 * _DAY, last_weekday(y, 5, 0),
           _kept(datetime.date(y, 6, 19)) if y >= JUNETEENTH_FROM else None,
           _kept(datetime.date(y, 7, 4)), nth_weekday(y, 9, 0, 1),
           nth_weekday(y, 11, 3, 4), _kept(datetime.date(y, 12, 25))]
    return sorted(_ymd(d) for d in out if d is not None)


def third_friday(y, m):
    return nth_weekday(y, m, 4, 3)


def second_saturday_before(d):
    back = (d.weekday() - 5) % 7 or 7
    return d - (back + 7) * _DAY


def quarter_window(y, q):
    """(first, last) calendar day of line 24's window in quarter q."""
    start = datetime.date(y, 3 * q - 2, 1)
    end = datetime.date(y + (q == 4), (3 * q) % 12 + 1, 1) - _DAY
    return (start + (WINDOW_FIRST - 1) * _DAY,
            end - WINDOW_BEFORE_END * _DAY)


# ---------------------------------------------------------------------
# registration 2: sizes, ranks and the index
# ---------------------------------------------------------------------
def normal_sizes(values):
    """values: [x or None] in time order -> [the mean of |x| over the 20
    earlier ones that exist, or None]."""
    out, hist = [], []
    for x in values:
        out.append(S.mean(hist[-NORMAL_N:]) if len(hist) >= NORMAL_N
                   else None)
        if x is not None:
            hist.append(abs(x))
    return out


def fifth(hist, x):
    """+1 in the top fifth of the last 250 of hist, -1 in the bottom
    fifth, else 0."""
    if len(hist) < RANK_N:
        return 0
    last = hist[-RANK_N:]
    if sum(1 for u in last if x > u) >= RANK_K:
        return 1
    if sum(1 for u in last if x < u) >= RANK_K:
        return -1
    return 0


def median(v):
    v = sorted(v)
    n = len(v)
    return v[n // 2] if n % 2 else 0.5 * (v[n // 2 - 1] + v[n // 2])


def iv_before(ivl):
    """{date: the value before it in the file}, where that is dated no
    more than 5 calendar days earlier."""
    out = {}
    for (d0, v0), (d1, _v1) in zip(ivl, ivl[1:]):
        if (_date(d1) - _date(d0)).days <= IV_MAX_AGE:
            out[d1] = v0
    return out


def iv_moves(ivl):
    """({date: the log change}, {date: its normal size})."""
    val, bef = dict(ivl), iv_before(ivl)
    dates = [d for d, _v in ivl]
    v = [math.log(val[d] / bef[d]) if d in bef else None for d in dates]
    nrm = normal_sizes(v)
    return ({d: x for d, x in zip(dates, v) if x is not None},
            {d: x for d, x in zip(dates, nrm) if x is not None})


def iv_highs(ivl):
    """The dates on which the value stands above the 19 before it."""
    return {ivl[k][0] for k in range(HIGH_N - 1, len(ivl))
            if ivl[k][1] > max(v for _d, v in ivl[k - HIGH_N + 1:k])}


# ---------------------------------------------------------------------
# registration 2: the forecast
# ---------------------------------------------------------------------
def forecasts(days, order):
    """({session: F, made at its close for the next session},
    {session: log R})."""
    seq = [(s, W34.cash_range(days[s])) for s in order]
    seq = [(s, r) for s, r in seq if r > 0]
    R = [r for _s, r in seq]
    last = HAR_N[-1]
    rows = [(s, math.log(r),
             [math.log(S.mean(R[i - n:i])) for n in HAR_N])
            for i, (s, r) in enumerate(seq) if i >= last]
    out = {}
    for y in sorted({s[:4] for s, _r in seq}):
        past = [row for row in rows if row[0][:4] < y]
        if len(past) < FIT_MIN:
            continue
        try:
            b = W34.ols([[1.0] + h for _s, _y, h in past],
                        [v for _s, v, _h in past])
        except ValueError:
            raise CX.ContextDataError(
                'the three past ranges do not determine a fit before %s. '
                'Nothing was computed.' % y)
        for i, (s, _r) in enumerate(seq):
            if s[:4] == y and i + 1 >= last:
                x = [math.log(S.mean(R[i + 1 - n:i + 1])) for n in HAR_N]
                out[s] = b[0] + sum(p * q for p, q in zip(b[1:], x))
    return out, {s: math.log(r) for s, r in seq}


# ---------------------------------------------------------------------
# registration 2 and 4: one market, its prices and its pieces
# ---------------------------------------------------------------------
class Ctx(object):
    """What the lines need of one traded market."""

    def __init__(self, market, chain, vol, px, rt, days=None, order=None,
                 iv=None, events=None, sig=None):
        self.market, self.chain, self.vol, self.rt = market, chain, vol, rt
        self.ses = [r['session'] for r in chain]
        self.con = [r['contract'] for r in chain]
        self.n = len(chain)
        self.idx = {s: i for i, s in enumerate(self.ses)}
        self.today, self.before = [], []
        for i in range(self.n):
            c, d = self.con[i], self.ses[i]
            self.before.append({m: px.at(c, self.ses[i - 1], m)
                                for m in BEFORE} if i else {})
            self.today.append({m: px.at(c, d, m) for m in MINUTES})
        self.iv = iv or {}                 # {series: [(date, value)]}
        self.events = events or {}         # {kind: set of dates}
        self.sig = sig or {}               # {market: [record]}
        self.rec = {mk: {r['d']: r for r in v}
                    for mk, v in self.sig.items()}
        self.F, self.lnR = forecasts(days, order) if days else ({}, {})
        self._bench = {}

    def P(self, i, m):
        """The price at minute m of day i, on i's contract."""
        return self.today[i][m]

    def Q(self, i, m):
        """The price at minute m of the trading day before i, on i's
        contract."""
        return self.before[i].get(m)

    def full(self, i):
        return 0 <= i < self.n and self.today[i][T_1600] is not None

    def ret(self, kind, i):
        """(the return, the first price) of a piece that ends on day i,
        or None."""
        k = kind[0]
        if k == 'D':
            r, c = self.chain[i]['ret'], self.chain[i]['close']
            if r is None or not c:
                return None
            return r, c / (1.0 + r)
        if k == 'O':
            a, b = self.P(i, T_0930), self.chain[i]['close']
        elif k == 'C':
            a, b = self.P(i, kind[1]), self.P(i, kind[2])
        else:
            a, b = self.Q(i, kind[1]), self.P(i, kind[2])
        if not a or not b:
            return None
        return b / a - 1.0, a

    def bench(self, kind):
        """{half: the mean of g / s over every trading day of the half
        on which that piece has a return and an s}."""
        if kind not in self._bench:
            v = collections.defaultdict(list)
            for i in range(self.n):
                s, r = self.vol.get(self.ses[i]), self.ret(kind, i)
                if s and r is not None:
                    v[S.half_of(self.ses[i])].append(r[0] / s)
            self._bench[kind] = {h: S.mean(v[h]) if v[h] else 0.0
                                 for h in S.HALVES}
        return self._bench[kind]

    def events_of(self, kinds=EVENT_KINDS):
        out = set()
        for k in kinds:
            out |= set(self.events.get(k, ()))
        return {d for d in out if self.ses and d <= self.ses[-1]}

    def before_day(self, day):
        """The index of the last trading day dated before `day`."""
        k = bisect.bisect_left(self.ses, day) - 1
        return k if k >= 0 else None


def _ends(kind, i):
    """Where a piece begins and where it ends."""
    k = kind[0]
    if k == 'D':
        return ('close', i - 1), ('close', i)
    if k == 'O':
        return ('at', i, T_0930), ('close', i)
    if k == 'C':
        return ('at', i, kind[1]), ('at', i, kind[2])
    return ('at', i - 1, kind[1]), ('at', i, kind[2])


def measure(ctx, pieces):
    """pieces: [(kind, i, side)] in time order.
    -> (rows [(session, x, x costs doubled)], trades [dict], pieces
    without a return or an s)."""
    rows, trades, miss = [], [], 0
    cur, end, side0 = None, None, None
    for kind, i, side in pieces:
        begin, stop = _ends(kind, i)
        if cur is None or begin != end or side != side0:
            cur = dict(side=side, day=ctx.ses[i], half=S.half_of(ctx.ses[i]),
                       pieces=0, gross=0.0, cost=0.0)
            trades.append(cur)
        end, side0 = stop, side
        r, s = ctx.ret(kind, i), ctx.vol.get(ctx.ses[i])
        if r is None or not s:
            miss += 1
            continue
        g, first = r
        c = ctx.rt / first if cur['pieces'] == 0 else 0.0
        b = ctx.bench(kind)[S.half_of(ctx.ses[i])]
        rows.append((ctx.ses[i], (side * g - c) / s - side * b,
                     (side * g - 2.0 * c) / s - side * b))
        cur['pieces'] += 1
        cur['gross'] += side * g
        cur['cost'] += c
    return rows, [t for t in trades if t['pieces']], miss


def _stretches(ctx, pos):
    """pos: {i: side} -> an opening piece on the first day of a stretch
    and daily pieces after it."""
    out = []
    for i in sorted(pos):
        first = pos.get(i - 1) != pos[i]
        out.append((O_PIECE if first else D_PIECE, i, pos[i]))
    return out


def _daily(ctx, pos):
    return [(D_PIECE, i, pos[i]) for i in sorted(pos) if i >= 1]


# ---------------------------------------------------------------------
# registration 3: the twenty-five lines
# ---------------------------------------------------------------------
def line01(ctx):
    val = dict(ctx.iv.get(INDEX[ctx.market], ()))
    hist, pos = [], {}
    for i, d in enumerate(ctx.ses):
        f, v = ctx.F.get(d), val.get(d)
        if f is None or v is None:
            continue
        gap = math.log(v) - f
        if fifth(hist, gap) > 0 and i + 1 < ctx.n:
            pos[i + 1] = 1
        hist.append(gap)
    return [(across(T_1635, T_1635), i, 1) for i in sorted(pos)]


def _night(ctx, i):
    a, b = ctx.Q(i, T_1600), ctx.P(i, T_0925)
    return b / a - 1.0 if a and b else None


def _of_other(ctx, mk, i, key):
    """Another market's quantity on day i, when its day before is this
    market's too."""
    r = ctx.rec.get(mk, {}).get(ctx.ses[i])
    if r is None or i == 0 or r['prev'] != ctx.ses[i - 1]:
        return None
    return r.get(key)


def line02(ctx):
    out = []
    for i in range(1, ctx.n):
        on = off = 0
        for mk in OTHERS:
            x = _of_other(ctx, mk, i, 'night')
            if x:
                if S.sign(x) * VOTE[mk] > 0:
                    on += 1
                else:
                    off += 1
        vote = 1 if on >= 4 else (-1 if off >= 4 else 0)
        own = _night(ctx, i)
        if vote and own is not None and vote * own <= 0 and ctx.full(i):
            out.append((clock(T_0930, T_1100), i, vote))
    return out


def _morning(ctx, i):
    a, b = ctx.P(i, T_0930), ctx.P(i, T_1100)
    return b / a - 1.0 if a and b else None


def _normal_of(recs, key, when=None):
    """{date: the normal size of another market's quantity}."""
    use = [r for r in recs if when is None or when(r)]
    nrm = normal_sizes([r.get(key) for r in use])
    return {r['d']: x for r, x in zip(use, nrm) if x is not None}


def line03(ctx):
    mine = [_morning(ctx, i) for i in range(ctx.n)]
    nrm = normal_sizes(mine)
    theirs = _normal_of(ctx.sig.get('RTY', ()), 'morning')
    rec = ctx.rec.get('RTY', {})
    out = []
    for i, d in enumerate(ctx.ses):
        r = rec.get(d)
        if mine[i] is None or not nrm[i] or r is None or \
                r.get('morning') is None or not theirs.get(d) or \
                not ctx.full(i):
            continue
        z, zr = mine[i] / nrm[i], r['morning'] / theirs[d]
        if z > 0 and zr > z:
            out.append((clock(T_1100, T_1600), i, 1))
        elif z < 0 and zr < z:
            out.append((clock(T_1100, T_1600), i, -1))
    return out


def line04(ctx):
    hist, pos = [], {}
    for i, d in enumerate(ctx.ses):
        f = ctx.F.get(d)
        if f is None:
            continue
        if len(hist) >= MEDIAN_N and f < median(hist[-MEDIAN_N:]) and \
                i + 1 < ctx.n:
            pos[i + 1] = 1
        hist.append(f)
    return _daily(ctx, pos)


def line05(ctx):
    ev = ctx.events_of()
    return _daily(ctx, {i: 1 for i, d in enumerate(ctx.ses) if d in ev})


def line06(ctx):
    v, nv = iv_moves(ctx.iv.get(INDEX[ctx.market], []))
    out = []
    for i, d in enumerate(ctx.ses):
        r, s = ctx.chain[i]['ret'], ctx.vol.get(d)
        if r is None or not s or d not in v or d not in nv:
            continue
        if abs(r) < QUARTER * s or abs(v[d]) < QUARTER * nv[d]:
            continue
        side = -1 if r > 0 and v[d] > 0 else (1 if r < 0 and v[d] < 0 else 0)
        if side and ctx.full(i + 1):
            out.append((clock(T_0930, T_1600), i + 1, side))
    return out


def line07(ctx):
    nrm = _normal_of(ctx.sig.get('BTC', ()), 'night')
    out = []
    for i in range(1, ctx.n):
        x, big = _of_other(ctx, 'BTC', i, 'night'), nrm.get(ctx.ses[i])
        if x and big and abs(x) > big and ctx.full(i):
            out.append((clock(T_0930, T_1030), i, S.sign(x)))
    return out


def _week_days(ctx, monday):
    """The indices of the trading days of the week that starts on
    `monday`."""
    a, b = _ymd(monday), _ymd(monday + 4 * _DAY)
    return [i for i, d in enumerate(ctx.ses) if a <= d <= b]


def line08(ctx):
    if not ctx.n:
        return []
    out = []
    months = sorted({d[:6] for d in ctx.ses})
    for ym in months:
        f3 = third_friday(int(ym[:4]), int(ym[4:]))
        monday = f3 - 4 * _DAY
        legs = (([i for i in _week_days(ctx, monday)
                  if ctx.ses[i] < _ymd(f3)], 1),
                (_week_days(ctx, monday + 7 * _DAY), -1))
        for idx, side in legs:
            for k, i in enumerate(idx):
                out.append((O_PIECE if k == 0 else D_PIECE, i, side))
    return sorted(out, key=lambda p: (p[1], p[0] != O_PIECE))


def line09(ctx):
    d_ = [None]
    for i in range(1, ctx.n):
        r, e = ctx.chain[i]['ret'], _of_other(ctx, 'ES', i, 'ret')
        d_.append(r - e if r is not None and e is not None else None)
    nrm = normal_sizes(d_)
    pos = {}
    for i in range(ctx.n - 1):
        if d_[i] is not None and nrm[i] and abs(d_[i]) > TWICE * nrm[i]:
            pos[i + 1] = -S.sign(d_[i])
    return _daily(ctx, pos)


def line10(ctx):
    ev = ctx.events_of(('CPI', 'NFP'))
    out = []
    for i, d in enumerate(ctx.ses):
        a, b = ctx.P(i, T_0830), ctx.P(i, T_0835)
        if d in ev and ctx.full(i) and a and b and a != b:
            out.append((clock(T_0835, T_1030), i, S.sign(b - a)))
    return out


def line11(ctx):
    vxn = dict(ctx.iv.get('VXNCLS', ()))
    vix = dict(ctx.iv.get('VIXCLS', ()))
    hist, state = [], {}
    for d in sorted(set(vxn) & set(vix)):
        q = vxn[d] / vix[d]
        state[d] = fifth(hist, q)
        hist.append(q)
    pos = {}
    for u in range(1, ctx.n):
        for j in range(u - 1, max(-1, u - 1 - HOLD_11), -1):
            if state.get(ctx.ses[j]):
                pos[u] = state[ctx.ses[j]]
                break
    return _stretches(ctx, pos)


def line12(ctx):
    a = []
    for i in range(ctx.n):
        p0, p1 = ctx.P(i, T_1600), ctx.P(i, T_1635)
        a.append(p1 / p0 - 1.0 if p0 and p1 else None)
    nrm = normal_sizes(a)
    return [(across(T_1635, T_0930), i + 1, S.sign(a[i]))
            for i in range(ctx.n - 1)
            if a[i] and nrm[i] and abs(a[i]) > THRICE * nrm[i]]


def _after_weekend(d, prev):
    """A Monday whose trading day before is the Friday three days
    earlier."""
    return prev is not None and _date(d).weekday() == 0 and \
        (_date(d) - _date(prev)).days == 3


def line13(ctx):
    mine = []
    for i, d in enumerate(ctx.ses):
        a, b = ctx.Q(i, T_1600), ctx.P(i, EVE_1805)
        ok = i and _after_weekend(d, ctx.ses[i - 1])
        mine.append((b / a - 1.0 if a and b else None) if ok else None)
    mondays = [i for i, d in enumerate(ctx.ses)
               if i and _after_weekend(d, ctx.ses[i - 1])]
    nrm = dict(zip(mondays, normal_sizes([mine[i] for i in mondays])))
    theirs = _normal_of(ctx.sig.get('BTC', ()), 'weekend',
                        lambda r: _after_weekend(r['d'], r['prev']))
    out = []
    for i in mondays:
        w, big = _of_other(ctx, 'BTC', i, 'weekend'), theirs.get(ctx.ses[i])
        if not w or not big or mine[i] is None or not nrm.get(i) or \
                not ctx.full(i):
            continue
        if abs(w) > big and abs(mine[i]) < HALF * nrm[i]:
            out.append((clock(EVE_1805, T_0930), i, S.sign(w)))
    return out


def listed_holidays(first, last):
    """The ten holidays and the two days of mourning dated from `first`
    to `last`."""
    out = set(MOURNING)
    for y in range(int(first[:4]), int(last[:4]) + 1):
        out |= set(holidays(y))
    return sorted(d for d in out if first <= d <= last)


def line14(ctx):
    if not ctx.n:
        return []
    pos = {}
    for h in listed_holidays(ctx.ses[0], ctx.ses[-1]):
        k = ctx.before_day(h)
        if k is not None:
            pos[k] = 1
    return _daily(ctx, pos)


def line15(ctx):
    ev = ctx.events_of(('CPI', 'NFP'))
    pos = {}
    for i in range(1, ctx.n - 1):
        d = ctx.ses[i]
        y, f = ctx.lnR.get(d), ctx.F.get(ctx.ses[i - 1])
        if d in ev and y is not None and f is not None and y <= f:
            pos[i + 1] = 1
    return _daily(ctx, pos)


def _held(ctx, days_, n):
    """{i: 1} for the n trading days after each day of days_."""
    pos = {}
    for i, d in enumerate(ctx.ses):
        if d in days_:
            for u in range(i + 1, min(ctx.n, i + 1 + n)):
                pos[u] = 1
    return pos


def line16(ctx):
    highs = None
    for name in ('VIXCLS', 'VXNCLS', 'RVXCLS'):
        h = iv_highs(ctx.iv.get(name, []))
        highs = h if highs is None else highs & h
    return _stretches(ctx, _held(ctx, highs or set(), HOLD_16))


def line17(ctx):
    out = []
    for i in range(ctx.n):
        a, b = ctx.P(i, T_1550), ctx.P(i, T_1552)
        if ctx.full(i) and a and b and a != b:
            out.append((clock(T_1552, T_1600), i, S.sign(b - a)))
    return out


def line18(ctx):
    c = []
    for i in range(ctx.n):
        a, b = ctx.P(i, T_1550), ctx.P(i, T_1600)
        c.append(b / a - 1.0 if a and b else None)
    nrm = normal_sizes(c)
    return [(clock(T_1600, T_1615), i, -S.sign(c[i]))
            for i in range(ctx.n) if c[i] and nrm[i] and abs(c[i]) > nrm[i]]


def line19(ctx):
    pos = {}
    for d in sorted(ctx.events_of(('FOMC',))):
        if d < QUIET_FROM:
            continue
        e = ctx.before_day(_ymd(second_saturday_before(_date(d))))
        x = ctx.before_day(d)
        if e is None or x is None:
            continue
        for i in range(e + 1, x + 1):
            pos[i] = 1
    return _daily(ctx, pos)


def line20(ctx):
    out = []
    for d in sorted(ctx.events_of(('FOMC',))):
        i = ctx.idx.get(d)
        if i is None or not ctx.full(i) or not ctx.full(i + 1):
            continue
        a, b = ctx.P(i, T_1400), ctx.P(i, T_1600)
        if a and b and a != b:
            out.append((clock(T_0930, T_1600), i + 1, -S.sign(b - a)))
    return out


def line21(ctx):
    out = []
    for i in range(ctx.n - 1):
        r, s = ctx.chain[i]['ret'], ctx.vol.get(ctx.ses[i])
        if r is not None and s and r < -TWICE * s and ctx.full(i + 1):
            out.append((clock(T_0930, T_1030), i + 1, -1))
            out.append((clock(T_1030, T_1600), i + 1, 1))
    return out


def line22(ctx):
    ivl = ctx.iv.get(INDEX[ctx.market], [])
    val, bef = dict(ivl), iv_before(ivl)
    fell = {d for d in bef if val[d] < DROP_22 * bef[d]}
    return _stretches(ctx, _held(ctx, fell, HOLD_22))


def line23(ctx):
    out = []
    for d in sorted(ctx.events_of(('FOMC',))):
        i = ctx.idx.get(d)
        if i is None or not ctx.full(i) or not (
                d >= PRESS_FROM or d[4:6] in PRESS_MONTHS):
            continue
        a, b = ctx.P(i, T_1400), ctx.P(i, T_1430)
        if a and b and a != b:
            out.append((clock(T_1430, T_1600), i, -S.sign(b - a)))
    return out


def line24(ctx):
    pos = {}
    for y in sorted({int(d[:4]) for d in ctx.ses}):
        for q in (1, 2, 3, 4):
            a, b = (_ymd(x) for x in quarter_window(y, q))
            for i, d in enumerate(ctx.ses):
                if a <= d <= b:
                    pos[i] = 1
    return _daily(ctx, pos)


def line25(ctx):
    eves = set()
    for d in ctx.events_of():
        k = ctx.before_day(d)
        if k is not None and ctx.full(k):
            eves.add(k)
    return [(clock(T_1500, T_1600), i, -1) for i in sorted(eves)]


LINE_FN = collections.OrderedDict(
    (lid, globals()['line%s' % lid[1:]]) for lid in LINES)


# ---------------------------------------------------------------------
# registration 5: the gates
# ---------------------------------------------------------------------
def gates(rd, chain, market, gaps_ok):
    """(the share of bars in the daily break, the holes) or a stop."""
    share = K40.break_share(rd)
    if share >= BREAK_SHARE:
        raise CX.ContextDataError(
            '%.2f %% of the %s bars to 2020 start between 17:00 and 18:00 ET, '
            'when the market was closed: the time stamps are not UTC bar '
            'ends. Nothing was computed.' % (100 * share, market))
    g = W25.gaps(chain)
    if g and not gaps_ok:
        raise CX.ContextDataError(
            'the %s exports have no day session between %s: a contract was '
            'not exported. Nothing was computed. Export it and run again; '
            'if the feed has no bars for those days, add --gaps-ok.'
            % (market, W25._gap_text(g)))
    if len(chain) < MIN_DAYS:
        raise CX.ContextDataError(
            'only %d %s trading days; %d are needed. Nothing was computed.'
            % (len(chain), market, MIN_DAYS))
    return share, g


def holiday_check(ctx):
    """Gate 4. dict(listed, mourning_full, unlisted_closed), or a stop
    when one of the ten holidays is a full day in the files."""
    first, last = ctx.ses[0], ctx.ses[-1]
    listed = listed_holidays(first, last)
    full = [h for h in listed if h in ctx.idx and ctx.full(ctx.idx[h])]
    wrong = [h for h in full if h not in MOURNING]
    if wrong:
        raise CX.ContextDataError(
            'the %s files hold a full day on %s, which the list of holidays '
            'has as a holiday: the list would be wrong. Nothing was '
            'computed.' % (ctx.market, ', '.join(wrong[:5])))
    closed, d = [], _date(first)
    while _ymd(d) <= last:
        s = _ymd(d)
        if d.weekday() < 5 and s not in ctx.idx and s not in listed:
            closed.append(s)
        d += _DAY
    return dict(listed=len(listed), mourning_full=full,
                unlisted_closed=closed)


def needs(market):
    """The markets whose prices a traded market's lines draw on."""
    want = set(OTHERS)
    if market in LINES['L03'].markets:
        want.add('RTY')
    if market in LINES['L09'].markets:
        want.add('ES')
    want.discard(market)
    return tuple(mk for mk in PRICE_MARKETS if mk in want)


def load_prices(folder, market):
    """{market: its prices report} for what `market` needs, or a stop."""
    out, missing = {}, []
    for mk in needs(market):
        f = os.path.join(folder or '', PRICES_FILE % mk.lower())
        try:
            with open(f) as fh:
                rep = json.load(fh)
            ok = rep.get('wave42') == W42_VERSION and \
                rep.get('part') == 'prices' and rep.get('market') == mk
        except (OSError, ValueError, AttributeError):
            ok = False
        if ok:
            out[mk] = rep
        else:
            missing.append(mk)
    if missing:
        raise CX.ContextDataError(
            'the prices of %s are needed first (%s in %s): read them with '
            '--prices. Nothing was read.' % (
                ', '.join(missing),
                ', '.join(PRICES_FILE % mk.lower() for mk in missing),
                folder or 'the folder given by --prices-dir'))
    return out


def load_beside(iv_dir, events_path):
    """({series: [(date, value)]}, {kind: dates}) or a stop."""
    iv = {}
    for mk in MARKETS:
        iv[INDEX[mk]] = W34.read_iv(
            os.path.join(iv_dir or '', INDEX[mk] + '.csv'), mk)
    if not events_path:
        raise CX.ContextDataError('give --events <the events file>. '
                                  'Nothing was read.')
    events = W34.read_events(events_path)
    short = [k for k in EVENT_KINDS
             if not events.get(k) or max(events[k]) < EVENTS_TO]
    if short:
        raise CX.ContextDataError(
            'the events file holds no %s day from 2026-06 on: it does not '
            'reach the end of the bars. Nothing was read.'
            % ', '.join(short))
    return iv, events


# ---------------------------------------------------------------------
# the prices of another market (registration 9)
# ---------------------------------------------------------------------
def run_prices(path, market, gaps_ok=False):
    if market not in PRICE_MARKETS:
        raise CX.ContextDataError('unknown market %r: one of %s'
                                  % (market, ', '.join(PRICE_MARKETS)))
    if market in MARKETS:
        rd, _chk = W25.read(path, market)
        _days, _order, chain = S.build(rd)
    else:
        with W28.setup(market):
            rd = W28.read(path, market)
            _days, _order, chain = S.build(rd)
    share, g = gates(rd, chain, market, gaps_ok)
    px = K40.Prices(rd)
    rows = []
    for i, r in enumerate(chain):
        d, c = r['session'], r['contract']
        prev = chain[i - 1]['session'] if i else None
        was = px.at(c, prev, T_1600) if prev else None
        p925, eve = px.at(c, d, T_0925), px.at(c, d, EVE_1805)
        o, m = px.at(c, d, T_0930), px.at(c, d, T_1100)
        rows.append(dict(
            d=d, prev=prev,
            night=p925 / was - 1.0 if was and p925 else None,
            weekend=eve / was - 1.0 if was and eve else None,
            morning=m / o - 1.0 if o and m else None,
            ret=r['ret']))
    return dict(
        wave42=W42_VERSION, registration=REGISTRATION, part='prices',
        market=market, files=len(rd.files), bad_lines=rd.bad_lines,
        trading_days=len(chain), first_day=chain[0]['session'],
        last_day=chain[-1]['session'], gaps=[list(x) for x in g],
        break_share=round(share, 6),
        refused_from_gate=len(rd.refused_sessions),
        with_a_night=sum(1 for r in rows if r['night'] is not None),
        days=rows)


# ---------------------------------------------------------------------
# one traded market
# ---------------------------------------------------------------------
def _bp(v):
    return round(1e4 * S.mean(v), 4) if v else None


def line_report(lid, rows, trades, miss):
    st = W28.stats([(d, x) for d, x, _x2 in rows])
    by_half = {h: sum(1 for t in trades if t['half'] == h)
               for h in S.HALVES}
    years = collections.OrderedDict()
    for y in sorted({t['day'][:4] for t in trades}):
        ty = [t for t in trades if t['day'][:4] == y]
        xy = [x for d, x, _x2 in rows if d[:4] == y]
        years[y] = dict(trades=len(ty),
                        gross_bp=_bp([t['gross'] for t in ty]),
                        net_bp=_bp([t['gross'] - t['cost'] for t in ty]),
                        x=round(S.mean(xy), 6) if xy else None)
    st.update(
        line=lid, name=LINES[lid].name, pieces=len(rows),
        trades=len(trades), trades_by_half=by_half, no_return=miss,
        mean_costs_doubled=S.mean([x2 for _d, _x, x2 in rows])
        if rows else None,
        gross_bp=_bp([t['gross'] for t in trades]),
        net_bp=_bp([t['gross'] - t['cost'] for t in trades]),
        years=years)
    return st


def run_lines(ctx):
    """The lines of ctx's market: ({line: its report}, {line: series},
    {line: series with costs doubled})."""
    lines = collections.OrderedDict()
    series, twice = {}, {}
    for lid, ln in LINES.items():
        if ctx.market not in ln.markets:
            continue
        rows, trades, miss = measure(ctx, LINE_FN[lid](ctx))
        lines[lid] = line_report(lid, rows, trades, miss)
        series[lid] = [[d, round(x, 6)] for d, x, _x2 in rows]
        twice[lid] = [[d, round(x2, 6)] for d, _x, x2 in rows]
    return lines, series, twice


def run_market(path, market, iv_dir, events_path, prices_dir,
               gaps_ok=False):
    if market not in MARKETS:
        raise CX.ContextDataError('unknown market %r: one of %s'
                                  % (market, ', '.join(MARKETS)))
    prices = load_prices(prices_dir, market)           # gate 5, first
    iv, events = load_beside(iv_dir, events_path)
    rd, chk = W25.read(path, market)
    days, order, chain = S.build(rd)
    share, g = gates(rd, chain, market, gaps_ok)
    rt = W25.market_costs(market)['rt']
    ctx = Ctx(market, chain, L27.daily_vol(chain), K40.Prices(rd), rt,
              days, order, iv, events,
              {mk: rep['days'] for mk, rep in prices.items()})
    hol = holiday_check(ctx)
    lines, series, twice = run_lines(ctx)
    fc = sorted(ctx.F)
    return dict(
        wave42=W42_VERSION, registration=REGISTRATION, part='market',
        market=market, index=INDEX[market], files=len(rd.files),
        bad_lines=rd.bad_lines, stamp_check=chk,
        trading_days=len(chain), first_day=chain[0]['session'],
        last_day=chain[-1]['session'], gaps=[list(x) for x in g],
        break_share=round(share, 6),
        refused_from_gate=len(rd.refused_sessions),
        round_trip=rt, prices_of=sorted(prices),
        full_days=sum(1 for i in range(ctx.n) if ctx.full(i)),
        holidays=hol,
        forecast=dict(n=len(fc), first=fc[0] if fc else None),
        lines=lines, series=series, series_costs_doubled=twice,
        n_pieces=sum(v['pieces'] for v in lines.values()))


# ---------------------------------------------------------------------
# registration 6: the decision
# ---------------------------------------------------------------------
def decide(reps):
    """reps: the three market reports. -> the decision."""
    by = {}
    for r in reps:
        if r.get('wave42') != W42_VERSION or r.get('part') != 'market':
            raise CX.ContextDataError(
                'a report is not a market report of %s' % W42_VERSION)
        if r['market'] in by:
            raise CX.ContextDataError('two reports of %s' % r['market'])
        by[r['market']] = r
    lack = [mk for mk in MARKETS if mk not in by]
    if lack:
        raise CX.ContextDataError(
            'the decision needs the three markets; %s is not given'
            % ', '.join(lack))
    tests = []
    for lid, ln in LINES.items():
        pairs, twice, alone = [], [], collections.OrderedDict()
        halves = dict.fromkeys(S.HALVES, 0)
        for mk in ln.markets:
            ser = [tuple(x) for x in by[mk]['series'][lid]]
            pairs += ser
            twice += [x for _d, x in by[mk]['series_costs_doubled'][lid]]
            alone[mk] = S.mean([x for _d, x in ser]) if ser else None
            for h in S.HALVES:
                halves[h] += by[mk]['lines'][lid]['trades_by_half'][h]
        st = W28.stats(pairs)
        few = any(halves[h] < MIN_TRADES for h in S.HALVES)
        tests.append(dict(
            line=lid, name=ln.name, markets=list(ln.markets),
            trades_by_half=halves, too_few=few, n=st['n'],
            weeks=st['weeks'], mean=st['mean'], t=st['t'],
            p=None if few else st['p'], halves=st['halves'],
            positive_halves=st['positive_halves'],
            mean_costs_doubled=S.mean(twice) if twice else None,
            alone=alone))
    qs = DI.bh_q([t['p'] for t in tests])
    for t, q in zip(tests, qs):
        t['q'] = q
        t['kept'] = bool(q is not None and q <= BH_Q)
        t['each_market'] = all(v is not None and v > 0
                               for v in t['alone'].values())
        t['passes'] = bool(
            t['kept'] and t['positive_halves'] and
            t['mean_costs_doubled'] is not None and
            t['mean_costs_doubled'] > 0 and t['each_market'])
    return dict(
        wave42=W42_VERSION, registration=REGISTRATION, part='decide',
        markets=list(MARKETS), lines=tests, judged_together=len(tests),
        passed=[t['line'] for t in tests if t['passes']])


# ---------------------------------------------------------------------
# text, ledger, command
# ---------------------------------------------------------------------
def _h(x, fmt='%+7.2f'):
    """A mean in hundredths of s."""
    return '    n/a' if x is None else fmt % (100.0 * x)


def _n(x, fmt='%+.2f'):
    return ' n/a' if x is None else fmt % x


def text(rep):
    part = rep.get('part')
    if part == 'decide':
        return text_decide(rep)
    if part == 'prices':
        return '\n'.join((
            '%s   the prices of %s' % (rep['wave42'], rep['market']),
            'files %d   trading days %d (%s to %s)' % (
                rep['files'], rep['trading_days'], rep['first_day'],
                rep['last_day']),
            'gates: bars in the daily break to 2020 %.3f %%;  holes %s' % (
                100 * rep['break_share'],
                'none' if not rep['gaps'] else '%d (read with --gaps-ok)'
                % len(rep['gaps'])),
            'days with a night move: %d' % rep['with_a_night'],
            'Prices at clock times only: no line was computed. No order '
            'was placed.'))
    hol = rep['holidays']
    L = ['%s   %s (index %s)' % (rep['wave42'], rep['market'],
                                 rep['index']),
         'files %d   trading days %d (%s to %s), %d of them full days' % (
             rep['files'], rep['trading_days'], rep['first_day'],
             rep['last_day'], rep['full_days']),
         'gates: bars in the daily break to 2020 %.3f %%;  holes %s;  '
         'holidays listed %d, none a full day' % (
             100 * rep['break_share'],
             'none' if not rep['gaps'] else '%d (read with --gaps-ok)'
             % len(rep['gaps']), hol['listed']),
         'round trip %g points   forecasts %d (from %s)   prices of %s' % (
             rep['round_trip'], rep['forecast']['n'],
             rep['forecast']['first'] or 'n/a',
             ', '.join(rep['prices_of']))]
    if hol['mourning_full']:
        L.append('a day of mourning on which the futures traded a full '
                 'day: %s' % ', '.join(hol['mourning_full']))
    if hol['unlisted_closed']:
        L.append('weekdays without a trading day that are no listed '
                 'holiday (nothing is traded for them): %s' % ', '.join(
                     hol['unlisted_closed'][:12]) + (
                         ' and %d more' % (len(hol['unlisted_closed']) - 12)
                         if len(hol['unlisted_closed']) > 12 else ''))
    L += ['',
          'One market alone is reported, never judged: the twenty-five '
          'lines are judged together by --decide.',
          'x is in hundredths of the day\'s own s: after costs and over '
          'holding it anyway at the same risk.',
          '  line  trades (halves)   pieces  no return   mean x      t   '
          'first half  second half  costs doubled   bp a trade: gross   net'
          '   name']
    for lid, r in rep['lines'].items():
        L.append('  %-4s %6d (%4d %4d)  %6d  %9d  %s  %s     %s      %s'
                 '        %s            %s  %s   %s' % (
                     lid, r['trades'], r['trades_by_half']['H1'],
                     r['trades_by_half']['H2'], r['pieces'], r['no_return'],
                     _h(r['mean']), _n(r['t'], '%+5.2f'),
                     _h(r['halves']['H1']), _h(r['halves']['H2']),
                     _h(r['mean_costs_doubled']),
                     _n(r['gross_bp'], '%+7.2f'), _n(r['net_bp'], '%+7.2f'),
                     r['name']))
    L.append('Minute bars, costs charged; not P&L. No order was placed.')
    return '\n'.join(L)


def text_decide(rep):
    L = ['%s   THE DECISION' % rep['wave42'],
         'markets: %s' % ', '.join(rep['markets']),
         '',
         'THE TWENTY-FIVE LINES, JUDGED TOGETHER (Benjamini-Hochberg at '
         '%.0f %% over %d)' % (100 * BH_Q, rep['judged_together']),
         '  line  trades (halves)  weeks   mean x      t      q   halves     '
         'costs doubled   each market   verdict    name']
    for t in rep['lines']:
        verdict = 'PASSED' if t['passes'] else (
            'TOO FEW' if t['too_few'] else 'dropped')
        L.append('  %-4s  %5d %5d     %5d  %s  %s  %s   %-9s  %s         '
                 '%-11s   %-8s   %s' % (
                     t['line'], t['trades_by_half']['H1'],
                     t['trades_by_half']['H2'], t['weeks'], _h(t['mean']),
                     _n(t['t'], '%+5.2f'),
                     '  n/a' if t['q'] is None else '%.3f' % t['q'],
                     'both up' if t['positive_halves'] else 'not both',
                     _h(t['mean_costs_doubled']),
                     'all up' if t['each_market'] else 'not all',
                     verdict, t['name']))
    L += ['',
          'PASSED: %s' % (', '.join(rep['passed']) or 'nothing'),
          'A line that passed is looked at once more on its markets\' '
          'sessions from 2026-07-01 to 2026-11-13, then tracked forward '
          'with no orders. A line that did not is dropped.',
          'x is in hundredths of a day\'s own s. Minute bars, costs '
          'charged; not P&L. No order was placed.']
    return '\n'.join(L)


def reads(path):
    """This wave's entries on the ledger."""
    return [r for r in W25.ledger_doc(path).get('reads', [])
            if r.get('version') == W42_VERSION]


def read_made(path, part, market):
    return any(r.get('part') == part and r.get('market') == market
               for r in reads(path))


def decision_made(path):
    return any(r.get('part') == 'decide' for r in reads(path))


def record(entry, path):
    doc = W25.ledger_doc(path)
    entry = dict(entry, version=W42_VERSION,
                 at=datetime.datetime.now(datetime.timezone.utc).strftime(
                     '%Y-%m-%dT%H:%M:%SZ'))
    doc.setdefault('reads', []).append(entry)
    try:
        with open(path, 'w') as fh:
            json.dump(doc, fh, indent=1)
    except OSError as exc:
        raise CX.ContextDataError(
            'the ledger %s cannot be written (%s): no result is shown '
            'before the read is on record.' % (os.path.basename(path), exc))
    return len(doc['reads'])


def _main_decide(argv, ledger, out):
    final = '--final' in argv
    files = [a for a in argv[argv.index('--decide') + 1:]
             if not a.startswith('--') and a != out]
    reps = []
    try:
        for f in files:
            with open(f) as fh:
                reps.append(json.load(fh))
        have = {r['market'] for r in reps}
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print('STOPPED: cannot read the reports (%s). Nothing was decided.'
              % exc)
        return 2
    on_ledger = sorted({r['market'] for r in reads(ledger)
                        if r.get('part') == 'market'})
    if decision_made(ledger):
        print('REFUSED: this wave\'s decision has been made (%s). It is '
              'made once.' % HISTORY_LEDGER)
        return 2
    unread = sorted(h for h in have if h not in on_ledger)
    if unread:
        print('STOPPED: the ledger has no read of %s: its report is not '
              'this wave\'s. Nothing was decided.' % ', '.join(unread))
        return 2
    lack = [mk for mk in MARKETS if mk not in have]
    if lack or len(reps) != len(MARKETS):
        print('STOPPED: the decision needs the three market reports, each '
              'once; %s is not given. Nothing was decided.'
              % (', '.join(lack) or 'one of them twice'))
        return 2
    if not final:
        print('The decision would be made on: %s.' % ', '.join(MARKETS))
        print('It is made ONCE. Nothing was computed. Add --final to make '
              'it.')
        return 0
    rep = decide(reps)
    if out:
        with open(out, 'w') as fh:
            json.dump(rep, fh, indent=1, default=str)
    try:
        n = record(dict(part='decide', markets=sorted(have),
                        passed=rep['passed']), ledger)
    except CX.ContextDataError:
        if out and os.path.exists(out):
            os.remove(out)
        raise
    print(text(rep))
    if out:
        print('\nwave-forty-two decision -> %s' % out)
    print('decision recorded (%d entries in %s)' % (n, HISTORY_LEDGER))
    return 0


def main(argv=None, ledger=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv:
        print(__doc__)
        return 2
    ledger = ledger or os.path.join(HERE, HISTORY_LEDGER)

    def arg(k):
        i = argv.index(k) + 1 if k in argv else len(argv)
        return argv[i] if i < len(argv) else None
    out = arg('--out')
    try:
        if out and not W25.can_write(out):
            print('STOPPED: %s cannot be written (does the folder exist?). '
                  'Nothing was read.' % out)
            return 2
        if '--decide' in argv:
            return _main_decide(argv, ledger, out)
        if argv[0].startswith('--'):
            print(__doc__)
            return 2
        prices = '--prices' in argv
        market = (arg('--prices') if prices else arg('--market') or '')
        market = (market or '').upper()
        allowed = PRICE_MARKETS if prices else MARKETS
        if market not in allowed:
            print('STOPPED: %s is one of %s.' % (
                '--prices' if prices else '--market', ', '.join(allowed)))
            return 2
        if not out:
            print('STOPPED: give --out <file>: the report holds what the '
                  'next step is made on. Nothing was read.')
            return 2
        if decision_made(ledger):
            print('REFUSED: this wave\'s decision has been made (%s); no '
                  'market is read after it.' % HISTORY_LEDGER)
            return 2
        part = 'prices' if prices else 'market'
        if read_made(ledger, part, market):
            print('REFUSED: this wave has read %s%s (%s). Each is read '
                  'once.' % ('the prices of ' if prices else '', market,
                             HISTORY_LEDGER))
            return 2
        if prices:
            rep = run_prices(argv[0], market, '--gaps-ok' in argv)
            n_of = rep['trading_days']
        else:
            lack = [mk for mk in needs(market)
                    if not read_made(ledger, 'prices', mk)]
            if lack:
                print('STOPPED: the ledger has no read of the prices of '
                      '%s: read them with --prices first. Nothing was read.'
                      % ', '.join(lack))
                return 2
            rep = run_market(argv[0], market, arg('--iv-dir'),
                             arg('--events'), arg('--prices-dir'),
                             '--gaps-ok' in argv)
            n_of = rep['n_pieces']
        with open(out, 'w') as fh:
            json.dump(rep, fh, indent=1, default=str)
        try:
            n = record(dict(part=part, market=market,
                            first=rep['first_day'], last=rep['last_day'],
                            n=n_of), ledger)
        except CX.ContextDataError:
            os.remove(out)
            raise
    except CX.ContextDataError as exc:
        print('STOPPED: %s' % exc)
        return 2
    print(text(rep))
    print('\nwave-forty-two report -> %s' % out)
    print('read recorded (%d entries in %s)' % (n, HISTORY_LEDGER))
    return 0


if __name__ == '__main__':
    sys.exit(main())
