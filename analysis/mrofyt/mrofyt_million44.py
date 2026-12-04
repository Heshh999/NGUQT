#!/usr/bin/env python3
"""mrofyt_million44.py - MROF-YT-W44-MILLION-1.0

MROF_YT_WAVE44_MILLION_REGISTRATION.md turned into running code: a
million rules from one frozen menu, found on NQ, with the luck of the
whole menu measured and taken out.

    the menu      67 quantities, each with the time it is known; four
                  states each against its last 250 values; eight states
                  of the calendar; 92 stretches of holding; two sides:
                  1,074,712 rules, none picked by hand
    one number    a trade: its return with the side, less the round
                  trip, over the day's own s, less holding it anyway;
                  kept in 256ths
    luck          300 rotations of the results against the conditions;
                  the best t of each is what luck did; a rule must stand
                  above all but fewer than 15 of them
    the verdict   1,000 trades on NQ, above luck, above zero in eight of
                  the nine full years, in each half and with every cost
                  doubled, and above zero on ES and on RTY

Wave forty-two's and forty-three's tools (unchanged) supply the words
all three registrations share. Sessions from 2026-07-01 are not read.
Read-only; no order is placed.

    python mrofyt_million44.py "<6E minute exports>" --prices 6E
        --out w44_p_6e.json          (add --gaps-ok only where the feed
                                      has no bars for the missing days)
    python mrofyt_million44.py "<NQ minute exports>" --market NQ
        --iv-dir <folder with VXNCLS.csv, VIXCLS.csv, RVXCLS.csv>
        --events events.csv --yield DGS10.csv
        --prices-dir <folder with the w44_p files> --out w44_nq.json
        (the rotations are shared among half the machine's processors,
         eight at most; --workers 1 keeps them in one process)
    python mrofyt_million44.py "<ES minute exports>" --market ES
        (the same files) --rules w44_nq.json --out w44_es.json
    python mrofyt_million44.py --decide w44_nq.json w44_es.json
        w44_rty.json     shows what would be decided on; add --final to
                         decide (once), and --out w44.json to keep it
"""
import bisect
import collections
import concurrent.futures
import datetime
import heapq
import itertools
import json
import math
import multiprocessing
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import mrofyt_context as CX          # noqa: E402
import mrofyt_screen15 as S          # noqa: E402
import mrofyt_confirm25 as W25       # noqa: E402
import mrofyt_levels27 as L27        # noqa: E402
import mrofyt_markets28 as W28       # noqa: E402
import mrofyt_range34 as W34         # noqa: E402
import mrofyt_clock40 as K40         # noqa: E402
import mrofyt_fifty42 as K42         # noqa: E402
import mrofyt_fifty43 as K43         # noqa: E402

W44_VERSION = 'MROF-YT-W44-MILLION-1.0'
REGISTRATION = 'MROF_YT_WAVE44_MILLION_REGISTRATION.md'
HISTORY_LEDGER = W25.HISTORY_LEDGER

MARKETS = ('NQ', 'ES', 'RTY')
FOUND_ON = 'NQ'
INDEX = K42.INDEX                     # NQ: VXNCLS, ES: VIXCLS, RTY: RVXCLS
OTHERS = ('6E', '6J', 'GC', 'HG', 'CL', 'BTC')
PRICES_FILE = 'w44_p_%s.json'

# clock times, in minutes from midnight New York time of the session's
# day; negative on the evening before
EVE = K42.EVE_1805                    # 18:05 of the evening before
T_0300, T_0825, T_0925, T_0930 = 180, 505, 565, 570
T_1030, T_1500, T_1600 = 630, 900, 960
GRID = tuple(range(570, 961, 30))     # 09:30, 10:00, ... 16:00
NIGHT_FROM, NIGHT_TO = -360, 565      # bars from 18:00 to 09:24

HIST = 250                            # the last 250
HALF_K, QUARTER_K = 126, 188          # of the 250
MEAN_N = 20                           # days or file values of a mean
HIGH_N = 20                           # dd: the highest of 20 days
RET_N = (5, 20, 60)
QUANTUM, X_MAX = 256, 4095            # x in 256ths, held within 4095
MIN_TRADES = 1000                     # an eligible rule
N_ROT, ROT_EDGE, BEAT = 300, 20, 15   # the rotations
YEARS = tuple(str(y) for y in range(2017, 2026))
YEARS_UP = 8
CENSUS = (2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0)
TOP_N = 50
EVENT_KINDS = K42.EVENT_KINDS         # FOMC, CPI, NFP
YIELD_TO = K43.YIELD_TO               # gate 5

_date, _ymd = K42._date, K42._ymd


def hhmm(T):
    return '%02d%02d' % divmod(T, 60)


# ---------------------------------------------------------------------
# registration 3: the menu
# ---------------------------------------------------------------------
E_NAMES = ('r1', 'r5', 'r20', 'r60', 'dd', 'absr', 's', 'day1', 'first1',
           'last1', 'rng1', 'loc1', 'vol1', 'night1', 'mtd', 'iv', 'div',
           'ivt', 'ivr', 'ivx') + tuple('o' + m for m in OTHERS) + ('after',)
M_NAMES = ('night', 'part1', 'part2', 'pre', 'nrng') + tuple(
    'n' + m for m in OTHERS) + ('dy1', 'ytr')
INTRA = (('m', (600, 630, 660, 720, 780, 840, 900)),
         ('h', (660, 720, 780, 840, 900)),
         ('c', (600, 660, 720, 780, 840, 900)),
         ('g', (630, 720, 840)), ('k', (630, 720, 840)),
         ('w', (630, 720, 840)))
KNOWN = collections.OrderedDict(      # quantity -> the time it is known
    [(nm, EVE) for nm in E_NAMES] + [(nm, T_0925) for nm in M_NAMES] +
    [(p + hhmm(T), T) for p, ts in INTRA for T in ts])
STATES = ('A', 'B', 'NL', 'NH')
LOOSE = ('NL', 'NH')
CAL = ('notMon', 'notTue', 'notWed', 'notThu', 'notFri', 'notEvent',
       'firstHalf', 'secondHalf')
CAL_NOT = CAL[:6]
STRETCHES = tuple(itertools.combinations(GRID, 2)) + ((EVE, T_0930),)
SIDES = (1, -1)


def conditions():
    """Every condition of the menu, in the registration's order. A term
    is (quantity, state), or (calendar state, '')."""
    names = list(KNOWN)
    out = [((q, st),) for q in names for st in STATES]
    out += [((c, ''),) for c in CAL]
    out += [((a, sa), (b, sb)) for a, b in itertools.combinations(names, 2)
            for sa in LOOSE for sb in LOOSE]
    out += [((c, ''), (q, st)) for c in CAL_NOT for q in names
            for st in LOOSE]
    return out


_ORDER = {nm: k for k, nm in enumerate(KNOWN)}


def is_condition(cond):
    """Whether a tuple of terms is one of the menu's conditions, as
    conditions() writes it."""
    if len(cond) == 1:
        nm, st = cond[0]
        return (st == '' and nm in CAL) or (nm in KNOWN and st in STATES)
    if len(cond) != 2:
        return False
    (a, sa), (b, sb) = cond
    if b not in KNOWN or sb not in LOOSE:
        return False
    if sa == '':
        return a in CAL_NOT
    return a in KNOWN and sa in LOOSE and _ORDER[a] < _ORDER[b]


def known(cond):
    """The time by which every quantity of a condition is known; the
    calendar is known the evening before."""
    return max(KNOWN.get(nm, EVE) for nm, _st in cond)


def allowed(cond, stretch):
    """A stretch of the clock from a time at or after that; the evening
    stretch only when everything is known the evening before."""
    return known(cond) <= stretch[0]


def count_rules():
    conds = conditions()
    return len(SIDES) * sum(1 for c in conds for st in STRETCHES
                            if allowed(c, st))


def term_id(term):
    return term[0] if term[1] == '' else '%s.%s' % term


def stretch_id(stretch):
    a, b = stretch
    return '%s-%s' % ('eve' if a == EVE else hhmm(a), hhmm(b))


def rule_id(cond, stretch, side):
    return '%s@%s:%s' % ('+'.join(term_id(t) for t in cond),
                         stretch_id(stretch), 'L' if side > 0 else 'S')


def parse_rule(rid):
    """(condition, stretch, side) of a rule's name, or a stop."""
    try:
        cs, rest = rid.split('@')
        ss, sd = rest.split(':')
        cond = tuple((t.split('.')[0], t.split('.')[1]) if '.' in t
                     else (t, '') for t in cs.split('+'))
        a, b = ss.split('-')
        stretch = (EVE if a == 'eve' else int(a[:2]) * 60 + int(a[2:]),
                   int(b[:2]) * 60 + int(b[2:]))
        side = {'L': 1, 'S': -1}[sd]
        ok = stretch in STRETCHES and is_condition(cond) and \
            allowed(cond, stretch) and rule_id(cond, stretch, side) == rid
    except (ValueError, KeyError, IndexError, TypeError, AttributeError):
        ok = False
    if not ok:
        raise CX.ContextDataError('%r is no rule of the menu' % (rid,))
    return cond, stretch, side


# ---------------------------------------------------------------------
# registration 2 and 3.1: one market and its quantities
# ---------------------------------------------------------------------
class Ctx(K42.Ctx):
    """Wave forty-two's market; a price at any clock time on demand."""

    def __init__(self, market, chain, vol, px, rt, events=None, sig=None):
        K42.Ctx.__init__(self, market, chain, vol, px, rt, None, None,
                         None, events, sig)
        self.px = px

    def P(self, i, m):
        t = self.today[i]
        if m not in t:
            t[m] = self.px.at(self.con[i], self.ses[i], m)
        return t[m]


def day_scan(rd, contract, session, upto):
    """{T: (H, Lo, V)}: the highest and lowest one-minute close and the
    volume of the bars that start from 09:30 to one minute before T."""
    st = rd.days.get((contract, session))
    if st is None:
        return {}
    bars, vols = st['bars'], st.get('vols') or []
    rows = []
    for k in range(len(bars) // 4):
        m = int(bars[4 * k] // 60)
        if T_0930 <= m < T_1600:
            rows.append((m, bars[4 * k + 3], vols[k] if k < len(vols) else 0))
    out = {}
    for T in upto:
        sel = [(c, v) for m, c, v in rows if m < T]
        if sel:
            out[T] = (max(c for c, _v in sel), min(c for c, _v in sel),
                      float(sum(v for _c, v in sel)))
    return out


def night_scan(px, contract, session):
    """(highest, lowest) one-minute close of the session's bars that
    start from 18:00 of the evening before to 09:24, or None."""
    mp = px.minutes(contract, session)
    v = [c for m, c in (mp or {}).items() if NIGHT_FROM <= m < NIGHT_TO]
    return (max(v), min(v)) if v else None


def trailing_mean(vals, n=MEAN_N):
    """[the mean of the n earlier values that exist, or None]."""
    out, hist = [], []
    for v in vals:
        out.append(S.mean(hist[-n:]) if len(hist) >= n else None)
        if v is not None:
            hist.append(v)
    return out


def _over(a, b):
    return a / b - 1.0 if a and b else None


def file_means(rows, n=MEAN_N):
    """{date: the mean of the n values before it in its file}."""
    v = [x for _d, x in rows]
    return {rows[k][0]: S.mean(v[k - n:k]) for k in range(n, len(rows))}


def quantities(ctx, rd, iv, yl):
    """{name: [its value on each trading day, or None]}: the 67
    quantities of the registration, each from what is known by its
    time."""
    n, ses, con, chain = ctx.n, ctx.ses, ctx.con, ctx.chain
    P, Q = ctx.P, ctx.Q
    out = {nm: [None] * n for nm in KNOWN}
    ret = [r['ret'] for r in chain]
    sv = [ctx.vol.get(d) for d in ses]
    L = K43.levels([{'ret': r} for r in ret])
    times = sorted({T for p, ts in INTRA if p in 'gkw' for T in ts} |
                   {T_1600})
    scans = [day_scan(rd, con[i], ses[i], times) for i in range(n)]
    V = {T: [scans[i][T][2] if T in scans[i] else None for i in range(n)]
         for T in times}
    Vm = {T: trailing_mean(V[T]) for T in times}
    night = [_over(P(i, T_0925), Q(i, T_1600)) if i else None
             for i in range(n)]
    own = iv.get(INDEX[ctx.market], [])
    ival, ibef, imean = dict(own), K42.iv_before(own), file_means(own)
    three = [dict(iv.get(nm, [])) for nm in sorted(set(INDEX.values()))]
    yval, ymean = dict(yl), file_means(yl)
    ychg = dict(K43.yield_changes(yl))
    other = {mk: {r['d']: r for r in ctx.sig.get(mk, ())} for mk in OTHERS}
    month_end = None                  # last day of the month before i-1's
    for i in range(n):
        j = i - 1
        o = P(i, T_0930)
        # ---- known the evening before ----------------------------------
        if j >= 0:
            d1 = ses[j]
            if j >= 1 and ses[j][:6] != ses[j - 1][:6]:
                month_end = j - 1
            out['r1'][i] = ret[j]
            for nm, k in zip(('r5', 'r20', 'r60'), RET_N):
                if j - k >= 0:
                    out[nm][i] = L[j] / L[j - k] - 1.0
            if j - HIGH_N + 1 >= 0:
                out['dd'][i] = L[j] / max(L[j - HIGH_N + 1:j + 1]) - 1.0
            if ret[j] is not None and sv[j]:
                out['absr'][i] = abs(ret[j]) / sv[j]
            out['day1'][i] = _over(P(j, T_1600), P(j, T_0930))
            out['first1'][i] = _over(P(j, T_1030), P(j, T_0930))
            out['last1'][i] = _over(P(j, T_1600), P(j, T_1500))
            sc = scans[j].get(T_1600)
            if sc and P(j, T_0930):
                hi, lo, _v = sc
                out['rng1'][i] = (hi - lo) / P(j, T_0930)
                if hi > lo and P(j, T_1600):
                    out['loc1'][i] = (P(j, T_1600) - lo) / (hi - lo)
            if V[T_1600][j] is not None and Vm[T_1600][j]:
                out['vol1'][i] = V[T_1600][j] / Vm[T_1600][j]
            out['night1'][i] = night[j]
            if month_end is not None:
                out['mtd'][i] = L[j] / L[month_end] - 1.0
            if d1 in ival:
                out['iv'][i] = ival[d1]
                if d1 in ibef:
                    out['div'][i] = math.log(ival[d1] / ibef[d1])
                if imean.get(d1):
                    out['ivt'][i] = ival[d1] / imean[d1]
                if sv[i]:
                    out['ivr'][i] = ival[d1] / sv[i]
                if all(d1 in x for x in three):
                    out['ivx'][i] = ival[d1] / S.mean([x[d1] for x in three])
            for mk in OTHERS:
                r = other[mk].get(d1)
                if r is not None:
                    out['o' + mk][i] = r.get('ret')
            out['after'][i] = _over(P(i, EVE), Q(i, T_1600))
            # ---- known by 09:25 ----------------------------------------
            out['night'][i] = night[i]
            for mk in OTHERS:
                out['n' + mk][i] = K42._of_other(ctx, mk, i, 'night')
            out['dy1'][i] = ychg.get(d1)
            if d1 in ymean:
                out['ytr'][i] = yval[d1] - ymean[d1]
        out['s'][i] = sv[i]
        out['part1'][i] = _over(P(i, T_0300), P(i, EVE))
        out['part2'][i] = _over(P(i, T_0925), P(i, T_0300))
        out['pre'][i] = _over(P(i, T_0925), P(i, T_0825))
        ns = night_scan(ctx.px, con[i], ses[i])
        if ns and P(i, T_0925):
            out['nrng'][i] = (ns[0] - ns[1]) / P(i, T_0925)
        # ---- known at a clock time -------------------------------------
        for p, ts in INTRA:
            for T in ts:
                nm = p + hhmm(T)
                if p == 'm':
                    out[nm][i] = _over(P(i, T), o)
                elif p == 'h':
                    out[nm][i] = _over(P(i, T), P(i, T - 60))
                elif p == 'c':
                    out[nm][i] = _over(P(i, T), Q(i, T_1600)) if i else None
                else:
                    sc = scans[i].get(T)
                    if not sc:
                        continue
                    hi, lo, v = sc
                    if p == 'g' and o:
                        out[nm][i] = (hi - lo) / o
                    elif p == 'k' and hi > lo and P(i, T):
                        out[nm][i] = (P(i, T) - lo) / (hi - lo)
                    elif p == 'w' and Vm[T][i]:
                        out[nm][i] = v / Vm[T][i]
    return out


def states_of(vals):
    """{state: the days on which the quantity is in it}, each day
    against the last 250 values before it."""
    out = dict.fromkeys(STATES, 0)
    win, srt = collections.deque(), []
    for i, v in enumerate(vals):
        if v is None:
            continue
        if len(win) == HIST:
            less = bisect.bisect_left(srt, v)
            more = HIST - bisect.bisect_right(srt, v)
            bit = 1 << i
            if less >= HALF_K:
                out['A'] |= bit
            if more >= HALF_K:
                out['B'] |= bit
            if more < QUARTER_K:
                out['NL'] |= bit
            if less < QUARTER_K:
                out['NH'] |= bit
            del srt[bisect.bisect_left(srt, win.popleft())]
        win.append(v)
        bisect.insort(srt, v)
    return out


def calendar(ctx):
    """{calendar state: the days on which it holds}."""
    ev = ctx.events_of(EVENT_KINDS)
    out = dict.fromkeys(CAL, 0)
    for i, d in enumerate(ctx.ses):
        bit, wd = 1 << i, _date(d).weekday()
        for k in range(5):
            if wd != k:
                out[CAL[k]] |= bit
        if d not in ev:
            out['notEvent'] |= bit
        out['firstHalf' if int(d[6:]) <= 15 else 'secondHalf'] |= bit
    return out


def keep(x):
    """x in 256ths: the nearest, a half going up, held within 4095."""
    return max(-X_MAX, min(X_MAX, int(math.floor(x * QUANTUM + 0.5))))


class Board(object):
    """One market's menu on its own days."""

    def __init__(self, ctx, rd, iv, yl):
        self.ctx, self.n = ctx, ctx.n
        self.vals = quantities(ctx, rd, iv, yl)
        self.st = {nm: states_of(v) for nm, v in self.vals.items()}
        self.cal = calendar(ctx)
        self._out = {}

    def mask(self, cond):
        m = (1 << self.n) - 1
        for nm, st in cond:
            m &= self.cal[nm] if st == '' else self.st[nm][st]
        return m

    def outcome(self, stretch, side, times=1):
        """[x of the stretch on each day in 256ths, or None]: full days
        with a return and an s; `times` multiplies the cost."""
        key = (stretch, side, times)
        if key not in self._out:
            ctx, kind = self.ctx, K42.clock(*stretch)
            bench = ctx.bench(kind)
            v = []
            for i, d in enumerate(ctx.ses):
                r = ctx.ret(kind, i) if ctx.full(i) else None
                s = ctx.vol.get(d)
                if r is None or not s:
                    v.append(None)
                    continue
                g, first = r
                v.append(keep((side * g - times * ctx.rt / first) / s -
                              side * bench[S.half_of(d)]))
            self._out[key] = v
        return self._out[key]


# ---------------------------------------------------------------------
# registration 4 and 5: a rule's t, by bit planes, and the rotations
# ---------------------------------------------------------------------
def t_of(n, s, q):
    """The mean over its standard error, from the count, the sum and the
    sum of squares; None without two trades or without spread."""
    if n < 2:
        return None
    v = (q - s * s / float(n)) * n / (n - 1.0)
    return s / math.sqrt(v) if v > 0 else None


def planes_of(vals):
    """vals: [x in 256ths or None] -> (the days that have one, planes of
    the positive sizes, of the negative sizes, of the squares); a plane
    is (its weight, the days whose value has that bit)."""
    valid = 0
    pos, neg, sq = [0] * 12, [0] * 12, [0] * 24
    for i, x in enumerate(vals):
        if x is None:
            continue
        bit = 1 << i
        valid |= bit
        a, tgt = (x, pos) if x > 0 else (-x, neg)
        b = 0
        while a:
            if a & 1:
                tgt[b] |= bit
            a >>= 1
            b += 1
        a, b = x * x, 0
        while a:
            if a & 1:
                sq[b] |= bit
            a >>= 1
            b += 1

    def trim(p):
        return tuple((1 << b, v) for b, v in enumerate(p) if v)
    return valid, trim(pos), trim(neg), trim(sq)


def sums(m, planes):
    """(n, S, Q) of the days of m under one side's planes."""
    valid, pos, neg, sq = planes
    s = q = 0
    for w, p in pos:
        s += w * (m & p).bit_count()
    for w, p in neg:
        s -= w * (m & p).bit_count()
    for w, p in sq:
        q += w * (m & p).bit_count()
    return (m & valid).bit_count(), s, q


def rotate(planes, k, n):
    """The planes with each day's results moved k days on, round from
    the last day to the first."""
    full = (1 << n) - 1

    def rot(p):
        return ((p << k) | (p >> (n - k))) & full

    def side(pl):
        return tuple(tuple((w, rot(p)) for w, p in grp) for grp in pl)
    return [(rot(valid), tuple(side(pl) for pl in sides))
            for valid, sides in planes]


def offset(j, n):
    return ROT_EDGE + (j * (n - 2 * ROT_EDGE)) // N_ROT


def sweep(masks, elig, planes, level=None):
    """The largest t over the eligible rules and the census of them,
    under the given planes. With a level: also every rule above it and
    the TOP_N best, each as (t, condition, stretch, side)."""
    best, counts = float('-inf'), [0] * len(CENSUS)
    above, top = [], []
    sqrt, c0 = math.sqrt, CENSUS[0]
    for si, (valid, sides) in enumerate(planes):
        for ci in elig[si]:
            m = masks[ci]
            k = (m & valid).bit_count()
            if k < 2:
                continue
            for sd, (pos, neg, sq) in enumerate(sides):
                s = 0
                for w, p in pos:
                    s += w * (m & p).bit_count()
                for w, p in neg:
                    s -= w * (m & p).bit_count()
                if s <= 0 < best and level is None:
                    continue              # not the best and never counted
                q = 0
                for w, p in sq:
                    q += w * (m & p).bit_count()
                v = (q - s * s / float(k)) * k / (k - 1.0)
                if v <= 0:
                    continue
                t = s / sqrt(v)
                if t > best:
                    best = t
                if t > c0:
                    for z, thr in enumerate(CENSUS):
                        if t > thr:
                            counts[z] += 1
                        else:
                            break
                if level is not None:
                    if t > level:
                        above.append((t, ci, si, sd))
                    if len(top) < TOP_N:
                        heapq.heappush(top, (t, ci, si, sd))
                    elif t > top[0][0]:
                        heapq.heapreplace(top, (t, ci, si, sd))
    return best, counts, above, sorted(top, reverse=True)


_POOL = {}


def _pool_init(masks, elig, planes, n):
    _POOL.update(masks=masks, elig=elig, planes=planes, n=n)


def _pool_rot(k):
    """One rotation's best and census, in a worker."""
    return sweep(_POOL['masks'], _POOL['elig'],
                 rotate(_POOL['planes'], k, _POOL['n']))[:2]


def default_workers(cpus):
    """Half the machine's processors, eight at most."""
    return max(1, min(8, (cpus or 1) // 2))


def luck_bests(masks, elig, planes, n, progress=None, workers=1):
    """[(the best t, the census counts)] of each rotation, in order.
    With more than one worker the rotations are shared among processes:
    each is the same arithmetic on the same numbers, and whatever a
    failed pool leaves undone is done here."""
    ks = [offset(j, n) for j in range(N_ROT)]
    out = []
    if workers > 1:
        try:
            with concurrent.futures.ProcessPoolExecutor(
                    workers, mp_context=multiprocessing.get_context('spawn'),
                    initializer=_pool_init,
                    initargs=(masks, elig, planes, n)) as ex:
                for r in ex.map(_pool_rot, ks):
                    if progress:
                        progress(len(out))
                    out.append((r[0], list(r[1])))
        except Exception as exc:          # the pool, never the arithmetic
            sys.stderr.write('  the %d workers stopped (%s: %s); going on '
                             'in one process\n' % (
                                 workers, type(exc).__name__, exc))
            sys.stderr.flush()
    for j in range(len(out), N_ROT):
        if progress:
            progress(j)
        out.append(sweep(masks, elig, rotate(planes, ks[j], n))[:2])
    return out


def detail(board, cond, stretch, side):
    """A rule on one market, worked out day by day."""
    ctx = board.ctx
    m = board.mask(cond)
    x1 = board.outcome(stretch, side)
    x2 = board.outcome(stretch, side, 2)
    days = [i for i in range(board.n) if m >> i & 1 and x1[i] is not None]
    n = len(days)
    s1 = sum(x1[i] for i in days)
    halves = {}
    for h in S.HALVES:
        v = [x1[i] for i in days if S.half_of(ctx.ses[i]) == h]
        halves[h] = sum(v) / float(len(v)) / QUANTUM if v else None
    years = collections.OrderedDict()
    for i in days:
        y = ctx.ses[i][:4]
        years[y] = years.get(y, 0) + x1[i]
    up = sum(1 for y in YEARS if years.get(y, 0) > 0)
    mean2 = sum(x2[i] for i in days) / float(n) / QUANTUM if n else None
    return dict(
        rule=rule_id(cond, stretch, side), trades=n,
        mean=s1 / float(n) / QUANTUM if n else None,
        t=t_of(n, s1, sum(x1[i] * x1[i] for i in days)),
        halves=halves,
        years=collections.OrderedDict(
            (y, round(v / float(QUANTUM), 4)) for y, v in years.items()),
        years_up=up, mean_costs_doubled=mean2,
        eligible=n >= MIN_TRADES, years_ok=up >= YEARS_UP,
        halves_ok=all(halves[h] is not None and halves[h] > 0
                      for h in S.HALVES),
        doubled_ok=mean2 is not None and mean2 > 0)


def find(board, progress=None, workers=1):
    """Registration 5 on the market the rules are found on: the menu,
    the rotations, the level a rule needs, the census, every rule above
    the level and the fifty best."""
    n = board.n
    conds = conditions()
    masks = [board.mask(c) for c in conds]
    kn = [known(c) for c in conds]
    planes, elig = [], []
    n_rules = n_elig = 0
    for st in STRETCHES:
        sides = tuple(planes_of(board.outcome(st, sd)) for sd in SIDES)
        valid = sides[0][0]
        planes.append((valid, tuple(pl[1:] for pl in sides)))
        idx = [ci for ci in range(len(conds)) if kn[ci] <= st[0]]
        e = [ci for ci in idx
             if (masks[ci] & valid).bit_count() >= MIN_TRADES]
        n_rules += len(SIDES) * len(idx)
        n_elig += len(SIDES) * len(e)
        elig.append(e)
    rot = luck_bests(masks, elig, planes, n, progress, workers)
    bests, luck = [b for b, _c in rot], [c for _b, c in rot]
    level = sorted(bests, reverse=True)[BEAT - 1]
    best, cnt, above, top = sweep(masks, elig, planes, level)

    def named(rows):
        return [detail(board, conds[ci], STRETCHES[si], SIDES[sd])
                for _t, ci, si, sd in rows]
    census = [dict(t=thr, rules=cnt[z],
                   luck_mean=round(S.mean([c[z] for c in luck]), 3),
                   luck_max=max(c[z] for c in luck))
              for z, thr in enumerate(CENSUS)]
    return dict(
        menu=dict(quantities=len(KNOWN), conditions=len(conds),
                  rules=n_rules, eligible=n_elig),
        luck=dict(rotations=N_ROT, offsets=[offset(j, n) for j in
                                            range(N_ROT)],
                  bests=[round(b, 6) for b in bests],
                  level=round(level, 6)),
        best_t=round(best, 6), census=census,
        beats=named(sorted(above, reverse=True)), top=named(top))


# ---------------------------------------------------------------------
# registration 6: the files beside, and the prices of another market
# ---------------------------------------------------------------------
def load_prices(folder):
    """{market: its prices report} for the six, or a stop."""
    out, missing = {}, []
    for mk in OTHERS:
        f = os.path.join(folder or '', PRICES_FILE % mk.lower())
        try:
            with open(f) as fh:
                rep = json.load(fh)
            ok = rep.get('wave44') == W44_VERSION and \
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


def load_beside(iv_dir, events_path, yield_path):
    """({series: [(date, value)]}, {kind: dates}, [(date, yield)]) or a
    stop."""
    iv, events = K42.load_beside(iv_dir, events_path)
    if not yield_path:
        raise CX.ContextDataError('give --yield <FRED\'s DGS10 file>. '
                                  'Nothing was read.')
    yl = K43.read_yield(yield_path)
    if yl[-1][0] < YIELD_TO:
        raise CX.ContextDataError(
            'the ten-year yield\'s file ends on %s: it does not reach '
            '2026-06. Download it again from FRED. Nothing was read.'
            % yl[-1][0])
    return iv, events, yl


def run_prices(path, market, gaps_ok=False):
    if market not in OTHERS:
        raise CX.ContextDataError('unknown market %r: one of %s'
                                  % (market, ', '.join(OTHERS)))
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
        wave44=W44_VERSION, registration=REGISTRATION, part='prices',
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
def board_of(path, market, iv_dir, events_path, yield_path, prices_dir,
             gaps_ok=False):
    """(the market's board, what its report says of the files)."""
    prices = load_prices(prices_dir)                   # gate 5, first
    iv, events, yl = load_beside(iv_dir, events_path, yield_path)
    rd, chk = W25.read(path, market)
    _days, _order, chain = S.build(rd)
    share, g = K42.gates(rd, chain, market, gaps_ok)
    if yl[0][0] >= chain[0]['session']:
        raise CX.ContextDataError(
            'the ten-year yield\'s file starts on %s: it holds no value '
            'before the first %s trading day (%s). Download it with its '
            'whole history (Max). Nothing was computed.'
            % (yl[0][0], market, chain[0]['session']))
    rt = W25.market_costs(market)['rt']
    ctx = Ctx(market, chain, L27.daily_vol(chain), K40.Prices(rd), rt,
              events, {mk: rep['days'] for mk, rep in prices.items()})
    hol = K42.holiday_check(ctx)
    board = Board(ctx, rd, iv, yl)
    head = dict(
        wave44=W44_VERSION, registration=REGISTRATION, part='market',
        market=market, index=INDEX[market], files=len(rd.files),
        bad_lines=rd.bad_lines, stamp_check=chk,
        trading_days=len(chain), first_day=chain[0]['session'],
        last_day=chain[-1]['session'], gaps=[list(x) for x in g],
        break_share=round(share, 6),
        refused_from_gate=len(rd.refused_sessions), round_trip=rt,
        full_days=sum(1 for i in range(ctx.n) if ctx.full(i)),
        yield_span=[yl[0][0], yl[-1][0]], holidays=hol,
        with_state={nm: (st['NL'] | st['NH']).bit_count()
                    for nm, st in board.st.items()})
    return board, head


def run_found(path, iv_dir, events_path, yield_path, prices_dir,
              gaps_ok=False, progress=None, workers=1):
    """NQ: the menu, the rotations, the census, what stands above luck
    and the fifty best."""
    board, rep = board_of(path, FOUND_ON, iv_dir, events_path, yield_path,
                          prices_dir, gaps_ok)
    rep.update(find(board, progress, workers))
    return rep


def named_rules(found):
    """The rules a confirming market computes: those above luck, then
    the fifty best, each once."""
    out = []
    for d in found.get('beats', []) + found.get('top', []):
        if d['rule'] not in out:
            out.append(d['rule'])
    return out


def run_confirm(path, market, found, iv_dir, events_path, yield_path,
                prices_dir, gaps_ok=False):
    """ES or RTY: the rules NQ's report names, on this market's own
    bars."""
    if market not in MARKETS or market == FOUND_ON:
        raise CX.ContextDataError('a confirming market is ES or RTY')
    if found.get('wave44') != W44_VERSION or found.get('part') != \
            'market' or found.get('market') != FOUND_ON:
        raise CX.ContextDataError(
            '--rules must be the %s report of %s. Nothing was read.'
            % (FOUND_ON, W44_VERSION))
    rules = [(rid, parse_rule(rid)) for rid in named_rules(found)]
    board, rep = board_of(path, market, iv_dir, events_path, yield_path,
                          prices_dir, gaps_ok)
    out = collections.OrderedDict()
    for rid, (cond, stretch, side) in rules:
        d = detail(board, cond, stretch, side)
        out[rid] = dict(trades=d['trades'], mean=d['mean'], t=d['t'])
    rep.update(rules=out, n_rules=len(out))
    return rep


# ---------------------------------------------------------------------
# registration 7: the decision
# ---------------------------------------------------------------------
def decide(reps):
    """reps: the three market reports. -> the decision."""
    by = {}
    for r in reps:
        if r.get('wave44') != W44_VERSION or r.get('part') != 'market':
            raise CX.ContextDataError(
                'a report is not a market report of %s' % W44_VERSION)
        if r['market'] in by:
            raise CX.ContextDataError('two reports of %s' % r['market'])
        by[r['market']] = r
    lack = [mk for mk in MARKETS if mk not in by]
    if lack:
        raise CX.ContextDataError(
            'the decision needs the three markets; %s is not given'
            % ', '.join(lack))
    found = by[FOUND_ON]

    def judged(d, beats):
        row = dict(d, beats_luck=beats, other={})
        ok = beats and d['eligible'] and d['years_ok'] and \
            d['halves_ok'] and d['doubled_ok']
        for mk in MARKETS:
            if mk == FOUND_ON:
                continue
            o = by[mk]['rules'].get(d['rule'])
            mean = o['mean'] if o else None
            row['other'][mk] = mean
            ok = ok and mean is not None and mean > 0
        row['passes'] = bool(ok)
        return row
    beats = [judged(d, True) for d in found['beats']]
    names = {d['rule'] for d in found['beats']}
    top = [judged(d, d['rule'] in names) for d in found['top']]
    return dict(
        wave44=W44_VERSION, registration=REGISTRATION, part='decide',
        markets=list(MARKETS), menu=found['menu'],
        level=found['luck']['level'], best_t=found['best_t'],
        census=found['census'], beats=beats, top=top,
        passed=[d['rule'] for d in beats if d['passes']])


# ---------------------------------------------------------------------
# text, ledger, command
# ---------------------------------------------------------------------
def _h(x, fmt='%+7.2f'):
    """A mean in hundredths of s."""
    return '    n/a' if x is None else fmt % (100.0 * x)


def _rule_line(d, other=None):
    line = '  %7d  %s  %s  %s  %s      %d of %d    %s' % (
        d['trades'], _h(d['mean']),
        '  n/a' if d['t'] is None else '%+5.2f' % d['t'],
        _h(d['halves']['H1']), _h(d['halves']['H2']), d['years_up'],
        len(YEARS), _h(d['mean_costs_doubled']))
    if other is not None:
        line += '  %s  %s' % (_h(other.get('ES')), _h(other.get('RTY')))
    return line + '   ' + d['rule']


RULE_HEAD = ('   trades   mean x      t   first h  second h  years up  '
             'costs x2')


def _census_lines(census):
    L = ['  t above   rules on NQ   by luck: mean   most']
    for c in census:
        L.append('  %7.1f   %11d   %13.1f   %4d' % (
            c['t'], c['rules'], c['luck_mean'], c['luck_max']))
    return L


def text(rep):
    part = rep.get('part')
    if part == 'decide':
        return text_decide(rep)
    if part == 'prices':
        return '\n'.join((
            '%s   the prices of %s' % (rep['wave44'], rep['market']),
            'files %d   trading days %d (%s to %s)' % (
                rep['files'], rep['trading_days'], rep['first_day'],
                rep['last_day']),
            'gates: bars in the daily break to 2020 %.3f %%;  holes %s' % (
                100 * rep['break_share'],
                'none' if not rep['gaps'] else '%d (read with --gaps-ok)'
                % len(rep['gaps'])),
            'days with a night move: %d' % rep['with_a_night'],
            'Prices only: no rule was computed. No order was placed.'))
    hol = rep['holidays']
    L = ['%s   %s (index %s)' % (rep['wave44'], rep['market'],
                                 rep['index']),
         'files %d   trading days %d (%s to %s), %d of them full days' % (
             rep['files'], rep['trading_days'], rep['first_day'],
             rep['last_day'], rep['full_days']),
         'gates: bars in the daily break to 2020 %.3f %%;  holes %s;  '
         'holidays listed %d, none a full day' % (
             100 * rep['break_share'],
             'none' if not rep['gaps'] else '%d (read with --gaps-ok)'
             % len(rep['gaps']), hol['listed']),
         'round trip %g points   ten-year yield %s to %s' % (
             rep['round_trip'], rep['yield_span'][0], rep['yield_span'][1])]
    if 'menu' not in rep:
        L += ['',
              'The rules NQ\'s report names, on %s\'s own bars: %d. '
              'Reported, never judged alone.' % (rep['market'],
                                                 rep['n_rules']),
              'rules with a trade %d;  above zero %d' % (
                  sum(1 for v in rep['rules'].values() if v['trades']),
                  sum(1 for v in rep['rules'].values()
                      if v['mean'] is not None and v['mean'] > 0)),
              'Minute bars, costs charged; not P&L. No order was placed.']
        return '\n'.join(L)
    menu, luck = rep['menu'], rep['luck']
    bs = sorted(luck['bests'])
    L += ['',
          'THE MENU: %d quantities, %d conditions, %d rules; %d of them '
          'eligible (%d trades or more).' % (
              menu['quantities'], menu['conditions'], menu['rules'],
              menu['eligible'], MIN_TRADES),
          'LUCK: %d rotations. The best t that luck did: lowest %.2f, '
          'middle %.2f, highest %.2f.' % (
              luck['rotations'], bs[0], bs[len(bs) // 2], bs[-1]),
          'A rule needs a t above %.2f (fewer than %d rotations at or '
          'above it).' % (luck['level'], BEAT),
          'The best rule on NQ: t %.2f.   Rules above the level: %d.' % (
              rep['best_t'], len(rep['beats'])),
          '',
          'THE CENSUS (eligible rules; one market alone is reported, the '
          'verdict is --decide\'s)'] + _census_lines(rep['census'])
    L += ['', 'THE BEST ON NQ (x in hundredths of the day\'s own s: after '
          'costs and over holding it anyway)', RULE_HEAD + '   rule']
    L += [_rule_line(d) for d in rep['top'][:20]]
    L.append('Minute bars, costs charged; not P&L. No order was placed.')
    return '\n'.join(L)


def text_decide(rep):
    menu = rep['menu']
    L = ['%s   THE DECISION' % rep['wave44'],
         'markets: %s' % ', '.join(rep['markets']),
         '',
         '%d rules, %d of them eligible. A rule needed a t above %.2f on '
         'NQ; the best showed %.2f.' % (
             menu['rules'], menu['eligible'], rep['level'], rep['best_t']),
         'Rules above luck: %d.   PASSED: %d.' % (
             len(rep['beats']), len(rep['passed'])),
         '',
         'THE CENSUS'] + _census_lines(rep['census'])
    head = RULE_HEAD + '       ES      RTY   rule'
    if rep['beats']:
        L += ['', 'ABOVE LUCK (the first 30 by t; PASSED ones are marked)',
              head]
        for d in rep['beats'][:30]:
            L.append(_rule_line(d, d['other']) +
                     ('   PASSED' if d['passes'] else ''))
    L += ['', 'THE BEST ON NQ, reported beside (the first 20)', head]
    L += [_rule_line(d, d['other']) for d in rep['top'][:20]]
    L += ['',
          'PASSED: %s' % (', '.join(rep['passed'][:30]) or 'nothing') + (
              ' and %d more' % (len(rep['passed']) - 30)
              if len(rep['passed']) > 30 else ''),
          'A rule that passed is looked at once more on the sessions from '
          '2026-07-01 to 2026-11-13, then tracked forward with no orders. '
          'A rule that did not is dropped.',
          'x is in hundredths of a day\'s own s. Minute bars, costs '
          'charged; not P&L. No order was placed.']
    return '\n'.join(L)


def reads(path):
    """This wave's entries on the ledger."""
    return [r for r in W25.ledger_doc(path).get('reads', [])
            if r.get('version') == W44_VERSION]


def read_made(path, part, market):
    return any(r.get('part') == part and r.get('market') == market
               for r in reads(path))


def decision_made(path):
    return any(r.get('part') == 'decide' for r in reads(path))


def record(entry, path):
    doc = W25.ledger_doc(path)
    entry = dict(entry, version=W44_VERSION,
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
              'once; %s. Nothing was decided.' % (
                  '%s is not given' % ', '.join(lack) if lack
                  else 'one of them is given twice'))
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
        print('\nwave-forty-four decision -> %s' % out)
    print('decision recorded (%d entries in %s)' % (n, HISTORY_LEDGER))
    return 0


def _progress(j):
    if j % 10 == 0:
        sys.stderr.write('  luck: rotation %d of %d\n' % (j, N_ROT))
        sys.stderr.flush()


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
        allowed_ = OTHERS if prices else MARKETS
        if market not in allowed_:
            print('STOPPED: %s is one of %s.' % (
                '--prices' if prices else '--market', ', '.join(allowed_)))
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
        if not W25.can_write(ledger):
            print('STOPPED: the ledger %s cannot be written: a read must be '
                  'on record before its result is shown. Nothing was read.'
                  % HISTORY_LEDGER)
            return 2
        gaps_ok = '--gaps-ok' in argv
        if prices:
            rep = run_prices(argv[0], market, gaps_ok)
            n_of = rep['trading_days']
        else:
            lack = [mk for mk in OTHERS
                    if not read_made(ledger, 'prices', mk)]
            if lack:
                print('STOPPED: the ledger has no read of the prices of '
                      '%s: read them with --prices first. Nothing was read.'
                      % ', '.join(lack))
                return 2
            files = (arg('--iv-dir'), arg('--events'), arg('--yield'),
                     arg('--prices-dir'))
            if market == FOUND_ON:
                try:
                    workers = int(arg('--workers')) if '--workers' in argv \
                        else default_workers(os.cpu_count())
                except (TypeError, ValueError):
                    workers = 0
                if workers < 1:
                    print('STOPPED: --workers is a whole number, 1 or more. '
                          'Nothing was read.')
                    return 2
                rep = run_found(argv[0], *files, gaps_ok=gaps_ok,
                                progress=None if '--quiet' in argv
                                else _progress, workers=workers)
                n_of = rep['menu']['rules']
            else:
                if not read_made(ledger, 'market', FOUND_ON):
                    print('STOPPED: %s is read first: the rules are found '
                          'on it. Nothing was read.' % FOUND_ON)
                    return 2
                try:
                    with open(arg('--rules') or '') as fh:
                        found = json.load(fh)
                except (OSError, ValueError):
                    print('STOPPED: give --rules <the %s report of this '
                          'wave>. Nothing was read.' % FOUND_ON)
                    return 2
                rep = run_confirm(argv[0], market, found, *files,
                                  gaps_ok=gaps_ok)
                n_of = rep['n_rules']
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
    print('\nwave-forty-four report -> %s' % out)
    print('read recorded (%d entries in %s)' % (n, HISTORY_LEDGER))
    return 0


if __name__ == '__main__':
    sys.exit(main())
