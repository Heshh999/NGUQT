#!/usr/bin/env python3
"""mrofyt_range36.py - MROF-YT-W36-RANGE2-1.0

MROF_YT_WAVE36_RANGE2_REGISTRATION.md turned into running code: how far
the market will move, second version. What the open and the first
minutes add to wave thirty-four's forecast.

    BASE       wave thirty-four's HAR+IMPLIED, of the cash range R
    THREE      the index's week and month beside its last value
    YESTERDAY  yesterday's up or down move
    EVENTS     Fed, CPI and jobs-report days (needs --events)
    SMOOTH     four weighted means of past ranges in place of HAR
    GAP        the gap from yesterday's close to today's open
    POOLED     one set of slopes for NQ, ES and RTY (in --decide)
    FIVE       the first five minutes, of the range after 09:35
    THIRTY     the first thirty minutes, of the range after 10:00
    the odds   do BASE's 50, 80 and 90 % calls come true that often

    python3 mrofyt_range36.py "<NQ exports>" --market NQ --iv VXNCLS.csv
                              [--events events.csv] --out w36_nq.json
    python3 mrofyt_range36.py "<ES exports>" --market ES --iv VIXCLS.csv
                              [--events events.csv] --out w36_es.json
    python3 mrofyt_range36.py "<RTY exports>" --market RTY --iv RVXCLS.csv
                              [--events events.csv] --out w36_rty.json
    python3 mrofyt_range36.py --decide w36_nq.json w36_es.json w36_rty.json
    options: --stamps-tz UTC|ET  --stamps end|start  --gaps-ok

Each year is forecast from a fit on the sessions before it. Each read is
made once and recorded before any result is shown. Read-only; nothing
here trades and no order is placed.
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

import mrofyt_confirm25 as W25       # noqa: E402
import mrofyt_context as CX          # noqa: E402
import mrofyt_markets28 as W28       # noqa: E402
import mrofyt_range34 as W34         # noqa: E402
import mrofyt_screen15 as S          # noqa: E402

W36_VERSION = 'MROF-YT-W36-RANGE2-1.0'
REGISTRATION = 'MROF_YT_WAVE36_RANGE2_REGISTRATION.md'
HISTORY_LEDGER = W25.HISTORY_LEDGER
MARKETS, JUDGED_ON = W34.MARKETS, W34.JUDGED_ON
MIN_FIT, T_BAR = W34.MIN_FIT, W34.T_BAR
IV_N = (1, 5, 22)                    # the index's last value, 5 and 22
CENTRES = (1, 5, 25, 125)            # of the four weighted means
EXP_MIN = 22                         # previous sessions they need
VOL_N = 14                           # sessions of the usual volume
FIRST = collections.OrderedDict((('five', 5), ('thirty', 30)))
EVENT_INPUTS = ('FOMC', 'CPI', 'NFP')
PER_CENT = 100.0                     # the unit of a gap and of a move
LEVELS = (50, 80, 90, 95)            # per cent
JUDGED_LEVELS = (50, 80, 90)
TOLERANCE = 4                        # points
QUANTITIES = collections.OrderedDict((
    ('y', 'R'), ('y5', 'R after 09:35'), ('y30', 'R after 10:00')))
REST = collections.OrderedDict((('y5', 5), ('y30', 30)))
NEEDED = ('y', 'y5', 'y30', 'har', 'iv', 'iv3', 'prev', 'exp', 'gap',
          'five', 'thirty')
GROUPS = collections.OrderedDict((
    ('H', lambda r: r['har']), ('I', lambda r: (r['iv'],)),
    ('I3', lambda r: r['iv3']), ('L', lambda r: r['prev']),
    ('EV', lambda r: r['ev']), ('E', lambda r: r['exp']),
    ('G', lambda r: r['gap']), ('F5', lambda r: r['five']),
    ('F30', lambda r: r['thirty']),
    ('F5R', lambda r: r['five'][:1]), ('F5V', lambda r: r['five'][1:]),
    ('F30R', lambda r: r['thirty'][:1]),
    ('F30V', lambda r: r['thirty'][1:])))
AT_OPEN = ('H', 'I', 'L', 'G')
FORECASTS = collections.OrderedDict((
    ('BASE', ('y', ('H', 'I'))),
    ('THREE', ('y', ('H', 'I3'))),
    ('YESTERDAY', ('y', ('H', 'I', 'L'))),
    ('EVENTS', ('y', ('H', 'I', 'EV'))),
    ('SMOOTH', ('y', ('E', 'I'))),
    ('GAP', ('y', ('H', 'I', 'G'))),
    ('OPEN', ('y', AT_OPEN)),
    ('OPEN5', ('y5', AT_OPEN)),
    ('FIVE', ('y5', AT_OPEN + ('F5',))),
    ('OPEN30', ('y30', AT_OPEN)),
    ('THIRTY', ('y30', AT_OPEN + ('F30',)))))
BESIDE_FORECASTS = collections.OrderedDict((
    ('FIVE RANGE', ('y5', AT_OPEN + ('F5R',))),
    ('FIVE VOLUME', ('y5', AT_OPEN + ('F5V',))),
    ('THIRTY RANGE', ('y30', AT_OPEN + ('F30R',))),
    ('THIRTY VOLUME', ('y30', AT_OPEN + ('F30V',)))))
POOLED = 'POOLED'
STATEMENTS = collections.OrderedDict((   # d = the first's loss - the 2nd's
    ('THREE ADDS', ('BASE', 'THREE')),
    ('YESTERDAY ADDS', ('BASE', 'YESTERDAY')),
    ('EVENTS ADD', ('BASE', 'EVENTS')),
    ('SMOOTH BEATS HAR', ('BASE', 'SMOOTH')),
    ('GAP ADDS', ('BASE', 'GAP')),
    ('POOLING HELPS', ('BASE', POOLED)),
    ('FIVE ADDS', ('OPEN5', 'FIVE')),
    ('THIRTY ADDS', ('OPEN30', 'THIRTY'))))
BESIDE = collections.OrderedDict((
    ('OPEN', ('BASE', 'OPEN')),
    ('FIVE RANGE', ('OPEN5', 'FIVE RANGE')),
    ('FIVE VOLUME', ('OPEN5', 'FIVE VOLUME')),
    ('THIRTY RANGE', ('OPEN30', 'THIRTY RANGE')),
    ('THIRTY VOLUME', ('OPEN30', 'THIRTY VOLUME'))))
ODDS_OF = ('BASE', 'OPEN', 'FIVE', 'THIRTY')
ODDS = 'ODDS HONEST'
RANKS = collections.OrderedDict((       # first minutes: quantity, forecast
    ('five', ('y5', 'OPEN5')), ('thirty', ('y30', 'OPEN30'))))
CHANGES = collections.OrderedDict((
    ('THREE ADDS', "the index's week and month beside its last value"),
    ('YESTERDAY ADDS', "yesterday's move added"),
    ('EVENTS ADD', 'Fed, CPI and jobs-report days added'),
    ('GAP ADDS', 'the gap added, at the open'),
    ('SMOOTH BEATS HAR', 'the four weighted means in place of HAR'),
    ('POOLING HELPS', 'one set of slopes for the three markets'),
    ('FIVE ADDS', 'an update at 09:35 from the first five minutes'),
    ('THIRTY ADDS', 'an update at 10:00 from the first thirty minutes')))
_r = W34._r


# ---------------------------------------------------------------------
# sections 1 and 2: the three quantities and the inputs
# ---------------------------------------------------------------------
def rest_range(d, m):
    """The highest high less the lowest low of minutes m + 1 to 390,
    over the open."""
    return (max(d.h[m:]) - min(d.l[m:])) / d.o


def first_range(d, m):
    """The same over minutes 1 to m."""
    return (max(d.h[:m]) - min(d.l[:m])) / d.o


def sizes(x):
    """(max(x, 0), max(-x, 0)) in per cent; None for None."""
    if x is None:
        return None
    return (PER_CENT * max(0.0, x), PER_CENT * max(0.0, -x))


def iv_means(ivs, session, dates):
    """The logs of the index's last value dated before the session, of
    the mean of its last 5 and of its last 22; None when the last one is
    more than 5 calendar days before or fewer than 22 exist."""
    k = bisect.bisect_left(dates, session)
    if k < IV_N[-1] or W34.iv_before(ivs, session, dates) is None:
        return None
    return tuple(math.log(S.mean([v for _d, v in ivs[k - n:k]]))
                 for n in IV_N)


def table(days, order, chain, ivs, events=None):
    """Wave thirty-four's rows (session, y = log R, har, iv), each with
    y5 and y30 (the logs of R after 09:35 and after 10:00), iv3, prev
    (yesterday's move), ev, exp (the four weighted means), gap, five and
    thirty (the first minutes' range and their volume over its usual).
    An input that does not exist is None."""
    rows = W34.table(days, order, ivs)
    dates = [d for d, _v in ivs]
    ret = {r['session']: r.get('ret') for r in chain}
    before = {r['session']: r.get('prev') for r in chain}
    lam = [c / (1.0 + c) for c in CENTRES]
    tot, wt = [0.0] * len(CENTRES), [0.0] * len(CENTRES)
    vols = {k: [] for k in FIRST}
    for i, r in enumerate(rows):
        s = r['session']
        d = days[s]
        for key, m in REST.items():
            x = rest_range(d, m)
            r[key] = math.log(x) if x > 0 else None
        r['iv3'] = iv_means(ivs, s, dates)
        r['prev'] = sizes(ret.get(before.get(s)))
        r['gap'] = sizes(math.log(d.o / d.pc) if d.pc and d.pc > 0
                         else None)
        r['ev'] = None if events is None else tuple(
            1.0 if s in events.get(k, ()) else 0.0 for k in EVENT_INPUTS)
        r['exp'] = tuple(math.log(a / b) for a, b in zip(tot, wt)) \
            if i >= EXP_MIN else None
        for key, m in FIRST.items():
            fr, v, h = first_range(d, m), sum(d.v[:m]), vols[key]
            usual = S.mean(h[-VOL_N:]) if len(h) >= VOL_N else 0.0
            r[key] = (math.log(fr), math.log(v / usual)) \
                if fr > 0 and v > 0 and usual > 0 else None
            h.append(v)
        rv = W34.cash_range(d)
        for j in range(len(CENTRES)):
            tot[j] = rv + lam[j] * tot[j]
            wt[j] = 1.0 + lam[j] * wt[j]
    return rows


def usable(rows):
    """The compared sessions: all three quantities and every input."""
    return [r for r in rows if all(r[k] is not None for k in NEEDED)]


def inputs(groups):
    """A row's inputs for those groups, in their order, as one list."""
    def x_of(r):
        out = []
        for g in groups:
            out.extend(GROUPS[g](r))
        return out
    return x_of


# ---------------------------------------------------------------------
# least squares with a constant, the walk forward and the odds
# ---------------------------------------------------------------------
def solve(X, y):
    """[constant, slope of each input]: least squares, worked on the
    inputs less their means. An input that is 0 on every row gets 0.
    Raises ValueError when the others do not determine a fit."""
    k = len(X[0])
    keep = [j for j in range(k) if any(r[j] != 0.0 for r in X)]
    mx = [S.mean([r[j] for r in X]) for j in keep]
    my = S.mean(y)
    b = [0.0] * k
    if keep:
        sl = W34.ols([[r[j] - m for j, m in zip(keep, mx)] for r in X],
                     [v - my for v in y])
        for j, v in zip(keep, sl):
            b[j] = v
    return [my - sum(b[j] * m for j, m in zip(keep, mx))] + b


def predict(b, x):
    return b[0] + sum(p * q for p, q in zip(b[1:], x))


def fit(rows, x_of, key, what):
    if len(rows) < MIN_FIT:
        raise CX.ContextDataError(
            'only %d sessions to fit %s on: at least %d are needed. '
            'Nothing was computed.' % (len(rows), what, MIN_FIT))
    try:
        return solve([x_of(r) for r in rows], [r[key] for r in rows])
    except ValueError:
        raise CX.ContextDataError(
            'the inputs of %s do not determine a fit. Nothing was '
            'computed.' % what)


def level_errors(errors):
    """{level: the k-th smallest error, k the smallest whole number at
    or above level x their count}."""
    e = sorted(errors)
    return collections.OrderedDict(
        (p, e[(p * len(e) + 99) // 100 - 1]) for p in LEVELS)


def walk(rows, years, x_of, key, what):
    """({session: forecast}, {year: the level errors of its fit}): each
    year from the fit on every row before that year."""
    fc, cuts = collections.OrderedDict(), collections.OrderedDict()
    for y in years:
        test = [r for r in rows if r['session'][:4] == y]
        if not test:
            continue
        past = [r for r in rows if r['session'][:4] < y]
        b = fit(past, x_of, key, '%s before %s' % (what, y))
        cuts[y] = level_errors([r[key] - predict(b, x_of(r))
                                for r in past])
        for r in test:
            fc[r['session']] = predict(b, x_of(r))
    return fc, cuts


def odds(scored, key, fc, cuts):
    """dict(n, hits = {level: the calls that came true}, share): a call
    at a level came true when the session's log is at or below its
    forecast plus the level error of its year's fit. The levels are
    text, as a report read back from its file has them."""
    hits = collections.OrderedDict((str(p), 0) for p in LEVELS)
    for r in scored:
        s = r['session']
        for p in LEVELS:
            if r[key] <= fc[s] + cuts[s[:4]][p]:
                hits[str(p)] += 1
    n = len(scored)
    return dict(n=n, hits=hits, share=collections.OrderedDict(
        (p, round(h / float(n), 4) if n else None)
        for p, h in hits.items()))


def within(hits, n, level):
    """Whether hits of n is within TOLERANCE points of the level."""
    return bool(n) and abs(100 * hits - level * n) <= TOLERANCE * n


def ranks(v):
    """The ranks from 1, ties sharing the mean rank."""
    idx = sorted(range(len(v)), key=lambda i: v[i])
    out = [0.0] * len(v)
    i = 0
    while i < len(idx):
        j = i
        while j + 1 < len(idx) and v[idx[j + 1]] == v[idx[i]]:
            j += 1
        for k in range(i, j + 1):
            out[idx[k]] = (i + j) / 2.0 + 1.0
        i = j + 1
    return out


def rank_corr(a, b):
    """Spearman's rank correlation; None without three pairs or without
    a spread in one of them."""
    if len(a) < 3:
        return None
    ra, rb = ranks(a), ranks(b)
    ma, mb = S.mean(ra), S.mean(rb)
    saa = sum((x - ma) ** 2 for x in ra)
    sbb = sum((x - mb) ** 2 for x in rb)
    if not (saa > 0 and sbb > 0):
        return None
    return sum((x - ma) * (z - mb) for x, z in zip(ra, rb)) / \
        math.sqrt(saa * sbb)


# ---------------------------------------------------------------------
# sections 3 to 5: one market
# ---------------------------------------------------------------------
def _d(loss, a, b, sessions):
    return [(s, loss[a][s] - loss[b][s]) for s in sessions]


def evaluate(days, order, chain, ivs, events=None):
    """Everything of one market from its eligible sessions, the index's
    values and, when given, the events."""
    rows = usable(table(days, order, chain, ivs, events))
    years = W34.forecast_years(order)
    if not years:
        raise CX.ContextDataError(
            'the sessions span fewer than three calendar years: no year '
            'can be forecast. Nothing was computed.')
    scored = [r for r in rows if r['session'][:4] in years]
    if len(scored) < 2:
        raise CX.ContextDataError(
            'no session can be scored: does the index file cover the '
            'exports? Nothing was computed.')
    ses = [r['session'] for r in scored]
    todo = collections.OrderedDict(
        (k, v) for k, v in list(FORECASTS.items()) +
        list(BESIDE_FORECASTS.items()) if events is not None or
        'EV' not in v[1])
    fc, cuts, loss = {}, {}, {}
    models, fit_all = collections.OrderedDict(), collections.OrderedDict()
    for name, (key, groups) in todo.items():
        x_of = inputs(groups)
        fc[name], cuts[name] = walk(rows, years, x_of, key, name)
        loss[name] = {r['session']: (r[key] - fc[name][r['session']]) ** 2
                      for r in scored}
        my = S.mean([r[key] for r in scored])
        sst = sum((r[key] - my) ** 2 for r in scored)
        sse = sum(loss[name].values())
        models[name] = dict(
            of=QUANTITIES[key], inputs=len(x_of(scored[0])), n=len(scored),
            loss=_r(sse / len(scored), 7),
            r2=_r(1.0 - sse / sst, 5) if sst > 0 else None)
        if name in FORECASTS:
            fit_all[name] = dict(
                rows=len(rows),
                coefficients=[_r(b, 6) for b in fit(rows, x_of, key, name)],
                error_sd=_r(S.stdev([r[key] - fc[name][r['session']]
                                     for r in scored]), 5))
    statements = collections.OrderedDict()
    for name, (a, b) in STATEMENTS.items():
        if a in loss and b in loss:
            d = _d(loss, a, b, ses)
            statements[name] = W34.paired(d)
            statements[name]['series'] = collections.OrderedDict(
                (s, round(v, 9)) for s, v in d)
    beside = collections.OrderedDict(
        (name, W34.paired(_d(loss, a, b, ses)))
        for name, (a, b) in BESIDE.items())
    rk = collections.OrderedDict()
    for name, (key, f) in RANKS.items():
        x = [r[name][0] for r in scored]
        rk[name] = dict(
            with_rest=_r(rank_corr(x, [r[key] for r in scored]), 4),
            with_error=_r(rank_corr(
                x, [r[key] - fc[f][r['session']] for r in scored]), 4))
    key0 = FORECASTS['BASE'][0]
    return dict(
        sessions=len(order), usable=len(rows), scored=len(scored),
        years=years, first_scored=ses[0], last_scored=ses[-1],
        models=models, statements=statements, beside=beside, ranks=rk,
        odds=collections.OrderedDict(
            (name, odds(scored, FORECASTS[name][0], fc[name], cuts[name]))
            for name in ODDS_OF),
        odds_years=collections.OrderedDict(
            (y, odds([r for r in scored if r['session'][:4] == y], key0,
                     fc['BASE'], cuts['BASE'])['share']) for y in years
            if any(r['session'][:4] == y for r in scored)),
        fit_all=fit_all,
        rows=collections.OrderedDict(
            (r['session'], [round(v, 10) for v in
                            [r['y']] + inputs(FORECASTS['BASE'][1])(r)])
            for r in rows))


def run_market(path, market, iv_path, events_path=None, stamps_tz='UTC',
               stamps='end', gaps_ok=False):
    if market not in MARKETS:
        raise CX.ContextDataError('--market is one of %s'
                                  % ', '.join(MARKETS))
    ivs = W34.read_iv(iv_path, market)
    events = W34.read_events(events_path) if events_path else None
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
    res = evaluate(days, order, chain, ivs, events)
    rep = dict(
        wave36=W36_VERSION, registration=REGISTRATION, part='market',
        market=market, files=len(rd.files), stamp_check=chk,
        first_session=order[0], last_session=order[-1],
        gaps=[list(x) for x in g],
        index=dict(series=W34.SERIES[market], first=ivs[0][0],
                   last_used=max(d for d, _v in ivs
                                 if d < order[-1]) if ivs[0][0] < order[-1]
                   else None),
        events_given=sorted(events) if events else [])
    rep.update(res)
    return rep


# ---------------------------------------------------------------------
# section 3: POOLED, from the three reports
# ---------------------------------------------------------------------
def rows_of(rep):
    """A report's compared sessions as rows with y, har and iv."""
    return [dict(session=s, y=v[0], har=tuple(v[1:4]), iv=v[4])
            for s, v in sorted(rep['rows'].items())]


def pooled_fit(by_market, year):
    """{market: [its level, the shared slopes]}: least squares on the
    rows of every market dated before the year, each market having its
    own level and no other constant."""
    x_of = inputs(FORECASTS['BASE'][1])
    X, y, means = [], [], collections.OrderedDict()
    for m, rows in by_market.items():
        past = [r for r in rows if r['session'][:4] < year]
        if not past:
            continue
        xs = [x_of(r) for r in past]
        mx = [S.mean([x[j] for x in xs]) for j in range(len(xs[0]))]
        my = S.mean([r['y'] for r in past])
        means[m] = (mx, my)
        X += [[v - a for v, a in zip(x, mx)] for x in xs]
        y += [r['y'] - my for r in past]
    if len(X) < MIN_FIT:
        raise CX.ContextDataError(
            'only %d sessions to fit %s before %s on: at least %d are '
            'needed. Nothing was decided.' % (len(X), POOLED, year, MIN_FIT))
    try:
        b = W34.ols(X, y)
    except ValueError:
        raise CX.ContextDataError(
            'the inputs of %s before %s do not determine a fit. Nothing '
            'was decided.' % (POOLED, year))
    return collections.OrderedDict(
        (m, [my - sum(p * q for p, q in zip(b, mx))] + b)
        for m, (mx, my) in means.items())


def pooling(by):
    """{market: POOLING HELPS' d}: BASE's loss, from the market's own
    fit, less POOLED's, session by session over its forecast years."""
    rows = collections.OrderedDict((m, rows_of(by[m])) for m in MARKETS)
    x_of = inputs(FORECASTS['BASE'][1])
    fits, out = {}, collections.OrderedDict()
    for m in MARKETS:
        years = by[m]['years']
        own, _cuts = walk(rows[m], years, x_of, 'y', 'BASE')
        mine = {r['session']: (r['y'] - own[r['session']]) ** 2
                for r in rows[m] if r['session'] in own}
        told = by[m]['models']['BASE']['loss']
        if not mine or told is None or \
                abs(S.mean(list(mine.values())) - told) > 5e-7:
            raise CX.ContextDataError(
                "the rows of the %s report do not give back its own BASE. "
                'Nothing was decided.' % m)
        d = []
        for r in rows[m]:
            s = r['session']
            if s not in own:
                continue
            if s[:4] not in fits:
                fits[s[:4]] = pooled_fit(rows, s[:4])
            f = predict(fits[s[:4]][m], x_of(r))
            d.append((s, mine[s] - (r['y'] - f) ** 2))
        out[m] = W34.paired(d)
        out[m]['series'] = collections.OrderedDict(
            (s, round(v, 9)) for s, v in d)
    return out


# ---------------------------------------------------------------------
# sections 3 and 4: the verdicts
# ---------------------------------------------------------------------
def over_both(series):
    """d over ES and RTY together: a session's d is the average of the
    markets that have it."""
    both = collections.defaultdict(list)
    for ser in series:
        for s, v in ser.items():
            both[s].append(v)
    return [(s, S.mean(v)) for s, v in sorted(both.items())]


def judge(by):
    """One statement from {market: dict(mean, t, series)}: HELD when the
    mean of d is above 0 on ES and on RTY and, over both, above 0 with a
    weekly t of 2.5 or more; NOT TESTED when ES or RTY has none. The
    bar is put to the unrounded numbers."""
    means = collections.OrderedDict(
        (m, by[m]['mean'] if m in by else None) for m in MARKETS)
    if any(m not in by for m in JUDGED_ON):
        return dict(means=means, pooled=None, status='NOT TESTED')
    pairs = over_both([by[m]['series'] for m in JUDGED_ON])
    st = W28.stats(pairs)
    held = bool(
        all(by[m]['series'] and
            S.mean(list(by[m]['series'].values())) > 0 for m in JUDGED_ON)
        and st['mean'] is not None and st['mean'] > 0 and
        st['t'] is not None and st['t'] >= T_BAR)
    return dict(means=means, pooled=W34.paired(pairs),
                status='HELD' if held else 'NOT HELD')


def decide(reps):
    for r in reps:
        if r.get('wave36') != W36_VERSION:
            raise CX.ContextDataError('a report is not one of %s. Nothing '
                                      'was decided.' % W36_VERSION)
    by = {r['market']: r for r in reps}
    missing = [m for m in MARKETS if m not in by]
    if missing or len(by) != len(reps):
        raise CX.ContextDataError(
            'the reports of %s are needed, each once. Nothing was decided.'
            % ', '.join(missing or MARKETS))
    pool = pooling(by)
    sts = collections.OrderedDict()
    for name, (_a, b) in STATEMENTS.items():
        sts[name] = judge(pool if b == POOLED else {
            m: by[m]['statements'][name] for m in MARKETS
            if name in by[m]['statements']})
    base = {m: by[m]['odds']['BASE'] for m in MARKETS}
    honest = all(within(base[m]['hits'][str(p)], base[m]['n'], p)
                 for m in JUDGED_ON for p in JUDGED_LEVELS)
    sts[ODDS] = dict(
        share=collections.OrderedDict(
            (m, collections.OrderedDict(
                (str(p), base[m]['share'][str(p)]) for p in LEVELS))
            for m in MARKETS),
        status='HELD' if honest else 'NOT HELD')
    held = [k for k in CHANGES if sts[k]['status'] == 'HELD']
    return dict(
        wave36=W36_VERSION, part='decide', statements=sts,
        next_forecast=['BASE'] + [CHANGES[k] for k in held],
        odds_shown=honest,
        r2=collections.OrderedDict(
            (m, collections.OrderedDict(
                (k, v['r2']) for k, v in by[m]['models'].items()
                if k in FORECASTS)) for m in MARKETS))


# ---------------------------------------------------------------------
# text, ledger, command
# ---------------------------------------------------------------------
def _f(x, fmt='%+.4f'):
    return 'n/a' if x is None else fmt % x


def _pct(x):
    return 'n/a' if x is None else '%.1f%%' % (100.0 * x)


def _d_line(name, v):
    return '  %-17s  %12s  %8s' % (name, _f(v['mean'], '%+.6f'),
                                   _f(v['t'], '%+.2f'))


def text(rep):
    L = []
    if rep['part'] == 'market':
        ix = rep['index']
        L += ['%s  %s  (%s .. %s)' % (rep['wave36'], rep['market'],
                                      rep['first_session'],
                                      rep['last_session']),
              'How far, second version: forecasts of the log of the range, '
              'each year from a fit on the years before.',
              '  index %s; %d sessions, %d compared, %d scored (%s .. %s)'
              % (ix['series'], rep['sessions'], rep['usable'],
                 rep['scored'], rep['first_scored'], rep['last_scored']), '',
              '  forecast       of              inputs  mean squared error'
              '  R2 out of sample']
        for name, v in rep['models'].items():
            L.append('  %-13s  %-14s  %6d  %18s  %16s' % (
                name, v['of'], v['inputs'], _f(v['loss'], '%.5f'),
                _f(v['r2'], '%+.4f')))
        L += ['', '  what each change adds (d, above 0 when it helps):',
              '  statement                d mean  weekly t']
        L += [_d_line(k, v) for k, v in rep['statements'].items()]
        if 'EVENTS ADD' not in rep['statements']:
            L.append('  EVENTS ADD: no events file was given.')
        L.append('  POOLING HELPS is worked out by --decide from the three '
                 'reports.')
        L += ['', '  beside, never judged:']
        L += [_d_line(k, v) for k, v in rep['beside'].items()]
        for name, m in FIRST.items():
            v = rep['ranks'][name]
            L += ['  rank correlation of the first %d minutes\' range '
                  'with %s: %s' % (m, QUANTITIES[RANKS[name][0]],
                                   _f(v['with_rest'], '%+.3f')),
                  '    and with what %s leaves of it: %s' % (
                      RANKS[name][1], _f(v['with_error'], '%+.3f'))]
        L += ['', '  the odds: how often a call at each level came true',
              '  forecast      ' + ''.join('%9d%%' % p for p in LEVELS)]
        for name, o in rep['odds'].items():
            L.append('  %-13s ' % name + ''.join(
                '%10s' % _pct(o['share'][str(p)]) for p in LEVELS))
        L.append('  BASE by year:')
        for y, sh in rep['odds_years'].items():
            L.append('  %-13s ' % y + ''.join(
                '%10s' % _pct(sh[str(p)]) for p in LEVELS))
        L += ['', '  each forecast fitted on all %d compared sessions (the '
              'constant, then its inputs in order):' % rep['usable']]
        for name, v in rep['fit_all'].items():
            L.append('  %-10s %s' % (name, ' '.join(
                _f(c, '%+.4f') for c in v['coefficients'])))
    else:
        L += ['How far, second version: what each change adds to the '
              'forecast before it.',
              '  (the bar: d above 0 on ES and on RTY, and over both a '
              'weekly t of %.1f)' % T_BAR, '']
        for name, v in rep['statements'].items():
            if name == ODDS:
                continue
            p = v['pooled']
            L.append('%s: %s' % (name, v['status']))
            L.append('  d: ' + ', '.join(
                '%s %s' % (m, _f(x, '%+.6f')) for m, x in v['means'].items()))
            if p is not None:
                L.append('  ES and RTY together %s, weekly t %s over %d '
                         'weeks' % (_f(p['mean'], '%+.6f'),
                                    _f(p['t'], '%+.2f'), p['weeks']))
        o = rep['statements'][ODDS]
        L += ['%s: %s' % (ODDS, o['status']),
              "  BASE's calls that came true (within %d points of the "
              'level at %s on ES and on RTY):' % (
                  TOLERANCE, ', '.join('%d%%' % p for p in JUDGED_LEVELS))]
        for m, sh in o['share'].items():
            L.append('  %-3s  ' % m + '  '.join(
                '%s%%: %s' % (p, _pct(x)) for p, x in sh.items()))
        nxt = rep['next_forecast']
        L += ['', 'THE NEXT FORECAST: %s, %s' % (
            nxt[0], 'with' if nxt[1:] else 'unchanged')]
        L += ['  - ' + c for c in nxt[1:]]
        L += ['  Each change was judged alone. A later file confirms the '
              'combination on the sessions',
              '  from 2026-07-01 before the describing tool uses it.',
              '  Odds are %s.' % (
                  'shown' if rep['odds_shown'] else
                  'not shown until a later file repairs them'),
              '  NQ is reported, never judged.', '',
              '  R2 out of sample  ' + ''.join('%9s' % m for m in MARKETS)]
        for k in FORECASTS:
            L.append('  %-16s  ' % k + ''.join(
                '%9s' % _f(rep['r2'][m].get(k), '%+.4f') for m in MARKETS))
    L.append('A forecast of the range, not of direction; nothing here '
             'trades. No order was placed.')
    return '\n'.join(L)


def read_made(path, market):
    return any(r.get('version') == W36_VERSION and r.get('market') == market
               for r in W25.ledger_doc(path).get('reads', []))


def record_read(rep, path):
    doc = W25.ledger_doc(path)
    doc.setdefault('reads', []).append(dict(
        version=W36_VERSION, part=rep['part'], market=rep['market'],
        first=rep['first_session'], last=rep['last_session'],
        n=rep['scored'],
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
        print('\nwave-thirty-six report -> %s' % out)
    print('read recorded (%d read(s) in %s)' % (n, HISTORY_LEDGER))
    return 0


if __name__ == '__main__':
    sys.exit(main())
