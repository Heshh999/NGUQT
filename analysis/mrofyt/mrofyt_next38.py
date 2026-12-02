#!/usr/bin/env python3
"""mrofyt_next38.py - MROF-YT-W38-NEXT-1.0

MROF_YT_WAVE38_NEXT_REGISTRATION.md turned into running code: the next
forecast of wave thirty-six, on sessions it has not seen.

    HAR      wave thirty-four's three past ranges
    BASE     HAR and the index's last value
    NEXT     HAR, the index with its week and month, yesterday's move,
             Fed, CPI and jobs-report days
    NEXT5    NEXT's inputs and the first five minutes (after 09:35)
    NEXT30   NEXT's inputs and the first thirty minutes (after 10:00)

Each is fitted once on the sessions before 2026-07-01 and then set to
the sessions of 2026-07-01 to 2026-11-13, which no range tool has read.

    python3 mrofyt_next38.py "<NQ exports>" --market NQ --iv VXNCLS.csv
                             --events events.csv --out w38_nq.json
    python3 mrofyt_next38.py "<ES exports>" --market ES --iv VIXCLS.csv
                             --events events.csv --out w38_es.json
    python3 mrofyt_next38.py "<RTY exports>" --market RTY --iv RVXCLS.csv
                             --events events.csv --out w38_rty.json
    python3 mrofyt_next38.py --decide w38_nq.json w38_es.json w38_rty.json
    options: --stamps-tz UTC|ET  --stamps end|start  --gaps-ok

Each read is made once and recorded before any result is shown. Sessions
from 2026-11-16 are never read. Read-only; nothing here trades and no
order is placed.
"""
import collections
import datetime
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import mrofyt_confirm25 as W25       # noqa: E402
import mrofyt_context as CX          # noqa: E402
import mrofyt_range34 as W34         # noqa: E402
import mrofyt_range36 as W36         # noqa: E402
import mrofyt_screen15 as S          # noqa: E402
import mrofyt_stretchfade as SF      # noqa: E402

W38_VERSION = 'MROF-YT-W38-NEXT-1.0'
REGISTRATION = 'MROF_YT_WAVE38_NEXT_REGISTRATION.md'
HISTORY_LEDGER = W25.HISTORY_LEDGER
MARKETS, JUDGED_ON = W34.MARKETS, W34.JUDGED_ON
FIT_BEFORE = W25.LATER_FROM                    # 2026-07-01
WINDOW = (W25.LATER_FROM, W25.LATER_TO)        # to 2026-11-13
REFUSE = W25.LATER_REFUSE_FROM                 # the gate, for these reads
MIN_WINDOW = 80                      # compared sessions the window needs
EVENTS_REACH = collections.OrderedDict((   # days before the window's end
    ('FOMC', 60), ('CPI', 30), ('NFP', 30)))
LEVELS = W36.LEVELS
NEXT_INPUTS = ('H', 'I3', 'L', 'EV')
FORECASTS = collections.OrderedDict((
    ('HAR', ('y', ('H',))),
    ('BASE', ('y', ('H', 'I'))),
    ('NEXT', ('y', NEXT_INPUTS)),
    ('REST5', ('y5', NEXT_INPUTS)),
    ('NEXT5', ('y5', NEXT_INPUTS + ('F5',))),
    ('REST30', ('y30', NEXT_INPUTS)),
    ('NEXT30', ('y30', NEXT_INPUTS + ('F30',)))))
STATEMENTS = collections.OrderedDict((   # d = the first's loss - the 2nd's
    ('NEXT BEATS HAR', ('HAR', 'NEXT')),
    ('NEXT BEATS BASE', ('BASE', 'NEXT')),
    ('THE 09:35 UPDATE', ('REST5', 'NEXT5')),
    ('THE 10:00 UPDATE', ('REST30', 'NEXT30'))))
MAIN = 'NEXT BEATS HAR'
UPDATES = collections.OrderedDict((
    ('09:35', ('THE 09:35 UPDATE', 'NEXT5')),
    ('10:00', ('THE 10:00 UPDATE', 'NEXT30'))))
ODDS_OF = ('NEXT', 'NEXT5', 'NEXT30')
HOLDS, AGAINST, MIXED = 'HOLDS UP', 'AGAINST', 'MIXED'
_r = W34._r


def _date(s):
    return datetime.date(int(s[:4]), int(s[4:6]), int(s[6:8]))


def in_window(session):
    return WINDOW[0] <= session <= WINDOW[1]


# ---------------------------------------------------------------------
# the read and the checks made before any forecast
# ---------------------------------------------------------------------
def read(path, market, stamps_tz='UTC', stamps='end'):
    """Wave twenty-two's reader over `market`'s exports with the refusal
    at 2026-11-14 for this call, put back whatever happens."""
    old = CX.REFUSE_FROM
    CX.REFUSE_FROM = REFUSE
    try:
        rd = SF.VolReader(market, stamps_tz, stamps, None)
        rd.read_path(path)
    finally:
        CX.REFUSE_FROM = old
    if not rd.days:
        raise CX.ContextDataError(CX._nothing_read(
            rd, market, 'before %s' % REFUSE))
    return rd, rd.check_stamps()


def events_short(events):
    """The kinds whose last date in the events file is too early for
    the window: none within the last 60 days of it for FOMC, the last
    30 for CPI and for NFP, or after it."""
    end = _date(WINDOW[1])
    out = []
    for kind, reach in EVENTS_REACH.items():
        first = (end - datetime.timedelta(days=reach - 1)).strftime(
            '%Y%m%d')
        if not any(d >= first for d in events.get(kind, ())):
            out.append(kind)
    return out


def window_holes(gaps):
    """The holes that reach into the window."""
    return [g for g in gaps if g[1] > WINDOW[0]]


# ---------------------------------------------------------------------
# sections 2, 4 and 5: one market
# ---------------------------------------------------------------------
def evaluate(days, order, chain, ivs, events):
    """Everything of one market: each forecast fitted once on the
    compared sessions before 2026-07-01, then set to the window's."""
    rows = W36.usable(W36.table(days, order, chain, ivs, events))
    past = [r for r in rows if r['session'] < FIT_BEFORE]
    win = [r for r in rows if in_window(r['session'])]
    if len(win) < MIN_WINDOW:
        raise CX.ContextDataError(
            'only %d sessions from %s to %s can be compared; %d are '
            'needed. Do the exports, the index file and the events file '
            'reach %s? Nothing was computed, and the read was not used '
            'up.' % (len(win), WINDOW[0], WINDOW[1], MIN_WINDOW, WINDOW[1]))
    ses = [r['session'] for r in win]
    loss = {}
    models, fits = collections.OrderedDict(), collections.OrderedDict()
    odds = collections.OrderedDict()
    for name, (key, groups) in FORECASTS.items():
        x_of = W36.inputs(groups)
        b = W36.fit(past, x_of, key, name)
        res = [r[key] - W36.predict(b, x_of(r)) for r in past]
        cuts = W36.level_errors(res)
        fc = [W36.predict(b, x_of(r)) for r in win]
        err = [r[key] - f for r, f in zip(win, fc)]
        loss[name] = dict(zip(ses, [e * e for e in err]))
        models[name] = dict(
            of=W36.QUANTITIES[key], inputs=len(b) - 1, n=len(win),
            loss=_r(S.mean(list(loss[name].values())), 7),
            error=_r(S.mean(err), 5),
            rank=_r(W36.rank_corr(fc, [r[key] for r in win]), 4))
        fits[name] = dict(
            rows=len(past), coefficients=[_r(v, 6) for v in b],
            levels=collections.OrderedDict(
                (str(p), _r(c, 6)) for p, c in cuts.items()),
            error_sd=_r(S.stdev(res), 5))
        if name in ODDS_OF:
            hits = collections.OrderedDict(
                (str(p), sum(1 for e in err if e <= cuts[p]))
                for p in LEVELS)
            odds[name] = dict(n=len(win), hits=hits, share=collections.
                              OrderedDict((p, round(h / float(len(win)), 4))
                                          for p, h in hits.items()))
    statements = collections.OrderedDict()
    for name, (a, b) in STATEMENTS.items():
        d = [(s, loss[a][s] - loss[b][s]) for s in ses]
        statements[name] = W34.paired(d)
        statements[name]['series'] = collections.OrderedDict(
            (s, round(v, 9)) for s, v in d)
    return dict(
        sessions=sum(1 for s in order if in_window(s)), compared=len(win),
        fitted=len(past), first_fitted=past[0]['session'],
        last_fitted=past[-1]['session'], first_session=ses[0],
        last_session=ses[-1], models=models, statements=statements,
        odds=odds, fits=fits)


def run_market(path, market, iv_path, events_path, stamps_tz='UTC',
               stamps='end', gaps_ok=False):
    if market not in MARKETS:
        raise CX.ContextDataError('--market is one of %s'
                                  % ', '.join(MARKETS))
    ivs = W34.read_iv(iv_path, market)
    events = W34.read_events(events_path)
    short = events_short(events)
    if short:
        raise CX.ContextDataError(
            'the events file ends before the window does: no late date '
            'of %s. It needs every Fed, CPI and jobs-report day to %s. '
            'Nothing was read.' % (', '.join(short), WINDOW[1]))
    rd, chk = read(path, market, stamps_tz, stamps)
    last_read = max(s for (_c, s) in rd.days)
    if last_read >= REFUSE:                      # the gate did not hold
        raise CX.ContextDataError('a session from 2026-11-14 on was read '
                                  '(%s). Nothing was computed.' % last_read)
    days, order, chain = S.build(rd)
    if len(order) < W25.MIN_SESSIONS:
        raise CX.ContextDataError(
            'only %d usable %s sessions: this needs years of minute bars. '
            'Nothing was computed.' % (len(order), market))
    g = W25.gaps(chain)
    inside = window_holes(g)
    if inside or (g and not gaps_ok):
        raise CX.ContextDataError(
            'the %s exports have no cash session between %s: a contract was '
            'not exported. Nothing was computed, and the read was not used '
            'up. Export it and run again%s.' % (
                market, W25._gap_text(inside or g),
                '' if inside else '; if the feed has no bars for those '
                'days, add --gaps-ok'))
    res = evaluate(days, order, chain, ivs, events)
    rep = dict(
        wave38=W38_VERSION, registration=REGISTRATION, part='market',
        market=market, files=len(rd.files), stamp_check=chk,
        window=list(WINDOW), fitted_before=FIT_BEFORE,
        trading_days=sum(1 for r in chain if in_window(r['session'])),
        last_session_read=last_read, refused=len(rd.refused_sessions),
        gaps=[list(x) for x in g],
        index=dict(series=W34.SERIES[market],
                   last_used=max(d for d, _v in ivs if d < last_read)
                   if ivs[0][0] < last_read else None),
        events_given=sorted(events))
    rep.update(res)
    return rep


# ---------------------------------------------------------------------
# section 4: the verdicts, from the three reports
# ---------------------------------------------------------------------
def verdict(es, rty):
    """HOLDS UP when the mean of d is above 0 on ES and on RTY, AGAINST
    when it is at or below 0 on both, MIXED otherwise."""
    if es > 0 and rty > 0:
        return HOLDS
    if es <= 0 and rty <= 0:
        return AGAINST
    return MIXED


def decide(reps):
    for r in reps:
        if r.get('wave38') != W38_VERSION or r.get('part') != 'market':
            raise CX.ContextDataError('a report is not one of %s. Nothing '
                                      'was decided.' % W38_VERSION)
    by = {r['market']: r for r in reps}
    missing = [m for m in MARKETS if m not in by]
    if missing or len(by) != len(reps):
        raise CX.ContextDataError(
            'the reports of %s are needed, each once. Nothing was decided.'
            % ', '.join(missing or MARKETS))
    sts = collections.OrderedDict()
    for name in STATEMENTS:
        ser = collections.OrderedDict(
            (m, by[m]['statements'][name]['series']) for m in MARKETS)
        means = collections.OrderedDict(
            (m, S.mean(list(ser[m].values()))) for m in MARKETS)
        sts[name] = dict(
            means=collections.OrderedDict(
                (m, _r(v, 7)) for m, v in means.items()),
            pooled=W34.paired(W36.over_both([ser[m] for m in JUDGED_ON])),
            status=verdict(*(means[m] for m in JUDGED_ON)))
    main_ok = sts[MAIN]['status'] != AGAINST
    updates = collections.OrderedDict(
        (clock, bool(main_ok and sts[name]['status'] != AGAINST))
        for clock, (name, _f) in UPDATES.items())
    used = ['NEXT' if main_ok else 'HAR'] + [
        f for clock, (_n, f) in UPDATES.items() if updates[clock]]
    return dict(
        wave38=W38_VERSION, part='decide', window=list(WINDOW),
        statements=sts, before_the_open=used[0], updates=updates,
        starts_from=collections.OrderedDict(
            (m, collections.OrderedDict(
                (f, by[m]['fits'][f]) for f in used)) for m in MARKETS),
        odds=collections.OrderedDict(
            (m, collections.OrderedDict(
                (f, by[m]['odds'][f]['share']) for f in ODDS_OF))
            for m in MARKETS),
        compared=collections.OrderedDict(
            (m, by[m]['compared']) for m in MARKETS))


# ---------------------------------------------------------------------
# text, ledger, command
# ---------------------------------------------------------------------
_f, _pct = W36._f, W36._pct
WHAT = collections.OrderedDict((
    ('HAR', 'the three past ranges'),
    ('NEXT', 'HAR, the index\'s week and month, yesterday\'s move, the '
             'event days')))


def _span(w):
    return '%s-%s-%s to %s-%s-%s' % (w[0][:4], w[0][4:6], w[0][6:],
                                     w[1][:4], w[1][4:6], w[1][6:])


def text(rep):
    L = []
    if rep['part'] == 'market':
        L += ['%s  %s  the window %s .. %s' % (
            rep['wave38'], rep['market'], rep['window'][0],
            rep['window'][1]),
            'The next forecast on sessions it has not seen.',
            '  Each forecast is fitted once, on the sessions before '
            '2026-07-01.',
            '  index %s; fitted on %d compared sessions (%s .. %s)' % (
                rep['index']['series'], rep['fitted'], rep['first_fitted'],
                rep['last_fitted']),
            '  the window: %d trading days, %d eligible sessions, %d '
            'compared (%s .. %s)' % (
                rep['trading_days'], rep['sessions'], rep['compared'],
                rep['first_session'], rep['last_session']),
            '  Sessions from 2026-11-14 on were refused unread (%d in these '
            'files); the last one read is %s.' % (
                rep['refused'], rep['last_session_read']), '',
            '  forecast  of              inputs  mean squared error  '
            'mean error  rank correlation']
        for name, v in rep['models'].items():
            L.append('  %-8s  %-14s  %6d  %18s  %10s  %16s' % (
                name, v['of'], v['inputs'], _f(v['loss'], '%.5f'),
                _f(v['error'], '%+.4f'), _f(v['rank'], '%+.3f')))
        L += ['  (mean error: above 0 when the days ran wider than '
              'forecast)', '',
              '  what the second forecast gains on the first (d, above 0 '
              'when it is the better one):',
              '  statement                d mean  weekly t']
        L += [W36._d_line(k, v) for k, v in rep['statements'].items()]
        L += ['', '  the odds in the window (reported, not judged): how '
              'often a call at each level came true',
              '  forecast      ' + ''.join('%9d%%' % p for p in LEVELS)]
        for name, o in rep['odds'].items():
            L.append('  %-13s ' % name + ''.join(
                '%10s' % _pct(o['share'][str(p)]) for p in LEVELS))
        L += ['', '  what the describing tool starts from (the constant, '
              'then the inputs in order):']
        for name, v in rep['fits'].items():
            c = [_f(x, '%+.4f') for x in v['coefficients']]
            L.append('  %-7s %s' % (name, ' '.join(c[:8])))
            if c[8:]:
                L.append('  %-7s %s' % ('', ' '.join(c[8:])))
        L.append('  the level errors of each fit, in logs:')
        for name, v in rep['fits'].items():
            L.append('  %-7s ' % name + '  '.join(
                '%s%%: %s' % (p, _f(x, '%+.4f'))
                for p, x in v['levels'].items()) +
                '   spread %s' % _f(v['error_sd'], '%.4f'))
    else:
        L += ['The next forecast on sessions it has not seen (%s).'
              % _span(rep['window']),
              '  HOLDS UP: d above 0 on ES and on RTY.  AGAINST: at or '
              'below 0 on both.  MIXED: anything else.',
              '  Only AGAINST counts against a forecast. NQ is reported, '
              'never judged.', '']
        for name, v in rep['statements'].items():
            p = v['pooled']
            L += ['%s: %s' % (name, v['status']),
                  '  d: ' + ', '.join('%s %s' % (m, _f(x, '%+.6f'))
                                      for m, x in v['means'].items()),
                  '  ES and RTY together %s, weekly t %s over %d weeks '
                  '(reported)' % (_f(p['mean'], '%+.6f'),
                                  _f(p['t'], '%+.2f'), p['weeks'])]
        b = rep['before_the_open']
        L += ['', "THE DESCRIBING TOOL'S EXPECTED RANGE",
              '  before the open: %s (%s)' % (b, WHAT[b])]
        for clock, on in rep['updates'].items():
            L.append('  the update at %s: %s' % (
                clock, 'shown' if on else 'not shown'))
        L += ['  The coefficients are each market\'s own, from the fit on '
              'the sessions before 2026-07-01.',
              '  A later file sets up the forward log on sessions from '
              '2026-11-16.', '',
              '  the odds in the window (reported, not judged):']
        for m, od in rep['odds'].items():
            for f, sh in od.items():
                L.append('  %-3s  %-6s  ' % (m, f) + '  '.join(
                    '%s%%: %s' % (p, _pct(x)) for p, x in sh.items()))
        L.append('  compared sessions: ' + ', '.join(
            '%s %d' % (m, n) for m, n in rep['compared'].items()))
    L.append('A forecast of the range, not of direction; nothing here '
             'trades. No order was placed.')
    return '\n'.join(L)


def read_made(path, market):
    return any(r.get('version') == W38_VERSION and r.get('market') == market
               for r in W25.ledger_doc(path).get('reads', []))


def record_read(rep, path):
    doc = W25.ledger_doc(path)
    doc.setdefault('reads', []).append(dict(
        version=W38_VERSION, part=rep['part'], market=rep['market'],
        first=rep['first_session'], last=rep['last_session'],
        n=rep['compared'],
        at=datetime.datetime.now(datetime.timezone.utc).strftime(
            '%Y-%m-%dT%H:%M:%SZ')))
    try:
        with open(path, 'w') as fh:
            json.dump(doc, fh, indent=1)
    except OSError as exc:
        raise CX.ContextDataError(
            'the ledger %s cannot be written (%s): no result is shown '
            'before the read is on record.' % (os.path.basename(path), exc))
    return len(doc['reads'])


def main(argv=None, ledger=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv:
        print(__doc__)
        return 2

    def arg(k):
        i = argv.index(k) + 1 if k in argv else len(argv)
        return argv[i] if i < len(argv) else None
    if '--decide' in argv:
        files = argv[argv.index('--decide') + 1:]
        try:
            reps = []
            for f in files:
                with open(f) as fh:
                    reps.append(json.load(fh))
            rep = decide(reps)
        except (OSError, ValueError, KeyError, TypeError) as exc:
            print('STOPPED: cannot read the reports (%s).' % exc)
            return 2
        except CX.ContextDataError as exc:
            print('STOPPED: %s' % exc)
            return 2
        print(text(rep))
        return 0
    if argv[0].startswith('--'):
        print(__doc__)
        return 2
    stz = (arg('--stamps-tz') or 'UTC').upper()
    stp = (arg('--stamps') or 'end').lower()
    market = (arg('--market') or '').upper()
    ledger = ledger or os.path.join(HERE, HISTORY_LEDGER)
    if market not in MARKETS:
        print('STOPPED: --market is one of %s.' % ', '.join(MARKETS))
        return 2
    if not arg('--iv'):
        print("STOPPED: give --iv, FRED's file of %s for %s. Nothing was "
              'read.' % (W34.SERIES[market], market))
        return 2
    if not arg('--events'):
        print('STOPPED: give --events, the events file: the next forecast '
              'has the event days among its inputs. Nothing was read.')
        return 2
    out = arg('--out')
    if out and not W25.can_write(out):
        print('STOPPED: %s cannot be written (does the folder exist?). '
              'Nothing was read.' % out)
        return 2
    try:
        if read_made(ledger, market):
            print('REFUSED: this wave has read %s (%s). Each read is made '
                  'once.' % (market, HISTORY_LEDGER))
            return 2
        rep = run_market(argv[0], market, arg('--iv'), arg('--events'),
                         stz, stp, '--gaps-ok' in argv)
        n = record_read(rep, ledger)
    except CX.ContextDataError as exc:
        print('STOPPED: %s' % exc)
        return 2
    if out:
        with open(out, 'w') as fh:
            json.dump(rep, fh, indent=1, default=str)
    print(text(rep))
    if out:
        print('\nwave-thirty-eight report -> %s' % out)
    print('read recorded (%d read(s) in %s)' % (n, HISTORY_LEDGER))
    return 0


if __name__ == '__main__':
    sys.exit(main())
