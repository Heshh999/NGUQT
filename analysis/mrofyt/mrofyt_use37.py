#!/usr/bin/env python3
"""mrofyt_use37.py - MROF-YT-W37-USE-1.0

MROF_YT_WAVE37_USE_REGISTRATION.md turned into running code: A and B
with the forecast.

    BIG5     at 09:35, wave thirty-six's forecast of the rest of the day
             is above the usual of the 14 sessions before
    BIG30    the same at 10:00
    ABIG     A on BIG5 sessions only
    BBIG     B on BIG30 sessions only
    BSIZE    B sized by the 10:00 forecast over the usual
    verdict  each against its own rule: wave twenty-four's bar on NQ,
             ES and RTY, and on ES and on RTY a Sharpe at least 5 %
             higher with a lower fall ratio

    python3 mrofyt_use37.py "<NQ exports>" --market NQ --iv VXNCLS.csv
                            --out w37_nq.json
    python3 mrofyt_use37.py "<ES exports>" --market ES --iv VIXCLS.csv
                            --out w37_es.json
    python3 mrofyt_use37.py "<RTY exports>" --market RTY --iv RVXCLS.csv
                            --out w37_rty.json
    python3 mrofyt_use37.py --decide w37_nq.json w37_es.json w37_rty.json
    options: --stamps-tz UTC|ET  --stamps end|start  --gaps-ok

Each read is made once and recorded before any result is shown. A, B,
their sizing, the reader and the costs are waves twenty-four to
twenty-six's own; the forecasts are wave thirty-six's. Read-only; no
order is placed.
"""
import collections
import datetime
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import mrofyt_clocks30 as C30        # noqa: E402
import mrofyt_confirm25 as W25       # noqa: E402
import mrofyt_context as CX          # noqa: E402
import mrofyt_dealer33 as W33        # noqa: E402
import mrofyt_improve26 as W26       # noqa: E402
import mrofyt_lateday32 as Y         # noqa: E402
import mrofyt_range34 as W34         # noqa: E402
import mrofyt_range36 as W36         # noqa: E402
import mrofyt_screen15 as S          # noqa: E402

W37_VERSION = 'MROF-YT-W37-USE-1.0'
REGISTRATION = 'MROF_YT_WAVE37_USE_REGISTRATION.md'
HISTORY_LEDGER = W25.HISTORY_LEDGER
MARKETS, JUDGED_ON = W36.MARKETS, W36.JUDGED_ON
USUAL_N = 14
SHARPE_GAIN = 1.05
QUARTERS = 4
READINGS = collections.OrderedDict((     # wave 36's forecast, its quantity
    ('five', ('FIVE', 'y5')), ('thirty', ('THIRTY', 'y30')),
    ('before', ('BASE', 'y'))))
CHANGES = collections.OrderedDict((      # the change: its rule
    ('ABIG', 'A'), ('BBIG', 'B'), ('BSIZE', 'B')))
AT = {'A': 'five', 'B': 'thirty'}        # the reading at a rule's decision
NAMES = collections.OrderedDict((
    ('A', 'A unchanged'), ('ABIG', 'A on the big days'),
    ('B', 'B unchanged'), ('BBIG', 'B on the big days'),
    ('BSIZE', 'B sized by the forecast')))
KIND = {'A': 'A', 'ABIG': 'A', 'B': 'B', 'BBIG': 'B', 'BSIZE': 'B'}


# ---------------------------------------------------------------------
# section 2: the forecast at the decision
# ---------------------------------------------------------------------
def usual(rows, key):
    """{session: the mean of `key` over the 14 rows before it}, None
    with fewer than 14 or when one of them has none."""
    out = {}
    for i, r in enumerate(rows):
        prev = [p[key] for p in rows[max(0, i - USUAL_N):i]]
        out[r['session']] = S.mean(prev) if len(prev) == USUAL_N and \
            all(v is not None for v in prev) else None
    return out


def readings(days, order, chain, ivs):
    """{session: {reading: (forecast, usual)}} over this file's
    sessions: wave thirty-six's scored sessions that have the usual of
    each reading. The forecasts are wave thirty-six's own walk."""
    rows = W36.table(days, order, chain, ivs)
    use = W36.usable(rows)
    years = W34.forecast_years(order)
    if not years:
        raise CX.ContextDataError(
            'the sessions span fewer than three calendar years: no year '
            'can be forecast. Nothing was computed.')
    fc, us = {}, {}
    for name, (f, key) in READINGS.items():
        fc[name], _cuts = W36.walk(use, years,
                                   W36.inputs(W36.FORECASTS[f][1]), key, f)
        us[name] = usual(rows, key)
    out = collections.OrderedDict()
    for r in use:
        s = r['session']
        if all(s in fc[k] and us[k][s] is not None for k in READINGS):
            out[s] = collections.OrderedDict(
                (k, (fc[k][s], us[k][s])) for k in READINGS)
    if len(out) < 2:
        raise CX.ContextDataError(
            'no session has a forecast: does the index file cover the '
            'exports? Nothing was computed.')
    return out


def big(rd, s, reading):
    """BIG: the forecast is above the usual."""
    f, u = rd[s][reading]
    return f > u


def ratio(rd, s):
    """q: the 10:00 forecast over the usual."""
    f, u = rd[s]['thirty']
    return math.exp(f - u)


# ---------------------------------------------------------------------
# section 3: three changes
# ---------------------------------------------------------------------
def rules(days, rd, bi):
    """{rule: trades} of A, ABIG, B, BBIG and BSIZE over this file's
    sessions."""
    ses_b = [s for s in rd if s in bi]
    a = W26.rule_a(days, list(rd))
    b = C30.rule(days, ses_b, bi, S.B_TIMES)
    bsize = []
    for t in b:
        s = t['session']
        u = dict(t)
        u['lev'] = min(S.B_VOL_TARGET / (bi[s][1] * ratio(rd, s)),
                       S.B_MAX_LEV)
        bsize.append(u)
    return collections.OrderedDict((
        ('A', a),
        ('ABIG', [t for t in a if big(rd, t['session'], 'five')]),
        ('B', b),
        ('BBIG', [t for t in b if big(rd, t['session'], 'thirty')]),
        ('BSIZE', bsize)))


def session_x(kind, sessions, trades):
    """[(session, net basis points in the rule's own sizing)]: 0 on a
    session without a trade."""
    by = dict(S.nets(kind, trades, {}))
    return [(s, by.get(s, 0.0)) for s in sessions]


def judged(name, trades, sessions):
    """Wave twenty-four's bar on the rule's trades, with its result a
    session."""
    pairs = S.nets(KIND[name], trades, {})
    res = S.judge(pairs)
    res.update(rule=name, name=NAMES[name], trades=len(trades),
               per_session=round(sum(x for _s, x in pairs) /
                                 len(sessions), 4) if sessions else None)
    return res


# ---------------------------------------------------------------------
# section 5: reported beside
# ---------------------------------------------------------------------
def _m(v):
    return round(S.mean(v), 5) if v else None


def split(xs, rd, reading):
    """A rule's session results on BIG sessions and on the others: wave
    thirty-three's comparison, the share of BIG sessions, and by year."""
    yes = [x for s, x in xs if big(rd, s, reading)]
    no = [x for s, x in xs if not big(rd, s, reading)]
    out = W33.compare(yes, no)
    out['share'] = round(len(yes) / float(len(xs)), 4) if xs else None
    out['years'] = collections.OrderedDict()
    for y in sorted({s[:4] for s, _x in xs}):
        u = [(s, x) for s, x in xs if s[:4] == y]
        out['years'][y] = dict(
            sessions=len(u),
            share=round(sum(1 for s, _x in u if big(rd, s, reading)) /
                        float(len(u)), 4),
            big=_m([x for s, x in u if big(rd, s, reading)]),
            other=_m([x for s, x in u if not big(rd, s, reading)]))
    return out


def quarters(xs, rd):
    """B's mean result in each quarter of its sessions by q, the lowest
    first: a session's quarter is its rank times 4 over the count."""
    ranked = sorted(xs, key=lambda p: (ratio(rd, p[0]), p[0]))
    n = len(ranked)
    out = []
    for k in range(QUARTERS):
        g = [(s, x) for i, (s, x) in enumerate(ranked)
             if i * QUARTERS // n == k]
        out.append(dict(
            n=len(g), mean=_m([x for _s, x in g]),
            q_low=round(ratio(rd, g[0][0]), 4) if g else None,
            q_high=round(ratio(rd, g[-1][0]), 4) if g else None))
    return out


def judge_all(days, order, chain, ivs):
    rd = readings(days, order, chain, ivs)
    bi = W26.b_inputs(days, order, chain)
    ses = list(rd)
    ses_b = [s for s in ses if s in bi]
    of = {'A': ses, 'B': ses_b}
    rs = rules(days, rd, bi)
    xs = collections.OrderedDict(
        (name, session_x(KIND[name], of[KIND[name]], trades))
        for name, trades in rs.items())
    res = dict(
        sessions=len(ses), sessions_b=len(ses_b),
        first_scored=ses[0], last_scored=ses[-1],
        rules=collections.OrderedDict(
            (name, judged(name, trades, of[KIND[name]]))
            for name, trades in rs.items()),
        perf=collections.OrderedDict(
            (name, Y.perf(x)) for name, x in xs.items()),
        big=collections.OrderedDict(
            ('%s %s' % (k, reading), split(xs[k], rd, reading))
            for k in ('A', 'B') for reading in (AT[k], 'before')),
        quarters=quarters(xs['B'], rd),
        leverage=dict(B=_m([t['lev'] for t in rs['B']]),
                      BSIZE=_m([t['lev'] for t in rs['BSIZE']])))
    res['n_trades'] = sum(len(t) for t in rs.values())
    return res


# ---------------------------------------------------------------------
# the read
# ---------------------------------------------------------------------
def run_market(path, market, iv_path, stamps_tz='UTC', stamps='end',
               gaps_ok=False):
    if market not in MARKETS:
        raise CX.ContextDataError('--market is one of %s'
                                  % ', '.join(MARKETS))
    ivs = W34.read_iv(iv_path, market)
    rd, chk = W25.read(path, market, stamps_tz, stamps)
    days, order, chain = S.build(rd)
    if len(order) < W25.MIN_SESSIONS:
        raise CX.ContextDataError(
            'only %d usable %s sessions: this needs years of minute bars. '
            'Nothing was computed.' % (len(order), market))
    g = W25.gaps(chain)
    if g and not gaps_ok:
        raise CX.ContextDataError(
            'the %s exports have no cash session between %s: a contract was '
            'not exported. Nothing was computed. Export it and run again; '
            'if the feed has no bars for those days, add --gaps-ok.'
            % (market, W25._gap_text(g)))
    with W25.costs(market) as c:
        res = judge_all(days, order, chain, ivs)
    rep = dict(
        wave37=W37_VERSION, registration=REGISTRATION, part='market',
        market=market, files=len(rd.files), stamp_check=chk,
        first_session=order[0], last_session=order[-1],
        gaps=[list(x) for x in g], index=W34.SERIES[market],
        costs=dict(tick=c['tick'], round_trip=c['rt'], stop=c['stop']))
    rep.update(res)
    return rep


# ---------------------------------------------------------------------
# section 4: the verdict
# ---------------------------------------------------------------------
def gains(perf, rule, change):
    """Whether, on one market, the rule's Sharpe is above 0, the
    change's is at least 5 % higher and its fall ratio is lower."""
    y, x = perf[rule], perf[change]
    return bool(
        y['sharpe'] is not None and y['sharpe'] > 0 and
        x['sharpe'] is not None and
        x['sharpe'] >= SHARPE_GAIN * y['sharpe'] and
        y['fall_ratio'] is not None and x['fall_ratio'] is not None and
        x['fall_ratio'] < y['fall_ratio'])


def decide(reps):
    for r in reps:
        if r.get('wave37') != W37_VERSION:
            raise CX.ContextDataError('a report is not one of %s. Nothing '
                                      'was decided.' % W37_VERSION)
    by = {r['market']: r for r in reps}
    missing = [m for m in MARKETS if m not in by]
    if missing or len(by) != len(reps):
        raise CX.ContextDataError(
            'the reports of %s are needed, each once. Nothing was decided.'
            % ', '.join(missing or MARKETS))
    out = collections.OrderedDict()
    for change, rule in CHANGES.items():
        passes = collections.OrderedDict(
            (m, by[m]['rules'][change]['status'] == 'PASS')
            for m in MARKETS)
        gain = collections.OrderedDict(
            (m, gains(by[m]['perf'], rule, change)) for m in JUDGED_ON)
        better = all(passes.values()) and all(gain.values())
        out[change] = dict(
            rule=rule, passes=passes, gains=gain,
            status='BETTER THAN %s' % rule if better else 'NOT BETTER',
            sharpe={m: dict(rule=by[m]['perf'][rule]['sharpe'],
                            change=by[m]['perf'][change]['sharpe'])
                    for m in MARKETS},
            fall_ratio={m: dict(rule=by[m]['perf'][rule]['fall_ratio'],
                                change=by[m]['perf'][change]['fall_ratio'])
                        for m in MARKETS})
    notes = []
    if any(v['status'] != 'NOT BETTER' for v in out.values()):
        notes = ['A better change goes on only if its rule passes wave '
                 'twenty-five, and only after a later',
                 'file has confirmed the forecast and its use together on '
                 'the sessions from 2026-07-01.']
    return dict(wave37=W37_VERSION, part='decide', changes=out, notes=notes)


# ---------------------------------------------------------------------
# text, ledger, command
# ---------------------------------------------------------------------
def _f(x, fmt='%+.3f'):
    return 'n/a' if x is None else fmt % x


def _pct(x):
    return 'n/a' if x is None else '%.0f%%' % (100.0 * x)


WHEN = {'five': 'the 09:35 forecast', 'thirty': 'the 10:00 forecast',
        'before': 'the forecast before the open'}


def text(rep):
    L = []
    if rep['part'] == 'market':
        L += ['%s  %s  (%s .. %s)' % (rep['wave37'], rep['market'],
                                      rep['first_session'],
                                      rep['last_session']),
              'A and B with the forecast (bp of capital, each rule\'s own '
              'sizing).',
              '  %d sessions with a forecast (%s .. %s); B has its inputs '
              'on %d of them' % (rep['sessions'], rep['first_scored'],
                                 rep['last_scored'], rep['sessions_b']), '',
              '  rule   bar   trades   bp a session     Sharpe  fall ratio'
              '   what']
        for name, v in rep['rules'].items():
            p = rep['perf'][name]
            L.append('  %-5s  %-4s  %6d  %13s  %9s  %10s   %s' % (
                name, v['status'], v['trades'], _f(v['per_session']),
                _f(p['sharpe'], '%+.4f'), _f(p['fall_ratio'], '%.1f'),
                v['name']))
        L.append('')
        for key, v in rep['big'].items():
            k, reading = key.split(' ')
            L += ['  %s when %s is above the usual (%s of sessions):'
                  % (k, WHEN[reading], _pct(v['share'])),
                  '    big days %s bp (%d), the others %s bp (%d); '
                  'difference %s, Welch t %s' % (
                      _f(v['mean_yes']), v['n_yes'], _f(v['mean_no']),
                      v['n_no'], _f(v['diff']), _f(v['t'], '%+.2f'))]
        L += ['', '  B by quarter of the 10:00 forecast over the usual, '
              'the lowest first:']
        for i, q in enumerate(rep['quarters']):
            L.append('    %d: forecast over usual %s to %s  %5d sessions  '
                     '%s bp' % (i + 1, _f(q['q_low'], '%.2f'),
                                _f(q['q_high'], '%.2f'), q['n'],
                                _f(q['mean'])))
        lv = rep['leverage']
        L += ['  mean leverage: B %s, BSIZE %s' % (
            _f(lv['B'], '%.2f'), _f(lv['BSIZE'], '%.2f')), '',
            '  year  A sessions  big  A big bp  A other bp    '
            'B sessions  big  B big bp  B other bp']
        ya = rep['big']['A five']['years']
        yb = rep['big']['B thirty']['years']
        for y in sorted(set(ya) | set(yb)):
            a, b = ya.get(y), yb.get(y)
            L.append('  %s  %10s  %3s  %8s  %10s    %10s  %3s  %8s  %10s' % (
                y, a['sessions'] if a else 'n/a',
                _pct(a['share']) if a else 'n/a',
                _f(a['big'], '%+.2f') if a else 'n/a',
                _f(a['other'], '%+.2f') if a else 'n/a',
                b['sessions'] if b else 'n/a',
                _pct(b['share']) if b else 'n/a',
                _f(b['big'], '%+.2f') if b else 'n/a',
                _f(b['other'], '%+.2f') if b else 'n/a'))
    else:
        for change, v in rep['changes'].items():
            L.append('%s, %s: %s' % (change, NAMES[change], v['status']))
            for m in MARKETS:
                L.append('  %-3s  bar %-4s  Sharpe %s %s  %s %s   fall '
                         'ratio %s %s  %s %s%s' % (
                             m, 'PASS' if v['passes'][m] else 'FAIL',
                             v['rule'], _f(v['sharpe'][m]['rule'], '%+.4f'),
                             change, _f(v['sharpe'][m]['change'], '%+.4f'),
                             v['rule'],
                             _f(v['fall_ratio'][m]['rule'], '%.1f'), change,
                             _f(v['fall_ratio'][m]['change'], '%.1f'),
                             '' if m not in v['gains'] else
                             '   gains' if v['gains'][m] else '   no gain'))
        L += ['  ' + n for n in rep['notes']]
    L.append('Minute bars, costs charged; not P&L. No order was placed.')
    return '\n'.join(L)


def read_made(path, market):
    return any(r.get('version') == W37_VERSION and r.get('market') == market
               for r in W25.ledger_doc(path).get('reads', []))


def record_read(rep, path):
    doc = W25.ledger_doc(path)
    doc.setdefault('reads', []).append(dict(
        version=W37_VERSION, part=rep['part'], market=rep['market'],
        first=rep['first_session'], last=rep['last_session'],
        n=rep['n_trades'],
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
        rep = run_market(argv[0], market, arg('--iv'), stz, stp,
                         '--gaps-ok' in argv)
        n = record_read(rep, ledger)
    except CX.ContextDataError as exc:
        print('STOPPED: %s' % exc)
        return 2
    if out:
        with open(out, 'w') as fh:
            json.dump(rep, fh, indent=1, default=str)
    print(text(rep))
    if out:
        print('\nwave-thirty-seven report -> %s' % out)
    print('read recorded (%d read(s) in %s)' % (n, HISTORY_LEDGER))
    return 0


if __name__ == '__main__':
    sys.exit(main())
