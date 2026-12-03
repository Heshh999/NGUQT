#!/usr/bin/env python3
"""mrofyt_clock40.py - MROF-YT-W40-CLOCK-1.0

MROF_YT_WAVE40_CLOCK_REGISTRATION.md turned into running code: thirteen
lines that say the same hours do the same thing every day, on gold,
silver, natural gas, the euro, the yen and bitcoin.

    the lines     eleven with their hours and side from published
                  studies, two of this project's own (S6, N6)
    a price       the close of the last one-minute bar that starts in
                  the five minutes before the time, on the day's front
                  contract
    one number    a day and line: the return, less the cost, less
                  holding that side anyway, over the day's own s
    the gates     before any result: the time stamps, no hole, 750
                  trading days; a line needs 500 days of its own
    one market    one read, once, on the ledger
    the decision  once, on every market read: the thirteen judged
                  together (Benjamini and Hochberg at 10 %), above zero
                  in each half, above zero with every cost doubled

Sessions from 2026-07-01 are not read. Read-only; no order is placed.

    python mrofyt_clock40.py "<GC minute exports>" --market GC
        --out w40_gc.json            (add --gaps-ok only where the feed
                                      has no bars for the missing days)
    python mrofyt_clock40.py --decide w40_gc.json w40_si.json ...
        shows what would be decided on; add --final to decide (once),
        and --out w40.json to keep the report
"""
import collections
import datetime
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import mrofyt_context as CX          # noqa: E402
import mrofyt_discover as DI         # noqa: E402
import mrofyt_screen15 as S          # noqa: E402
import mrofyt_confirm25 as W25       # noqa: E402
import mrofyt_levels27 as L27        # noqa: E402
import mrofyt_markets28 as W28       # noqa: E402

W40_VERSION = 'MROF-YT-W40-CLOCK-1.0'
REGISTRATION = 'MROF_YT_WAVE40_CLOCK_REGISTRATION.md'
HISTORY_LEDGER = W25.HISTORY_LEDGER

Line = collections.namedtuple('Line', 'market kind trips name')
LINES = collections.OrderedDict((     # the registration, section 3
    ('G1', Line('GC', 'asia', 1, 'gold through the Asian day')),
    ('S4', Line('SI', 'asia', 1, 'silver through the Asian day')),
    ('G4', Line('GC', 'last', 1, 'gold\'s last half hour')),
    ('S1', Line('SI', 'last', 1, 'silver\'s last half hour')),
    ('N3', Line('NG', 'last_big', 1, 'natural gas, big days')),
    ('S6', Line('SI', 'after', 1, 'silver after the settle')),
    ('N6', Line('NG', 'after', 1, 'natural gas after the settle')),
    ('E1', Line('6E', 'morning', 1, 'the European morning')),
    ('E2', Line('6E', 'afternoon', 1, 'the American afternoon')),
    ('E7', Line('6E', 'tokyo', 2, 'the euro\'s Tokyo legs')),
    ('J8', Line('6J', 'tokyo', 2, 'the yen\'s Tokyo legs')),
    ('B3', Line('BTC', 'evening', 1, 'bitcoin\'s two evening hours')),
    ('B4', Line('BTC', 'night', 1, 'bitcoin outside stock hours'))))
MARKETS = ('GC', 'SI', 'NG', '6E', '6J', 'BTC')
HELD = ('asia', 'morning', 'afternoon', 'tokyo', 'evening', 'night')

TOL = 5                               # minutes: section 2, the price
REOPEN = -18 * 20                     # 18:00 ET of the evening before
T_0200, T_0930, T_1100, T_1600, T_1700 = 120, 570, 660, 960, 1020
HALF_HOUR, AFTER_MIN, AFTER_DAYS = 30, 45, 20
BREAK_UNTIL = '20201231'              # gate 1's sessions
BREAK_SHARE = W28.BREAK_SHARE         # gate 1
MIN_DAYS = 750                        # gate 3
MIN_LINE_DAYS = 500                   # gate 4
BH_Q = 0.10
ZERO = (0.0, 0.0, 0.0)


# ---------------------------------------------------------------------
# registration 2: clock times, and the price at a time
# ---------------------------------------------------------------------
def _ymd(d):
    return d.strftime('%Y%m%d')


def day_before(session):
    return _ymd(W25._date(session) - datetime.timedelta(days=1))


def eu_summer(epoch):
    """Frankfurt and London keep summer time from the last Sunday of
    March to the last Sunday of October, changing at 01:00 UTC."""
    y = time.gmtime(epoch).tm_year
    a = CX._day_epoch(_ymd(CX._last_sunday(y, 3))) + 3600
    b = CX._day_epoch(_ymd(CX._last_sunday(y, 10))) + 3600
    return a <= epoch < b


def tokyo_fix(day):
    """09:55 Tokyo time of `day`, as a UTC instant (Tokyo is UTC+9)."""
    return CX._day_epoch(day) + 55 * 60


def frankfurt_fix(day):
    """14:15 Frankfurt time of `day`."""
    e = CX._day_epoch(day) + 13 * 3600 + 15 * 60
    return e - 3600 if eu_summer(e) else e


def london_fix(day):
    """16:00 London time of `day`."""
    e = CX._day_epoch(day) + 16 * 3600
    return e - 3600 if eu_summer(e) else e


def utc_hour(day, hh):
    return CX._day_epoch(day) + hh * 3600


def locate(epoch):
    """(session, minute) of a UTC instant, as the reader would place a
    bar that starts at it: the minute counts from midnight ET of the
    session's day, and is negative on the evening before."""
    loc = int(epoch) + CX.et_offset(epoch, time.gmtime(epoch).tm_year)
    day, sod = divmod(loc, 86400)
    if sod >= CX.SESSION_ROLL:
        day, sod = day + 1, sod - 86400
    return CX._day_str(day), sod // 60


class Prices(object):
    """P(T) on one contract, from the reader's bars. A few sessions'
    minutes are kept at a time."""

    def __init__(self, rd, keep=24):
        self.rd, self.keep = rd, keep
        self._maps = collections.OrderedDict()

    def minutes(self, contract, session):
        key = (contract, session)
        mp = self._maps.get(key)
        if mp is None:
            st = self.rd.days.get(key)
            if st is None:
                return None
            bars = st['bars']
            mp = {int(bars[k] // 60): bars[k + 3]
                  for k in range(0, len(bars), 4)}
            self._maps[key] = mp
            if len(self._maps) > self.keep:
                self._maps.popitem(last=False)
        else:
            self._maps.move_to_end(key)
        return mp

    def _bar(self, contract, session, minute):
        """The close of the bar that starts at `minute` of `session`;
        a minute before 18:00 of the evening before lies in the session
        of the calendar day before."""
        if minute < REOPEN:
            session, minute = day_before(session), minute + 1440
        mp = self.minutes(contract, session)
        return None if mp is None else mp.get(minute)

    def at(self, contract, session, minute):
        for j in range(1, TOL + 1):
            v = self._bar(contract, session, minute - j)
            if v is not None:
                return v
        if minute == REOPEN:
            for j in range(TOL):
                v = self._bar(contract, session, minute + j)
                if v is not None:
                    return v
        return None


# ---------------------------------------------------------------------
# registration 3-4: one line, one day
# ---------------------------------------------------------------------
def _ret(a, b):
    return b / a - 1.0


class Env(object):
    """What a line needs of one market: the chain, s, the bench, the
    prices, the round trip and the day session's close."""

    def __init__(self, market, chain, vol, bench, px, rt):
        m = W28.MARKETS[market]
        self.market, self.chain, self.vol, self.bench = market, chain, vol, \
            bench
        self.px, self.rt = px, rt
        self.close = m.close[0] * 60 + m.close[1]


def held_day(kind, env, i):
    """(gross, cost, hours long less hours short) of a line that holds
    one side for a fixed part of the day, or None without a price."""
    ch, px, rt = env.chain, env.px, env.rt
    D, c = ch[i]['session'], ch[i]['contract']
    prev = ch[i - 1]['session'] if i else None
    nxt = ch[i + 1]['session'] if i + 1 < len(ch) else None
    if kind == 'asia':
        a = px.at(c, D, T_1100)
        b = px.at(c, nxt, T_0200) if nxt else None
        hours = 15.0
    elif kind == 'night':
        a = px.at(c, D, T_1600)
        b = px.at(c, nxt, T_0930) if nxt else None
        hours = 17.5
    elif kind == 'evening':
        a = px.at(c, *locate(utc_hour(D, 21)))
        b = px.at(c, *locate(utc_hour(D, 23)))
        hours = 2.0
    elif kind == 'morning':
        ses, fm = locate(frankfurt_fix(D))
        a = px.at(c, D, T_0200)
        b = px.at(c, ses, fm)
        if a is None or b is None:
            return None
        return -_ret(a, b), rt / a, -(fm - T_0200) / 60.0
    elif kind == 'afternoon':
        ses, fm = locate(london_fix(D))
        a = px.at(c, ses, fm)
        b = px.at(c, D, T_1700)
        hours = (T_1700 - fm) / 60.0
    elif kind == 'tokyo':
        ses, fm = locate(tokyo_fix(D))
        a = px.at(c, prev, T_1700) if prev else None
        f = px.at(c, ses, fm)
        b = px.at(c, D, T_0200)
        if a is None or f is None or b is None:
            return None
        clock = fm + 1440                     # the fix, on the evening's clock
        short_h = (clock - T_1700) / 60.0
        long_h = (1440 + T_0200 - clock) / 60.0
        return (-_ret(a, f) + _ret(f, b), rt / a + rt / f, long_h - short_h)
    else:
        raise ValueError(kind)
    if a is None or b is None:
        return None
    return _ret(a, b), rt / a, hours


def rows_of(lid, env):
    """([(session, gross, cost, anyway, s, traded)] for the days in the
    line's series, the days left out for a missing price)."""
    kind = LINES[lid].kind
    ch, px, rt, cm = env.chain, env.px, env.rt, env.close
    out, miss, sizes = [], 0, []
    for i, r in enumerate(ch):
        D, c = r['session'], r['contract']
        s = env.vol.get(D)
        if kind in HELD:
            if not s:
                continue
            res = held_day(kind, env, i)
            if res is None:
                miss += 1
                continue
            g, cost, hours = res
            b = env.bench.get(S.half_of(D), 0.0) * hours / 24.0
            out.append((D, g, cost, b, s, True))
            continue
        if kind == 'after':
            a, e = px.at(c, D, cm - HALF_HOUR), px.at(c, D, cm)
            mv = None if a is None or e is None else _ret(a, e)
            earlier = sizes[-AFTER_DAYS:] if len(sizes) >= AFTER_DAYS \
                else None
            if mv is not None:
                sizes.append(abs(mv))
            if not s or earlier is None:
                continue
            if mv is None:
                miss += 1
                continue
            if abs(mv) > S.mean(earlier):
                x = px.at(c, D, cm + AFTER_MIN)
                if x is None:
                    miss += 1
                    continue
                res = (-S.sign(mv) * _ret(e, x), rt / e, 0.0)
            else:
                res = ZERO
        else:                                  # last, last_big
            if not s:
                continue
            prev = ch[i - 1]['session'] if i else None
            pc = px.at(c, prev, cm) if prev else None
            a = px.at(c, D, cm - HALF_HOUR)
            e = px.at(c, D, cm)
            if pc is None or a is None or (kind == 'last' and e is None):
                miss += 1
                continue
            sg = S.sign(a - pc)
            if kind == 'last_big' and not abs(_ret(pc, a)) > s:
                sg = 0
            if sg == 0:
                res = ZERO
            elif e is None:
                miss += 1
                continue
            else:
                res = (sg * _ret(a, e), rt / a, 0.0)
        out.append((D, res[0], res[1], 0.0, s, res is not ZERO))
    return out, miss


def x_of(row, times=1.0):
    _d, g, cost, b, s, _t = row
    return (g - times * cost - b) / s


# ---------------------------------------------------------------------
# registration 5: the gates
# ---------------------------------------------------------------------
def break_share(rd):
    """Gate 1: the share of the bars of the sessions to 2020-12-31 that
    start between 17:00 and 18:00 ET."""
    total = inside = 0
    lo, hi = 17 * 3600.0, 18 * 3600.0
    for (_c, s), st in rd.days.items():
        if s > BREAK_UNTIL:
            continue
        bars = st['bars']
        total += len(bars) // 4
        inside += sum(1 for k in range(0, len(bars), 4) if lo <= bars[k] < hi)
    return inside / float(total) if total else 0.0


# ---------------------------------------------------------------------
# one market
# ---------------------------------------------------------------------
def _bp(v):
    return None if not v else round(1e4 * S.mean(v), 4)


def _beside(rows):
    def block(rs):
        return dict(
            n=len(rs), trades=sum(1 for r in rs if r[5]),
            gross_bp=_bp([r[1] for r in rs]),
            net_bp=_bp([r[1] - r[2] for r in rs]),
            net_over_anyway_bp=_bp([r[1] - r[2] - r[3] for r in rs]),
            costs_doubled_bp=_bp([r[1] - 2 * r[2] - r[3] for r in rs]),
            x=round(S.mean([x_of(r) for r in rs]), 6) if rs else None,
            x_costs_doubled=round(S.mean([x_of(r, 2.0) for r in rs]), 6)
            if rs else None)
    out = dict(all=block(rows), halves={}, years=collections.OrderedDict())
    for h in S.HALVES:
        out['halves'][h] = block([r for r in rows if S.half_of(r[0]) == h])
    for y in sorted({r[0][:4] for r in rows}):
        out['years'][y] = block([r for r in rows if r[0][:4] == y])
    return out


def line_report(lid, rows, miss):
    pairs = [(r[0], x_of(r)) for r in rows]
    st = W28.stats(pairs)
    st.update(line=lid, name=LINES[lid].name, trades=sum(1 for r in rows
                                                         if r[5]),
              no_price=miss, left_out=None,
              mean_costs_doubled=S.mean([x_of(r, 2.0) for r in rows])
              if rows else None,
              beside=_beside(rows))
    if len(rows) < MIN_LINE_DAYS:
        st['left_out'] = 'only %d days in its series; %d are needed' % (
            len(rows), MIN_LINE_DAYS)
    return st


def run_market(path, market, gaps_ok=False):
    if market not in MARKETS:
        raise CX.ContextDataError('unknown market %r: one of %s'
                                  % (market, ', '.join(MARKETS)))
    m = W28.MARKETS[market]
    with W28.setup(market):
        rd = W28.read(path, market)
        _days, _order, chain = S.build(rd)
    share = break_share(rd)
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
    seen, per_file = W28.observed_tick(rd)
    tick = max(m.tick, seen or 0.0)
    rt = W28.market_costs(market, tick)['rt']
    bench = S.session_returns(chain)
    env = Env(market, chain, L27.daily_vol(chain), bench, Prices(rd), rt)
    rep = dict(
        wave40=W40_VERSION, registration=REGISTRATION, part='market',
        market=market,
        day_session='%02d:%02d-%02d:%02d ET' % (m.open + m.close),
        files=len(rd.files), bad_lines=rd.bad_lines,
        trading_days=len(chain), first_day=chain[0]['session'],
        last_day=chain[-1]['session'], gaps=[list(x) for x in g],
        break_share=round(share, 6),
        refused_from_gate=len(rd.refused_sessions),
        tick=dict(registered=m.tick, observed=seen, used=tick,
                  files_larger=sorted(c for c, v in per_file.items()
                                      if v and v > m.tick * (1 + 1e-9))),
        round_trip=rt,
        mean_daily_return={h: bench.get(h) for h in S.HALVES},
        lines=collections.OrderedDict(), series={}, series_costs_doubled={},
        together={}, n_days=0)
    kept = {}
    for lid, ln in LINES.items():
        if ln.market != market:
            continue
        rows, miss = rows_of(lid, env)
        rep['lines'][lid] = line_report(lid, rows, miss)
        rep['series'][lid] = [[r[0], round(x_of(r), 6)] for r in rows]
        rep['series_costs_doubled'][lid] = [[r[0], round(x_of(r, 2.0), 6)]
                                            for r in rows]
        rep['n_days'] += len(rows)
        kept[lid] = rows
    if 'E1' in kept and 'E2' in kept:           # beside: as the study adds them
        two = {r[0]: x_of(r) for r in kept['E2']}
        both = [(r[0], x_of(r) + two[r[0]]) for r in kept['E1']
                if r[0] in two]
        st = W28.stats(both)
        rep['together']['E1+E2'] = dict(n=st['n'], mean=st['mean'],
                                        t=st['t'], halves=st['halves'])
    return rep


# ---------------------------------------------------------------------
# registration 6: the decision
# ---------------------------------------------------------------------
def decide(reps):
    """reps: this wave's market reports. -> the decision."""
    by = {}
    for r in reps:
        if r.get('wave40') != W40_VERSION or r.get('part') != 'market':
            raise CX.ContextDataError(
                'a report is not a market report of %s' % W40_VERSION)
        if r['market'] in by:
            raise CX.ContextDataError('two reports of %s' % r['market'])
        by[r['market']] = r
    tests = []
    for lid, ln in LINES.items():
        r = by.get(ln.market)
        t = dict(line=lid, market=ln.market, name=ln.name, left_out=None,
                 n=0, mean=None, t=None, p=None, weeks=0,
                 halves=dict.fromkeys(S.HALVES), positive_halves=False,
                 mean_costs_doubled=None)
        if r is None:
            t['left_out'] = 'its market was not read'
        elif r['lines'][lid].get('left_out'):
            t['left_out'] = r['lines'][lid]['left_out']
        else:
            st = W28.stats([tuple(x) for x in r['series'][lid]])
            twice = [x for _s, x in r['series_costs_doubled'][lid]]
            t.update(n=st['n'], mean=st['mean'], t=st['t'], p=st['p'],
                     weeks=st['weeks'], halves=st['halves'],
                     positive_halves=st['positive_halves'],
                     mean_costs_doubled=S.mean(twice) if twice else None)
        tests.append(t)
    qs = DI.bh_q([t['p'] for t in tests])
    for t, q in zip(tests, qs):
        t['q'] = q
        t['kept'] = bool(q is not None and q <= BH_Q)
        t['passes'] = bool(
            t['kept'] and t['positive_halves'] and
            t['mean_costs_doubled'] is not None and
            t['mean_costs_doubled'] > 0)
    return dict(
        wave40=W40_VERSION, registration=REGISTRATION, part='decide',
        markets=[mk for mk in MARKETS if mk in by],
        not_read=[mk for mk in MARKETS if mk not in by],
        lines=tests, judged_together=len(tests),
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
    if rep.get('part') == 'decide':
        return text_decide(rep)
    L = ['%s   %s   day session %s' % (rep['wave40'], rep['market'],
                                       rep['day_session']),
         'files %d   trading days %d (%s to %s)' % (
             rep['files'], rep['trading_days'], rep['first_day'],
             rep['last_day']),
         'gates: bars in the daily break to 2020 %.3f %%;  holes %s' % (
             100 * rep['break_share'],
             'none' if not rep['gaps'] else '%d (read with --gaps-ok)'
             % len(rep['gaps'])),
         'tick %g (registered %g, seen %s)   round trip %g' % (
             rep['tick']['used'], rep['tick']['registered'],
             'n/a' if rep['tick']['observed'] is None
             else '%g' % rep['tick']['observed'], rep['round_trip']),
         '',
         'One market alone is reported, never judged: the thirteen lines '
         'are judged together by --decide.',
         'x is in hundredths of the day\'s own s: after costs, and for a '
         'line that holds one side, over holding it anyway.',
         '  line  days   trades  no price   mean x      t   first half  '
         'second half  costs doubled   bp a day: gross   net']
    for lid, r in rep['lines'].items():
        b = r['beside']['all']
        L.append('  %-4s %5d  %6d  %8d  %s  %s     %s      %s        %s'
                 '          %s  %s%s' % (
                     lid, r['n'], r['trades'], r['no_price'], _h(r['mean']),
                     _n(r['t'], '%+5.2f'), _h(r['halves']['H1']),
                     _h(r['halves']['H2']), _h(r['mean_costs_doubled']),
                     _n(b['gross_bp'], '%+6.2f'), _n(b['net_bp'], '%+6.2f'),
                     '   LEFT OUT: %s' % r['left_out'] if r['left_out']
                     else ''))
    for lid, r in rep['lines'].items():
        L += ['', '  %s  %s, by year (x in hundredths of s; net basis '
              'points a day)' % (lid, r['name'])]
        L.append('    ' + '   '.join(
            '%s %s/%s' % (y, _h(v['x'], '%+.1f').strip(),
                          _n(v['net_bp'], '%+.1f'))
            for y, v in r['beside']['years'].items()))
    for k, v in rep['together'].items():
        L += ['', '  %s together, as the study adds them: days %d, mean x '
              '%s, t %s' % (k, v['n'], _h(v['mean']).strip(),
                            _n(v['t']))]
    L.append('Minute bars, costs charged; not P&L. No order was placed.')
    return '\n'.join(L)


def text_decide(rep):
    L = ['%s   THE DECISION' % rep['wave40'],
         'markets read: %s' % (', '.join(rep['markets']) or 'none')]
    if rep['not_read']:
        L.append('not read, their lines count as not kept: %s'
                 % ', '.join(rep['not_read']))
    L += ['', 'THE THIRTEEN LINES, JUDGED TOGETHER (Benjamini-Hochberg at '
          '%.0f %% over %d)' % (100 * BH_Q, rep['judged_together']),
          '  line  market   days   mean x      t      q   halves     costs '
          'doubled   verdict']
    for t in rep['lines']:
        if t['left_out']:
            L.append('  %-4s  %-6s  left out: %s' % (t['line'], t['market'],
                                                     t['left_out']))
            continue
        L.append('  %-4s  %-6s %5d  %s  %s  %s   %-8s   %s         %s' % (
            t['line'], t['market'], t['n'], _h(t['mean']),
            _n(t['t'], '%+5.2f'),
            ' n/a ' if t['q'] is None else '%.3f' % t['q'],
            'both up' if t['positive_halves'] else 'not both',
            _h(t['mean_costs_doubled']),
            'PASSES' if t['passes'] else 'dropped'))
    L += ['', 'PASSED: %s' % (', '.join(rep['passed']) or 'nothing'),
          'A line that passed is looked at once more on its market\'s '
          'sessions from 2026-07-01 to 2026-11-13, then tracked forward '
          'with no orders. A line that did not is dropped.',
          'x is in hundredths of a day\'s own s. Minute bars, costs '
          'charged; not P&L. No order was placed.']
    return '\n'.join(L)


def reads(path):
    """This wave's entries on the ledger."""
    return [r for r in W25.ledger_doc(path).get('reads', [])
            if r.get('version') == W40_VERSION]


def read_made(path, market):
    return any(r.get('part') == 'market' and r.get('market') == market
               for r in reads(path))


def decision_made(path):
    return any(r.get('part') == 'decide' for r in reads(path))


def record(entry, path):
    doc = W25.ledger_doc(path)
    entry = dict(entry, version=W40_VERSION,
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
    missing = [mk for mk in on_ledger if mk not in have]
    never = [mk for mk in MARKETS if mk not in on_ledger and mk not in have]
    if decision_made(ledger):
        print('REFUSED: this wave\'s decision has been made (%s). It is '
              'made once.' % HISTORY_LEDGER)
        return 2
    if missing:
        print('STOPPED: %s was read by this wave and its report is not '
              'given. A market that was read cannot be left out. Nothing '
              'was decided.' % ', '.join(missing))
        return 2
    unread = sorted(h for h in have if h not in on_ledger)
    if unread:
        print('STOPPED: the ledger has no read of %s: its report is not '
              'this wave\'s. Nothing was decided.' % ', '.join(unread))
        return 2
    if not have:
        print('STOPPED: no report was given. Nothing was decided.')
        return 2
    if not final:
        print('The decision would be made on: %s.' % ', '.join(sorted(have)))
        if never:
            print('Not read, and so left out for good (their lines count '
                  'as not kept): %s.' % ', '.join(never))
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
        print('\nwave-forty decision -> %s' % out)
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
        market = (arg('--market') or '').upper()
        if market not in MARKETS:
            print('STOPPED: --market is one of %s.' % ', '.join(MARKETS))
            return 2
        if not out:
            print('STOPPED: give --out <file>: the report holds the '
                  'numbers the decision is made on. Nothing was read.')
            return 2
        if decision_made(ledger):
            print('REFUSED: this wave\'s decision has been made (%s); no '
                  'market is read after it.' % HISTORY_LEDGER)
            return 2
        if read_made(ledger, market):
            print('REFUSED: this wave has read %s (%s). Each market is read '
                  'once.' % (market, HISTORY_LEDGER))
            return 2
        rep = run_market(argv[0], market, '--gaps-ok' in argv)
        with open(out, 'w') as fh:
            json.dump(rep, fh, indent=1, default=str)
        try:
            n = record(dict(part='market', market=market,
                            first=rep['first_day'], last=rep['last_day'],
                            n=rep['n_days']), ledger)
        except CX.ContextDataError:
            os.remove(out)
            raise
    except CX.ContextDataError as exc:
        print('STOPPED: %s' % exc)
        return 2
    print(text(rep))
    print('\nwave-forty report -> %s' % out)
    print('read recorded (%d entries in %s)' % (n, HISTORY_LEDGER))
    return 0


if __name__ == '__main__':
    sys.exit(main())
