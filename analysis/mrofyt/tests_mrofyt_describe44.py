#!/usr/bin/env python3
# MROF-YT-W44-DESCRIBE-1.0 suite. A rule in plain words, for every
# quantity, state and calendar state of wave forty-four's menu; a list
# of trades in points turned into trades, winners, points a trade and
# totals, by calendar year and over all, with the size of a win and of
# a loss, the profit factor, the worst trade and the deepest fall; a
# rule's trades in points on a hand-built board, for both sides and
# beside every day; then wave forty-four run through its own commands
# on synthetic NinjaTrader-format exports with one planted effect, and
# its rules described through this tool's command: only after the
# decision, only on the bars the wave read, the planted rule's years
# worked out apart from the bars themselves.
# Synthetic data verifies CODE BEHAVIOR only, never market evidence. No
# order, fill or P&L exists.
import array
import datetime as _dt
import html
import io
import json
import math
import os
import random
import re
import shutil
import sys
import tempfile
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import mrofyt_context as CX          # noqa: E402
import mrofyt_describe44 as DS       # noqa: E402
import mrofyt_million44 as K         # noqa: E402
import mrofyt_fifty42 as K42         # noqa: E402
import mrofyt_fifty43 as K43         # noqa: E402
import mrofyt_clock40 as K40         # noqa: E402
import mrofyt_confirm25 as W25       # noqa: E402
import mrofyt_markets28 as W28       # noqa: E402
import mrofyt_screen15 as S          # noqa: E402
import mrofyt_levels27 as L27        # noqa: E402

OK = []


def t(name, cond):
    OK.append((name, bool(cond)))
    print('  %-72s %s' % (name[:72], 'PASS' if cond else 'FAIL'))


def near(a, b, tol=1e-9):
    if a is None or b is None:
        return a is None and b is None
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


WORK = tempfile.mkdtemp(prefix='mrofyt_d44_')
D = _dt.date
HOME_LEDGER = os.path.join(HERE, DS.HISTORY_LEDGER)
home_before = open(HOME_LEDGER, 'rb').read() \
    if os.path.exists(HOME_LEDGER) else None
EPOCH = _dt.datetime(1970, 1, 1, tzinfo=_dt.timezone.utc)


def said_by(fn):
    buf = io.StringIO()
    with redirect_stdout(buf):
        rc = fn()
    return rc, buf.getvalue()


def ymd(d):
    return d.strftime('%Y%m%d')


def jload(path):
    with open(path) as fh:
        return json.load(fh)


def weekdays(a, b):
    d, out = a, []
    while d <= b:
        if d.weekday() < 5:
            out.append(d)
        d += _dt.timedelta(days=1)
    return out


def stopped_with(fn):
    try:
        fn()
    except CX.ContextDataError as exc:
        return str(exc)
    return None


# ---------------------------------------------------------------------
# G1: a rule in plain words
# ---------------------------------------------------------------------
W = DS.words()
SAID = {
    'first1.NL+ivx.NH@eve-0930:L':
        'Buy at 18:05 the evening before, sell at 09:30, on days when '
        'yesterday\'s first hour (09:30 to 10:30) was not weak and the '
        'fear index (VXN) against the average of VXN, VIX and RVX was not '
        'high.',
    'm1400.A@1500-1530:L':
        'Buy at 15:00, sell at 15:30, on days when the move from 09:30 to '
        '14:00 was on the strong side.',
    'loc1.NL+iv.NL@1000-1600:S':
        'Sell short at 10:00, buy back at 16:00, on days when yesterday\'s '
        'close was not near the bottom of yesterday\'s range and the fear '
        'index (VXN) was not low.',
    'notWed+r5.NL@1530-1600:L':
        'Buy at 15:30, sell at 16:00, on days when it was not a Wednesday '
        'and the move over the last 5 days was not weak.',
    'k1400.B@1500-1530:S':
        'Sell short at 15:00, buy back at 15:30, on days when the price at '
        '14:00 was in the lower part of the day\'s range so far.',
    'ytr.B@1030-1230:L':
        'Buy at 10:30, sell at 12:30, on days when the ten-year yield '
        'against its 20-day average was on the low side.',
    'dd.NH+w1200.NL@1200-1300:S':
        'Sell short at 12:00, buy back at 13:00, on days when the market '
        'was not close to its 20-day high and the volume by 12:00 was not '
        'light.',
    'w1200.A@1200-1300:L':
        'Buy at 12:00, sell at 13:00, on days when the volume by 12:00 was '
        'on the heavy side.',
    'div.NL+nrng.NH@0930-1000:L':
        'Buy at 09:30, sell at 10:00, on days when yesterday\'s change in '
        'the fear index (VXN) was not a big fall and the night\'s range '
        'was not large.',
    'secondHalf@eve-0930:S':
        'Sell short at 18:05 the evening before, buy back at 09:30, on '
        'days when the date was the 16th or later.',
    'notEvent+oBTC.NH@1300-1400:L':
        'Buy at 13:00, sell at 14:00, on days when it was not a day of a '
        'Fed decision, CPI or payrolls and yesterday\'s move in bitcoin '
        'was not strong.',
}
every = []
for c_ in K.conditions():
    st_ = next(s_ for s_ in K.STRETCHES if K.allowed(c_, s_))
    every.append(DS.describe(K.rule_id(c_, st_, -1)))
t('G1a: every quantity of the menu has its words and its kind, every '
  'calendar state its words; a rule is one plain sentence: what is done, '
  'from when to when, and on which days',
  set(W) == set(K.KNOWN) and len(W) == 67 and
  all(w_[1] in DS.KINDS and (len(w_) == 3) == (w_[1] == 'place')
      for w_ in W.values()) and
  all(len(v) == 4 for v in DS.KINDS.values()) and
  set(DS.CAL_WORDS) == set(K.CAL) and
  all(DS.describe(r_) == s_ for r_, s_ in SAID.items()) and
  len(every) == 9924 and len(set(every)) == 9924 and
  all(s_.startswith('Sell short at ') and s_.endswith('.') and
      '%' not in s_ and '  ' not in s_ for s_ in every))
t('G1b: the four states of a quantity are said apart, the fear index is '
  'the market\'s own, and a name that is no rule of the menu is refused',
  len({DS.term_words((q_, st_)) for q_ in K.KNOWN for st_ in K.STATES})
  == 268 and
  DS.term_words(('iv', 'A'), 'ES') == 'the fear index (VIX) was on the '
  'high side' and
  DS.term_words(('iv', 'B'), 'RTY') == 'the fear index (RVX) was on the '
  'low side' and
  DS.term_words(('m1300', 'NH')) == 'the move from 09:30 to 13:00 was not '
  'strong' and
  DS.term_words(('h1100', 'A')) == 'the hour before 11:00 was on the '
  'strong side' and
  DS.term_words(('g1030', 'B')) == 'the day\'s range by 10:30 was on the '
  'small side' and
  DS.term_words(('vol1', 'NL')) == 'yesterday\'s volume was not light' and
  'no rule of the menu' in (stopped_with(
      lambda: DS.describe('m1200.A@0930-1100:L')) or '') and
  DS.clock(570) == '09:30' and DS.clock(960) == '16:00')

# ---------------------------------------------------------------------
# G2: trades in points, counted
# ---------------------------------------------------------------------
ROWS = [('20200102', 5.0), ('20200103', -3.0), ('20210104', 2.0),
        ('20210105', 0.0), ('20210106', -6.0)]
s2, y2, o2 = DS.stats(ROWS), DS.by_year(ROWS), DS.overall(ROWS)
t('G2a: trades, winners (above zero after costs, a trade at zero is '
  'none), the share that won, points a trade and the total; by calendar '
  'year in order; nothing where there is no trade',
  (s2['trades'], s2['wins'], s2['total']) == (5, 2, -2.0) and
  near(s2['win_rate'], 0.4) and near(s2['points'], -0.4) and
  list(y2) == ['2020', '2021'] and
  (y2['2020']['trades'], y2['2020']['wins'], y2['2020']['total']) ==
  (2, 1, 2.0) and near(y2['2020']['points'], 1.0) and
  (y2['2021']['trades'], y2['2021']['wins'], y2['2021']['total']) ==
  (3, 1, -4.0) and near(y2['2021']['points'], -4.0 / 3, 1e-4) and
  near(y2['2021']['win_rate'], 1.0 / 3, 1e-5) and
  DS.stats([]) == dict(trades=0, wins=0, win_rate=None, points=None,
                       total=0) and DS.by_year([]) == {})
t('G2b: over all: the size of a win and of a loss, the profit factor, '
  'the worst and the best trade, and the deepest fall of the running '
  'total from a top it had reached',
  near(o2['average_win'], 3.5) and near(o2['average_loss'], -4.5) and
  near(o2['profit_factor'], 7.0 / 9.0, 1e-4) and
  (o2['worst_trade'], o2['best_trade'], o2['deepest_fall']) ==
  (-6.0, 5.0, 7.0) and o2['trades'] == 5 and
  DS.overall([('20200102', 4.0), ('20200103', 1.0)])['profit_factor']
  is None and
  DS.overall([('20200102', 4.0), ('20200103', 1.0)])['deepest_fall'] == 0
  and DS.overall([('20200102', -2.0), ('20200103', -1.0), ('20200106', 4.0),
                  ('20200107', -3.5)])['deepest_fall'] == 3.5 and
  DS.overall([('20200102', 5.0), ('20200103', -8.0), ('20200106', 10.0)])[
      'deepest_fall'] == 8.0 and
  DS.overall([('20200102', -2.0)])['average_win'] is None and
  DS.overall([])['worst_trade'] is None)


# ---------------------------------------------------------------------
# G3: a rule's trades in points, on a hand-built board
# ---------------------------------------------------------------------
class Rd(object):
    def __init__(self):
        self.days = {}

    def put(self, session, minute, close, vol=0, contract='X'):
        st = self.days.setdefault((contract, session),
                                  {'bars': array.array('d'), 'vols': []})
        st['bars'].extend((minute * 60.0, close + 1.0, close - 1.0, close))
        st['vols'].append(vol)
        return self


s3 = [ymd(d) for d in weekdays(D(2020, 12, 28), D(2021, 1, 5))]   # 7 days
r3 = Rd()
px3 = {0: (100.0, 103.0), 1: (200.0, 198.0), 2: (100.0, 100.5),
       3: (100.0, 99.0), 4: (400.0, 404.0), 5: (100.0, 100.25),
       6: (300.0, 290.0)}
for i_, (a_, b_) in px3.items():
    r3.put(s3[i_], 599, a_).put(s3[i_], 659, b_)
    if i_ != 3:
        r3.put(s3[i_], 959, 100.0)               # day 3 is not full
chain3 = [dict(session=d, contract='X', close=100.0, high=1, low=1, ret=0.0,
               prev=None) for d in s3]
vol3 = {d: 0.01 for i_, d in enumerate(s3) if i_ != 5}    # day 5 has no s
c3 = K.Ctx('NQ', chain3, vol3, K40.Prices(r3), 0.5)
b3 = K.Board.__new__(K.Board)
b3.ctx, b3.n, b3._out, b3.cal = c3, c3.n, {}, {}
b3.st = {'r1': {'A': 0b1011011, 'B': 0, 'NL': 0, 'NH': 0}}  # days 0,1,3,4,6
C3, ST3 = (('r1', 'A'),), (600, 660)
tl3 = DS.trades_of(b3, C3, ST3, 1)
ts3 = DS.trades_of(b3, C3, ST3, -1)
ev3 = DS.every_day(b3, ST3, 1)
t('G3: a trade\'s points are the price at the stretch\'s end less the '
  'price at its start, with the side, less the round trip; a rule trades '
  'the full days with an s on which its condition holds, as the wave '
  'measured it; every day is every such day, the condition aside',
  tl3 == [(s3[0], 2.5), (s3[1], -2.5), (s3[4], 3.5), (s3[6], -10.5)] and
  ts3 == [(s3[0], -3.5), (s3[1], 1.5), (s3[4], -4.5), (s3[6], 9.5)] and
  ev3 == [(s3[0], 2.5), (s3[1], -2.5), (s3[2], 0.0), (s3[4], 3.5),
          (s3[6], -10.5)] and
  DS.stats(tl3)['wins'] == 2 and DS.stats(ev3)['wins'] == 2 and
  list(DS.by_year(tl3)) == ['2020', '2021'] and
  DS.by_year(tl3)['2021']['total'] == -7.0)


# ---------------------------------------------------------------------
# synthetic exports, and wave forty-four run on them
# ---------------------------------------------------------------------
def to_utc(local_epoch):
    y = _dt.datetime.fromtimestamp(local_epoch, _dt.timezone.utc).year
    for off in (4, 5):
        u_ = local_epoch + off * 3600
        w = CX._dst_window(y)
        if (off == 4) == (w[0] <= u_ < w[1]):
            return u_
    return local_epoch + 5 * 3600


def stamp(d, minute):
    loc = int((_dt.datetime(d.year, d.month, d.day, tzinfo=_dt.timezone.utc)
               - EPOCH).total_seconds()) + minute * 60
    return _dt.datetime.fromtimestamp(to_utc(loc) + 60,
                                      _dt.timezone.utc).strftime(
                                          '%Y%m%d %H%M%S')


SPAN = weekdays(D(2020, 9, 1), D(2021, 4, 30))
CLOSED = {D(2020, 9, 7), D(2020, 11, 26), D(2020, 12, 25), D(2021, 1, 1),
          D(2021, 4, 2)}
SHORT = {D(2021, 1, 18), D(2021, 2, 15)}
TICKS = {'NQ': 0.25, 'ES': 0.25, 'RTY': 0.10}
T_MIN = list(range(-360, -350)) + list(range(170, 185)) + \
    list(range(500, 1000))
O_MIN = list(range(-360, -350)) + list(range(480, 965))


def make(folder, mk, seed, px0, sd, plant=0.0, shift=0.0):
    """One contract file of market mk; `plant`: from 13:00 to 14:00 the
    price goes on the way it went from 09:30 to 13:00. `shift`: every
    price of 2021-03-10 from 13:00 on is moved by it."""
    traded = mk in K.MARKETS
    tick = TICKS[mk] if traded else W28.MARKETS[mk].tick
    rng = random.Random(seed)
    px = px0
    os.makedirs(folder, exist_ok=True)

    def snap(x):
        return round(round(x / tick) * tick, 9)
    with open(os.path.join(folder, '%s 12-21.Last.txt' % mk), 'a') as fh:
        for d in SPAN:
            if d in CLOSED:
                continue
            p930, side = None, 0
            for mm in (T_MIN if traded else O_MIN):
                if d in SHORT and mm >= 780:
                    break
                step = rng.gauss(0, sd)
                if mm == 780 and p930 is not None:
                    side = (px > p930) - (px < p930)
                if 780 <= mm < 840:
                    step += plant * side * px
                o = px
                px = snap(px + step)
                if mm == 569:
                    p930 = px
                c = px + (shift if d == D(2021, 3, 10) and mm >= 790
                          else 0.0)
                h, lo = snap(max(o, c) + tick), snap(min(o, c) - tick)
                vol = 50 if mm < 570 or mm >= 960 else (
                    3000 if mm == 570 else 900 + rng.randrange(300))
                fh.write('%s;%r;%r;%r;%r;%d\n' % (stamp(d, mm), o, h, lo,
                                                  c, vol))
    return folder


def write_series(path, name, seed, v0, sd, mult=True):
    rng = random.Random(seed)
    v = v0
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as fh:
        fh.write('observation_date,%s\n' % name)
        for d in weekdays(D(2020, 3, 2), D(2026, 6, 30)):
            v = max(0.3, v * math.exp(rng.gauss(0, sd)) if mult
                    else v + rng.gauss(0, sd))
            fh.write('%s,%s\n' % (d.isoformat(), '' if d in CLOSED
                                  else '%.2f' % v))
    return path


EVENTS = dict(
    CPI=[D(2020, 9, 11), D(2020, 10, 13), D(2020, 11, 12), D(2020, 12, 10),
         D(2021, 1, 13), D(2021, 2, 10), D(2021, 3, 10), D(2021, 4, 13),
         D(2026, 6, 10)],
    NFP=[D(2020, 9, 4), D(2020, 10, 2), D(2020, 11, 6), D(2020, 12, 4),
         D(2021, 1, 8), D(2021, 2, 5), D(2021, 3, 5), D(2021, 4, 2),
         D(2026, 6, 5)],
    FOMC=[D(2020, 9, 16), D(2020, 11, 5), D(2020, 12, 16), D(2021, 1, 27),
          D(2021, 3, 17), D(2021, 4, 28), D(2026, 6, 17)])

K42.MIN_DAYS = 60
K.HIST, K.HALF_K, K.QUARTER_K = 40, 21, 31
K.MIN_TRADES, K.N_ROT, K.BEAT = 40, 3, 1
K.YEARS, K.YEARS_UP = ('2020', '2021'), 2
FOLD = {}
for k_, (mk_, px_, sd_) in enumerate((
        ('NQ', 12000.0, 2.0), ('ES', 3500.0, 0.6), ('RTY', 1800.0, 0.5),
        ('6E', 1.18, 0.00005), ('6J', 0.0095, 0.000002),
        ('GC', 1800.0, 0.25), ('HG', 3.5, 0.001), ('CL', 45.0, 0.02),
        ('BTC', 20000.0, 15.0))):
    FOLD[mk_] = make(os.path.join(WORK, mk_), mk_, 100 + k_, px_, sd_,
                     plant=0.00006 if mk_ in K.MARKETS else 0.0)
NQ_OTHER = make(os.path.join(WORK, 'other', 'NQ'), 'NQ', 100, 12000.0, 2.0,
                plant=0.00006, shift=40.0)      # one afternoon differs
FRED = os.path.join(WORK, 'fred')
for k_, nm_ in enumerate(('VXNCLS', 'VIXCLS', 'RVXCLS')):
    write_series(os.path.join(FRED, nm_ + '.csv'), nm_, 300 + k_, 25.0, 0.05)
YF = write_series(os.path.join(FRED, 'DGS10.csv'), 'DGS10', 7, 2.0, 0.04,
                  mult=False)
EVF = os.path.join(FRED, 'events.csv')
with open(EVF, 'w') as fh_:
    fh_.write('date,kind,source\n')
    for kind_, ds_ in EVENTS.items():
        for d_ in ds_:
            fh_.write('%s,%s,synthetic\n' % (d_.isoformat(), kind_))
OUT = os.path.join(WORK, 'out')
os.makedirs(OUT)
LEDGER = os.path.join(WORK, 'ledger.json')
with open(LEDGER, 'w') as fh_:
    json.dump(dict(reads=[dict(version=K43.W43_VERSION, part='decide',
                               at='-', markets=['ES', 'NQ', 'RTY'],
                               passed=[])]), fh_)


def wave(*argv):
    return said_by(lambda: K.main(list(argv) + ['--quiet'], ledger=LEDGER))


def m_out(mk):
    return os.path.join(OUT, 'w44_%s.json' % mk.lower())


def market_args(mk, *more):
    return (FOLD[mk], '--market', mk, '--iv-dir', FRED, '--events', EVF,
            '--yield', YF, '--prices-dir', OUT, '--out', m_out(mk),
            '--workers', '1') + more


def describe(folder=None, rules=None, out=None, ledger=None, **kw):
    argv = [folder or FOLD['NQ'], '--iv-dir', FRED, '--events', EVF,
            '--yield', YF, '--prices-dir', OUT]
    if rules is not False:
        argv += ['--rules', rules or m_out('NQ')]
    if out is not False:
        argv += ['--out', out or D_OUT]
    return said_by(lambda: DS.main(argv, ledger=ledger or LEDGER))


D_OUT = os.path.join(OUT, 'w44_describe_nq.json')
D_PAGE = os.path.join(OUT, 'w44_describe_nq.html')
rcs = [wave(FOLD[mk_], '--prices', mk_, '--out',
            os.path.join(OUT, K.PRICES_FILE % mk_.lower()))[0]
       for mk_ in K.OTHERS]
rcs.append(wave(*market_args('NQ'))[0])
nq = jload(m_out('NQ'))
rc_early, out_early = describe()                 # before the decision
rcs.append(wave(*market_args('ES', '--rules', m_out('NQ')))[0])
rcs.append(wave(*market_args('RTY', '--rules', m_out('NQ')))[0])
rcs.append(wave('--decide', m_out('NQ'), m_out('ES'), m_out('RTY'),
                '--final', '--out', os.path.join(OUT, 'w44.json'))[0])
n_wave = len(jload(LEDGER)['reads'])
PLANT, MIRROR = 'm1300.A@1300-1400:L', 'm1300.B@1300-1400:S'
named = [d['rule'] for d in nq['beats']] + [
    d['rule'] for d in nq['top']
    if d['rule'] not in {x['rule'] for x in nq['beats']}]

# ---------------------------------------------------------------------
# G4: what stops the describing
# ---------------------------------------------------------------------
rc_no, out_no = describe(out=False)
rc_ext, out_ext = describe(out=os.path.join(OUT, 'd.txt'))
rc_dir, out_dir = describe(out=os.path.join(WORK, 'no', 'such', 'd.json'))
rc_nr, out_nr = describe(rules=False)
rc_es, out_es = describe(rules=m_out('ES'))
bad_led = os.path.join(WORK, 'bad_ledger.json')
with open(bad_led, 'w') as fh_:
    fh_.write('not a ledger')
rc_bl, out_bl = describe(ledger=bad_led)
rc_ob, out_ob = describe(folder=NQ_OTHER)
more = dict(nq, top=[dict(d, trades=d['trades'] + 1) if k_ == 3 else d
                     for k_, d in enumerate(nq['top'])])
off = dict(nq, beats=[dict(d, mean=d['mean'] + 1e-6) if k_ == 5 else d
                      for k_, d in enumerate(nq['beats'])])
alien = dict(nq, top=nq['top'] + [dict(nq['top'][0],
                                       rule='m1200.A@0930-1100:L')])
for nm_, doc_ in (('more', more), ('off', off), ('alien', alien)):
    with open(os.path.join(WORK, nm_ + '.json'), 'w') as fh_:
        json.dump(doc_, fh_)
rc_m, out_m = describe(rules=os.path.join(WORK, 'more.json'))
rc_o, out_o = describe(rules=os.path.join(WORK, 'off.json'))
rc_al, out_al = describe(rules=os.path.join(WORK, 'alien.json'))
t('G4a: wave forty-four ran through its own commands; before its '
  'decision is on the ledger nothing is described, another wave\'s '
  'decision being none of its own',
  rcs == [0] * 10 and len(nq['beats']) > 0 and len(nq['top']) == 50 and
  PLANT in named and MIRROR in named and
  rc_early == 2 and 'decision is made first' in out_early and
  'Nothing was read.' in out_early)
t('G4b: nothing is described without a .json file for it that can be '
  'written, without NQ\'s own report of the wave, on a ledger that cannot '
  'be read, or for a name that is no rule of the menu',
  rc_no == 2 and 'give --out' in out_no and
  rc_ext == 2 and 'give --out' in out_ext and
  rc_dir == 2 and 'cannot be written' in out_dir and
  rc_nr == 2 and 'give --rules' in out_nr and
  rc_es == 2 and '--rules must be the NQ report' in out_es and
  rc_bl == 2 and 'cannot be read' in out_bl and
  rc_al == 2 and 'no rule of the menu' in out_al)
t('G4c: bars that are not the ones the wave read stop it: other prices '
  'on one afternoon, or a report whose trades or mean are not what these '
  'bars give; nothing is written and nothing recorded',
  rc_ob == 2 and 'not the bars the wave read' in out_ob and
  rc_m == 2 and 'trades on these bars and %d in the wave\'s report'
  % (nq['top'][3]['trades'] + 1) in out_m and
  rc_o == 2 and '%s has another mean on these bars' % nq['beats'][5]['rule']
  in out_o and 'Nothing is described.' in out_o and
  not os.path.exists(D_OUT) and not os.path.exists(D_PAGE) and
  not os.path.exists(os.path.join(OUT, 'd.txt')) and
  len(jload(LEDGER)['reads']) == n_wave)

# ---------------------------------------------------------------------
# G5: the description
# ---------------------------------------------------------------------
rc_d, out_d = describe()
rep = jload(D_OUT)
led = jload(LEDGER)['reads']
rc_d2, out_d2 = describe(out=os.path.join(OUT, 'again.json'))
by = {r['rule']: r for r in rep['rules']}

rdn, _chk = W25.read(FOLD['NQ'], 'NQ')
_d, _o, chn = S.build(rdn)
voln = L27.daily_vol(chn)
pxn = K40.Prices(rdn)
cn = chn[0]['contract']
sesn = [r['session'] for r in chn]


def Pn(d, T):
    return pxn.at(cn, d, T)


def apart(side):
    """The planted rule (side 1) or its mirror (side -1), in points,
    from the bars themselves: ([(day, points)] of its trades, the same
    of every day)."""
    mine, all_, hist = [], [], []
    for d in sesn:
        full = bool(Pn(d, 960) and voln.get(d) and Pn(d, 780) and Pn(d, 840))
        pts = side * (Pn(d, 840) - Pn(d, 780)) - 0.5 if full else None
        if full:
            all_.append((d, pts))
        if not (Pn(d, 780) and Pn(d, 570)):
            continue
        v = Pn(d, 780) / Pn(d, 570) - 1.0
        if len(hist) >= 40 and full and sum(
                1 for u in hist[-40:] if (v > u if side > 0 else v < u)) >= 21:
            mine.append((d, pts))
        hist.append(v)
    return mine, all_


def same(got, rows):
    n = len(rows)
    wins = sum(1 for _d, p in rows if p > 0)
    tot = sum(p for _d, p in rows)
    if not n:
        return got == DS.stats([])
    return got['trades'] == n and got['wins'] == wins and \
        abs(got['total'] - tot) < 0.006 and \
        abs(got['points'] - tot / n) < 0.00006 and \
        abs(got['win_rate'] - wins / float(n)) < 0.000001


def year_rows(rows, y):
    return [(d, p) for d, p in rows if d[:4] == y]


ok5 = True
for rule_, side_ in ((PLANT, 1), (MIRROR, -1)):
    mine_, all_ = apart(side_)
    r_ = by[rule_]
    ok5 = ok5 and same(r_['all'], mine_) and same(r_['every_day'], all_) and \
        list(r_['years']) == ['2020', '2021'] and \
        all(same(r_['years'][y_], year_rows(mine_, y_)) and
            same(r_['every_day_years'][y_], year_rows(all_, y_))
            for y_ in ('2020', '2021')) and \
        near(r_['all']['worst_trade'], min(p for _d, p in mine_), 1e-6) and \
        r_['all']['trades'] > 40 and r_['every_day']['trades'] > 100
t('G5a: the planted rule and its mirror on the short side, described: '
  'trades, winners, points a trade and totals by year and over all, on '
  'the rule\'s days and on every day, as worked out apart from the bars',
  rc_d == 0 and ok5 and by[PLANT]['all']['points'] > 5 and
  by[PLANT]['all']['win_rate'] > 0.6 and
  by[PLANT]['all']['points'] > by[PLANT]['every_day']['points'] + 5)
known5 = {d['rule']: d for d in nq['top'] + nq['beats']}
t('G5b: every rule NQ\'s report names is described once, in its order, '
  'with the report\'s own t and count of trades; its years add up to the '
  'whole, a rule above luck is said to be and the others not',
  [r['rule'] for r in rep['rules']] == named and
  [r['rank'] for r in rep['rules']] == list(range(1, len(named) + 1)) and
  rep['n_rules'] == len(named) and
  all(r['all']['trades'] == known5[r['rule']]['trades'] and
      r['t'] == known5[r['rule']]['t'] and
      r['words'] == DS.describe(r['rule']) and
      sum(y['trades'] for y in r['years'].values()) == r['all']['trades']
      and sum(y['wins'] for y in r['years'].values()) == r['all']['wins']
      and near(sum(y['total'] for y in r['years'].values()),
               r['all']['total'], 1e-6) and
      sum(y['trades'] for y in r['every_day_years'].values()) ==
      r['every_day']['trades'] >= r['all']['trades']
      for r in rep['rules']) and
  [r['above_luck'] for r in rep['rules']] ==
  [k_ < len(nq['beats']) for k_ in range(len(named))] and
  rep['level'] == nq['luck']['level'] and rep['best_t'] == nq['best_t']
  and rep['part'] == 'describe' and rep['describe44'] == DS.D44_VERSION
  and rep['market'] == 'NQ' and near(rep['round_trip'], 0.5) and
  'with_state' not in rep)
t('G5c: the description is recorded on the ledger under its own name '
  'before it is shown, and is none of the wave\'s reads; it may be made '
  'again; the home ledger is untouched',
  'read recorded (%d entries' % (n_wave + 1) in out_d and
  len(led) == n_wave + 1 and led[-1]['version'] == DS.D44_VERSION and
  led[-1]['part'] == 'describe' and led[-1]['market'] == 'NQ' and
  led[-1]['n'] == len(named) and led[:n_wave] == jload(LEDGER)['reads'][
      :n_wave] and
  len(K.reads(LEDGER)) == 10 and K.decision_made(LEDGER) and
  rc_d2 == 0 and 'read recorded (%d entries' % (n_wave + 2) in out_d2 and
  jload(os.path.join(OUT, 'again.json'))['rules'] == rep['rules'] and
  (open(HOME_LEDGER, 'rb').read() if os.path.exists(HOME_LEDGER) else None)
  == home_before)

few = dict(nq, beats=nq['beats'][:5])            # five above luck only
rep_few = DS.run(FOLD['NQ'], few, FRED, EVF, YF, OUT)
txt_few = DS.text(rep_few)
named_few = [d['rule'] for d in few['beats']] + [
    d['rule'] for d in nq['top']
    if d['rule'] not in {x['rule'] for x in few['beats']}]
t('G5d: where only some of the named rules stood above luck, those are '
  'said to and the others are said not to, in the numbers, the text and '
  'the page',
  [r['rule'] for r in rep_few['rules']] == named_few and
  len(named_few) > 5 and
  [r['above_luck'] for r in rep_few['rules']] ==
  [True] * 5 + [False] * (len(named_few) - 5) and
  txt_few.count('   above luck') == 5 and
  txt_few.count('not above luck: dropped') == len(named_few) - 5 and
  '5 of these stood above luck' in ' '.join(txt_few.split()) and
  DS.page(rep_few).count('NQ: above luck.') == 5 and
  DS.page(rep_few).count('NQ: not above luck, dropped.') ==
  len(named_few) - 5)

# ---------------------------------------------------------------------
# G6: what is printed, and the page
# ---------------------------------------------------------------------
txt = DS.text(rep)
pg = open(D_PAGE, encoding='utf-8').read()
plain = ' '.join(re.sub(r'<[^>]+>', ' ', pg).split())
pl = by[PLANT]
apo = next(r for r in rep['rules'] if "'" in r['words'])
line20 = '    2020  %6d   %5.1f       %+9.2f  %+9.1f     %5d   %5.1f     ' \
    '%+9.2f' % (
        pl['years']['2020']['trades'],
        100 * pl['years']['2020']['win_rate'], pl['years']['2020']['points'],
        pl['years']['2020']['total'],
        pl['every_day_years']['2020']['trades'],
        100 * pl['every_day_years']['2020']['win_rate'],
        pl['every_day_years']['2020']['points'])
t('G6a: the text names each rule with its words, says whether it stood '
  'above luck, gives its years as counted, and says that nothing is '
  'judged and nothing was traded',
  out_d.startswith('%s   NQ: %d rules described' % (DS.D44_VERSION,
                                                    len(named))) and
  txt in out_d and line20 in txt and
  '#1  %s   t %+.2f   above luck' % (named[0], known5[named[0]]['t'])
  in txt and
  ('not above luck: dropped' in txt) == (len(named) > len(nq['beats']))
  and all(w_ in txt for w_ in DS.describe(PLANT).split()) and
  'Described, not judged' in txt and 'No order was placed.' in txt and
  'Described, not judged: no verdict follows from this. Points are NQ '
  'points after the round trip of 0.5; a win is a trade above zero after '
  'it.' in ' '.join(txt.split()) and
  '%d of these stood above luck' % len(nq['beats']) in ' '.join(
      txt.split()) and
  'None of these stood above luck: each is dropped.' in ' '.join(DS.text(
      dict(rep, rules=[dict(r, above_luck=False)
                       for r in rep['rules']])).split()) and
  'the same as a page -> %s' % D_PAGE in out_d and
  max(len(ln) for ln in txt.split('\n')) < 100)
t('G6b: the page holds the same rules, words and numbers, opens with '
  'what none of them is, and carries no script',
  pg.startswith('<!doctype html>') and '<script' not in pg.lower() and
  pg.count('<section id="r') == len(named) and
  pg.count('<section') == pg.count('</section>') == len(named) + 1 and
  pg.count('<table') == pg.count('</table>') == len(named) + 1 and
  '%d of these stood above luck' % len(nq['beats']) in plain and
  'None of these stood above luck: each is dropped.' in DS.page(dict(
      rep, rules=[dict(r, above_luck=False) for r in rep['rules']])) and
  'The best-looking of 1,074,712 rules' in plain and
  'that is what picking does' in plain and
  DS.describe(PLANT).replace("'", '&#x27;') in pg and
  DS.describe(MIRROR) in plain.replace('&#x27;', "'") and
  '%+.2f' % pl['all']['points'] in plain and
  '%.1f' % (100 * pl['all']['win_rate']) in plain and
  'Described, not judged' in plain and 'No order was placed.' in plain and
  'href="http' not in pg and 'src=' not in pg and
  pg.count(html.escape(apo['words'])) == 2 and apo['words'] not in pg and
  pl['all']['points'] > 0 > pl['every_day']['points'] and
  '<td class="up">%+.2f</td><td class="down">%+.2f</td><td>%d</td></tr>'
  % (pl['all']['points'], pl['every_day']['points'], pl['years_up'])
  in pg)

shutil.rmtree(WORK, ignore_errors=True)
n_ok = sum(1 for _n, ok in OK if ok)
print('%d/%d tests passed' % (n_ok, len(OK)))
sys.exit(0 if n_ok == len(OK) else 1)
