#!/usr/bin/env python3
# MROF-YT-W40-CLOCK-1.0 suite. The lines and constants against the
# registration, the clock (three fixes, two summer-time rules), the
# price at a time, every line on hand-built days worked out apart, the
# gates, a market from synthetic NinjaTrader-format exports with a
# planted effect, the reader's refusal, the decision over thirteen with
# its three conditions, and the once-only reads through the command.
# Synthetic data verifies CODE BEHAVIOR only, never market evidence. No
# order, fill or P&L exists.
import array
import datetime as _dt
import io
import json
import os
import random
import shutil
import sys
import tempfile
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import mrofyt_context as CX          # noqa: E402
import mrofyt_clock40 as K           # noqa: E402
import mrofyt_markets28 as W28       # noqa: E402
import mrofyt_screen15 as S          # noqa: E402
import mrofyt_levels27 as L27        # noqa: E402

OK = []


def t(name, cond):
    OK.append((name, bool(cond)))
    print('  %-72s %s' % (name[:72], 'PASS' if cond else 'FAIL'))


def near(a, b, tol=1e-9):
    return a is not None and b is not None and \
        abs(a - b) <= tol * max(1.0, abs(a), abs(b))


WORK = tempfile.mkdtemp(prefix='mrofyt_w40_')
D = _dt.date
REG = ' '.join(open(os.path.join(HERE, K.REGISTRATION),
                    encoding='utf-8').read().split())
HOME_LEDGER = os.path.join(HERE, K.HISTORY_LEDGER)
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


# ---------------------------------------------------------------------
# C1: the lines, the markets and the numbers are the registration's
# ---------------------------------------------------------------------
ROWS = (
    '| G1 | GC | long from 11:00 to 02:00 of the next trading day | 1 |',
    '| S4 | SI | the same as G1 | 1 |',
    '| G4 | GC | from 13:00 to 13:30, the way the day has gone | 1 |',
    '| S1 | SI | from 12:55 to 13:25, the way the day has gone | 1 |',
    '| N3 | NG | from 14:00 to 14:30, the way the day has gone, on big '
    'days only | 1 |',
    '| S6 | SI | from 13:25 to 14:10, against the 12:55–13:25 move, when '
    'that move was larger than normal | 1 |',
    '| N6 | NG | from 14:30 to 15:15, against the 14:00–14:30 move, when '
    'that move was larger than normal | 1 |',
    '| E1 | 6E | short from 02:00 to the Frankfurt fix, 14:15 Frankfurt '
    'time | 1 |',
    '| E2 | 6E | long from the London fix, 16:00 London time, to 17:00 | 1 |',
    '| E7 | 6E | short from 17:00 of the previous trading day to the Tokyo '
    'fix, 09:55 Tokyo time; long from the fix to 02:00 | 2 |',
    '| J8 | 6J | the same as E7 | 2 |',
    '| B3 | BTC | long from 21:00 UTC to 23:00 UTC of the same day | 1 |',
    '| B4 | BTC | long from 16:00 to 09:30 of the next trading day | 1 |')
KINDS = dict(G1='asia', S4='asia', G4='last', S1='last', N3='last_big',
             S6='after', N6='after', E1='morning', E2='afternoon',
             E7='tokyo', J8='tokyo', B3='evening', B4='night')


def fmt(x):
    return ('%.7f' % x).rstrip('0').rstrip('.')


def market_row(mk):
    m = W28.MARKETS[mk]
    rt = W28.market_costs(mk)['rt']
    return '| %s | %02d:%02d–%02d:%02d | %s | %s | %s | %s |' % (
        mk, m.open[0], m.open[1], m.close[0], m.close[1],
        '%.2f' % m.tick if m.tick >= 0.1 else fmt(m.tick),
        '{:,}'.format(int(m.point)),
        '1 tick' if m.spread == 1 else '%d ticks' % m.spread,
        '%.2f' % rt if mk == 'BTC' else fmt(rt))


t('C1: the thirteen lines (market, rule, round trips, order), the six '
  'markets\' sessions and costs, the five minutes, the gates and the '
  'rule of the decision are the registration\'s',
  list(K.LINES) == [r.split('|')[1].strip() for r in ROWS] and
  all(r in REG for r in ROWS) and
  all(K.LINES[r.split('|')[1].strip()].market == r.split('|')[2].strip()
      and K.LINES[r.split('|')[1].strip()].trips ==
      int(r.split('|')[-2]) for r in ROWS) and
  {k: v.kind for k, v in K.LINES.items()} == KINDS and
  K.MARKETS == ('GC', 'SI', 'NG', '6E', '6J', 'BTC') and
  all(market_row(mk) in REG for mk in K.MARKETS) and
  sorted({ln.market for ln in K.LINES.values()}) == sorted(K.MARKETS) and
  (K.TOL, K.REOPEN, K.HALF_HOUR, K.AFTER_MIN, K.AFTER_DAYS) ==
  (5, -360, 30, 45, 20) and
  (K.T_0200, K.T_0930, K.T_1100, K.T_1600, K.T_1700) ==
  (120, 570, 660, 960, 1020) and
  (K.BREAK_UNTIL, K.BREAK_SHARE, K.MIN_DAYS, K.MIN_LINE_DAYS, K.BH_Q) ==
  ('20201231', 0.001, 750, 500, 0.10) and
  K.HELD == ('asia', 'morning', 'afternoon', 'tokyo', 'evening', 'night')
  and all(x in REG for x in (
      'FROZEN on 2026-12-03, before its tool was written',
      'starts before T and no more than five minutes before it',
      'the close of the first bar that starts at T or within five minutes '
      'after it',
      'from the last Sunday of March to the last Sunday of October, '
      'changing at 01:00 UTC',
      '**x = (g − c − b) ÷ s**',
      'G1 and S4: 15 hours. B3: 2. B4: 17.5. E1: minus 6.25. E2: 6. E7 and '
      'J8: 3 hours 10 minutes in winter, 1 hour 10 in summer.',
      'on the last 20 earlier trading days that have one',
      'out 45 minutes later',
      'Among the bars of the sessions to 2020-12-31, fewer than 1 in 1,000',
      'more than 5 calendar days apart', '750 trading days or more',
      '500 days or more in its series',
      'Benjamini and Hochberg at 10 %',
      'counts among the thirteen and is not kept',
      'its mean is above 0 in each half',
      'its mean over all its days is above 0 with every cost doubled',
      'A market that was read cannot be left out of it',
      'sessions from 2026-07-01 are not read by this wave\'s market reads',
      'Explicitly NOT registered', 'Expected beforehand')))

# ---------------------------------------------------------------------
# C2: the clock
# ---------------------------------------------------------------------
def et(epoch):
    """'HH:MM' New York time and the calendar day of a UTC instant, by
    the reader's own offset."""
    y = _dt.datetime.fromtimestamp(epoch, _dt.timezone.utc).year
    loc = _dt.datetime.fromtimestamp(epoch + CX.et_offset(epoch, y),
                                     _dt.timezone.utc)
    return loc.strftime('%Y%m%d %H:%M')


known = (
    # day, Frankfurt fix, London fix, Tokyo fix: New York time
    ('20210113', '20210113 08:15', '20210113 11:00', '20210112 19:55'),
    ('20210317', '20210317 09:15', '20210317 12:00', '20210316 20:55'),
    ('20210326', '20210326 09:15', '20210326 12:00', '20210325 20:55'),
    ('20210329', '20210329 08:15', '20210329 11:00', '20210328 20:55'),
    ('20210714', '20210714 08:15', '20210714 11:00', '20210713 20:55'),
    ('20211029', '20211029 08:15', '20211029 11:00', '20211028 20:55'),
    ('20211101', '20211101 09:15', '20211101 12:00', '20211031 20:55'),
    ('20211105', '20211105 09:15', '20211105 12:00', '20211104 20:55'),
    ('20211108', '20211108 08:15', '20211108 11:00', '20211107 19:55'))
by_hand = all(
    (et(K.frankfurt_fix(d)), et(K.london_fix(d)), et(K.tokyo_fix(d))) ==
    (f, l, k) for d, f, l, k in known)
db_ok, db_days = True, 0
try:                                  # the IANA database, where there is one
    from zoneinfo import ZoneInfo
    Z = {k: ZoneInfo(v) for k, v in (
        ('F', 'Europe/Berlin'), ('L', 'Europe/London'), ('T', 'Asia/Tokyo'),
        ('N', 'America/New_York'))}
    d = D(2015, 1, 1)
    while d <= D(2028, 12, 31):
        if d.weekday() < 5:
            for z, hm, fn in (('F', (14, 15), K.frankfurt_fix),
                              ('L', (16, 0), K.london_fix),
                              ('T', (9, 55), K.tokyo_fix)):
                want = _dt.datetime(d.year, d.month, d.day, hm[0], hm[1],
                                    tzinfo=Z[z])
                e = fn(ymd(d))
                db_ok = db_ok and e == int(want.timestamp()) and \
                    et(e) == want.astimezone(Z['N']).strftime('%Y%m%d %H:%M')
            db_days += 1
        d += _dt.timedelta(days=1)
except Exception:                        # Windows without tzdata: by hand only
    db_days = -1
loc = [K.locate(K.tokyo_fix('20210111')), K.locate(K.tokyo_fix('20210713')),
       K.locate(K.frankfurt_fix('20210317')),
       K.locate(K.london_fix('20210317')),
       K.locate(K.utc_hour('20210112', 21)),
       K.locate(K.utc_hour('20210112', 23)),
       K.locate(K.utc_hour('20210713', 21)),
       K.locate(K.utc_hour('20210713', 23)),
       K.locate(K.utc_hour('20210115', 23))]
t('C2: the three fixes at their local times, summer time in Frankfurt '
  'and London from the last Sunday of March to the last of October, the '
  'weeks the two sides differ, and where an instant falls in the '
  'reader\'s sessions; against the time-zone database where there is one',
  by_hand and db_ok and db_days != 0 and
  loc == [('20210111', -245), ('20210713', -185), ('20210317', 555),
          ('20210317', 720), ('20210112', 960), ('20210113', -360),
          ('20210713', 1020), ('20210714', -300), ('20210116', -360)] and
  K.eu_summer(K.utc_hour('20210328', 1)) and
  not K.eu_summer(K.utc_hour('20210328', 0)) and
  K.eu_summer(K.utc_hour('20211031', 0)) and
  not K.eu_summer(K.utc_hour('20211031', 1)) and
  K.day_before('20210301') == '20210228' and
  K.day_before('20240301') == '20240229')

# ---------------------------------------------------------------------
# C3: the price at a time
# ---------------------------------------------------------------------
class Rd(object):
    def __init__(self):
        self.days = {}

    def put(self, contract, session, minute, close):
        st = self.days.setdefault((contract, session),
                                  {'bars': array.array('d')})
        st['bars'].extend((minute * 60.0, close + 1.0, close - 1.0, close))
        return self


r3 = Rd()
r3.put('X', '20210112', 655, 10.0).put('X', '20210112', 658, 11.0)
r3.put('X', '20210112', 660, 12.0)                 # starts AT 11:00: not it
r3.put('X', '20210112', 700, 13.0)                 # 11:40
r3.put('X', '20210112', 1018, 14.0)                # 16:58
r3.put('X', '20210113', -360, 20.0)                # 18:00, the reopening
r3.put('X', '20210113', -358, 21.0)
r3.put('X', '20210114', -355, 30.0)                # 18:05 only
r3.put('X', '20210115', -357, 40.0)                # 18:03
r3.put('X', '20210114', 1078, 39.0)                # 17:58 the day before
r3.put('X', '20210113', -300, 22.0)                # 19:00
p3 = K.Prices(r3, keep=2)
t('C3: a price is the close of the last bar that starts in the five '
  'minutes before the time, never the bar that starts at it, never an '
  'older one; at 18:00 the first bar of the reopening, unless the market '
  'traded through the break; another contract or session has none',
  p3.at('X', '20210112', 660) == 11.0 and
  p3.at('X', '20210112', 661) == 12.0 and
  p3.at('X', '20210112', 664) == 12.0 and
  p3.at('X', '20210112', 666) is None and
  p3.at('X', '20210112', 706) is None and
  p3.at('X', '20210112', 705) == 13.0 and
  p3.at('X', '20210112', 1020) == 14.0 and
  p3.at('X', '20210113', -360) == 20.0 and      # no bar 17:55-17:59
  p3.at('X', '20210114', -360) is None and      # 18:05 is too late
  p3.at('X', '20210115', -360) == 39.0 and      # 17:58, through the break
  p3.at('X', '20210113', -299) == 22.0 and
  p3.at('X', '20210113', -355) == 21.0 and
  p3.at('X', '20210113', -356) == 21.0 and
  p3.at('X', '20210113', -359) == 20.0 and
  p3.at('Y', '20210112', 660) is None and
  p3.at('X', '20210111', 660) is None and
  len(p3._maps) <= 2)

# ---------------------------------------------------------------------
# C4-C9: every line on hand-built days
# ---------------------------------------------------------------------
def chain_of(days_, contract='X'):
    out, prev = [], None
    for s in days_:
        out.append(dict(session=s, contract=contract, close=1.0, high=1.0,
                        low=1.0, ret=0.0, prev=prev))
        prev = s
    return out


def env(market, rd, days_, s=0.01, bench=None, rt=None):
    ch = chain_of(days_)
    vol = s if isinstance(s, dict) else {d: s for d in days_}
    return K.Env(market, ch, vol, bench or {'H1': 0.0, 'H2': 0.0},
                 K.Prices(rd), W28.market_costs(market)['rt']
                 if rt is None else rt)


def row_of(rows, day):
    return next((r for r in rows if r[0] == day), None)


# C4: through the Asian day (G1), and bitcoin's night (B4)
r4 = Rd()
r4.put('X', '20210108', 659, 1800.0)               # Friday 10:59
r4.put('X', '20210111', 119, 1809.0)               # Monday 01:59
r4.put('X', '20210111', 654, 1810.0)               # Monday 10:54: too old
r4.put('X', '20210112', 119, 1790.0)
r4.put('X', '20210112', 659, 1795.0)               # Tuesday, no next day
e4 = env('GC', r4, ['20210108', '20210111', '20210112'],
         bench={'H1': 0.0, 'H2': 0.0004})
rows4, miss4 = K.rows_of('G1', e4)
g4 = 1809.0 / 1800.0 - 1.0
x4 = (g4 - 0.15 / 1800.0 - 0.0004 * 15.0 / 24.0) / 0.01
r4b = Rd()
r4b.put('X', '20210108', 959, 40000.0)             # Friday 15:59
r4b.put('X', '20210111', 569, 40400.0)             # Monday 09:29
e4b = env('BTC', r4b, ['20210108', '20210111'],
          bench={'H1': 0.0, 'H2': 0.002})
rows4b, miss4b = K.rows_of('B4', e4b)
t('C4: G1 is long from Friday\'s 11:00 to Monday\'s 02:00 on one '
  'contract, pays one round trip over its entry, and is judged over '
  'being long 15 hours in 24 anyway; a stale price or no next day is no '
  'trade; B4 runs from 16:00 to the next 09:30 over 17.5 hours',
  len(rows4) == 1 and miss4 == 2 and rows4[0][0] == '20210108' and
  near(rows4[0][1], g4) and near(rows4[0][2], 0.15 / 1800.0) and
  near(rows4[0][3], 0.0004 * 15.0 / 24.0) and rows4[0][5] is True and
  near(K.x_of(rows4[0]), x4) and
  near(K.x_of(rows4[0], 2.0), x4 - (0.15 / 1800.0) / 0.01) and
  len(rows4b) == 1 and miss4b == 1 and
  near(rows4b[0][1], 0.01) and near(rows4b[0][2], 21.0 / 40000.0) and
  near(rows4b[0][3], 0.002 * 17.5 / 24.0))

# C5: the last half hour (G4), and natural gas on big days (N3)
r5 = Rd()
r5.put('X', '20210107', 809, 1790.0)               # Thursday's 13:30 close
for day, start, end in (('20210108', 1795.0, 1797.0),      # up day
                        ('20210111', 1797.0, 1799.0),      # side 0
                        ('20210112', 1790.0, 1780.0),      # down day
                        ('20210113', 1785.0, None)):       # no end
    r5.put('X', day, 779, start)
    if end is not None:
        r5.put('X', day, 809, end)
e5 = env('GC', r5, ['20210107', '20210108', '20210111', '20210112',
                    '20210113'])
rows5, miss5 = K.rows_of('G4', e5)
a5, b5, c5 = (row_of(rows5, d) for d in ('20210108', '20210111',
                                         '20210112'))
r5n = Rd()
r5n.put('X', '20210107', 869, 2.500)               # the 14:30 close
for day, start, end in (('20210108', 2.550, 2.580),        # +2 %: not big
                        ('20210111', 2.700, 2.720),        # +4.7 %: big
                        ('20210112', 2.730, None)):        # small, no end
    r5n.put('X', day, 839, start)
    if end is not None:
        r5n.put('X', day, 869, end)
e5n = env('NG', r5n, ['20210107', '20210108', '20210111', '20210112'],
          s=0.03)
rows5n, miss5n = K.rows_of('N3', e5n)
r5m = Rd()                                         # a big day without its end
r5m.put('X', '20210107', 869, 2.500).put('X', '20210108', 839, 2.380)
rows5m, miss5m = K.rows_of('N3', env('NG', r5m, ['20210107', '20210108'],
                                     s=0.03))
t('C5: the last half hour is traded the way the day has gone since the '
  'previous close: long after a rise, short after a fall, nothing when '
  'flat; G4 needs all three prices; N3 trades only when the day has '
  'moved more than s, and needs the half hour\'s end only then',
  [r[0] for r in rows5] == ['20210108', '20210111', '20210112'] and
  miss5 == 2 and                                   # the first day, the last
  near(a5[1], 1797.0 / 1795.0 - 1.0) and near(a5[2], 0.15 / 1795.0) and
  a5[3] == 0.0 and a5[5] is True and
  b5[1:4] == (0.0, 0.0, 0.0) and b5[5] is False and
  near(c5[1], -(1780.0 / 1790.0 - 1.0)) and near(c5[2], 0.15 / 1790.0) and
  [r[0] for r in rows5n] == ['20210108', '20210111', '20210112'] and
  miss5n == 1 and rows5n[0][5] is False and rows5n[0][1] == 0.0 and
  near(rows5n[1][1], 2.720 / 2.700 - 1.0) and
  near(rows5n[1][2], 0.0015 / 2.700) and rows5n[2][5] is False and
  rows5m == [] and miss5m == 2)

# C6: after the settle (S6)
r6 = Rd()
days6 = [ymd(D(2021, 1, 4) + _dt.timedelta(days=k)) for k in range(40)]
days6 = [d for d in days6 if W28.W25._date(d).weekday() < 5][:24]
for k, day in enumerate(days6):
    if k == 3:
        continue                                   # a day without a half hour
    mv = 0.001
    if k == 22:
        mv = 0.003                                 # larger than normal: fade
    if k == 23:
        mv = -0.00105                              # just under the average
    r6.put('X', day, 774, 25.0)
    r6.put('X', day, 804, 25.0 * (1.0 + mv))
    if k == 22:
        r6.put('X', day, 849, 25.0 * 1.003 * 0.998)        # gives 0.2 % back
vol6 = {d: 0.02 for d in days6[5:]}
e6 = env('SI', r6, days6, s=vol6)
rows6, miss6 = K.rows_of('S6', e6)
norm23 = (19 * 0.001 + 0.003) / 20.0
r6b = Rd()                                         # the same, no price after
for (c_, s_), st in r6.days.items():
    for k in range(0, len(st['bars']), 4):
        if not (s_ == days6[22] and st['bars'][k] == 849 * 60.0):
            r6b.put(c_, s_, int(st['bars'][k] // 60), st['bars'][k + 3])
rows6b, miss6b = K.rows_of('S6', env('SI', r6b, days6, s=vol6))
t('C6: S6 needs 20 earlier half hours; when the last half hour is larger '
  'than their average size it is faded from the close for 45 minutes, '
  'otherwise nothing; a day without a half hour is passed over and does '
  'not count among the 20',
  [r[0] for r in rows6] == days6[21:24] and miss6 == 0 and
  rows6[0][5] is False and
  rows6[1][5] is True and near(rows6[1][1], -(0.998 - 1.0), 1e-7) and
  near(rows6[1][2], 0.006 / (25.0 * 1.003)) and rows6[1][3] == 0.0 and
  rows6[2][5] is False and 0.00105 < norm23 and
  [r[0] for r in rows6b] == [days6[21], days6[23]] and miss6b == 1)

# C7: the euro's morning and afternoon (E1, E2)
r7 = Rd()
for day, fix_m, lon_m in (('20210317', 555, 720), ('20210414', 495, 660)):
    r7.put('X', day, 119, 1.2000)                  # 01:59
    r7.put('X', day, fix_m - 1, 1.1970)            # the Frankfurt fix
    r7.put('X', day, lon_m - 1, 1.1980)            # the London fix
    r7.put('X', day, 1016, 1.2010)                 # 16:56
r7.put('X', '20210415', 119, 1.2000)
r7.put('X', '20210415', 554, 1.1900)               # the wrong hour: 09:15
e7 = env('6E', r7, ['20210317', '20210414', '20210415'],
         bench={'H1': 0.0, 'H2': 0.0003})
rows7a, miss7a = K.rows_of('E1', e7)
rows7b, miss7b = K.rows_of('E2', e7)
t('C7: E1 is short from 02:00 to the Frankfurt fix and E2 long from the '
  'London fix to 17:00, the fixes an hour later in New York in the weeks '
  'the clocks differ; a short line is judged over being short those '
  'hours anyway',
  [r[0] for r in rows7a] == ['20210317', '20210414'] and miss7a == 1 and
  all(near(r[1], -(1.1970 / 1.2000 - 1.0)) and near(r[2], 0.00009 / 1.2)
      for r in rows7a) and
  near(rows7a[0][3], 0.0003 * -7.25 / 24.0) and
  near(rows7a[1][3], 0.0003 * -6.25 / 24.0) and
  near(K.x_of(rows7a[1]), (0.0025 - 0.00009 / 1.2 +
                           0.0003 * 6.25 / 24.0) / 0.01) and
  [r[0] for r in rows7b] == ['20210317', '20210414'] and miss7b == 1 and
  all(near(r[1], 1.2010 / 1.1980 - 1.0) and near(r[2], 0.00009 / 1.198)
      for r in rows7b) and
  near(rows7b[0][3], 0.0003 * 5.0 / 24.0) and
  near(rows7b[1][3], 0.0003 * 6.0 / 24.0))

# C8: the Tokyo legs (E7, J8)
r8 = Rd()
r8.put('X', '20210108', 1019, 1.2200)              # Friday 16:59
r8.put('X', '20210111', -246, 1.2180)              # Sunday 19:54
r8.put('X', '20210111', 119, 1.2210)               # Monday 01:59
r8.put('X', '20210712', 1019, 1.1900)
r8.put('X', '20210713', -186, 1.1890)              # 20:54 in summer
r8.put('X', '20210713', -246, 1.5000)              # 19:54: the wrong hour
r8.put('X', '20210713', 119, 1.1880)
r8.put('X', '20210714', -186, 1.1890)              # no 17:00 the day before
r8.put('X', '20210714', 119, 1.1880)
e8 = env('6E', r8, ['20210108', '20210111', '20210712', '20210713',
                    '20210714'], bench={'H1': 0.0, 'H2': 0.0003})
rows8, miss8 = K.rows_of('E7', e8)
g8 = -(1.2180 / 1.2200 - 1.0) + (1.2210 / 1.2180 - 1.0)
g8s = -(1.1890 / 1.1900 - 1.0) + (1.1880 / 1.1890 - 1.0)
rows8j, _m = K.rows_of('J8', env('6J', r8, ['20210108', '20210111'],
                                 bench={'H1': 0.0, 'H2': 0.0}))
t('C8: the Tokyo legs are short from the previous trading day\'s 17:00 '
  'to 09:55 Tokyo time and long from there to 02:00, two round trips, '
  'judged over the hours long less the hours short; the fix is at 19:55 '
  'in winter and 20:55 in summer; the yen\'s line is the same',
  [r[0] for r in rows8] == ['20210111', '20210713'] and miss8 == 3 and
  near(rows8[0][1], g8) and
  near(rows8[0][2], 0.00009 / 1.2200 + 0.00009 / 1.2180) and
  near(rows8[0][3], 0.0003 * (6.0 + 5.0 / 60 - 2.0 - 55.0 / 60) / 24.0) and
  near(rows8[1][1], g8s) and
  near(rows8[1][3], 0.0003 * (5.0 + 5.0 / 60 - 3.0 - 55.0 / 60) / 24.0) and
  near((6.0 + 5.0 / 60) - (2.0 + 55.0 / 60), 3.0 + 10.0 / 60) and
  near((5.0 + 5.0 / 60) - (3.0 + 55.0 / 60), 1.0 + 10.0 / 60) and
  len(rows8j) == 1 and near(rows8j[0][1], g8) and
  near(rows8j[0][2], 0.0000009 / 1.2200 + 0.0000009 / 1.2180))

# C9: bitcoin's two evening hours (B3)
r9 = Rd()
r9.put('X', '20210112', 959, 35000.0)              # Tuesday 15:59 (winter)
r9.put('X', '20210113', -360, 35350.0)             # 18:00, the reopening
r9.put('X', '20210113', 959, 36000.0)              # Wednesday
r9.put('X', '20210114', -355, 36500.0)             # 18:05: too late
r9.put('X', '20210115', 959, 37000.0)              # Friday: no evening
r9.put('X', '20210713', 1019, 32000.0)             # summer: 16:59
r9.put('X', '20210714', -301, 32160.0)             # 18:59
e9 = env('BTC', r9, ['20210112', '20210113', '20210115', '20210713'],
         bench={'H1': 0.0, 'H2': 0.0024})
rows9, miss9 = K.rows_of('B3', e9)
t('C9: B3 is long from 21:00 to 23:00 UTC: 16:00 to the 18:00 reopening '
  'in winter, 17:00 to 19:00 in summer, across the daily break; an '
  'evening without bars is no trade; judged over 2 hours in 24',
  [r[0] for r in rows9] == ['20210112', '20210713'] and miss9 == 2 and
  near(rows9[0][1], 0.01) and near(rows9[0][2], 21.0 / 35000.0) and
  near(rows9[0][3], 0.0024 * 2.0 / 24.0) and
  near(rows9[1][1], 0.005) and near(rows9[1][2], 21.0 / 32000.0))

# ---------------------------------------------------------------------
# synthetic exports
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
    """The UTC end-of-bar stamp of the bar that starts `minute` minutes
    after midnight ET of d (negative: the evening before)."""
    loc = int((_dt.datetime(d.year, d.month, d.day, tzinfo=_dt.timezone.utc)
               - EPOCH).total_seconds()) + minute * 60
    return _dt.datetime.fromtimestamp(to_utc(loc) + 60,
                                      _dt.timezone.utc).strftime(
                                          '%Y%m%d %H%M%S')


def weekdays(a, b):
    d, out = a, []
    while d <= b:
        if d.weekday() < 5:
            out.append(d)
        d += _dt.timedelta(days=1)
    return out


def make(folder, mk, days_, seed, px0, sd, night=0.0, late=0.0,
         contract=None, in_break=0, skip=()):
    """One contract file of market mk: a bar every minute from 18:00 ET
    of the evening before to 17:00, a random walk on the tick. `night`
    is added to every minute from 11:00 to 02:00; in the day session's
    last half hour `late` is added the way the day has gone since the
    previous close. `in_break` bars are written into the daily break."""
    m = W28.MARKETS[mk]
    tick = m.tick
    c_min = m.close[0] * 60 + m.close[1]
    rng = random.Random(seed)
    px, pc = px0, None
    os.makedirs(folder, exist_ok=True)
    name = '%s.Last.txt' % (contract or '%s 12-21' % mk)

    def snap(x):
        return round(round(x / tick) * tick, 9)
    with open(os.path.join(folder, name), 'a') as fh:
        for d in days_:
            if d in skip:
                continue
            side = 0
            for mm in range(-360, 1020 + in_break):
                step = rng.gauss(0, sd)
                if mm >= 660 or mm < 120:
                    step += night
                if mm == c_min - 30 and pc is not None:
                    side = (px > pc) - (px < pc)
                if c_min - 30 <= mm < c_min:
                    step += side * late
                o = px
                px = snap(px + step)
                h, lo = snap(max(o, px) + tick), snap(min(o, px) - tick)
                fh.write('%s;%r;%r;%r;%r;%d\n' % (stamp(d, mm), o, h, lo,
                                                  px, 60))
                if mm == c_min - 1:
                    pc = px
    return folder


SPAN = weekdays(D(2020, 9, 1), D(2021, 4, 30))          # both halves
K.MIN_DAYS, K.MIN_LINE_DAYS = 60, 40

# ---------------------------------------------------------------------
# C10: one market from its exports
# ---------------------------------------------------------------------
f_gc = make(os.path.join(WORK, 'GC'), 'GC', SPAN, 5, 1800.0, 0.25,
            night=0.006)
rep_gc = K.run_market(f_gc, 'GC')
with W28.setup('GC'):
    rd10 = W28.read(f_gc, 'GC')
    _d10, _o10, chain10 = S.build(rd10)
vol10 = L27.daily_vol(chain10)
bench10 = S.session_returns(chain10)
px10 = K.Prices(rd10)
i10 = 40
D10, N10, P10 = (chain10[i10 + k]['session'] for k in (0, 1, -1))
c10 = chain10[i10]['contract']


def bar_close(rd, contract, session, minute):
    b = rd.days[(contract, session)]['bars']
    return next(b[k + 3] for k in range(0, len(b), 4)
                if b[k] == minute * 60.0)


in10 = bar_close(rd10, c10, D10, 659)
out10 = bar_close(rd10, c10, N10, 119)
x10 = ((out10 / in10 - 1.0) - 0.15 / in10 -
       bench10[S.half_of(D10)] * 15.0 / 24.0) / vol10[D10]
ser10 = dict((s, x) for s, x in rep_gc['series']['G1'])
ser10b = dict((s, x) for s, x in rep_gc['series_costs_doubled']['G1'])
a10 = bar_close(rd10, c10, D10, 779)
e10 = bar_close(rd10, c10, D10, 809)
pc10 = bar_close(rd10, c10, P10, 809)
sg10 = (a10 > pc10) - (a10 < pc10)
x10b = (sg10 * (e10 / a10 - 1.0) - (0.15 / a10 if sg10 else 0.0)) / \
    vol10[D10]
l1, l4 = rep_gc['lines']['G1'], rep_gc['lines']['G4']
st10 = W28.stats([tuple(x) for x in rep_gc['series']['G1']])
t('C10a: gold from its exports: every weekday a trading day, G1 and G4 '
  'its two lines, one number a day from the 16th day; a day\'s x is the '
  'bars\' own closes worked out apart, costs once and twice',
  rep_gc['market'] == 'GC' and rep_gc['day_session'] == '08:20-13:30 ET'
  and rep_gc['trading_days'] == len(SPAN) and rep_gc['files'] == 1 and
  rep_gc['gaps'] == [] and rep_gc['break_share'] == 0.0 and
  list(rep_gc['lines']) == ['G1', 'G4'] and
  near(rep_gc['round_trip'], 0.15) and
  l1['n'] == len(SPAN) - 16 and l1['no_price'] == 1 and
  l4['n'] == len(SPAN) - 15 and l4['no_price'] == 0 and
  near(ser10[D10], x10, 1e-5) and
  near(ser10b[D10], x10 - (0.15 / in10) / vol10[D10], 1e-5) and
  near(dict((s, x) for s, x in rep_gc['series']['G4'])[D10], x10b, 1e-5)
  and rep_gc['n_days'] == l1['n'] + l4['n'] and
  near(rep_gc['mean_daily_return']['H1'], bench10['H1']))
t('C10b: the planted rise from 11:00 to 02:00 shows in G1 over holding '
  'gold anyway, in both halves and with costs doubled; G4, with nothing '
  'planted, does not; the report\'s statistic is the series\' own',
  l1['mean'] > 0 and l1['t'] > 2.5 and l1['positive_halves'] and
  l1['mean_costs_doubled'] > 0 and l1['left_out'] is None and
  near(l1['t'], st10['t'], 1e-6) and near(l1['mean'], st10['mean'], 1e-6)
  and l1['beside']['all']['gross_bp'] > l1['beside']['all']['net_bp'] >
  l1['beside']['all']['net_over_anyway_bp'] >
  l1['beside']['all']['costs_doubled_bp'] and
  sorted(l1['beside']['years']) == ['2020', '2021'] and
  l1['beside']['halves']['H1']['n'] + l1['beside']['halves']['H2']['n']
  == l1['n'] and abs(l4['t']) < 2.5 and l4['trades'] <= l4['n'])

f_si = make(os.path.join(WORK, 'SI'), 'SI', SPAN, 7, 25.0, 0.004,
            late=0.0015)
rep_si = K.run_market(f_si, 'SI')
s1 = rep_si['lines']['S1']
t('C10c: silver has three lines; the planted last half hour shows in S1; '
  'S6 starts 20 days later and trades on some days only',
  list(rep_si['lines']) == ['S4', 'S1', 'S6'] and s1['t'] > 2.5 and
  s1['positive_halves'] and s1['mean_costs_doubled'] > 0 and
  0 < rep_si['lines']['S6']['trades'] < rep_si['lines']['S6']['n'] and
  rep_si['lines']['S6']['n'] <= s1['n'] and
  rep_si['lines']['S6']['n'] >= s1['n'] - 8 and
  near(rep_si['round_trip'], 0.006))

SPAN6E = weekdays(D(2021, 2, 1), D(2021, 6, 30))
f_6e = make(os.path.join(WORK, '6E'), '6E', SPAN6E, 9, 1.2, 0.00012)
rep_6e = K.run_market(f_6e, '6E')
e1, e2 = rep_6e['series']['E1'], rep_6e['series']['E2']
two = dict((s, x) for s, x in e2)
both = [x + two[s] for s, x in e1 if s in two]
t('C10d: the euro has E1, E2 and E7; the two European legs are added '
  'beside, day by day, as the study adds them',
  list(rep_6e['lines']) == ['E1', 'E2', 'E7'] and
  rep_6e['together']['E1+E2']['n'] == len(both) and
  near(rep_6e['together']['E1+E2']['mean'], sum(both) / len(both), 1e-6)
  and rep_6e['lines']['E7']['n'] > 0 and
  near(rep_6e['round_trip'], 0.00009))

# ---------------------------------------------------------------------
# C11: the gates
# ---------------------------------------------------------------------
def stopped_with(fn):
    try:
        fn()
    except CX.ContextDataError as exc:
        return str(exc)
    return None


f_brk = make(os.path.join(WORK, 'brk', 'GC'), 'GC', SPAN[:70], 5, 1800.0,
             0.25, in_break=3)
late_days = weekdays(D(2021, 1, 4), D(2021, 4, 30))
f_late = make(os.path.join(WORK, 'late', 'GC'), 'GC', late_days, 5,
              1800.0, 0.25, in_break=3)             # only after 2020: gate 1
f_hole = make(os.path.join(WORK, 'hole', 'GC'), 'GC', SPAN, 5, 1800.0,
              0.25, skip=set(weekdays(D(2020, 11, 2), D(2020, 11, 13))))
rep_late = K.run_market(f_late, 'GC')
rep_hole = K.run_market(f_hole, 'GC', gaps_ok=True)
K.MIN_DAYS = 10 ** 6
few = stopped_with(lambda: K.run_market(f_gc, 'GC'))
K.MIN_DAYS = 60
K.MIN_LINE_DAYS = 10 ** 6
rep_out = K.run_market(f_gc, 'GC')
K.MIN_LINE_DAYS = 40
t('C11: the gates: bars in the daily break among the sessions to 2020 '
  'stop the read, later ones do not; a hole stops it unless --gaps-ok; '
  'too few trading days stop it; a line with too few days of its own is '
  'left out and the read stands',
  'between 17:00 and 18:00 ET' in (stopped_with(
      lambda: K.run_market(f_brk, 'GC')) or '') and
  rep_late['break_share'] == 0.0 and rep_late['lines']['G1']['n'] > 0 and
  'no day session between 20201030 and 20201116' in (stopped_with(
      lambda: K.run_market(f_hole, 'GC')) or '') and
  rep_hole['gaps'] == [['20201030', '20201116']] and
  'trading days; 1000000 are needed' in (few or '') and
  all('days in its series' in rep_out['lines'][k]['left_out']
      for k in ('G1', 'G4')) and
  'unknown market' in (stopped_with(
      lambda: K.run_market(f_gc, 'CL')) or ''))

# ---------------------------------------------------------------------
# C12: the reader's refusal
# ---------------------------------------------------------------------
gate_days = weekdays(D(2026, 3, 2), D(2026, 7, 10))
f_gate = make(os.path.join(WORK, 'gate', 'GC'), 'GC', gate_days, 5,
              1800.0, 0.25)
rep_gate = K.run_market(f_gate, 'GC')
g1_days = [s for s, _x in rep_gate['series']['G1']]
t('C12: sessions from 2026-07-01 are not read; the last day\'s G1 would '
  'end in a refused session and is not made; the reader\'s gate is where '
  'it was',
  rep_gate['last_day'] == '20260630' and
  rep_gate['refused_from_gate'] == len(weekdays(D(2026, 7, 1),
                                                D(2026, 7, 10))) and
  g1_days[-1] == '20260629' and
  [s for s, _x in rep_gate['series']['G4']][-1] == '20260630' and
  CX.REFUSE_FROM == '20260701')

# ---------------------------------------------------------------------
# C13: the decision
# ---------------------------------------------------------------------
def bh(ps):
    """Benjamini and Hochberg q's over every entry, None counted."""
    m = len(ps)
    live = sorted((p, i) for i, p in enumerate(ps) if p is not None)
    q, prev = [None] * m, 1.0
    for rank in range(len(live), 0, -1):
        p, i = live[rank - 1]
        prev = min(prev, p * m / rank)
        q[i] = prev
    return q


FAB_DAYS = [ymd(d) for d in weekdays(D(2019, 1, 1), D(2022, 12, 30))]


def fab_series(mean1, mean2, seed, sd=0.5):
    rng = random.Random(seed)
    return [[d, round((mean1 if d < '20210101' else mean2) +
                      rng.gauss(0, sd), 6)] for d in FAB_DAYS]


def fab(market, spec):
    """A market report with fabricated series. spec: {line: (mean in the
    first half, mean in the second, the cost in x, left out or None)}."""
    rep = dict(wave40=K.W40_VERSION, part='market', market=market,
               lines={}, series={}, series_costs_doubled={})
    for k, (m1, m2, cost, out) in spec.items():
        ser = fab_series(m1, m2, sum(ord(c) for c in k))
        rep['lines'][k] = dict(left_out=out)
        rep['series'][k] = ser
        rep['series_costs_doubled'][k] = [[d, round(x - cost, 6)]
                                          for d, x in ser]
    return rep


reps13 = [
    fab('GC', dict(G1=(0.12, 0.10, 0.02, None),       # real: passes
                   G4=(0.0, 0.0, 0.02, None))),       # nothing
    fab('SI', dict(S4=(0.30, -0.02, 0.02, None),      # one half only
                   S1=(0.09, 0.08, 0.20, None),       # dies at twice the cost
                   S6=(0.2, 0.2, 0.0, 'only 3 days in its series; 500 are '
                       'needed'))),                   # left out
    fab('NG', dict(N3=(0.0, 0.0, 0.0, None), N6=(-0.1, -0.1, 0.0, None))),
    fab('6E', dict(E1=(0.11, 0.09, 0.01, None),       # real: passes
                   E2=(0.0, 0.0, 0.0, None), E7=(0.0, 0.0, 0.0, None)))]
dec = K.decide(reps13)
byl = {x['line']: x for x in dec['lines']}
ps13 = [x['p'] for x in dec['lines']]
q13 = bh(ps13)
want_p = {k: W28.stats([tuple(x) for x in r['series'][k]])['p']
          for r in reps13 for k in r['series']
          if not r['lines'][k]['left_out']}


def one_line(seed):
    """One line with a modest t, alone among the thirteen."""
    r = fab('GC', dict(G1=(0.0, 0.0, 0.0, None), G4=(-0.2, -0.2, 0.0, None)))
    r['series']['G1'] = fab_series(0.03, 0.03, seed)
    r['series_costs_doubled']['G1'] = r['series']['G1']
    return K.decide([r])


one = next(o for o in (one_line(sd_) for sd_ in range(1, 400))
           if 0.02 < o['lines'][0]['p'] < 0.06)
p_one = one['lines'][0]['p']
t('C13a: the thirteen are judged together: each p is its series\' weekly '
  't, one-sided; the q\'s are Benjamini and Hochberg over thirteen, a '
  'line left out or never read counted and not kept',
  dec['judged_together'] == 13 and len(dec['lines']) == 13 and
  [x['line'] for x in dec['lines']] == list(K.LINES) and
  all(near(byl[k]['p'], want_p[k]) for k in want_p) and
  all(byl[k]['p'] is None and not byl[k]['kept'] and not byl[k]['passes']
      for k in ('S6', 'J8', 'B3', 'B4')) and
  byl['S6']['left_out'].startswith('only 3 days') and
  byl['J8']['left_out'] == byl['B3']['left_out'] ==
  'its market was not read' and
  all((a is None and b is None) or near(a, b) for a, b in
      zip([x['q'] for x in dec['lines']], q13)) and
  dec['markets'] == ['GC', 'SI', 'NG', '6E'] and
  dec['not_read'] == ['6J', 'BTC'] and
  0.10 / 13 < p_one < 0.10 and not one['lines'][0]['kept'] and
  near(one['lines'][0]['q'], min(1.0, p_one * 13)))
t('C13b: a line passes when it is kept, above zero in each half, and '
  'above zero with every cost doubled; each of the three alone stops it',
  dec['passed'] == ['G1', 'E1'] and
  byl['G1']['kept'] and byl['G1']['positive_halves'] and
  byl['G1']['mean_costs_doubled'] > 0 and
  byl['S4']['kept'] and not byl['S4']['positive_halves'] and
  not byl['S4']['passes'] and
  byl['S1']['kept'] and byl['S1']['positive_halves'] and
  byl['S1']['mean_costs_doubled'] < 0 and not byl['S1']['passes'] and
  not byl['G4']['kept'] and not byl['N6']['kept'] and
  near(byl['S1']['mean_costs_doubled'], byl['S1']['mean'] - 0.20, 1e-6))
t('C13c: a report of another tool, or two of one market, stops the '
  'decision',
  'not a market report' in (stopped_with(lambda: K.decide(
      [dict(reps13[0], wave40='MROF-YT-W28-MARKETS-1.0')])) or '') and
  'two reports of GC' in (stopped_with(lambda: K.decide(
      [reps13[0], reps13[0]])) or ''))

# ---------------------------------------------------------------------
# C14: once, through the command
# ---------------------------------------------------------------------
LEDGER = os.path.join(WORK, 'ledger.json')
o_gc, o_si = os.path.join(WORK, 'w40_gc.json'), os.path.join(WORK,
                                                             'w40_si.json')
o_dec = os.path.join(WORK, 'w40.json')


def run(*argv):
    return said_by(lambda: K.main(list(argv), ledger=LEDGER))


rc_a, out_a = run(f_gc, '--market', 'GC', '--out', o_gc)
n_after_a = len(K.reads(LEDGER))
rc_b, out_b = run(f_gc, '--market', 'GC', '--out', o_gc)
rc_c, out_c = run(f_gc, '--market', 'GC')
rc_d, out_d = run(f_gc, '--market', 'CL', '--out', o_gc)
rc_e, out_e = run(f_hole, '--market', 'SI', '--out', o_si)   # no SI files
rc_f, out_f = run(f_gc, '--market', 'SI', '--out',
                  os.path.join(WORK, 'no', 'such', 'w.json'))
n_before_si = len(K.reads(LEDGER))
rc_g, out_g = run(f_si, '--market', 'SI', '--out', o_si)
rc_h, out_h = run('--decide', o_gc)                 # SI was read: not given
rc_i, out_i = run('--decide', o_gc, o_si)           # shows, decides nothing
n_shown = len(K.reads(LEDGER))
o_6e = os.path.join(WORK, 'w40_6e.json')
with open(o_6e, 'w') as fh_:
    json.dump(rep_6e, fh_)
rc_j, out_j = run('--decide', o_gc, o_si, o_6e, '--final')  # 6E: no read
rc_k, out_k = run('--decide', o_gc, o_si, '--final', '--out', o_dec)
rc_l, out_l = run('--decide', o_gc, o_si, '--final')
rc_m, out_m = run(f_6e, '--market', '6E', '--out', o_6e)
led = jload(LEDGER)['reads']
t('C14a: a market is read once and recorded before anything is shown; a '
  'second read is refused; a read needs --market and --out; a stop uses '
  'nothing up',
  rc_a == 0 and 'read recorded (1 entries' in out_a and n_after_a == 1 and
  rc_b == 2 and 'REFUSED: this wave has read GC' in out_b and
  rc_c == 2 and 'give --out' in out_c and
  rc_d == 2 and '--market is one of GC, SI, NG, 6E, 6J, BTC' in out_d and
  rc_e == 2 and out_e.startswith('STOPPED') and
  not os.path.exists(o_si.replace('w40_si', 'nothing')) and
  rc_f == 2 and 'cannot be written' in out_f and n_before_si == 1 and
  rc_g == 0 and 'read recorded (2 entries' in out_g and
  jload(o_gc)['market'] == 'GC')
t('C14b: the decision is shown first and made once with --final, on '
  'every market read and on no report without a read; after it nothing '
  'is read; the ledger holds the reads, the decision and what passed',
  rc_h == 2 and 'SI was read by this wave and its report is not given'
  in out_h and
  rc_i == 0 and 'would be made on: GC, SI.' in out_i and
  'left out for good' in out_i and 'NG, 6E, 6J, BTC' in out_i and
  n_shown == 2 and
  rc_j == 2 and 'the ledger has no read of 6E' in out_j and
  rc_k == 0 and 'THE DECISION' in out_k and
  'decision recorded (3 entries' in out_k and
  jload(o_dec)['part'] == 'decide' and
  rc_l == 2 and 'decision has been made' in out_l and
  rc_m == 2 and 'no market is read after it' in out_m and
  [x['part'] for x in led] == ['market', 'market', 'decide'] and
  led[0]['market'] == 'GC' and led[0]['version'] == K.W40_VERSION and
  led[2]['markets'] == ['GC', 'SI'] and
  led[2]['passed'] == jload(o_dec)['passed'] and
  'G1' in led[2]['passed'] and 'S1' in led[2]['passed'])

# ---------------------------------------------------------------------
# C15: what is printed, and nothing left behind
# ---------------------------------------------------------------------
txt = K.text(rep_gc)
txt_dec = K.text(dec)
home_after = open(HOME_LEDGER, 'rb').read() \
    if os.path.exists(HOME_LEDGER) else None
t('C15: the texts say what the numbers are and that nothing was traded; '
  'a line left out is named with its reason; the home ledger is '
  'untouched',
  'One market alone is reported, never judged' in txt and
  'x is in hundredths of the day\'s own s' in txt and
  'G1  gold through the Asian day, by year' in txt and
  'No order was placed.' in txt and
  'THE THIRTEEN LINES, JUDGED TOGETHER (Benjamini-Hochberg at 10 % over '
  '13)' in txt_dec and 'PASSED: G1, E1' in txt_dec and
  'left out: only 3 days in its series' in txt_dec and
  'not read, their lines count as not kept: 6J, BTC' in txt_dec and
  'No order was placed.' in txt_dec and
  'E1+E2 together, as the study adds them' in K.text(rep_6e) and
  'LEFT OUT' in K.text(rep_out) and home_after == home_before)

shutil.rmtree(WORK, ignore_errors=True)
n_ok = sum(1 for _n, ok in OK if ok)
print('%d/%d tests passed' % (n_ok, len(OK)))
sys.exit(0 if n_ok == len(OK) else 1)
