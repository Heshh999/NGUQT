#!/usr/bin/env python3
"""mrofyt_describe44.py - MROF-YT-W44-DESCRIBE-1.0

The rules that wave forty-four's NQ report names (the fifty best, and
any that stood above luck), DESCRIBED on NQ's own bars at the operator's
request: what each does in plain words and, for every calendar year,
its trades, the share of them that won, its points a trade after costs,
and what the same stretch gave on every day it could have been held.

This is a description, not a test. No rule is judged, changed or
added, and no verdict follows from it. It runs only after the wave's
decision is on the ledger, and it stops if a rule's trades or its mean
differ from NQ's report: then the bars are not the ones the wave read.
Wave forty-four's tool (unchanged) supplies the menu, the quantities
and the prices. Sessions from 2026-07-01 are not read. Read-only; no
order is placed.

    python mrofyt_describe44.py "<NQ minute exports>"
        --iv-dir <folder with VXNCLS.csv, VIXCLS.csv, RVXCLS.csv>
        --events events.csv --yield DGS10.csv
        --prices-dir <folder with the w44_p files> --rules w44_nq.json
        --out w44_describe_nq.json
    (writes w44_describe_nq.html beside it: the same numbers as a page)
"""
import collections
import datetime
import html
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import mrofyt_context as CX          # noqa: E402
import mrofyt_confirm25 as W25       # noqa: E402
import mrofyt_million44 as K         # noqa: E402

D44_VERSION = 'MROF-YT-W44-DESCRIBE-1.0'
HISTORY_LEDGER = K.HISTORY_LEDGER
MARKET = K.FOUND_ON                   # the rules were found on NQ
INDEX_NAME = {'VXNCLS': 'VXN', 'VIXCLS': 'VIX', 'RVXCLS': 'RVX'}
SAME = 1e-9                           # a mean is the report's own


# ---------------------------------------------------------------------
# a rule in plain words
# ---------------------------------------------------------------------
def clock(T):
    return '%02d:%02d' % divmod(T, 60)


# what the four states (A, B, NL, NH) are called for a kind of quantity
KINDS = {
    'move': ('was on the strong side', 'was on the weak side',
             'was not weak', 'was not strong'),
    'level': ('was on the high side', 'was on the low side',
              'was not low', 'was not high'),
    'size': ('was on the large side', 'was on the small side',
             'was not small', 'was not large'),
    'volume': ('was on the heavy side', 'was on the light side',
               'was not light', 'was not heavy'),
    'change': ('was on the rising side', 'was on the falling side',
               'was not a big fall', 'was not a big rise'),
    'near': ('was nearer its 20-day high than usual',
             'was further below its 20-day high than usual',
             'was not far below its 20-day high',
             'was not close to its 20-day high'),
    'place': ('was in the upper part of %s', 'was in the lower part of %s',
              'was not near the bottom of %s', 'was not near the top of %s'),
}
OTHER_NAMES = collections.OrderedDict((
    ('6E', 'the euro'), ('6J', 'the yen'), ('GC', 'gold'),
    ('HG', 'copper'), ('CL', 'crude oil'), ('BTC', 'bitcoin')))
CAL_WORDS = {
    'notMon': 'it was not a Monday', 'notTue': 'it was not a Tuesday',
    'notWed': 'it was not a Wednesday', 'notThu': 'it was not a Thursday',
    'notFri': 'it was not a Friday',
    'notEvent': 'it was not a day of a Fed decision, CPI or payrolls',
    'firstHalf': 'the date was the 1st to the 15th',
    'secondHalf': 'the date was the 16th or later'}


def words(market=MARKET):
    """{quantity: (what it is, its kind[, the range a place lies in])}."""
    fear = 'the fear index (%s)' % INDEX_NAME[K.INDEX[market]]
    w = {
        'r1': ("yesterday's move", 'move'),
        'r5': ('the move over the last 5 days', 'move'),
        'r20': ('the move over the last 20 days', 'move'),
        'r60': ('the move over the last 60 days', 'move'),
        'dd': ('the market', 'near'),
        'absr': ("the size of yesterday's move", 'size'),
        's': ('recent volatility', 'level'),
        'day1': ("yesterday's day session (09:30 to 16:00)", 'move'),
        'first1': ("yesterday's first hour (09:30 to 10:30)", 'move'),
        'last1': ("yesterday's last hour (15:00 to 16:00)", 'move'),
        'rng1': ("yesterday's range", 'size'),
        'loc1': ("yesterday's close", 'place', "yesterday's range"),
        'vol1': ("yesterday's volume", 'volume'),
        'night1': ("the night before yesterday's session", 'move'),
        'mtd': ('the month so far', 'move'),
        'iv': (fear, 'level'),
        'div': ("yesterday's change in %s" % fear, 'change'),
        'ivt': ('%s against its 20-day average' % fear, 'level'),
        'ivr': ('%s against recent actual volatility' % fear, 'level'),
        'ivx': ('%s against the average of VXN, VIX and RVX' % fear,
                'level'),
        'after': ("the move from yesterday's close to 18:05", 'move'),
        'night': ("the night (yesterday's close to 09:25)", 'move'),
        'part1': ('the early night (18:05 to 03:00)', 'move'),
        'part2': ('the late night (03:00 to 09:25)', 'move'),
        'pre': ('the hour before the open (08:25 to 09:25)', 'move'),
        'nrng': ("the night's range", 'size'),
        'dy1': ("yesterday's change in the ten-year yield", 'change'),
        'ytr': ('the ten-year yield against its 20-day average', 'level'),
    }
    for mk, name in OTHER_NAMES.items():
        w['o' + mk] = ("yesterday's move in %s" % name, 'move')
        w['n' + mk] = ("the night's move in %s" % name, 'move')
    for p, ts in K.INTRA:
        for T in ts:
            at = clock(T)
            w[p + K.hhmm(T)] = {
                'm': ('the move from 09:30 to %s' % at, 'move'),
                'h': ('the hour before %s' % at, 'move'),
                'c': ("the move from yesterday's close to %s" % at, 'move'),
                'g': ("the day's range by %s" % at, 'size'),
                'k': ('the price at %s' % at, 'place',
                      "the day's range so far"),
                'w': ('the volume by %s' % at, 'volume')}[p]
    return w


def term_words(term, market=MARKET):
    """One condition's term in words."""
    nm, st = term
    if st == '':
        return CAL_WORDS[nm]
    w = words(market)[nm]
    phrase = KINDS[w[1]][K.STATES.index(st)]
    if w[1] == 'place':
        phrase = phrase % w[2]
    return '%s %s' % (w[0], phrase)


def describe(rule, market=MARKET):
    """A rule of the menu in one plain sentence."""
    cond, (a, b), side = K.parse_rule(rule)
    start = '18:05 the evening before' if a == K.EVE else clock(a)
    act = ('Buy at %s, sell at %s' if side > 0 else
           'Sell short at %s, buy back at %s') % (start, clock(b))
    return '%s, on days when %s.' % (
        act, ' and '.join(term_words(t, market) for t in cond))


LEGEND = (
    '"On the strong (high, large, heavy, rising) side" means above the '
    'middle of the quantity\'s own last 250 days; "on the weak (low, '
    'small, light, falling) side" below it. "Not weak (low, small, '
    'light)" means not in the lowest quarter of its last 250 days; "not '
    'strong (high, large, heavy)" not in the highest quarter.')


# ---------------------------------------------------------------------
# a rule's trades in points
# ---------------------------------------------------------------------
def trades_of(board, cond, stretch, side):
    """[(session, points after costs)] of the rule's trades in date
    order: the days the wave measured it on."""
    ctx, m = board.ctx, board.mask(cond)
    x1 = board.outcome(stretch, side)
    out = []
    for i in range(board.n):
        if m >> i & 1 and x1[i] is not None:
            g = side * (ctx.P(i, stretch[1]) - ctx.P(i, stretch[0]))
            out.append((ctx.ses[i], g - ctx.rt))
    return out


def every_day(board, stretch, side):
    """[(session, points after costs)] of holding the stretch with the
    side on every day a rule could have traded it."""
    ctx = board.ctx
    x1 = board.outcome(stretch, side)
    return [(ctx.ses[i], side * (ctx.P(i, stretch[1]) -
                                 ctx.P(i, stretch[0])) - ctx.rt)
            for i in range(board.n) if x1[i] is not None]


def stats(rows):
    """Trades, winners (above zero after costs), points a trade, total."""
    n = len(rows)
    wins = sum(1 for _d, p in rows if p > 0)
    total = sum(p for _d, p in rows)
    return collections.OrderedDict((
        ('trades', n), ('wins', wins),
        ('win_rate', round(wins / float(n), 6) if n else None),
        ('points', round(total / float(n), 4) if n else None),
        ('total', round(total, 2))))


def by_year(rows):
    """{calendar year: its stats}, in order."""
    years = collections.OrderedDict()
    for d, p in rows:
        years.setdefault(d[:4], []).append((d, p))
    return collections.OrderedDict((y, stats(v)) for y, v in years.items())


def overall(rows):
    """All years together, with the size of a win and of a loss, the
    profit factor, the worst trade and the deepest fall of the running
    total."""
    out = stats(rows)
    won = [p for _d, p in rows if p > 0]
    lost = [p for _d, p in rows if p < 0]
    run = peak = fall = 0.0
    for _d, p in rows:
        run += p
        peak = max(peak, run)
        fall = max(fall, peak - run)
    out.update(
        average_win=round(sum(won) / len(won), 4) if won else None,
        average_loss=round(sum(lost) / len(lost), 4) if lost else None,
        profit_factor=round(sum(won) / -sum(lost), 4) if lost and won
        else None,
        worst_trade=round(min(p for _d, p in rows), 2) if rows else None,
        best_trade=round(max(p for _d, p in rows), 2) if rows else None,
        deepest_fall=round(fall, 2))
    return out


def run(path, found, iv_dir, events_path, yield_path, prices_dir,
        gaps_ok=False):
    """The rules NQ's report names, each described on NQ's bars."""
    if found.get('wave44') != K.W44_VERSION or found.get('part') != \
            'market' or found.get('market') != MARKET:
        raise CX.ContextDataError(
            '--rules must be the %s report of %s. Nothing was read.'
            % (MARKET, K.W44_VERSION))
    known = collections.defaultdict(list)      # a rule may be named twice
    for d in found.get('beats', []) + found.get('top', []):
        known[d['rule']].append(d)
    above = {d['rule'] for d in found.get('beats', [])}
    rules = [(rid, K.parse_rule(rid)) for rid in K.named_rules(found)]
    board, rep = K.board_of(path, MARKET, iv_dir, events_path, yield_path,
                            prices_dir, gaps_ok)
    out, anyway = [], {}
    for rank, (rid, (cond, stretch, side)) in enumerate(rules, 1):
        d, was = K.detail(board, cond, stretch, side), known[rid][0]
        for w in known[rid]:
            if d['trades'] != w['trades']:
                raise CX.ContextDataError(
                    '%s has %d trades on these bars and %d in the wave\'s '
                    'report: these are not the bars the wave read. Nothing '
                    'is described.' % (rid, d['trades'], w['trades']))
            if d['mean'] is None or w['mean'] is None or \
                    abs(d['mean'] - w['mean']) > SAME * max(1.0,
                                                            abs(w['mean'])):
                raise CX.ContextDataError(
                    '%s has another mean on these bars than in the wave\'s '
                    'report: these are not the bars the wave read. Nothing '
                    'is described.' % rid)
        if (stretch, side) not in anyway:
            anyway[(stretch, side)] = every_day(board, stretch, side)
        mine, every = trades_of(board, cond, stretch, side), \
            anyway[(stretch, side)]
        out.append(collections.OrderedDict((
            ('rank', rank), ('rule', rid), ('words', describe(rid)),
            ('t', was['t']), ('above_luck', rid in above),
            ('years_up', was['years_up']),
            ('all', overall(mine)), ('years', by_year(mine)),
            ('every_day', stats(every)),
            ('every_day_years', by_year(every)))))
    rep.update(
        describe44=D44_VERSION, part='describe', level=found['luck']['level'],
        best_t=found['best_t'], menu=found['menu'], n_rules=len(out),
        rules=out)
    rep.pop('with_state', None)
    return rep


# ---------------------------------------------------------------------
# text, page, ledger, command
# ---------------------------------------------------------------------
def note(rep):
    """What the described rules are, and how many stood above luck."""
    n = sum(1 for r in rep['rules'] if r['above_luck'])
    return ('The best-looking of {:,} rules, described; the description '
            'is no result. A rule needed a t above {:.2f} on NQ to stand '
            'above luck; the best showed {:.2f}. {}').format(
                rep['menu']['rules'], rep['level'], rep['best_t'],
                'None of these stood above luck: each is dropped.' if not n
                else '%d of these stood above luck; whether any passed is '
                'the wave\'s decision, not this page.' % n)


NOT_JUDGED = ('Described, not judged: no verdict follows from this. Points '
              'are NQ points after the round trip of %g; a win is a trade '
              'above zero after it. Minute bars, costs charged; not P&L. '
              'No order was placed.')


def _pct(x):
    return '  n/a' if x is None else '%5.1f' % (100.0 * x)


def _pts(x, fmt='%+9.2f'):
    return ' ' * (len(fmt % 0.0) - 3) + 'n/a' if x is None else fmt % x


def _wrap(s, width, indent):
    out, line = [], indent
    for w in s.split():
        if len(line) + len(w) + 1 > width and line.strip():
            out.append(line.rstrip())
            line = indent
        line += w + ' '
    return out + [line.rstrip()]


def text(rep):
    L = ['%s   %s: %d rules described' % (rep['describe44'], rep['market'],
                                          rep['n_rules']),
         'files %d   trading days %d (%s to %s), %d of them full days' % (
             rep['files'], rep['trading_days'], rep['first_day'],
             rep['last_day'], rep['full_days'])]
    L += _wrap(note(rep), 78, '')
    L += _wrap(NOT_JUDGED % rep['round_trip'], 78, '')
    L += [''] + _wrap(LEGEND, 78, '')
    for r in rep['rules']:
        a, e = r['all'], r['every_day']
        L += ['', '#%d  %s   t %+.2f   %s' % (
            r['rank'], r['rule'], r['t'],
            'above luck' if r['above_luck'] else 'not above luck: dropped')]
        L += _wrap(r['words'], 78, '    ')
        L += ['          on the rule\'s days                      '
              '   on every day',
              '    year  trades  wins %  points a trade      total  '
              '   days  wins %  points a day']
        for y, s in list(r['years'].items()) + [('all', a)]:
            ev = e if y == 'all' else r['every_day_years'].get(y, stats([]))
            L.append('    %-4s  %6d   %s       %s  %s     %5d   %s     %s' % (
                y, s['trades'], _pct(s['win_rate']), _pts(s['points']),
                _pts(s['total'], '%+9.1f'), ev['trades'],
                _pct(ev['win_rate']), _pts(ev['points'])))
        L.append('    a win %s   a loss %s   profit factor %s   worst trade '
                 '%s   deepest fall %s' % (
                     _pts(a['average_win'], '%+.2f').strip(),
                     _pts(a['average_loss'], '%+.2f').strip(),
                     'n/a' if a['profit_factor'] is None
                     else '%.2f' % a['profit_factor'],
                     _pts(a['worst_trade'], '%+.1f').strip(),
                     _pts(-a['deepest_fall'], '%+.1f').strip()))
    L += ['', 'Described, not judged. No order was placed.']
    return '\n'.join(L)


CSS = '''
:root{--bg:#fbfaf7;--ink:#1d2327;--soft:#5d6770;--line:#d9d6cf;
--card:#ffffff;--up:#1f6f4a;--down:#a23a2e;--warn:#7a4b00;--warnbg:#fdf3dc}
@media (prefers-color-scheme: dark){:root{--bg:#14171a;--ink:#e6e3dc;
--soft:#9aa3ab;--line:#2c3237;--card:#1b1f23;--up:#6fcf9a;--down:#f08d80;
--warn:#f2c46b;--warnbg:#2a2412}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);
font:16px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
main{max-width:980px;margin:0 auto;padding:24px 16px 64px}
h1{font-size:1.6rem;line-height:1.25;margin:0 0 8px}
h2{font-size:1.05rem;margin:0 0 4px}
p{margin:8px 0}
.warn{background:var(--warnbg);color:var(--warn);border:1px solid var(--line);
border-radius:6px;padding:12px 14px;margin:16px 0}
.soft{color:var(--soft);font-size:.92rem}
section{background:var(--card);border:1px solid var(--line);border-radius:6px;
padding:14px 16px;margin:18px 0}
.scroll{overflow-x:auto}
table{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums;
font-size:.92rem}
th,td{padding:4px 8px;text-align:right;border-bottom:1px solid var(--line);
white-space:nowrap}
th{color:var(--soft);font-weight:600}
td.l,th.l{text-align:left;white-space:normal}
td.w{min-width:17rem}
tr.all td{font-weight:700;border-top:2px solid var(--line)}
.up{color:var(--up)}.down{color:var(--down)}
code{font-family:ui-monospace,Consolas,monospace;font-size:.88rem}
a{color:inherit}
'''


def _num(x, fmt, signed=True):
    if x is None:
        return '<td>n/a</td>'
    cls = (' class="up"' if x > 0 else ' class="down"' if x < 0 else '') \
        if signed else ''
    return '<td%s>%s</td>' % (cls, fmt % x)


def page(rep):
    """The same numbers as one page that opens in a browser."""
    E = html.escape
    H = ['<!doctype html><html lang="en"><head><meta charset="utf-8">',
         '<meta name="viewport" content="width=device-width, '
         'initial-scale=1">',
         '<title>The fifty, described</title><style>%s</style></head>' % CSS,
         '<body><main>',
         '<h1>The %d best-looking rules of the million, described on %s'
         '</h1>' % (rep['n_rules'], E(rep['market'])),
         '<p class="warn"><b>Read this first.</b> %s These rules were '
         'picked as the best-looking, so their numbers look good; that '
         'is what picking does.</p>' % E(note(rep)),
         '<p class="soft">%s</p>' % E(NOT_JUDGED % rep['round_trip']),
         '<p class="soft">%s</p>' % E(LEGEND),
         '<section><h2>All of them at a glance</h2><div class="scroll">'
         '<table><tr><th>#</th><th class="l">what it does</th>'
         '<th>trades</th><th>wins %</th><th>points a trade</th>'
         '<th>every day</th><th>good years</th></tr>']
    for r in rep['rules']:
        a, e = r['all'], r['every_day']
        H.append('<tr><td><a href="#r%d">%d</a></td><td class="l w">%s</td>'
                 '<td>%d</td>%s%s%s<td>%d</td></tr>' % (
                     r['rank'], r['rank'], E(r['words']), a['trades'],
                     _num(None if a['win_rate'] is None
                          else 100 * a['win_rate'], '%.1f', False),
                     _num(a['points'], '%+.2f'), _num(e['points'], '%+.2f'),
                     r['years_up']))
    H.append('</table></div><p class="soft">"Every day" is what the same '
             'stretch and side gave, a day, on every day a rule could have '
             'traded it. "Good years" is the wave\'s own count, of the '
             'nine years 2017 to 2025.</p></section>')
    for r in rep['rules']:
        a, e = r['all'], r['every_day']
        H.append('<section id="r%d"><h2>#%d &nbsp;<code>%s</code></h2>'
                 '<p>%s</p><p class="soft">t %+.2f on NQ: %s.</p>'
                 '<div class="scroll"><table><tr><th class="l">year</th>'
                 '<th>trades</th><th>wins %%</th><th>points a trade</th>'
                 '<th>total points</th><th>days</th><th>wins %% every day'
                 '</th><th>points every day</th></tr>' % (
                     r['rank'], r['rank'], E(r['rule']), E(r['words']),
                     r['t'], 'above luck' if r['above_luck']
                     else 'not above luck, dropped'))
        for y, s in list(r['years'].items()) + [('all', a)]:
            ev = e if y == 'all' else r['every_day_years'].get(y, stats([]))
            H.append('<tr%s><td class="l">%s</td><td>%d</td>%s%s%s<td>%d'
                     '</td>%s%s</tr>' % (
                         ' class="all"' if y == 'all' else '', E(y),
                         s['trades'],
                         _num(None if s['win_rate'] is None
                              else 100 * s['win_rate'], '%.1f', False),
                         _num(s['points'], '%+.2f'),
                         _num(s['total'], '%+.1f'), ev['trades'],
                         _num(None if ev['win_rate'] is None
                              else 100 * ev['win_rate'], '%.1f', False),
                         _num(ev['points'], '%+.2f')))
        H.append('</table></div><p class="soft">A win %s points, a loss %s; '
                 'profit factor %s; worst trade %s; deepest fall of the '
                 'running total %s.</p></section>' % (
                     'n/a' if a['average_win'] is None
                     else '%+.2f' % a['average_win'],
                     'n/a' if a['average_loss'] is None
                     else '%+.2f' % a['average_loss'],
                     'n/a' if a['profit_factor'] is None
                     else '%.2f' % a['profit_factor'],
                     'n/a' if a['worst_trade'] is None
                     else '%+.1f' % a['worst_trade'],
                     '%+.1f' % -a['deepest_fall']))
    H.append('<p class="soft">%s &nbsp; %s to %s. Described, not judged. No '
             'order was placed.</p></main></body></html>' % (
                 E(rep['describe44']), E(rep['first_day']),
                 E(rep['last_day'])))
    return '\n'.join(H)


def record(entry, path):
    doc = W25.ledger_doc(path)
    entry = dict(entry, version=D44_VERSION,
                 at=datetime.datetime.now(datetime.timezone.utc).strftime(
                     '%Y-%m-%dT%H:%M:%SZ'))
    doc.setdefault('reads', []).append(entry)
    try:
        with open(path, 'w') as fh:
            json.dump(doc, fh, indent=1)
    except OSError as exc:
        raise CX.ContextDataError(
            'the ledger %s cannot be written (%s): nothing is shown before '
            'the read is on record.' % (os.path.basename(path), exc))
    return len(doc['reads'])


def main(argv=None, ledger=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0].startswith('--'):
        print(__doc__)
        return 2
    ledger = ledger or os.path.join(HERE, HISTORY_LEDGER)

    def arg(k):
        i = argv.index(k) + 1 if k in argv else len(argv)
        return argv[i] if i < len(argv) else None
    out = arg('--out')
    try:
        if not out or not out.lower().endswith('.json'):
            print('STOPPED: give --out <file>.json: the page is written '
                  'beside it. Nothing was read.')
            return 2
        page_file = out[:-5] + '.html'
        if not W25.can_write(out) or not W25.can_write(page_file):
            print('STOPPED: %s cannot be written (does the folder exist?). '
                  'Nothing was read.' % out)
            return 2
        if not K.decision_made(ledger):
            print('STOPPED: wave forty-four\'s decision is made first (%s '
                  'holds none): its rules are described only after it. '
                  'Nothing was read.' % HISTORY_LEDGER)
            return 2
        try:
            with open(arg('--rules') or '') as fh:
                found = json.load(fh)
        except (OSError, ValueError):
            print('STOPPED: give --rules <the %s report of wave '
                  'forty-four>. Nothing was read.' % MARKET)
            return 2
        if not W25.can_write(ledger):
            print('STOPPED: the ledger %s cannot be written: a read must be '
                  'on record before its result is shown. Nothing was read.'
                  % HISTORY_LEDGER)
            return 2
        rep = run(argv[0], found, arg('--iv-dir'), arg('--events'),
                  arg('--yield'), arg('--prices-dir'),
                  gaps_ok='--gaps-ok' in argv)
        with open(out, 'w') as fh:
            json.dump(rep, fh, indent=1, default=str)
        with open(page_file, 'w', encoding='utf-8') as fh:
            fh.write(page(rep))
        try:
            n = record(dict(part='describe', market=MARKET,
                            first=rep['first_day'], last=rep['last_day'],
                            n=rep['n_rules']), ledger)
        except CX.ContextDataError:
            os.remove(out)
            os.remove(page_file)
            raise
    except CX.ContextDataError as exc:
        print('STOPPED: %s' % exc)
        return 2
    print(text(rep))
    print('\nwave-forty-four description -> %s' % out)
    print('the same as a page -> %s' % page_file)
    print('read recorded (%d entries in %s)' % (n, HISTORY_LEDGER))
    return 0


if __name__ == '__main__':
    sys.exit(main())
