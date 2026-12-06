#!/usr/bin/env python3
"""mrofyt_observe45.py - MROF-YT-W45-OBSERVE-1.0

MROF_YT_WAVE45_OBSERVE_REGISTRATION.md turned into running code: five
rules of wave forty-four's menu that did not pass, watched on NQ's
sessions from 2026-12-08. Nothing here can qualify a rule.

    the rules     named in the operator's registry file, taken from it
                  only when its sha256 is the one the registration
                  holds; each is a rule of wave forty-four's menu,
                  worked out by that wave's own functions, unchanged
    the sessions  NQ's trading days from 2026-12-08 to the read's last
                  session; earlier sessions are read for states only,
                  and no result of them is computed
    the reads     eight, at fixed dates, each once and in order; reads
                  1 to 7 describe, the eighth judges, once
    what is kept  for each rule: net points and dollars, profit factor,
                  Sharpe ratio, drawdown, trade frequency, and two
                  chances: against its own noise, and against its own
                  luck on the observed sessions

    python mrofyt_observe45.py "<NQ minute exports>" --read 1
        --registry <the registry file>
        --iv-dir <folder with VXNCLS.csv ...> --yield DGS10.csv
        --out w45_1.json
            (the files beside are those the registry's rules need;
             --events <file> where a rule needs the events)
    python mrofyt_observe45.py --end       the observation is ended:
                                           no later read, no judgment
    options: --stamps-tz UTC|ET  --stamps end|start  --gaps-ok

Each read is recorded before any result is shown. Read-only; no order
is placed, and nothing here authorizes one.
"""
import collections
import datetime
import hashlib
import json
import math
import os
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import mrofyt_context as CX          # noqa: E402
import mrofyt_screen15 as S          # noqa: E402
import mrofyt_stretchfade as SF      # noqa: E402
import mrofyt_confirm25 as W25       # noqa: E402
import mrofyt_levels27 as L27        # noqa: E402
import mrofyt_range34 as W34         # noqa: E402
import mrofyt_clock40 as K40         # noqa: E402
import mrofyt_fifty42 as K42         # noqa: E402
import mrofyt_fifty43 as K43         # noqa: E402
import mrofyt_million44 as K44       # noqa: E402

W45_VERSION = 'MROF-YT-W45-OBSERVE-1.0'
REGISTRATION = 'MROF_YT_WAVE45_OBSERVE_REGISTRATION.md'
HISTORY_LEDGER = W25.HISTORY_LEDGER
REGISTRY_FILE = 'NGUQT_EXPLORATORY_FORWARD_OBSERVATION_REGISTRY.json'
REGISTRY_SHA256 = ('e1271728cb68d5ad53359ad60b6296db'
                   '4cffa28ab880461cdc59a5fb9b12e737')

MARKET = 'NQ'
FIRST = '20261208'                    # the first observed session
READS = collections.OrderedDict((
    (1, '20270212'), (2, '20270514'), (3, '20270813'), (4, '20271112'),
    (5, '20280211'), (6, '20280512'), (7, '20280811'), (8, '20281110')))
LAST_READ = 8                         # the read that judges
HISTORY_MIN = 320                     # trading days before FIRST
MIN_SHARE = 85                        # trading days in 100 weekdays
YEAR = 252
POINT_DOLLARS = 20.0                  # one NQ contract: 5 dollars a 0.25
ROT_EDGE = K44.ROT_EDGE               # 20
MIN_LUCK_DAYS = 120                   # forward days for a chance
MIN_MONEY = 30                        # trades for the first question
ALPHA = 0.025                         # a rule; and the five together
WORD_SE = 2.5
IN_LINE, WEAK, COLLAPSED, TOO_FEW = 'IN LINE', 'WEAK', 'COLLAPSED', \
    'TOO FEW'
SHOWN, NOT_SHOWN, TOGETHER = 'SHOWN', 'NOT SHOWN', 'SHOWN TOGETHER'

INDEX_QUANTITIES = ('iv', 'div', 'ivt', 'ivr')
YIELD_QUANTITIES = ('dy1', 'ytr')
_date = W25._date


def next_day(s):
    return (_date(s) + datetime.timedelta(days=1)).strftime('%Y%m%d')


def weekdays_in(first, last):
    d, n = _date(first), 0
    while d <= _date(last):
        n += d.weekday() < 5
        d += datetime.timedelta(days=1)
    return n


# ---------------------------------------------------------------------
# registration 1: the registry and its rules
# ---------------------------------------------------------------------
def load_registry(path):
    """[(rule, (condition, stretch, side), group)] from the registry
    file, or a stop: the file must be the one the registration holds."""
    try:
        with open(path, 'rb') as fh:
            raw = fh.read()
    except (OSError, TypeError) as exc:
        raise CX.ContextDataError(
            'the registry file cannot be read (%s): give --registry <%s>. '
            'Nothing was read.' % (exc, REGISTRY_FILE))
    got = hashlib.sha256(raw).hexdigest()
    if got != REGISTRY_SHA256:
        raise CX.ContextDataError(
            'this is not the registry the registration holds: its sha256 is '
            '%s..., and %s... is frozen there. The file is not edited; take '
            'the copy that was sent. Nothing was read.'
            % (got[:16], REGISTRY_SHA256[:16]))
    try:
        cands = json.loads(raw.decode('utf-8'))['candidates']
        rows = [(c['rule'], c['mechanism_group']) for c in cands]
    except (ValueError, KeyError, TypeError) as exc:
        raise CX.ContextDataError('the registry cannot be understood (%s). '
                                  'Nothing was read.' % exc)
    out = [(rid, K44.parse_rule(rid), grp) for rid, grp in rows]
    if not out or len({r for r, _p, _g in out}) != len(out):
        raise CX.ContextDataError('the registry names no rule, or one twice. '
                                  'Nothing was read.')
    return out


def needs(rules):
    """The files beside that the rules' quantities need, or a stop for a
    rule this wave cannot observe."""
    out = set()
    for rid, (cond, _st, _sd), _g in rules:
        for nm, st in cond:
            if st == '':
                if nm == 'notEvent':
                    out.add('events')
            elif nm in INDEX_QUANTITIES:
                out.add('index')
            elif nm == 'ivx':
                out.add('indices')
            elif nm in YIELD_QUANTITIES:
                out.add('yield')
            elif nm[1:] in K44.OTHERS and nm[0] in 'on':
                raise CX.ContextDataError(
                    '%s needs the prices of another market, which this wave '
                    'does not read. Nothing was read.' % rid)
    return out


def load_beside(need, iv_dir, yield_path, events_path):
    """({series: [(date, value)]}, [(date, yield)], {kind: dates}): only
    what is needed is read."""
    iv, yl, events = {}, [], {}
    if 'index' in need or 'indices' in need:
        for mk in (K44.MARKETS if 'indices' in need else (MARKET,)):
            iv[K44.INDEX[mk]] = W34.read_iv(
                os.path.join(iv_dir or '', K44.INDEX[mk] + '.csv'), mk)
    if 'yield' in need:
        if not yield_path:
            raise CX.ContextDataError("give --yield <FRED's DGS10 file>: a "
                                      'rule of the registry needs it. '
                                      'Nothing was read.')
        yl = K43.read_yield(yield_path)
    if 'events' in need:
        if not events_path:
            raise CX.ContextDataError('give --events <the events file>: a '
                                      'rule of the registry needs it. '
                                      'Nothing was read.')
        events = W34.read_events(events_path)
    return iv, yl, events


# ---------------------------------------------------------------------
# registration 4: what is tracked, on plain lists of numbers
# ---------------------------------------------------------------------
def _sd(v):
    return S.stdev(v) if len(v) >= 2 else None


def money(ys):
    """The first question: dict(n, total, mean, t, p) of the trades' net
    results; t and p only with MIN_MONEY trades and some spread."""
    n = len(ys)
    out = dict(n=n, total=sum(ys), mean=sum(ys) / n if n else None,
               t=None, p=None)
    sd = _sd(ys)
    if n >= MIN_MONEY and sd:
        out['t'] = out['mean'] / (sd / math.sqrt(n))
        out['p'] = 1.0 - statistics.NormalDist().cdf(out['t'])
    return out


def profit_factor(ys):
    """The trades above 0 over the size of those below 0; None when no
    trade is below 0."""
    lose = -sum(y for y in ys if y < 0)
    return sum(y for y in ys if y > 0) / lose if lose > 0 else None


def sharpe(ds):
    """The mean of the daily results over their standard deviation
    (D - 1), times the root of 252; None without spread."""
    sd = _sd(ds)
    return S.mean(ds) / sd * math.sqrt(YEAR) if sd else None


def drawdown(ds):
    """(the deepest fall of the running sum from its highest value so
    far, the most days in a row below that highest value)."""
    run = high = deep = 0.0
    under = longest = 0
    for d in ds:
        run += d
        if run >= high:
            high, under = run, 0
        else:
            under += 1
            longest = max(longest, under)
            deep = max(deep, high - run)
    return deep, longest


def word(ys):
    """Wave thirty-nine's word on a rule's net results, to read only."""
    n = len(ys)
    sd = _sd(ys)
    if n < MIN_MONEY or sd is None:
        return TOO_FEW
    m, se = S.mean(ys), sd / math.sqrt(n)
    return IN_LINE if m > 0 else (WEAK if m >= -WORD_SE * se else COLLAPSED)


def correlation(a, b):
    """How two daily series move together; None without spread."""
    if len(a) < 2:
        return None
    ma, mb = S.mean(a), S.mean(b)
    va = sum((x - ma) ** 2 for x in a)
    vb = sum((x - mb) ** 2 for x in b)
    if not va or not vb:
        return None
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / math.sqrt(va * vb)


# ---------------------------------------------------------------------
# registration 5: luck on the observed sessions
# ---------------------------------------------------------------------
def t_rule(cond, xs, k=0):
    """Wave forty-four's t of a rule on the forward days: cond[i] says
    whether its condition holds on forward day i, xs[i] is the x of its
    stretch there in 256ths or None; under a rotation by k each day is
    given the result of k days before, round from the last to the
    first."""
    d = len(cond)
    n = s = q = 0
    for i in range(d):
        if cond[i]:
            x = xs[(i - k) % d]
            if x is not None:
                n += 1
                s += x
                q += x * x
    return K44.t_of(n, s, q)


def t_together(conds, xss, k=0):
    """The t of the rules' summed x over every forward day, a rule
    without a trade counting 0; under a rotation every rule is given
    the results of the same other day."""
    d = len(conds[0]) if conds else 0
    tot = [0] * d
    for cond, xs in zip(conds, xss):
        for i in range(d):
            if cond[i]:
                x = xs[(i - k) % d]
                if x is not None:
                    tot[i] += x
    return K44.t_of(d, sum(tot), sum(v * v for v in tot))


def rotations(d):
    """Every whole k from ROT_EDGE to d - ROT_EDGE."""
    return list(range(ROT_EDGE, d - ROT_EDGE + 1))


def chance(own, others):
    """1 more than the rotations at or above the rule's own t, over 1
    more than the rotations that have a t; None without an own t."""
    v = [t for t in others if t is not None]
    if own is None or not v:
        return None
    return (1.0 + sum(1 for t in v if t >= own)) / (1.0 + len(v))


def luck(conds, xss):
    """dict(rules=[(t, chance, rotations with a t)], together=(...)) on
    the forward days, or None chances with fewer than MIN_LUCK_DAYS."""
    d = len(conds[0]) if conds else 0
    ks = rotations(d) if d >= MIN_LUCK_DAYS else []
    rules = []
    for cond, xs in zip(conds, xss):
        own = t_rule(cond, xs)
        rot = [t_rule(cond, xs, k) for k in ks]
        rules.append((own, chance(own, rot),
                      sum(1 for t in rot if t is not None)))
    own = t_together(conds, xss)
    rot = [t_together(conds, xss, k) for k in ks]
    return dict(rules=rules, rotations=len(ks),
                together=(own, chance(own, rot),
                          sum(1 for t in rot if t is not None)))


# ---------------------------------------------------------------------
# registration 6: the judgment
# ---------------------------------------------------------------------
def holm(ps):
    """Holm's adjusted chances, in the order given; a rule without a
    chance counts 1."""
    p = [1.0 if x is None else x for x in ps]
    m = len(p)
    order = sorted(range(m), key=lambda j: (p[j], j))
    out, top = [None] * m, 0.0
    for place, j in enumerate(order):
        top = max(top, min(1.0, (m - place) * p[j]))
        out[j] = top
    return out


def judge(rules, together_chance):
    """rules: [dict(chance, net, net_doubled)] in the registry's order.
    -> (their words with the adjusted chances, the word together)."""
    adj = holm([r['chance'] for r in rules])
    words = [SHOWN if a <= ALPHA and r['net'] > 0 and r['net_doubled'] > 0
             else NOT_SHOWN for a, r in zip(adj, rules)]
    tog = TOGETHER if (together_chance is not None and
                       together_chance <= ALPHA and
                       sum(r['net_doubled'] for r in rules) > 0) \
        else NOT_SHOWN
    return adj, words, tog


def judgment(rep):
    """The judgment of the eighth read from its report: each rule's
    chance against its own luck, its net points and its net points with
    costs doubled, and the chance of the rules together."""
    rows = rep['rules']
    adj, words, tog = judge(
        [dict(chance=r['chance_against_luck'], net=r['net_points'],
              net_doubled=r['net_points_costs_doubled']) for r in rows],
        rep['together']['chance_against_luck'])
    return collections.OrderedDict((
        ('rules', collections.OrderedDict(
            (r['rule'], collections.OrderedDict((
                ('adjusted_chance', _r(a, 6)), ('word', w))))
            for r, a, w in zip(rows, adj, words))),
        ('together', tog),
        ('shown', [r['rule'] for r, w in zip(rows, words) if w == SHOWN])))


# ---------------------------------------------------------------------
# one read
# ---------------------------------------------------------------------
def read(path, refuse, stamps_tz='UTC', stamps='end'):
    """Wave twenty-two's reader with the refusal at `refuse` for this
    call, put back whatever happens."""
    old = CX.REFUSE_FROM
    CX.REFUSE_FROM = refuse
    try:
        rd = SF.VolReader(MARKET, stamps_tz, stamps, None)
        rd.read_path(path)
    finally:
        CX.REFUSE_FROM = old
    if not rd.days:
        raise CX.ContextDataError(CX._nothing_read(
            rd, MARKET, 'before %s' % refuse))
    return rd, rd.check_stamps()


def _reach(rows, need, what):
    if not rows or rows[-1][0] < need:
        raise CX.ContextDataError(
            '%s holds no value dated %s or later (it ends on %s): download '
            'it again from FRED. Nothing was computed, and the read was not '
            'used up.' % (what, need, rows[-1][0] if rows else 'nothing'))


def observe(path, k, rules, iv_dir=None, yield_path=None, events_path=None,
            stamps_tz='UTC', stamps='end', gaps_ok=False):
    """Read k of the observation: the report, or a stop with nothing
    computed and nothing used up."""
    last = READS[k]
    refuse = next_day(last)
    unused = 'Nothing was computed, and the read was not used up.'
    need = needs(rules)
    iv, yl, events = load_beside(need, iv_dir, yield_path, events_path)
    rd, chk = read(path, refuse, stamps_tz, stamps)
    last_read = max(s for (_c, s) in rd.days)
    if last_read >= refuse:                      # the gate did not hold
        raise CX.ContextDataError('a session after %s was read (%s). '
                                  'Nothing was computed.' % (last, last_read))
    if not rd.refused_sessions:
        raise CX.ContextDataError(
            'these NQ exports do not go past %s: a read needs exports made '
            'after its last session, so that its window is whole. Export '
            'again and run it then. %s' % (last, unused))
    _days, _order, chain = S.build(rd)
    ses = [r['session'] for r in chain]
    before = sum(1 for s in ses if s < FIRST)
    fwd = [i for i, s in enumerate(ses) if FIRST <= s <= last]
    if before < HISTORY_MIN:
        raise CX.ContextDataError(
            'only %d trading days before %s: a rule needs its last 250 '
            'values. Give the folder with EVERY NQ contract. %s'
            % (before, FIRST, unused))
    wd = weekdays_in(FIRST, last)
    if 100 * len(fwd) < MIN_SHARE * wd:
        raise CX.ContextDataError(
            'these exports hold only %d trading days of the %d weekdays '
            'from %s to %s: a contract is missing or was not exported to '
            'the end. %s' % (len(fwd), wd, FIRST, last, unused))
    g = W25.gaps(chain)
    holes = [x for x in g if x[1] > FIRST]
    if holes or (g and not gaps_ok):
        raise CX.ContextDataError(
            'the NQ exports have no cash session between %s: a contract '
            'was not exported. %s%s' % (
                W25._gap_text(holes or g), unused,
                '' if holes else ' If the feed has no bars for those '
                'days, add --gaps-ok.'))
    share = K40.break_share(rd)
    if share >= K42.BREAK_SHARE:
        raise CX.ContextDataError(
            '%.2f %% of the NQ bars to 2020 start between 17:00 and 18:00 '
            'ET, when the market was closed: the time stamps are not UTC '
            'bar ends. %s' % (100 * share, unused))
    day_before_last = ses[fwd[-1] - 1]
    if 'index' in need or 'indices' in need:
        for nm, rows in sorted(iv.items()):
            _reach(rows, day_before_last, nm + '.csv')
    if 'yield' in need:
        _reach(yl, day_before_last, "the ten-year yield's file")
    if 'events' in need:
        for kind in K44.EVENT_KINDS:
            if not events.get(kind) or max(events[kind]) < day_before_last:
                raise CX.ContextDataError(
                    'the events file holds no %s day dated %s or later: it '
                    'does not reach the read. %s' % (kind, day_before_last,
                                                     unused))
    rt = W25.market_costs(MARKET)['rt']
    ctx = K44.Ctx(MARKET, chain, L27.daily_vol(chain), K40.Prices(rd), rt,
                  events, {})
    vals = K44.quantities(ctx, rd, iv, yl)
    cal = K44.calendar(ctx)
    states = {}

    def holds(cond):
        m = (1 << ctx.n) - 1
        for nm, st in cond:
            if st == '':
                m &= cal[nm]
            else:
                if nm not in states:
                    states[nm] = K44.states_of(vals[nm])
                m &= states[nm][st]
        return [bool(m >> i & 1) for i in fwd]
    d = len(fwd)
    rows, conds, xss, dss = [], [], [], []
    for rid, (cond, stretch, side), grp in rules:
        kind = K42.clock(*stretch)
        cond_f = holds(cond)
        rets = [ctx.ret(kind, i) for i in fwd]              # forward only
        svol = [ctx.vol.get(ses[i]) for i in fwd]
        gs = [r[0] / s for r, s in zip(rets, svol) if r is not None and s]
        bench = S.mean(gs) if gs else 0.0
        xs, ys, ys2, ys0, ds, hold, trades = [], [], [], [], [], [], []
        for j, i in enumerate(fwd):
            r, s = rets[j], svol[j]
            x = y = None
            if r is not None:
                gross = side * r[0] * r[1]       # side * (P(b) - P(a))
                hold.append(gross - rt)
                if ctx.full(i) and s:
                    x = K44.keep((side * r[0] - rt / r[1]) / s - side * bench)
                    if cond_f[j]:
                        y = gross - rt
                        ys.append(y)
                        ys2.append(gross - 2 * rt)
                        ys0.append(gross)
                        trades.append((ses[i], y))
            xs.append(x)
            ds.append(y if y is not None else 0.0)
        hold_d = [side * r[0] * r[1] - rt if r is not None else 0.0
                  for r in rets]
        m = money(ys)
        deep, under = drawdown(ds)
        wins = [y for y in ys if y > 0]
        loss = [y for y in ys if y < 0]
        n = len(ys)
        months = collections.OrderedDict()
        for s_, y in trades:
            e = months.setdefault(s_[:6], [0, 0.0])
            e[0] += 1
            e[1] += y
        rows.append(collections.OrderedDict((
            ('rule', rid), ('group', grp),
            ('side', 'long' if side > 0 else 'short'),
            ('stretch', K44.stretch_id(stretch)),
            ('trades', n),
            ('net_points', round(m['total'], 4)),
            ('net_dollars', round(POINT_DOLLARS * m['total'], 2)),
            ('net_points_a_trade', round(m['mean'], 4) if n else None),
            ('net_points_a_year', round(m['total'] * YEAR / d, 4)),
            ('net_points_costs_doubled', round(sum(ys2), 4)),
            ('net_points_before_costs', round(sum(ys0), 4)),
            ('profit_factor', _r(profit_factor(ys))),
            ('sharpe', _r(sharpe(ds))),
            ('deepest_fall_points', round(deep, 4)),
            ('deepest_fall_dollars', round(POINT_DOLLARS * deep, 2)),
            ('longest_days_under', under),
            ('share_of_days_traded', round(n / float(d), 4)),
            ('trades_a_year', round(n * YEAR / float(d), 2)),
            ('money_t', _r(m['t'])), ('money_p', _r(m['p'], 6)),
            ('word', word(ys)),
            ('won', round(len(wins) / float(n), 4) if n else None),
            ('mean_win', round(S.mean(wins), 4) if wins else None),
            ('mean_loss', round(S.mean(loss), 4) if loss else None),
            ('best_trade', round(max(ys), 4) if n else None),
            ('worst_trade', round(min(ys), 4) if n else None),
            ('holding_anyway', collections.OrderedDict((
                ('days', len(hold)), ('net_points', round(sum(hold), 4)),
                ('net_points_a_year', round(sum(hold) * YEAR / d, 4)),
                ('sharpe', _r(sharpe(hold_d)))))),
            ('by_month', collections.OrderedDict(
                (mth, dict(n=e[0], net_points=round(e[1], 4)))
                for mth, e in months.items())))))
        conds.append(cond_f)
        xss.append(xs)
        dss.append(ds)
    lk = luck(conds, xss)
    for row, (own, ch, nrot), cond_f, xs in zip(rows, lk['rules'], conds,
                                                xss):
        v = [x for c, x in zip(cond_f, xs) if c and x is not None]
        row['mean_x'] = round(sum(v) / float(len(v)) / K44.QUANTUM, 6) \
            if v else None
        row['t_x'] = _r(own)
        row['chance_against_luck'] = _r(ch, 6)
        row['rotations_with_a_t'] = nrot
    pairs = []
    for a in range(len(rows)):
        for b in range(a + 1, len(rows)):
            both = sum(1 for j in range(d)
                       if _traded(conds[a], xss[a], j) and
                       _traded(conds[b], xss[b], j))
            pairs.append(collections.OrderedDict((
                ('rules', [rows[a]['rule'], rows[b]['rule']]),
                ('share_of_days_both_trade', round(both / float(d), 4)),
                ('correlation', _r(correlation(dss[a], dss[b]))))))
    groups = collections.OrderedDict()
    for row, ds in zip(rows, dss):
        groups.setdefault(row['group'], []).append((row['rule'], ds))
    grp_rows = collections.OrderedDict()
    for gname, members in groups.items():
        tot = [sum(v) for v in zip(*[ds for _r_, ds in members])]
        deep, under = drawdown(tot)
        grp_rows[gname] = collections.OrderedDict((
            ('rules', [r_ for r_, _ds in members]),
            ('net_points', round(sum(tot), 4)), ('sharpe', _r(sharpe(tot))),
            ('deepest_fall_points', round(deep, 4)),
            ('longest_days_under', under)))
    tog_t, tog_ch, tog_rot = lk['together']
    rep = collections.OrderedDict((
        ('wave45', W45_VERSION), ('registration', REGISTRATION),
        ('part', 'observe'), ('read', k), ('market', MARKET),
        ('registry_sha256', REGISTRY_SHA256),
        ('files', len(rd.files)), ('bad_lines', rd.bad_lines),
        ('stamp_check', chk), ('window', [FIRST, last]),
        ('weekdays', wd), ('forward_days', d),
        ('first_session', ses[fwd[0]]), ('last_session', ses[fwd[-1]]),
        ('last_session_read', last_read),
        ('refused', len(rd.refused_sessions)), ('history_days', before),
        ('first_session_read', ses[0]),
        ('gaps', [list(x) for x in g]), ('break_share', round(share, 6)),
        ('round_trip', rt), ('point_dollars', POINT_DOLLARS),
        ('beside', sorted(need)),
        ('rotations', lk['rotations']),
        ('rules', rows), ('pairs', pairs), ('groups', grp_rows),
        ('together', collections.OrderedDict((
            ('t', _r(tog_t)), ('chance_against_luck', _r(tog_ch, 6)),
            ('rotations_with_a_t', tog_rot),
            ('net_points_costs_doubled',
             round(sum(r['net_points_costs_doubled'] for r in rows), 4))))),
        ('judged', k == LAST_READ), ('judgment', None),
        ('n_rules', len(rows))))
    if k == LAST_READ:
        rep['judgment'] = judgment(rep)
    return rep


def _traded(cond, xs, j):
    return cond[j] and xs[j] is not None


def _r(x, nd=4):
    return None if x is None else round(x, nd)


# ---------------------------------------------------------------------
# text
# ---------------------------------------------------------------------
def _n(x, fmt='%+.2f'):
    return 'n/a' if x is None else fmt % x


def _span(w):
    return '%s-%s-%s to %s-%s-%s' % (w[0][:4], w[0][4:6], w[0][6:],
                                     w[1][:4], w[1][4:6], w[1][6:])


def text(rep):
    k = rep['read']
    L = ['%s   read %d of %d on %s' % (W45_VERSION, k, len(READS),
                                       rep['market']),
         'AN OBSERVATION OF RULES THAT DID NOT PASS. NOTHING HERE IS A '
         'QUALIFIED STRATEGY.',
         'No order is placed, and nothing here authorizes one.',
         '',
         'observed sessions %s: %d trading days (of %d weekdays)' % (
             _span(rep['window']), rep['forward_days'], rep['weekdays']),
         'read for states only, with no result computed: %d trading days '
         'before %s-%s-%s' % (rep['history_days'], rep['window'][0][:4],
                              rep['window'][0][4:6], rep['window'][0][6:]),
         'round trip %.2f points; a point is %d dollars (one NQ contract)'
         % (rep['round_trip'], rep['point_dollars']),
         '']
    if not rep['judged']:
        L += ['READ %d DESCRIBES. Nothing is judged before read %d.'
              % (k, LAST_READ), '']
    for r in rep['rules']:
        h = r['holding_anyway']
        L += ['%s   (%s, group %s)' % (r['rule'], r['side'], r['group']),
              '  trades %d   on %.0f%% of the days   %.0f a year' % (
                  r['trades'], 100 * r['share_of_days_traded'],
                  r['trades_a_year']),
              '  net %s points = %s dollars   a trade %s   a year %s points'
              % (_n(r['net_points']), _n(r['net_dollars'], '%+.0f'),
                 _n(r['net_points_a_trade']), _n(r['net_points_a_year'])),
              '  with costs doubled %s points   before costs %s points' % (
                  _n(r['net_points_costs_doubled']),
                  _n(r['net_points_before_costs'])),
              '  profit factor %s   Sharpe ratio %s   won %s' % (
                  _n(r['profit_factor'], '%.2f'), _n(r['sharpe']),
                  'n/a' if r['won'] is None else '%.0f%%' % (100 * r['won'])),
              '  deepest fall %s points = %s dollars   longest under %d days'
              % (_n(r['deepest_fall_points'], '%.2f'),
                 _n(r['deepest_fall_dollars'], '%.0f'),
                 r['longest_days_under']),
              '  mean win %s   mean loss %s   best %s   worst %s' % (
                  _n(r['mean_win']), _n(r['mean_loss']),
                  _n(r['best_trade']), _n(r['worst_trade'])),
              '  did it make money beyond its own noise?  t %s   chance %s'
              '   (%s)' % (_n(r['money_t']), _n(r['money_p'], '%.4f'),
                           r['word']),
              '  did its condition add anything?  t of x %s   chance '
              'against its own luck %s' % (
                  _n(r['t_x']),
                  _n(r['chance_against_luck'], '%.4f')
                  if r['chance_against_luck'] is not None else
                  'none yet (%d forward days are needed)' % MIN_LUCK_DAYS),
              '  holding it anyway, every day: net %s points, a year %s, '
              'Sharpe ratio %s' % (_n(h['net_points']),
                                   _n(h['net_points_a_year']),
                                   _n(h['sharpe'])),
              '']
    L.append('how they move together (the share of days both trade, and '
             'the correlation of their daily results):')
    for p in rep['pairs']:
        L.append('  %s  and  %s:  %.0f%%   %s' % (
            p['rules'][0], p['rules'][1],
            100 * p['share_of_days_both_trade'], _n(p['correlation'])))
    L.append('')
    L.append('the groups, each read as one finding:')
    for gname, gr in rep['groups'].items():
        L.append('  %s (%d rule%s): net %s points   Sharpe ratio %s   '
                 'deepest fall %s points' % (
                     gname, len(gr['rules']),
                     '' if len(gr['rules']) == 1 else 's',
                     _n(gr['net_points']), _n(gr['sharpe']),
                     _n(gr['deepest_fall_points'], '%.2f')))
    t = rep['together']
    L += ['',
          'the %d together: t %s   chance against luck %s' % (
              rep['n_rules'], _n(t['t']),
              _n(t['chance_against_luck'], '%.4f')
              if t['chance_against_luck'] is not None else 'none yet')]
    if rep['judged']:
        j = rep['judgment']
        L += ['', 'THE JUDGMENT, made once, at this read:']
        for rid, v in j['rules'].items():
            L.append('  %s: %s   (adjusted chance %s)' % (
                rid, v['word'], _n(v['adjusted_chance'], '%.4f')))
        L += ['  together: %s' % j['together'],
              '',
              'SHOWN qualifies nothing: it allows a new test to be asked '
              'for, on later sessions.',
              'NOT SHOWN closes a rule. The verdict of wave forty-four '
              'stands either way.']
    else:
        L.append('(the chances are as they stand; they judge nothing '
                 'before read %d)' % LAST_READ)
    return '\n'.join(L)


# ---------------------------------------------------------------------
# the ledger
# ---------------------------------------------------------------------
def entries(path):
    return [r for r in W25.ledger_doc(path).get('reads', [])
            if r.get('version') == W45_VERSION]


def reads_made(es):
    return sorted(r.get('read') for r in es if r.get('part') == 'observe')


def ended(es):
    return any(r.get('part') == 'ended' for r in es)


def _append(path, entry):
    doc = W25.ledger_doc(path)
    entry = dict(entry, version=W45_VERSION,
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


def record_read(rep, path):
    e = dict(part='observe', read=rep['read'], market=rep['market'],
             first=rep['first_session'], last=rep['last_session'],
             n=rep['n_rules'], history_from=rep['first_session_read'])
    if rep['judged']:
        e['judgment'] = dict(
            rules=[v['word'] for v in rep['judgment']['rules'].values()],
            together=rep['judgment']['together'],
            shown=rep['judgment']['shown'])
    return _append(path, e)


# ---------------------------------------------------------------------
# command
# ---------------------------------------------------------------------
def main(argv=None, ledger=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv:
        print(__doc__)
        return 2
    ledger = ledger or os.path.join(HERE, HISTORY_LEDGER)

    def arg(k):
        i = argv.index(k) + 1 if k in argv else len(argv)
        return argv[i] if i < len(argv) else None
    try:
        es = entries(ledger)
        if argv == ['--end']:
            if ended(es):
                print('REFUSED: the observation has been ended (%s).'
                      % HISTORY_LEDGER)
                return 2
            n = _append(ledger, dict(part='ended', market=MARKET,
                                     after_reads=reads_made(es)))
            print('The observation is ended: no later read is made and no '
                  'judgment is made.\nrecorded (%d read(s) in %s)'
                  % (n, HISTORY_LEDGER))
            return 0
        if argv[0].startswith('--'):
            print(__doc__)
            return 2
        try:
            k = int(arg('--read'))
        except (TypeError, ValueError):
            k = 0
        if k not in READS:
            print('STOPPED: give --read 1 to %d. Nothing was read.'
                  % len(READS))
            return 2
        out = arg('--out')
        if out and not W25.can_write(out):
            print('STOPPED: %s cannot be written (does the folder exist?). '
                  'Nothing was read.' % out)
            return 2
        if ended(es):
            print('REFUSED: the observation has been ended (%s). No read is '
                  'made after that.' % HISTORY_LEDGER)
            return 2
        made = reads_made(es)
        if k in made:
            print('REFUSED: read %d has been made (%s). Each read is made '
                  'once.' % (k, HISTORY_LEDGER))
            return 2
        if made != list(range(1, k)):
            print('STOPPED: the reads are made in order, and read %d comes '
                  'next. Nothing was read.' % (len(made) + 1))
            return 2
        rules = load_registry(arg('--registry'))
        rep = observe(argv[0], k, rules, arg('--iv-dir'), arg('--yield'),
                      arg('--events'),
                      (arg('--stamps-tz') or 'UTC').upper(),
                      (arg('--stamps') or 'end').lower(),
                      '--gaps-ok' in argv)
        n = record_read(rep, ledger)       # on record before it is shown
    except CX.ContextDataError as exc:
        print('STOPPED: %s' % exc)
        return 2
    if out:
        with open(out, 'w') as fh:
            json.dump(rep, fh, indent=1, default=str)
    print(text(rep))
    if out:
        print('\nwave-forty-five report -> %s' % out)
    print('read recorded (%d read(s) in %s)' % (n, HISTORY_LEDGER))
    return 0


if __name__ == '__main__':
    sys.exit(main())
