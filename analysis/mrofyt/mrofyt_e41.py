#!/usr/bin/env python3
"""mrofyt_e41.py - MROF-YT-W41-E-1.0

MROF_YT_WAVE41_EELSEWHERE_REGISTRATION.md turned into running code: E
(buy weakness at the close), exactly as wave twenty-four coded it, on
eight markets that are not stock indices.

    the rule      wave twenty-four's own rule_e on the daily chain wave
                  twenty-eight builds: each market's own day session,
                  its own costs
    the markets   CL NG (energy), GC SI HG (metals), 6E 6J (currencies),
                  BTC (crypto)
    the gates     before any result: the time stamps, no hole, 750
                  trading days
    one number    a trade: its return, less its cost, less being long
                  anyway for the days held, over s on the day it was
                  bought
    one market    one read, once, on the ledger
    the decision  once, on every market read: a pooled test (weekly t
                  of 2.5 or more, above zero in each half), four class
                  tests under Benjamini and Hochberg at 10 %

Sessions from 2026-07-01 are never read. Read-only; no order is placed.

    python mrofyt_e41.py "<CL minute exports>" --market CL
        --out w41_cl.json            (add --gaps-ok only where the feed
                                      has no bars for the missing days)
    python mrofyt_e41.py --decide w41_cl.json w41_gc.json ...
        shows what would be decided on; add --final to decide (once),
        and --out w41.json to keep the report
"""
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
import mrofyt_clock40 as W40         # noqa: E402

W41_VERSION = 'MROF-YT-W41-E-1.0'
REGISTRATION = 'MROF_YT_WAVE41_EELSEWHERE_REGISTRATION.md'
HISTORY_LEDGER = W25.HISTORY_LEDGER

MARKETS = tuple(W28.MARKETS)           # the registration, section 2
CLASSES = W28.CLASSES
BREAK_SHARE = W28.BREAK_SHARE          # gate 1
MIN_DAYS = 750                         # gate 3
POOL_T = 2.5
BH_Q = 0.10
MIN_MARKETS, MIN_CLASSES = 4, 2


# ---------------------------------------------------------------------
# registration 1, 4: E on one market, one number a trade
# ---------------------------------------------------------------------
def e_trades(market, tick, chain, times=1.0):
    """(wave twenty-four's trades of E, its notes, its nets over being
    long anyway in basis points) under the market's costs."""
    sess = S.session_returns(chain)
    with W28.setup(market, tick, times):
        trades, notes = S.rule_e(chain)
        pairs = S.nets('E', trades, sess)
    return trades, notes, pairs


def series_e(pairs, vol):
    """[(the day it was bought, x)]: the net over being long anyway, as
    a share, over that day's s. A trade bought before s exists is left
    out; -> (series, how many were left out)."""
    out, left = [], 0
    for session, bp in pairs:
        s = vol.get(session)
        if not s:
            left += 1
            continue
        out.append((session, bp / 1e4 / s))
    return out, left


def _bar(pairs):
    """Wave twenty-four's bar on these nets (beside)."""
    j = S.judge(pairs)
    return dict(status=j['status'], strong=j['strong'], n=j['both']['n'],
                H1=j['halves']['H1'].get('net'),
                H2=j['halves']['H2'].get('net'))


def run_market(path, market, gaps_ok=False):
    if market not in W28.MARKETS:
        raise CX.ContextDataError('unknown market %r: one of %s'
                                  % (market, ', '.join(MARKETS)))
    m = W28.MARKETS[market]
    with W28.setup(market):
        rd = W28.read(path, market)
        _days, _order, chain = S.build(rd)
    share = W40.break_share(rd)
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
    vol = L27.daily_vol(chain)
    trades, notes, pairs = e_trades(market, tick, chain)
    _t2, _n2, pairs2 = e_trades(market, tick, chain, 2.0)
    ser, left = series_e(pairs, vol)
    st = W28.stats(ser)
    held = [t['units'] for t in trades]
    bench = S.session_returns(chain)
    st.update(
        trades=len(trades), before_s=left, notes=notes,
        days_held=round(S.mean(held), 3) if held else None,
        bar=_bar(pairs), bar_costs_doubled=_bar(pairs2)['status'],
        before_costs_bp=round(1e4 * S.mean([t['gross'] for t in trades]), 3)
        if trades else None,
        after_costs_bp=round(1e4 * S.mean([t['gross'] - t['cost']
                                           for t in trades]), 3)
        if trades else None,
        over_long_anyway_bp=round(S.mean([x for _s, x in pairs]), 3)
        if pairs else None,
        costs_doubled_bp=round(S.mean([x for _s, x in pairs2]), 3)
        if pairs2 else None)
    return dict(
        wave41=W41_VERSION, registration=REGISTRATION, part='market',
        market=market, cls=m.cls,
        day_session='%02d:%02d-%02d:%02d ET' % (m.open + m.close),
        files=len(rd.files), bad_lines=rd.bad_lines,
        trading_days=len(chain), first_day=chain[0]['session'],
        last_day=chain[-1]['session'], gaps=[list(x) for x in g],
        break_share=round(share, 6),
        refused_from_gate=len(rd.refused_sessions),
        tick=dict(registered=m.tick, observed=seen, used=tick,
                  files_larger=sorted(c for c, v in per_file.items()
                                      if v and v > m.tick * (1 + 1e-9))),
        round_trip=W28.market_costs(market, tick)['rt'],
        mean_daily_return={h: bench.get(h) for h in S.HALVES},
        e=st, series=[[s, round(x, 6)] for s, x in ser],
        n_trades=len(trades))


# ---------------------------------------------------------------------
# registration 5: the decision
# ---------------------------------------------------------------------
def _pairs(reps):
    return [tuple(x) for r in reps for x in r['series']]


def decide(reps):
    """reps: this wave's market reports. -> the decision."""
    seen = set()
    for r in reps:
        if r.get('wave41') != W41_VERSION or r.get('part') != 'market':
            raise CX.ContextDataError(
                'a report is not a market report of %s' % W41_VERSION)
        if r['market'] in seen:
            raise CX.ContextDataError('two reports of %s' % r['market'])
        seen.add(r['market'])
    out = dict(
        wave41=W41_VERSION, registration=REGISTRATION, part='decide',
        markets=[mk for mk in MARKETS if mk in seen],
        classes=[c for c in CLASSES if any(r['cls'] == c for r in reps)],
        decided=False, why=None, pooled=None, class_tests=[], holds=False,
        goes_on=[], goes_on_markets=[])
    if len(reps) < MIN_MARKETS or len(out['classes']) < MIN_CLASSES:
        out['why'] = 'no decision: %d markets from %d classes; %d from %d ' \
            'are needed' % (len(reps), len(out['classes']), MIN_MARKETS,
                            MIN_CLASSES)
        return out
    out['decided'] = True
    pooled = W28.stats(_pairs(reps))
    out['holds'] = bool(pooled['t'] is not None and pooled['t'] >= POOL_T
                        and pooled['positive_halves'])
    out['pooled'] = pooled
    tests = []
    for cls in CLASSES:
        mine = [r for r in reps if r['cls'] == cls]
        cs = W28.stats(_pairs(mine))
        cs.update(cls=cls, markets=[r['market'] for r in mine])
        tests.append(cs)
    qs = DI.bh_q([c['p'] for c in tests])          # over the four
    for c, q in zip(tests, qs):
        c['q'] = q
        c['kept'] = bool(q is not None and q <= BH_Q)
        c['passes'] = bool(c['kept'] and c['positive_halves'])
    out['class_tests'] = tests
    out['goes_on'] = [c['cls'] for c in tests
                      if (c['positive_halves'] if out['holds']
                          else c['passes'])]
    out['goes_on_markets'] = [r['market'] for r in reps
                              if r['cls'] in out['goes_on']]
    return out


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
    e = rep['e']
    L = ['%s   %s (%s)   day session %s' % (
        rep['wave41'], rep['market'], rep['cls'], rep['day_session']),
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
        'One market alone is reported, never judged: the markets are '
        'judged together by --decide.',
        'E, buy weakness at the close: %d trades (%d more before s '
        'exists), held %s days on average' % (
            len(rep['series']), e['before_s'],
            'n/a' if e['days_held'] is None else '%.1f' % e['days_held']),
        '  a trade, in basis points: before costs %s, after costs %s, '
        'over being long anyway %s' % (
            _n(e['before_costs_bp'], '%+.1f'),
            _n(e['after_costs_bp'], '%+.1f'),
            _n(e['over_long_anyway_bp'], '%+.1f')),
        '  x (over being long anyway, in hundredths of s): mean %s, '
        'weekly t %s; first half %s, second half %s' % (
            _h(e['mean']).strip(), _n(e['t']), _h(e['halves']['H1']).strip(),
            _h(e['halves']['H2']).strip()),
        '  wave 24\'s bar on this market alone: %s%s (with costs doubled: '
        '%s, and %s basis points a trade over being long anyway)' % (
            e['bar']['status'], ' strong' if e['bar']['strong'] else '',
            e['bar_costs_doubled'], _n(e['costs_doubled_bp'], '%+.1f')),
        'Minute bars, costs charged; not P&L. No order was placed.']
    return '\n'.join(L)


def text_decide(rep):
    L = ['%s   THE DECISION' % rep['wave41'],
         'markets: %s' % (', '.join(rep['markets']) or 'none')]
    if not rep['decided']:
        L.append(rep['why'])
        return '\n'.join(L)
    p = rep['pooled']
    L += ['', 'THE POOLED TEST (weekly t of %.1f or more, above zero in '
          'each half)' % POOL_T,
          '  trades  weeks   mean x      t   first half  second half',
          '  %6d  %5d  %s  %s     %s      %s    %s' % (
              p['n'], p['weeks'], _h(p['mean']), _n(p['t'], '%+5.2f'),
              _h(p['halves']['H1']), _h(p['halves']['H2']),
              'E HOLDS outside stock indices' if rep['holds']
              else 'E does not hold outside stock indices'),
          '', 'THE CLASS TESTS (Benjamini-Hochberg at %.0f %% over %d)'
          % (100 * BH_Q, len(rep['class_tests'])),
          '  class        markets        trades   mean x      t      q   '
          'halves']
    for c in rep['class_tests']:
        if not c['markets']:
            L.append('  %-11s  no market read: counted, not kept'
                     % c['cls'])
            continue
        L.append('  %-11s  %-12s  %6d  %s  %s  %s   %s   %s' % (
            c['cls'], ' '.join(c['markets']), c['n'], _h(c['mean']),
            _n(c['t'], '%+5.2f'),
            ' n/a ' if c['q'] is None else '%.3f' % c['q'],
            'both up' if c['positive_halves'] else 'not both',
            'PASSES' if c['passes'] else '-'))
    on = rep['goes_on_markets']
    L += ['', 'E goes on to a forward record on: %s' % (
        ', '.join(on) if on else 'nothing. It stays a rule for the index '
        'futures.'),
        'x is a trade\'s result over being long anyway, in hundredths of '
        's. Minute bars, costs charged; not P&L. No order was placed.']
    return '\n'.join(L)


def reads(path):
    """This wave's entries on the ledger."""
    return [r for r in W25.ledger_doc(path).get('reads', [])
            if r.get('version') == W41_VERSION]


def read_made(path, market):
    return any(r.get('part') == 'market' and r.get('market') == market
               for r in reads(path))


def decision_made(path):
    return any(r.get('part') == 'decide' for r in reads(path))


def record(entry, path):
    doc = W25.ledger_doc(path)
    entry = dict(entry, version=W41_VERSION,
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
    if not final:
        print('The decision would be made on: %s.' % (
            ', '.join(sorted(have)) or 'nothing'))
        if never:
            print('Not read, and so left out for good: %s.'
                  % ', '.join(never))
        print('It is made ONCE. Nothing was computed. Add --final to make '
              'it.')
        return 0
    rep = decide(reps)
    if not rep['decided']:
        print('STOPPED: %s. Nothing was recorded.' % rep['why'])
        return 2
    if out:
        with open(out, 'w') as fh:
            json.dump(rep, fh, indent=1, default=str)
    try:
        n = record(dict(part='decide', markets=sorted(have),
                        holds=rep['holds'],
                        goes_on=rep['goes_on_markets']), ledger)
    except CX.ContextDataError:
        if out and os.path.exists(out):
            os.remove(out)
        raise
    print(text(rep))
    if out:
        print('\nwave-forty-one decision -> %s' % out)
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
        if market not in W28.MARKETS:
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
                            n=rep['n_trades']), ledger)
        except CX.ContextDataError:
            os.remove(out)
            raise
    except CX.ContextDataError as exc:
        print('STOPPED: %s' % exc)
        return 2
    print(text(rep))
    print('\nwave-forty-one report -> %s' % out)
    print('read recorded (%d entries in %s)' % (n, HISTORY_LEDGER))
    return 0


if __name__ == '__main__':
    sys.exit(main())
