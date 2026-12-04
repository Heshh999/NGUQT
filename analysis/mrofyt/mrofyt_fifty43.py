#!/usr/bin/env python3
"""mrofyt_fifty43.py - MROF-YT-W43-FIFTY2-1.0

MROF_YT_WAVE43_FIFTY2_REGISTRATION.md turned into running code: the
second batch of the fifty strategies written for NQ, nineteen lines,
each run unchanged on NQ, ES and RTY (three of them on fewer).

Wave forty-two's tool (mrofyt_fifty42.py, unchanged) supplies the
words both registrations share: a trading day, P(T), s, the normal
size, the fifths, the holidays, a piece and its number x, the gates.
This file adds the nineteen lines, the ten-year yield, the prices of
the euro, and its own reads, ledger entries and decision.

    the prices    of ES, RTY, the euro, the yen, gold, copper and
                  bitcoin: one read each, no line computed
    one market    one read, once, on the ledger
    the decision  once, on the three markets: the nineteen judged
                  together (Benjamini and Hochberg at 10 %), above zero
                  in each half, with every cost doubled, and on each
                  market alone

Sessions from 2026-07-01 are not read. Read-only; no order is placed.

    python mrofyt_fifty43.py "<6E minute exports>" --prices 6E
        --out w43_p_6e.json          (add --gaps-ok only where the feed
                                      has no bars for the missing days)
    python mrofyt_fifty43.py "<NQ minute exports>" --market NQ
        --events events.csv --yield DGS10.csv
        --prices-dir <folder with the w43_p files> --out w43_nq.json
    python mrofyt_fifty43.py --decide w43_nq.json w43_es.json w43_rty.json
        shows what would be decided on; add --final to decide (once),
        and --out w43.json to keep the report
"""
import bisect
import collections
import datetime
import json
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
import mrofyt_fifty42 as K42         # noqa: E402

W43_VERSION = 'MROF-YT-W43-FIFTY2-1.0'
REGISTRATION = 'MROF_YT_WAVE43_FIFTY2_REGISTRATION.md'
HISTORY_LEDGER = W25.HISTORY_LEDGER

MARKETS = ('NQ', 'ES', 'RTY')
OTHERS = ('6E', '6J', 'GC', 'HG', 'BTC')
PRICE_MARKETS = ('ES', 'RTY') + OTHERS
PRICES_FILE = 'w43_p_%s.json'
YIELD = 'DGS10'

Line = collections.namedtuple('Line', 'markets name')
LINES = collections.OrderedDict((     # the registration, section 3
    ('L27', Line(MARKETS, 'stocks and bonds fall together')),
    ('L30', Line(('NQ',), 'the megacap fortnight')),
    ('L31', Line(MARKETS, 'the copper-gold tilt')),
    ('L32', Line(MARKETS, 'the dollar\'s week')),
    ('L33', Line(MARKETS, 'bitcoin\'s month')),
    ('L37', Line(MARKETS, 'the yen alarm')),
    ('L38', Line(MARKETS, 'the volatility echo')),
    ('L39', Line(MARKETS, 'weekend risk')),
    ('L40', Line(MARKETS, 'after the expiry print')),
    ('L41', Line(MARKETS, 'the week after a big number')),
    ('L42', Line(MARKETS, 'smart money flow')),
    ('L43', Line(MARKETS, 'the European close turn')),
    ('L44', Line(MARKETS, 'the Sunday gap')),
    ('L45', Line(('NQ',), 'window dressing')),
    ('L46', Line(('NQ', 'ES'), 'the narrow market')),
    ('L47', Line(MARKETS, 'after a holiday')),
    ('L48', Line(MARKETS, 'shrugged off')),
    ('L49', Line(MARKETS, 'absorption days')),
    ('L50', Line(MARKETS, 'the night against the day'))))

# clock times, in minutes from midnight New York time of the session's
# day; negative on the evening before
EVE_1805 = K42.EVE_1805
T_0830, T_0835, T_0915, T_0925, T_0930 = 510, 515, 555, 565, 570
T_0935, T_1000, T_1030, T_1130, T_1200 = 575, 600, 630, 690, 720
T_1230, T_1300, T_1500, T_1600 = 750, 780, 900, 960
RALLY = tuple(range(605, 901, 5))     # 10:05, 10:10, ... 15:00
EXTRA = (T_0915, T_0935, T_1000, T_1130, T_1200, T_1230, T_1300) + RALLY
DAY_FROM, DAY_TO, FRIDAY_TO = 570, 960, 900   # bars that start before

RANK_N = 250                          # the last 250
TENTH_K = 225                         # the top tenth of the last 250
QUARTER_N, QUARTER_K = 52, 39         # the top quarter of the last 52
YIELD_MAX_AGE = 5                     # calendar days, the yield's change
HOLD_27, HOLD_5 = 2, 5                # trading days
MEGA_MONTHS, MEGA_N = (1, 4, 7, 10), 10
RET_N = 5                             # a 5-day return
BTC_LAG = 20
TWICE_37 = 2.0
ECHO_LAG, ECHO_N, SHOCK_38 = 21, 3, 3.0
BIG_41 = 1.5
HALF_44 = 0.5
DRESS_N = 3
LOW_N, NEAR_46 = 20, 0.97
RUN_50 = 3
EVENTS_41 = ('CPI', 'NFP')
EVENTS_TO = K42.EVENTS_TO             # gate 5
YIELD_TO = '20260601'                 # gate 5

MIN_TRADES = K42.MIN_TRADES           # a half, section 6
BH_Q = K42.BH_Q

clock, across = K42.clock, K42.across
D_PIECE, O_PIECE = K42.D_PIECE, K42.O_PIECE
_date, _ymd, _DAY = K42._date, K42._ymd, K42._DAY


# ---------------------------------------------------------------------
# registration 2: the words this wave adds
# ---------------------------------------------------------------------
def top_of(hist, x, n, k):
    """Whether x is greater than at least k of the last n of hist."""
    if len(hist) < n:
        return False
    return sum(1 for u in hist[-n:] if x > u) >= k


def levels(recs):
    """[the level after each record]: the product of (1 + its return)
    over the records up to it; a record without a return keeps the
    level."""
    out, lv = [], 1.0
    for r in recs:
        if r.get('ret') is not None:
            lv *= 1.0 + r['ret']
        out.append(lv)
    return out


def returns_n(recs, n=RET_N):
    """{date: the n-day return of the market on that date}."""
    lv = levels(recs)
    return {recs[j]['d']: lv[j] / lv[j - n] - 1.0
            for j in range(n, len(recs))}


def nth_sunday(y, m, n):
    return K42.nth_weekday(y, m, 6, n)


def last_sunday(y, m):
    return K42.last_weekday(y, m, 6)


def us_summer(d):
    """Registration 2: from the second Sunday of March to the day
    before the first Sunday of November."""
    return nth_sunday(d.year, 3, 2) <= d < nth_sunday(d.year, 11, 1)


def uk_summer(d):
    """From the last Sunday of March to the day before the last Sunday
    of October."""
    return last_sunday(d.year, 3) <= d < last_sunday(d.year, 10)


def london_close(day):
    """Line 43's E(t): 12:30 New York time when only the United States
    is on summer time, else 11:30."""
    d = _date(day)
    return T_1230 if us_summer(d) and not uk_summer(d) else T_1130


def read_yield(path):
    """[(YYYYMMDD, value)] in date order from FRED's file of the
    ten-year yield; an empty value or a '.' is a day without one."""
    try:
        with open(path) as fh:
            lines = [ln.strip() for ln in fh if ln.strip()]
    except (OSError, UnicodeDecodeError, TypeError) as exc:
        raise CX.ContextDataError('the ten-year yield\'s file cannot be '
                                  'read (%s). Nothing was read.' % exc)
    head = [h.strip().strip('"').lstrip('﻿') for h in
            lines[0].split(',')] if lines else []
    if len(head) != 2 or head[1] != YIELD or \
            head[0] not in ('observation_date', 'DATE'):
        raise CX.ContextDataError(
            "%s is not FRED's %s (its first line is %r). Nothing was "
            'read.' % (os.path.basename(path), YIELD,
                       lines[0][:40] if lines else ''))
    out = []
    for ln in lines[1:]:
        p = [x.strip().strip('"') for x in ln.split(',')]
        try:
            if len(p) != 2:
                raise ValueError
            day = datetime.datetime.strptime(p[0], '%Y-%m-%d')
            v = None if p[1] in ('', '.') else float(p[1])
        except ValueError:
            raise CX.ContextDataError(
                'a line of %s is not "date,value" (%r). Nothing was '
                'read.' % (os.path.basename(path), ln[:40]))
        if v is not None:
            out.append((day.strftime('%Y%m%d'), v))
    out.sort()
    if not out:
        raise CX.ContextDataError('%s holds no value. Nothing was read.'
                                  % os.path.basename(path))
    return out


def yield_changes(yl):
    """[(date, the change from the value before it)] where that value
    is dated no more than 5 calendar days earlier."""
    return [(d1, v1 - v0) for (d0, v0), (d1, v1) in zip(yl, yl[1:])
            if (_date(d1) - _date(d0)).days <= YIELD_MAX_AGE]


def day_volume(rd, contract, session):
    """(V, A): the volume of the one-minute bars that start from 09:30
    to 15:59 of the session on the contract, and their closes weighted
    by their volumes; None without volume."""
    st = rd.days.get((contract, session))
    if st is None:
        return None
    bars, vols = st['bars'], st.get('vols') or []
    v = pv = 0.0
    for k in range(len(vols)):
        m = int(bars[4 * k] // 60)
        if DAY_FROM <= m < DAY_TO and vols[k]:
            v += vols[k]
            pv += vols[k] * bars[4 * k + 3]
    return (v, pv / v) if v > 0 else None


# ---------------------------------------------------------------------
# registration 2 and 4: one traded market
# ---------------------------------------------------------------------
class Ctx(K42.Ctx):
    """Wave forty-two's market, with the clock times of this wave, the
    ten-year yield and each day's volume."""

    def __init__(self, market, chain, vol, px, rt, events=None, sig=None,
                 yld=None, vv=None):
        K42.Ctx.__init__(self, market, chain, vol, px, rt, None, None,
                         None, events, sig)
        self.px = px
        for i in range(self.n):
            c, d = self.con[i], self.ses[i]
            for m in EXTRA:
                self.today[i][m] = px.at(c, d, m)
        self.yld = yld or []
        self.vv = vv or [None] * self.n

    def P(self, i, m):
        t = self.today[i]
        if m not in t:
            t[m] = self.px.at(self.con[i], self.ses[i], m)
        return t[m]

    def level(self):
        """The traded market's level on each of its trading days."""
        return levels([{'ret': r['ret']} for r in self.chain])


def held(ctx, trig, n):
    """trig: {i: side}. -> {u: side} for the n trading days after each
    day of trig; a later one inside the n starts the count again with
    its own side."""
    pos = {}
    for u in range(1, ctx.n):
        for j in range(u - 1, max(-1, u - 1 - n), -1):
            if trig.get(j):
                pos[u] = trig[j]
                break
    return pos


def _on_market(ctx, flags):
    """{i: side} for the dates of flags that are trading days of the
    traded market."""
    return {ctx.idx[d]: s for d, s in flags.items() if s and d in ctx.idx}


# ---------------------------------------------------------------------
# registration 3: the nineteen lines
# ---------------------------------------------------------------------
def line27(ctx):
    hist, top = [], {}
    for d, ch in yield_changes(ctx.yld):
        top[d] = top_of(hist, ch, RANK_N, TENTH_K)
        hist.append(ch)
    trig = {}
    for i, d in enumerate(ctx.ses):
        r, s = ctx.chain[i]['ret'], ctx.vol.get(d)
        if r is not None and s and r < -s and top.get(d):
            trig[i] = -1
    return K42._stretches(ctx, held(ctx, trig, HOLD_27))


def line30(ctx):
    pos = {}
    if not ctx.n:
        return []
    for y in range(int(ctx.ses[0][:4]), int(ctx.ses[-1][:4]) + 1):
        for m in MEGA_MONTHS:
            mon = _ymd(K42.nth_weekday(y, m, 0, 4))
            if mon < ctx.ses[0]:
                continue
            k = bisect.bisect_left(ctx.ses, mon)
            if k + MEGA_N > ctx.n:
                continue
            for u in range(k, k + MEGA_N):
                pos[u] = 1
    return K42._stretches(ctx, pos)


def line31(ctx):
    hg = returns_n(ctx.sig.get('HG', ()))
    gc = returns_n(ctx.sig.get('GC', ()))
    hist, flags = [], {}
    for d in sorted(set(hg) & set(gc)):
        k = hg[d] - gc[d]
        flags[d] = K42.fifth(hist, k)
        hist.append(k)
    return K42._stretches(ctx, held(ctx, _on_market(ctx, flags), HOLD_5))


def _returns_and_normal(recs):
    r5 = returns_n(recs)
    dates = [r['d'] for r in recs]
    nrm = K42.normal_sizes([r5.get(d) for d in dates])
    return r5, {d: x for d, x in zip(dates, nrm) if x is not None}


def line32(ctx):
    e5, en = _returns_and_normal(ctx.sig.get('6E', ()))
    j5, jn = _returns_and_normal(ctx.sig.get('6J', ()))
    flags = {}
    for d in set(e5) & set(j5) & set(en) & set(jn):
        if e5[d] < -en[d] and j5[d] < -jn[d]:
            flags[d] = -1
        elif e5[d] > en[d] and j5[d] > jn[d]:
            flags[d] = 1
    return K42._stretches(ctx, held(ctx, _on_market(ctx, flags), HOLD_5))


def line33(ctx):
    recs = list(ctx.sig.get('BTC', ()))
    days = [r['d'] for r in recs]
    lv = levels(recs)
    pos = {}
    for t in range(1, ctx.n):
        b = bisect.bisect_right(days, ctx.ses[t - 1]) - 1
        if b >= BTC_LAG and lv[b] > lv[b - BTC_LAG]:
            pos[t] = 1
    return K42._daily(ctx, pos)


def line37(ctx):
    nrm = K42._normal_of(ctx.sig.get('6J', ()), 'night')
    out = []
    for i in range(1, ctx.n):
        x, big = K42._of_other(ctx, '6J', i, 'night'), nrm.get(ctx.ses[i])
        if x is None or not big or x <= TWICE_37 * big or not ctx.full(i):
            continue
        a = ctx.P(i, T_1000)
        if not a:
            continue
        for m in RALLY:
            p = ctx.P(i, m)
            if p and p > a:
                out.append((clock(m, T_1600), i, -1))
                break
    return out


def line38(ctx):
    pos = {}
    for k in range(ctx.n):
        r, s = ctx.chain[k]['ret'], ctx.vol.get(ctx.ses[k])
        if r is None or not s or abs(r) <= SHOCK_38 * s:
            continue
        for u in range(k + ECHO_LAG, min(ctx.n, k + ECHO_LAG + ECHO_N)):
            pos[u] = 1
    return K42._stretches(ctx, pos)


def week_range(ctx, i):
    """Line 39's W on the Friday i, or None."""
    d = _date(ctx.ses[i])
    a, b = _ymd(d - 4 * _DAY), ctx.ses[i]
    week = [j for j in range(max(0, i - 6), i + 1) if a <= ctx.ses[j] <= b]
    con = ctx.con[i]
    hi = lo = None
    for j in week:
        mp = ctx.px.minutes(con, ctx.ses[j])
        top = FRIDAY_TO if j == i else DAY_TO
        v = [c for m, c in (mp or {}).items() if DAY_FROM <= m < top]
        if not v:
            return None
        hi = max(v) if hi is None else max(hi, max(v))
        lo = min(v) if lo is None else min(lo, min(v))
    p0 = ctx.px.at(con, ctx.ses[week[0]], T_0930)
    return (hi - lo) / p0 if p0 else None


def line39(ctx):
    hist, out = [], []
    for i, d in enumerate(ctx.ses):
        if _date(d).weekday() != 4 or not ctx.full(i):
            continue
        w = week_range(ctx, i)
        if w is None:
            continue
        if top_of(hist, w, QUARTER_N, QUARTER_K):
            out.append((clock(T_1500, T_1600), i, -1))
        hist.append(w)
    return out


def line40(ctx):
    out = []
    for i, d in enumerate(ctx.ses):
        if d != _ymd(K42.third_friday(int(d[:4]), int(d[4:6]))) or \
                not ctx.full(i):
            continue
        a, b = ctx.P(i, T_0915), ctx.P(i, T_0935)
        if a and b and a != b:
            out.append((clock(T_0935, T_1030), i, -S.sign(b - a)))
    return out


def line41(ctx):
    ev = ctx.events_of(EVENTS_41)
    trig = {}
    for i, d in enumerate(ctx.ses):
        r, s = ctx.chain[i]['ret'], ctx.vol.get(d)
        if d in ev and r is not None and s and abs(r) > BIG_41 * s:
            trig[i] = S.sign(r)
    return K42._stretches(ctx, held(ctx, trig, HOLD_5))


def line42(ctx):
    out = []
    for i in range(ctx.n - 1):
        if not ctx.full(i) or not ctx.full(i + 1):
            continue
        o, a, b = ctx.P(i, T_0930), ctx.P(i, T_1000), ctx.P(i, T_1500)
        c = ctx.P(i, T_1600)
        if not (o and a and b and c):
            continue
        f, l_ = a / o - 1.0, c / b - 1.0
        if f * l_ < 0 and abs(l_) > abs(f):
            out.append((clock(T_0930, T_1600), i + 1, S.sign(l_)))
    return out


def line43(ctx):
    m, when = [], []
    for i, d in enumerate(ctx.ses):
        e = london_close(d)
        a, b = ctx.P(i, T_0930), ctx.P(i, e)
        m.append(b / a - 1.0 if a and b else None)
        when.append(e)
    nrm = K42.normal_sizes(m)
    return [(clock(when[i], T_1300), i, -S.sign(m[i]))
            for i in range(ctx.n)
            if m[i] and nrm[i] and abs(m[i]) > nrm[i] and ctx.full(i)]


def line44(ctx):
    out = []
    for i in range(1, ctx.n):
        d = ctx.ses[i]
        if not K42._after_weekend(d, ctx.ses[i - 1]) or not ctx.full(i):
            continue
        a, b, s = ctx.Q(i, T_1600), ctx.P(i, EVE_1805), ctx.vol.get(d)
        if not (a and b and s):
            continue
        g = b / a - 1.0
        if abs(g) > HALF_44 * s:
            out.append((clock(EVE_1805, T_0930), i, -S.sign(g)))
    return out


def _quarter(day):
    return int(day[:4]), (int(day[4:6]) - 1) // 3 + 1


def quarter_end(y, q):
    """The last calendar day of quarter q of year y."""
    return datetime.date(y + (q == 4), (3 * q) % 12 + 1, 1) - _DAY


def line45(ctx):
    if not ctx.n:
        return []
    mine = ctx.level()
    other = {}
    for mk in ('ES', 'RTY'):
        recs = list(ctx.sig.get(mk, ()))
        other[mk] = ({r['d']: j for j, r in enumerate(recs)}, levels(recs))
    pos = {}
    quarters = collections.OrderedDict()
    for i, d in enumerate(ctx.ses):
        quarters.setdefault(_quarter(d), []).append(i)
    for (y, q), idx in quarters.items():
        if _ymd(quarter_end(y, q)) > ctx.ses[-1] or \
                len(idx) < DRESS_N + 1:
            continue
        last3 = idx[-DRESS_N:]
        e = last3[0] - 1
        p = ctx.before_day(ctx.ses[idx[0]])
        if p is None or e <= p:
            continue
        a, b = ctx.ses[p], ctx.ses[e]
        nq = mine[e] / mine[p] - 1.0
        ok = True
        for mk in ('ES', 'RTY'):
            where, lv = other[mk]
            if a not in where or b not in where:
                ok = False
                break
            if not nq > lv[where[b]] / lv[where[a]] - 1.0:
                ok = False
                break
        if ok:
            for u in last3:
                pos[u] = 1
    return K42._daily(ctx, pos)


def line46(ctx):
    recs = list(ctx.sig.get('RTY', ()))
    where = {r['d']: j for j, r in enumerate(recs)}
    lv_r = levels(recs)
    mine = ctx.level()
    trig = {}
    for t in range(LOW_N - 1, ctx.n):
        j = where.get(ctx.ses[t])
        if j is None or j < LOW_N - 1:
            continue
        if not lv_r[j] < min(lv_r[j - LOW_N + 1:j]):
            continue
        if mine[t] >= NEAR_46 * max(mine[t - LOW_N + 1:t + 1]):
            trig[t] = -1
    return K42._stretches(ctx, held(ctx, trig, HOLD_5))


def line47(ctx):
    if not ctx.n:
        return []
    firsts = set()
    for h in K42.listed_holidays(ctx.ses[0], ctx.ses[-1]):
        k = bisect.bisect_right(ctx.ses, h)
        if k < ctx.n:
            firsts.add(k)
    out = []
    for i in sorted(firsts):
        a, b = ctx.P(i, T_0930), ctx.P(i, T_1000)
        if ctx.full(i) and a and b and a != b:
            out.append((clock(T_1000, T_1200), i, S.sign(b - a)))
    return out


def line48(ctx):
    ev = ctx.events_of(EVENTS_41)
    out = []
    for i, d in enumerate(ctx.ses):
        if d not in ev or not ctx.full(i):
            continue
        a, b, c = ctx.P(i, T_0830), ctx.P(i, T_0835), ctx.P(i, T_1030)
        if not (a and b and c):
            continue
        if b < a and c > a:
            out.append((clock(T_1030, T_1600), i, 1))
        elif b > a and c < a:
            out.append((clock(T_1030, T_1600), i, -1))
    return out


def line49(ctx):
    hist, out = [], []
    for i in range(ctx.n):
        vv = ctx.vv[i]
        if vv is None:
            continue
        v, avg = vv
        big = K42.fifth(hist, v) > 0
        hist.append(v)
        if not big or i + 1 >= ctx.n or not ctx.full(i) or \
                not ctx.full(i + 1):
            continue
        r, c = ctx.chain[i]['ret'], ctx.P(i, T_1600)
        if r is None or not c:
            continue
        if r < 0 and c > avg:
            out.append((clock(T_0930, T_1600), i + 1, 1))
        elif r > 0 and c < avg:
            out.append((clock(T_0930, T_1600), i + 1, -1))
    return out


def _night_day(ctx, i):
    a, b, c = ctx.Q(i, T_1600), ctx.P(i, T_0930), ctx.P(i, T_1600)
    if not (a and b and c) or not ctx.full(i):
        return None
    return b / a - 1.0, c / b - 1.0


def line50(ctx):
    nd = [_night_day(ctx, i) if i else None for i in range(ctx.n)]
    out = []
    for t in range(RUN_50 - 1, ctx.n - 1):
        run = nd[t - RUN_50 + 1:t + 1]
        if any(x is None for x in run) or not ctx.full(t + 1):
            continue
        if all(n > 0 and d < 0 for n, d in run):
            out.append((clock(T_0930, T_1600), t + 1, -1))
        elif all(n < 0 and d > 0 for n, d in run):
            out.append((clock(T_0930, T_1600), t + 1, 1))
    return out


LINE_FN = collections.OrderedDict(
    (lid, globals()['line%s' % lid[1:]]) for lid in LINES)


# ---------------------------------------------------------------------
# registration 5: the files beside
# ---------------------------------------------------------------------
def needs(market):
    """The markets whose prices a traded market's lines draw on."""
    want = set()
    for lid, ln in LINES.items():
        if market not in ln.markets:
            continue
        want |= set({'L31': ('HG', 'GC'), 'L32': ('6E', '6J'),
                     'L33': ('BTC',), 'L37': ('6J',),
                     'L45': ('ES', 'RTY'), 'L46': ('RTY',)}.get(lid, ()))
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
            ok = rep.get('wave43') == W43_VERSION and \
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


def load_beside(events_path, yield_path):
    """({kind: dates}, [(date, yield)]) or a stop."""
    if not events_path:
        raise CX.ContextDataError('give --events <the events file>. '
                                  'Nothing was read.')
    events = W34.read_events(events_path)
    short = [k for k in EVENTS_41
             if not events.get(k) or max(events[k]) < EVENTS_TO]
    if short:
        raise CX.ContextDataError(
            'the events file holds no %s day from 2026-06 on: it does not '
            'reach the end of the bars. Nothing was read.'
            % ', '.join(short))
    if not yield_path:
        raise CX.ContextDataError('give --yield <FRED\'s DGS10 file>. '
                                  'Nothing was read.')
    yl = read_yield(yield_path)
    if yl[-1][0] < YIELD_TO:
        raise CX.ContextDataError(
            'the ten-year yield\'s file ends on %s: it does not reach '
            '2026-06. Download it again from FRED. Nothing was read.'
            % yl[-1][0])
    return events, yl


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
    share, g = K42.gates(rd, chain, market, gaps_ok)
    px = K40.Prices(rd)
    rows = []
    for i, r in enumerate(chain):
        d, c = r['session'], r['contract']
        prev = chain[i - 1]['session'] if i else None
        was = px.at(c, prev, T_1600) if prev else None
        p925 = px.at(c, d, T_0925)
        rows.append(dict(
            d=d, prev=prev,
            night=p925 / was - 1.0 if was and p925 else None,
            ret=r['ret']))
    return dict(
        wave43=W43_VERSION, registration=REGISTRATION, part='prices',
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
    """({line: its report}, {line: series}, {line: series with costs
    doubled}) for the lines of ctx's market."""
    lines = collections.OrderedDict()
    series, twice = {}, {}
    for lid, ln in LINES.items():
        if ctx.market not in ln.markets:
            continue
        rows, trades, miss = K42.measure(ctx, LINE_FN[lid](ctx))
        lines[lid] = line_report(lid, rows, trades, miss)
        series[lid] = [[d, round(x, 6)] for d, x, _x2 in rows]
        twice[lid] = [[d, round(x2, 6)] for d, _x, x2 in rows]
    return lines, series, twice


def run_market(path, market, events_path, yield_path, prices_dir,
               gaps_ok=False):
    if market not in MARKETS:
        raise CX.ContextDataError('unknown market %r: one of %s'
                                  % (market, ', '.join(MARKETS)))
    prices = load_prices(prices_dir, market)           # gate 5, first
    events, yl = load_beside(events_path, yield_path)
    rd, chk = W25.read(path, market)
    days, order, chain = S.build(rd)
    share, g = K42.gates(rd, chain, market, gaps_ok)
    if yl[0][0] >= chain[0]['session']:
        raise CX.ContextDataError(
            'the ten-year yield\'s file starts on %s, after the first %s '
            'trading day: download it with its whole history (Max). '
            'Nothing was computed.' % (yl[0][0], market))
    rt = W25.market_costs(market)['rt']
    px = K40.Prices(rd)
    vv = [day_volume(rd, r['contract'], r['session']) for r in chain]
    ctx = Ctx(market, chain, L27.daily_vol(chain), px, rt, events,
              {mk: rep['days'] for mk, rep in prices.items()}, yl, vv)
    hol = K42.holiday_check(ctx)
    lines, series, twice = run_lines(ctx)
    return dict(
        wave43=W43_VERSION, registration=REGISTRATION, part='market',
        market=market, files=len(rd.files),
        bad_lines=rd.bad_lines, stamp_check=chk,
        trading_days=len(chain), first_day=chain[0]['session'],
        last_day=chain[-1]['session'], gaps=[list(x) for x in g],
        break_share=round(share, 6),
        refused_from_gate=len(rd.refused_sessions),
        round_trip=rt, prices_of=sorted(prices),
        full_days=sum(1 for i in range(ctx.n) if ctx.full(i)),
        with_volume=sum(1 for x in vv if x is not None),
        yield_span=[yl[0][0], yl[-1][0]],
        holidays=hol, lines=lines, series=series,
        series_costs_doubled=twice,
        n_pieces=sum(v['pieces'] for v in lines.values()))


# ---------------------------------------------------------------------
# registration 6: the decision
# ---------------------------------------------------------------------
def decide(reps):
    """reps: the three market reports. -> the decision."""
    by = {}
    for r in reps:
        if r.get('wave43') != W43_VERSION or r.get('part') != 'market':
            raise CX.ContextDataError(
                'a report is not a market report of %s' % W43_VERSION)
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
        wave43=W43_VERSION, registration=REGISTRATION, part='decide',
        markets=list(MARKETS), lines=tests, judged_together=len(tests),
        passed=[t['line'] for t in tests if t['passes']])


# ---------------------------------------------------------------------
# text, ledger, command
# ---------------------------------------------------------------------
_h, _n = K42._h, K42._n


def text(rep):
    part = rep.get('part')
    if part == 'decide':
        return text_decide(rep)
    if part == 'prices':
        return '\n'.join((
            '%s   the prices of %s' % (rep['wave43'], rep['market']),
            'files %d   trading days %d (%s to %s)' % (
                rep['files'], rep['trading_days'], rep['first_day'],
                rep['last_day']),
            'gates: bars in the daily break to 2020 %.3f %%;  holes %s' % (
                100 * rep['break_share'],
                'none' if not rep['gaps'] else '%d (read with --gaps-ok)'
                % len(rep['gaps'])),
            'days with a night move: %d' % rep['with_a_night'],
            'Prices only: no line was computed. No order was placed.'))
    hol = rep['holidays']
    L = ['%s   %s' % (rep['wave43'], rep['market']),
         'files %d   trading days %d (%s to %s), %d of them full days, '
         '%d with volume' % (
             rep['files'], rep['trading_days'], rep['first_day'],
             rep['last_day'], rep['full_days'], rep['with_volume']),
         'gates: bars in the daily break to 2020 %.3f %%;  holes %s;  '
         'holidays listed %d, none a full day' % (
             100 * rep['break_share'],
             'none' if not rep['gaps'] else '%d (read with --gaps-ok)'
             % len(rep['gaps']), hol['listed']),
         'round trip %g points   ten-year yield %s to %s   prices of %s' % (
             rep['round_trip'], rep['yield_span'][0], rep['yield_span'][1],
             ', '.join(rep['prices_of']) or 'none')]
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
          'One market alone is reported, never judged: the nineteen '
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
    L = ['%s   THE DECISION' % rep['wave43'],
         'markets: %s' % ', '.join(rep['markets']),
         '',
         'THE NINETEEN LINES, JUDGED TOGETHER (Benjamini-Hochberg at '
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
            if r.get('version') == W43_VERSION]


def read_made(path, part, market):
    return any(r.get('part') == part and r.get('market') == market
               for r in reads(path))


def decision_made(path):
    return any(r.get('part') == 'decide' for r in reads(path))


def record(entry, path):
    doc = W25.ledger_doc(path)
    entry = dict(entry, version=W43_VERSION,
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
        print('\nwave-forty-three decision -> %s' % out)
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
            rep = run_market(argv[0], market, arg('--events'),
                             arg('--yield'), arg('--prices-dir'),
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
    print('\nwave-forty-three report -> %s' % out)
    print('read recorded (%d entries in %s)' % (n, HISTORY_LEDGER))
    return 0


if __name__ == '__main__':
    sys.exit(main())
