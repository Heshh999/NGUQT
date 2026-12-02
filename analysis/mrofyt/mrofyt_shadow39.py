#!/usr/bin/env python3
"""mrofyt_shadow39.py - MROF-YT-W39-SHADOW-1.0

MROF_YT_WAVE39_SHADOW_REGISTRATION.md turned into running code: the
third step. E tracked on sessions nothing has read; B on NQ and ES, a
new and narrower claim; A reported beside on NQ. The rules are wave
twenty-four's own functions under wave twenty-five's costs.

    part one   B on ES's later months, 2026-07-01 to 2026-11-13, once
    part two   the forward record from 2026-11-16, read four times:
               to 2027-02-12, 2027-05-14, 2027-08-13 and 2027-11-12

    python3 mrofyt_shadow39.py "<ES exports>" --market ES --later-months
                               --out w39_es_later.json
    python3 mrofyt_shadow39.py "<NQ exports>" --market NQ --read 1
                               --out w39_nq_1.json
    python3 mrofyt_shadow39.py "<ES exports>" --market ES --read 1
                               --out w39_es_1.json
    python3 mrofyt_shadow39.py "<RTY exports>" --market RTY --read 1
                               --out w39_rty_1.json
    python3 mrofyt_shadow39.py --decide w39_nq_1.json w39_es_1.json
                               w39_rty_1.json
    options: --stamps-tz UTC|ET  --stamps end|start  --gaps-ok

Each read is made once and recorded before any result is shown. A read
needs exports that go past its last session. Read-only; no order is
placed, and no verdict here authorizes one.
"""
import collections
import datetime
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import mrofyt_confirm25 as W25       # noqa: E402
import mrofyt_context as CX          # noqa: E402
import mrofyt_markets28 as W28       # noqa: E402
import mrofyt_range34 as W34         # noqa: E402
import mrofyt_screen15 as S          # noqa: E402
import mrofyt_stretchfade as SF      # noqa: E402

W39_VERSION = 'MROF-YT-W39-SHADOW-1.0'
REGISTRATION = 'MROF_YT_WAVE39_SHADOW_REGISTRATION.md'
HISTORY_LEDGER = W25.HISTORY_LEDGER
MARKETS = ('NQ', 'ES', 'RTY')
LATER_MARKET = 'ES'                   # part one
B_MARKETS = ('NQ', 'ES')              # the claim
A_MARKET = 'NQ'                       # reported beside
LATER = (W25.LATER_FROM, W25.LATER_TO)
FORWARD_FROM = '20261116'
READS = collections.OrderedDict((
    (1, '20270212'), (2, '20270514'), (3, '20270813'), (4, '20271112')))
HISTORY_BEFORE = W25.LATER_FROM       # "the sessions before 2026-07-01"
MIN_DAYS = W25.WINDOW_MIN_N           # 30 days of B
MIN_WEEKS = 12                        # weeks with a trade, E together
SE_LATER, SE_FORWARD = 2.0, 2.5
MIN_SHARE = 85                        # trading days in 100 weekdays
IN_LINE, WEAK, COLLAPSED, TOO_FEW = 'IN LINE', 'WEAK', 'COLLAPSED', \
    'TOO FEW'
UNIT = W25.UNIT


def _date(s):
    return datetime.date(int(s[:4]), int(s[4:6]), int(s[6:8]))


def next_day(s):
    return (_date(s) + datetime.timedelta(days=1)).strftime('%Y%m%d')


def weekdays_in(first, last):
    d, n = _date(first), 0
    while d <= _date(last):
        n += d.weekday() < 5
        d += datetime.timedelta(days=1)
    return n


# ---------------------------------------------------------------------
# the verdict of a series, and what is tracked
# ---------------------------------------------------------------------
def verdict(values, enough, k):
    """Wave twenty-five's 2b verdict with `enough` results and k plain
    standard errors: IN LINE, WEAK, COLLAPSED or TOO FEW."""
    n = len(values)
    out = dict(n=n)
    if n:
        m = S.mean(values)
        out.update(net=round(m, 3),
                   won=round(sum(1 for x in values if x > 0) / n, 4))
    if n >= 2:
        se = S.stdev(values) / math.sqrt(n)
        out['standard_error'] = round(se, 3)
    if n < max(enough, 2):           # a standard error needs two
        out['status'] = TOO_FEW
        return out
    out['status'] = IN_LINE if m > 0 else (
        WEAK if m >= -k * se else COLLAPSED)
    return out


def tracked(market, dropped):
    """The rules computed on a market in part two: E unless it was
    dropped, B on NQ and ES unless the claim ended, and A beside on NQ
    while anything is tracked there."""
    out = []
    if 'E' not in dropped:
        out.append('E')
    if market in B_MARKETS and 'B' not in dropped:
        out.append('B')
    if out and market == A_MARKET:
        out.append('A')
    return tuple(out)


def by_month(pairs):
    out = collections.OrderedDict()
    for s, x in sorted(pairs):
        out.setdefault(s[:6], []).append(x)
    return collections.OrderedDict(
        (m, dict(n=len(v), net=round(S.mean(v), 3))) for m, v in out.items())


def weekly_sums(series):
    """One number for each ISO week with a trade: the sum of the net
    results of every series' trades entered in it."""
    by = collections.OrderedDict()
    for pairs in series:
        for s, x in pairs:
            by.setdefault(W28.week_of(s), []).append(x)
    return [sum(by[w]) for w in sorted(by)]


def together(reports):
    """B on the markets given together: for every session that is an
    eligible session of the window on one of them, the average of the
    markets' results that day, a market without a trade counting 0."""
    res = [dict((s, x) for s, x in r['rules']['B']['series'])
           for r in reports]
    days = sorted(set().union(*[set(r['sessions_list']) for r in reports]))
    return [(s, S.mean([x.get(s, 0.0) for x in res])) for s in days]


# ---------------------------------------------------------------------
# one read of one market
# ---------------------------------------------------------------------
def read(path, market, refuse, stamps_tz='UTC', stamps='end'):
    """Wave twenty-two's reader with the refusal at `refuse` for this
    call, put back whatever happens."""
    old = CX.REFUSE_FROM
    CX.REFUSE_FROM = refuse
    try:
        rd = SF.VolReader(market, stamps_tz, stamps, None)
        rd.read_path(path)
    finally:
        CX.REFUSE_FROM = old
    if not rd.days:
        raise CX.ContextDataError(CX._nothing_read(
            rd, market, 'before %s' % refuse))
    return rd, rd.check_stamps()


def run_window(path, market, part, k, rules, stamps_tz='UTC', stamps='end',
               gaps_ok=False):
    """The rules of `rules` on one market over a window: part one's
    (part 'later') or read k's (part 'forward')."""
    first, last = LATER if part == 'later' else (FORWARD_FROM, READS[k])
    refuse = next_day(last)
    unused = 'Nothing was computed, and the read was not used up.'
    rd, chk = read(path, market, refuse, stamps_tz, stamps)
    last_read = max(s for (_c, s) in rd.days)
    if last_read >= refuse:                      # the gate did not hold
        raise CX.ContextDataError('a session after %s was read (%s). '
                                  'Nothing was computed.' % (last, last_read))
    if not rd.refused_sessions:
        raise CX.ContextDataError(
            'these %s exports do not go past %s: a read needs exports made '
            'after its last session, so that its window is whole. Export '
            'again and run it then. %s' % (market, last, unused))
    days, order, chain = S.build(rd)
    before = sum(1 for r in chain if r['session'] < first)
    inside = [r for r in chain if first <= r['session'] <= last]
    if before < W25.HISTORY_MIN_DAYS:
        raise CX.ContextDataError(
            'only %d trading days before %s: the rules need their '
            'histories. Give the folder with EVERY %s contract. %s'
            % (before, first, market, unused))
    wd = weekdays_in(first, last)
    if 100 * len(inside) < MIN_SHARE * wd:
        raise CX.ContextDataError(
            'these exports hold only %d trading days of the %d weekdays '
            'from %s to %s: a contract is missing or was not exported to '
            'the end. %s' % (len(inside), wd, first, last, unused))
    g = W25.gaps(chain)
    holes = [x for x in g if x[1] > first]
    if holes or (g and not gaps_ok):
        raise CX.ContextDataError(
            'the %s exports have no cash session between %s: a contract '
            'was not exported. %s%s' % (
                market, W25._gap_text(holes or g), unused,
                '' if holes else ' If the feed has no bars for those '
                'days, add --gaps-ok.'))
    rets = [r['ret'] for r in inside if r['ret'] is not None]
    bench = dict.fromkeys(S.HALVES, S.mean(rets) if rets else 0.0)
    old = [r for r in chain if r['session'] < HISTORY_BEFORE]
    bench_old = dict.fromkeys(S.HALVES, 0.0)
    bench_old.update(S.session_returns(old))
    out = collections.OrderedDict()
    with W25.costs(market) as c:
        for rule in rules:
            trades, notes = S.rule_e(chain) if rule == 'E' else (
                S.rule_a(days, order) if rule == 'A' else
                S.rule_b(days, order, chain))
            pairs = S.nets(rule, [t for t in trades
                                  if first <= t['session'] <= last], bench)
            hist = [x for _s, x in S.nets(
                rule, [t for t in trades if t['session'] < HISTORY_BEFORE],
                bench_old)]
            judged = rule == 'B'
            res = verdict([x for _s, x in pairs],
                          MIN_DAYS if judged else 0,
                          SE_LATER if part == 'later' else SE_FORWARD)
            if not judged:
                del res['status']
            res.update(
                rule=rule, name=S.NAMES[rule], notes=notes,
                series=[[s, round(x, 4)] for s, x in pairs],
                by_month=by_month(pairs),
                history=dict(n=len(hist),
                             net=round(S.mean(hist), 3) if hist else None))
            out[rule] = res
    win = [s for s in order if first <= s <= last]
    return dict(
        wave39=W39_VERSION, registration=REGISTRATION, part=part, read=k,
        market=market, files=len(rd.files), bad_lines=rd.bad_lines,
        stamp_check=chk, window=[first, last], weekdays=wd,
        trading_days=len(inside), sessions=len(win), sessions_list=win,
        first_session=inside[0]['session'],
        last_session=inside[-1]['session'], last_session_read=last_read,
        refused=len(rd.refused_sessions), history_days=before,
        gaps=[list(x) for x in g],
        costs=dict(tick=c['tick'], round_trip=c['rt'], stop=c['stop']),
        days_by_month=collections.OrderedDict(
            (m, sum(1 for r in inside if r['session'][:6] == m))
            for m in sorted({r['session'][:6] for r in inside})),
        rules=out, n_trades=sum(v['n'] for v in out.values()))


# ---------------------------------------------------------------------
# the verdicts of a forward read, from its reports
# ---------------------------------------------------------------------
def decide(reps, dropped=()):
    """The verdicts of one read of part two from its markets' reports.
    dropped: the rules dropped before this read."""
    for r in reps:
        if r.get('wave39') != W39_VERSION or r.get('part') != 'forward':
            raise CX.ContextDataError(
                'a report is not a forward read of %s. Nothing was '
                'decided.' % W39_VERSION)
    ks = sorted({r['read'] for r in reps})
    by = {r['market']: r for r in reps}
    want = [m for m in MARKETS if tracked(m, dropped)]
    if len(ks) != 1 or len(by) != len(reps) or sorted(by) != sorted(want):
        raise CX.ContextDataError(
            'the reports of one read are needed, each once: %s. Nothing '
            'was decided.' % (', '.join(want) or 'nothing is tracked'))
    for m in want:
        if tuple(by[m]['rules']) != tracked(m, dropped):
            raise CX.ContextDataError(
                'the %s report does not hold the rules tracked there (%s). '
                'Nothing was decided.' % (m, ', '.join(tracked(m, dropped))))
    k = ks[0]
    out = dict(wave39=W39_VERSION, part='decide', read=k,
               window=[FORWARD_FROM, READS[k]], dropped_before=sorted(dropped),
               e=None, b=None, b_together=None, a=None)
    now = []
    if 'E' not in dropped:
        ser = collections.OrderedDict(
            (m, [(s, x) for s, x in by[m]['rules']['E']['series']])
            for m in MARKETS)
        e = verdict(weekly_sums(ser.values()), MIN_WEEKS, SE_FORWARD)
        e['alone'] = collections.OrderedDict(
            (m, dict((q, by[m]['rules']['E'].get(q))
                     for q in ('n', 'net', 'standard_error')))
            for m in MARKETS)
        e['trades'] = sum(len(v) for v in ser.values())
        out['e'] = e
        if e['status'] == COLLAPSED:
            now.append('E')
    if 'B' not in dropped:
        out['b'] = collections.OrderedDict(
            (m, verdict([x for _s, x in by[m]['rules']['B']['series']],
                        MIN_DAYS, SE_FORWARD)) for m in B_MARKETS)
        out['b_together'] = W34.paired(together([by[m] for m in B_MARKETS]))
        if any(v['status'] == COLLAPSED for v in out['b'].values()):
            now.append('B')
    if A_MARKET in by and 'A' in by[A_MARKET]['rules']:
        out['a'] = dict((q, by[A_MARKET]['rules']['A'].get(q))
                        for q in ('n', 'net', 'won', 'standard_error'))
    out['dropped_now'] = now
    return out


# ---------------------------------------------------------------------
# text
# ---------------------------------------------------------------------
def _span(w):
    return '%s-%s-%s to %s-%s-%s' % (w[0][:4], w[0][4:6], w[0][6:],
                                     w[1][:4], w[1][4:6], w[1][6:])


def _line(v):
    if not v['n']:
        return 'n    0'
    return 'n %4d  won %2.0f%%  net %+8.2f%s' % (
        v['n'], 100 * v['won'], v['net'],
        '  (standard error %.2f)' % v['standard_error']
        if 'standard_error' in v else '')


def _months(bm):
    return ['    ' + '   '.join('%s n %d net %+.2f' % (m, x['n'], x['net'])
                                for m, x in chunk)
            for chunk in (list(bm.items())[i:i + 4]
                          for i in range(0, len(bm), 4))]


def text(rep):
    L = []
    if rep['part'] in ('later', 'forward'):
        later = rep['part'] == 'later'
        L += ['*** %s: %s sessions %s, once. ***' % (
            'PART ONE' if later else 'THE FORWARD RECORD, READ %d OF %d'
            % (rep['read'], len(READS)), rep['market'],
            _span(rep['window'])), '',
            '%s  %s  %d trading days (%s .. %s), %d usable' % (
                rep['wave39'], rep['market'], rep['trading_days'],
                rep['first_session'], rep['last_session'], rep['sessions']),
            'Sessions after %s were refused unread (%d in these files); the '
            'last one read is %s.' % (rep['window'][1], rep['refused'],
                                      rep['last_session_read']),
            ('About 96 sessions cannot prove a rule of this size; only '
             'COLLAPSED counts against the claim.') if later else
            ('The record can show a rule breaking; it cannot prove one. '
             'Only COLLAPSED drops a rule.'), '']
        for rule, v in rep['rules'].items():
            L += ['%-2s %s   [%s]' % (rule, v['name'], UNIT[rule]),
                  '    ' + _line(v)]
            if 'status' in v:
                L.append('    %s' % v['status'])
            h = v['history']
            L.append('    over the sessions before 2026-07-01: n %d, net %s'
                     % (h['n'], 'n/a' if h['net'] is None
                        else '%+.2f' % h['net']))
            if v['by_month']:
                L.append('    by month of entry:')
                L += _months(v['by_month'])
            if v['notes']:
                L.append('    notes: %s' % json.dumps(v['notes'],
                                                      sort_keys=True))
            L.append('')
        if later:
            b = rep['rules']['B']['status']
            L.append('THE CLAIM (B on NQ and ES): %s' % (
                'ENDED. B is not tracked in part two.' if b == COLLAPSED
                else 'STANDS for part two. Nothing is proved.'))
        else:
            L.append('The verdicts of this read come from its reports: '
                     '--decide.')
    else:
        L += ['%s  the forward record, read %d of %d: sessions %s' % (
            rep['wave39'], rep['read'], len(READS), _span(rep['window'])),
            '  COLLAPSED: below 0 by more than two and a half standard '
            'errors. Only COLLAPSED drops a rule.', '']
        e = rep['e']
        if e is None:
            L.append('E  dropped at an earlier read; not tracked.')
        else:
            L += ['E  on NQ, ES and RTY together   [one number a week, %s]'
                  % UNIT['E'],
                  '    weeks with a trade %d (%d trades)   %s' % (
                      e['n'], e['trades'],
                      'mean %+.2f%s' % (
                          e['net'], '  (standard error %.2f)'
                          % e['standard_error'] if 'standard_error' in e
                          else '') if e['n'] else ''),
                  '    %s' % e['status'],
                  '    alone (reported): ' + '; '.join(
                      '%s n %d%s' % (m, v['n'], '' if not v['n'] else
                                     ' net %+.2f' % v['net'])
                      for m, v in e['alone'].items())]
        L.append('')
        if rep['b'] is None:
            L.append('B  the claim ended earlier; not tracked.')
        else:
            for m, v in rep['b'].items():
                L += ['B  on %s   [%s]' % (m, UNIT['B']),
                      '    ' + _line(v), '    %s' % v['status']]
            t = rep['b_together']
            L.append('B  on NQ and ES together (reported): a session on '
                     'average %s, weekly t %s' % (
                         'n/a' if t['mean'] is None else '%+.3f' % t['mean'],
                         'n/a' if t['t'] is None else '%+.2f' % t['t']))
        L.append('')
        if rep['a'] is not None:
            L += ['A  on NQ (reported, never judged)   [%s]' % UNIT['A'],
                  '    ' + _line(rep['a']), '']
        L += ['DROPPED AT THIS READ: %s' % (
            ', '.join(rep['dropped_now']) or 'none'),
            'No verdict here authorizes an order.']
    L.append('Minute bars, costs charged; not P&L. No order was placed.')
    return '\n'.join(L)


# ---------------------------------------------------------------------
# the ledger: every read once, and what was dropped
# ---------------------------------------------------------------------
def entries(path):
    return [r for r in W25.ledger_doc(path).get('reads', [])
            if r.get('version') == W39_VERSION]


def later_status(es):
    """Part one's verdict on record, or None while it is not read."""
    for r in es:
        if r.get('part') == 'later':
            return r.get('status')
    return None


def dropped_so_far(es):
    out = set()
    if later_status(es) == COLLAPSED:
        out.add('B')
    for r in es:
        if r.get('part') == 'decide':
            out.update(r.get('dropped', []))
    return out


def read_made(es, part, market, k=None):
    return any(r.get('part') == part and r.get('market') == market and
               r.get('read') == k for r in es)


def undecided(es):
    """The reads of part two that have a market on record and no
    verdict yet."""
    done = {r.get('read') for r in es if r.get('part') == 'decide'}
    return sorted({r.get('read') for r in es
                   if r.get('part') == 'forward'} - done)


def _append(path, entry):
    doc = W25.ledger_doc(path)
    entry = dict(entry, version=W39_VERSION,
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
    e = dict(part=rep['part'], read=rep['read'], market=rep['market'],
             first=rep['first_session'], last=rep['last_session'],
             n=rep['n_trades'])
    if rep['part'] == 'later':
        e['status'] = rep['rules']['B']['status']
    return _append(path, e)


def record_decide(rep, path):
    statuses = collections.OrderedDict()
    if rep['e'] is not None:
        statuses['E'] = rep['e']['status']
    for m, v in (rep['b'] or {}).items():
        statuses['B %s' % m] = v['status']
    return _append(path, dict(part='decide', read=rep['read'],
                              statuses=statuses,
                              dropped=rep['dropped_now']))


# ---------------------------------------------------------------------
# command
# ---------------------------------------------------------------------
def _main_decide(files, ledger):
    try:
        reps = []
        for f in files:
            with open(f) as fh:
                reps.append(json.load(fh))
        es = entries(ledger)
        ks = {r.get('read') for r in reps if isinstance(r, dict)}
        # what was dropped when this read's reports were made: by part
        # one, and by the verdicts of the other reads on record
        rep = decide(reps, dropped_so_far(
            [r for r in es if not (r.get('part') == 'decide' and
                                   r.get('read') in ks)]))
        for r in reps:
            if not read_made(es, 'forward', r['market'], r['read']):
                raise CX.ContextDataError(
                    'the ledger has no read %d of %s: its report is not '
                    "this ledger's. Nothing was decided."
                    % (r['read'], r['market']))
        n = None
        if not any(r.get('part') == 'decide' and r.get('read') == rep['read']
                   for r in es):
            n = record_decide(rep, ledger)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print('STOPPED: cannot read the reports (%s).' % exc)
        return 2
    except CX.ContextDataError as exc:
        print('STOPPED: %s' % exc)
        return 2
    print(text(rep))
    print('verdicts %s (%s)' % (
        'recorded' if n else 'already on record', HISTORY_LEDGER))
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
    if '--decide' in argv:
        return _main_decide(argv[argv.index('--decide') + 1:], ledger)
    if argv[0].startswith('--'):
        print(__doc__)
        return 2
    stz = (arg('--stamps-tz') or 'UTC').upper()
    stp = (arg('--stamps') or 'end').lower()
    market = (arg('--market') or '').upper()
    later = '--later-months' in argv
    try:
        k = int(arg('--read')) if '--read' in argv else None
    except (TypeError, ValueError):
        k = 0
    if market not in MARKETS:
        print('STOPPED: --market is one of %s.' % ', '.join(MARKETS))
        return 2
    if later == (k is not None) or (k is not None and k not in READS):
        print('STOPPED: give either --later-months (part one, ES) or '
              '--read 1, 2, 3 or 4 (part two).')
        return 2
    if later and market != LATER_MARKET:
        print('STOPPED: part one reads %s only. Nothing was read.'
              % LATER_MARKET)
        return 2
    out = arg('--out')
    if out and not W25.can_write(out):
        print('STOPPED: %s cannot be written (does the folder exist?). '
              'Nothing was read.' % out)
        return 2
    part = 'later' if later else 'forward'
    try:
        es = entries(ledger)
        if read_made(es, part, market, k):
            print('REFUSED: this read of %s has been made (%s). Each read '
                  'is made once.' % (market, HISTORY_LEDGER))
            return 2
        if later:
            rules = ('B',)
        else:
            if later_status(es) is None:
                print("STOPPED: part one (ES's later months) has not been "
                      'read: it comes first. Nothing was read.')
                return 2
            wait = [j for j in undecided(es) if j != k]
            if wait:
                print('STOPPED: read %d has reports and no verdicts yet: '
                      'run --decide on them first. Nothing was read.'
                      % wait[0])
                return 2
            rules = tracked(market, dropped_so_far(es))
            if not rules:
                print('STOPPED: nothing is tracked on %s any more. Nothing '
                      'was read.' % market)
                return 2
        rep = run_window(argv[0], market, part, k, rules, stz, stp,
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
        print('\nwave-thirty-nine report -> %s' % out)
    print('read recorded (%d read(s) in %s)' % (n, HISTORY_LEDGER))
    return 0


if __name__ == '__main__':
    sys.exit(main())
