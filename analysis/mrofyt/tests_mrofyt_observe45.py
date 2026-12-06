#!/usr/bin/env python3
# MROF-YT-W45-OBSERVE-1.0 suite. The numbers against the registration;
# what is tracked, on hand-built series; luck on the observed sessions
# against pairing day by day; Holm's steps and the judgment; the
# registry and what its rules need; then made-up NinjaTrader-format
# exports read through the command: every rule's trades against wave
# forty-four's own board on the same bars, its figures worked out apart
# from its list of trades, nothing computed before the first observed
# session, the reads once and in order, the stops, the ending and the
# judgment at the eighth read.
# Synthetic data verifies CODE BEHAVIOR only, never market evidence. No
# order, fill or P&L exists. The rules named here are made up for the
# suite: none is a rule of the operator's registry.
import collections
import datetime as _dt
import hashlib
import io
import json
import math
import os
import random
import shutil
import statistics
import sys
import tempfile
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import mrofyt_context as CX          # noqa: E402
import mrofyt_observe45 as O         # noqa: E402
import mrofyt_million44 as K         # noqa: E402
import mrofyt_fifty42 as K42         # noqa: E402
import mrofyt_fifty43 as K43         # noqa: E402
import mrofyt_clock40 as K40         # noqa: E402
import mrofyt_confirm25 as W25       # noqa: E402
import mrofyt_range34 as W34         # noqa: E402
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


def said_by(fn):
    buf = io.StringIO()
    with redirect_stdout(buf):
        rc = fn()
    return rc, buf.getvalue()


def stopped_with(fn):
    try:
        fn()
    except CX.ContextDataError as exc:
        return str(exc)
    return None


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


WORK = tempfile.mkdtemp(prefix='mrofyt_w45_')
D = _dt.date
EPOCH = _dt.datetime(1970, 1, 1, tzinfo=_dt.timezone.utc)
REG = ' '.join(open(os.path.join(HERE, O.REGISTRATION),
                    encoding='utf-8').read().split())
HOME_LEDGER = os.path.join(HERE, O.HISTORY_LEDGER)
home_before = open(HOME_LEDGER, 'rb').read() \
    if os.path.exists(HOME_LEDGER) else None
SOURCE = open(os.path.join(HERE, 'mrofyt_observe45.py'),
              encoding='utf-8').read()

# ---------------------------------------------------------------------
# H1: the numbers are the registration's
# ---------------------------------------------------------------------
iso = lambda s: '%s-%s-%s' % (s[:4], s[4:6], s[6:])
t('H1a: the first observed session, the eight reads at their dates and '
  'the read that judges are the registration\'s',
  O.FIRST == '20261208' and 'dated from **2026-12-08** on' in REG and
  list(O.READS) == list(range(1, 9)) and O.LAST_READ == 8 and
  all('| %d | %s |' % (k, iso(v)) in REG for k, v in O.READS.items()) and
  all(_dt.date.fromisoformat(iso(v)).weekday() == 4
      for v in O.READS.values()) and
  list(O.READS.values()) == sorted(O.READS.values()) and
  O.FIRST < O.READS[1] and 'at the eighth read' in REG and
  O.MARKET == 'NQ' and 'The market is **NQ**' in REG)
t('H1b: the registry is taken only by the sha256 the registration holds',
  len(O.REGISTRY_SHA256) == 64 and '`%s`' % O.REGISTRY_SHA256 in REG and
  O.REGISTRY_FILE in REG)
t('H1c: the cost, the dollars of a point, the year, the days and trades '
  'a chance needs, the rotations\' edge, the level of the judgment and '
  'the stops\' numbers are the registration\'s',
  W25.market_costs('NQ')['rt'] == 0.5 and 'round trip of 0.50 points' in REG
  and 'y = σ · (P(b) − P(a)) − 0.50' in REG and
  O.POINT_DOLLARS == 20.0 == 5.0 / 0.25 and 'a point is 20' in REG and
  O.YEAR == 252 and 'N × 252 ÷ D' in REG and 'times √252' in REG and
  O.ROT_EDGE == 20 and 'every whole k from 20 to D − 20' in REG and
  O.MIN_LUCK_DAYS == 120 and 'With D below 120' in REG and
  O.MIN_MONEY == 30 and 'With fewer than 30 trades' in REG and
  O.ALPHA == 0.025 and REG.count('0.025 or less') == 2 and
  O.HISTORY_MIN == 320 and 'fewer than 320 trading days' in REG and
  O.MIN_SHARE == 85 and 'fewer than 85 in 100' in REG and
  O.WORD_SE == 2.5 and 'within two and a half standard errors' in REG and
  O.W45_VERSION == 'MROF-YT-W45-OBSERVE-1.0')
t('H1d: the tool reads nothing of A, B or E and imports none of their '
  'tools; it places no order',
  'mrofyt_shadow39' not in SOURCE and 'rule_a' not in SOURCE and
  'rule_b' not in SOURCE and 'rule_e' not in SOURCE and
  'no order is placed' in ' '.join(O.__doc__.split()) and
  'Nothing here can qualify a rule' in O.__doc__)

# ---------------------------------------------------------------------
# H2: what is tracked, on hand-built series
# ---------------------------------------------------------------------
ys2 = [3.0, -1.0, 2.5, -2.0, 0.5] * 6            # 30 trades
m2 = O.money(ys2)
sd2 = statistics.stdev(ys2)
t('H2a: the first question: the trades\' sum, mean, and the mean over its '
  'standard error with the chance of a value at or above it by the normal '
  'curve; none with fewer than 30 trades or without spread',
  m2['n'] == 30 and near(m2['total'], 18.0) and near(m2['mean'], 0.6) and
  near(m2['t'], 0.6 / (sd2 / math.sqrt(30))) and
  near(m2['p'], 1 - statistics.NormalDist().cdf(m2['t'])) and
  O.money(ys2[:29])['t'] is None and O.money(ys2[:29])['p'] is None and
  near(O.money(ys2[:29])['total'], sum(ys2[:29])) and
  O.money([1.0] * 40)['t'] is None and O.money([])['mean'] is None and
  O.money([])['total'] == 0 and
  near(O.money([-x for x in ys2])['p'], 1 - m2['p']))
t('H2b: the profit factor is the trades above 0 over the size of those '
  'below 0, and none when no trade is below 0',
  near(O.profit_factor([2, -1, 3, -4, 0]), 5.0 / 5.0) and
  near(O.profit_factor([6, -1.5]), 4.0) and
  O.profit_factor([1, 2, 0]) is None and O.profit_factor([]) is None and
  O.profit_factor([-1, -2]) == 0.0)
ds2 = [1.0, 0.0, -1.0, 2.0, 0.0, 0.0]


def plain_fall(ds):
    """The deepest fall and the longest time under, day by day."""
    runs = [sum(ds[:j + 1]) for j in range(len(ds))]
    deep, longest, cur = 0.0, 0, 0
    for j, r_ in enumerate(runs):
        high = max([0.0] + runs[:j + 1])
        deep = max(deep, high - r_)
        cur = cur + 1 if r_ < high else 0
        longest = max(longest, cur)
    return deep, longest


t('H2c: the Sharpe ratio is the mean of every forward day\'s result, the '
  'days without a trade counting 0, over its standard deviation (D - 1), '
  'times the root of 252',
  near(O.sharpe(ds2), (2.0 / 6) / statistics.stdev(ds2) * math.sqrt(252))
  and O.sharpe([0.0] * 5) is None and O.sharpe([1.0]) is None and
  O.sharpe(ds2) != O.sharpe([x for x in ds2 if x]))
t('H2d: the deepest fall is the most the running sum stands below its '
  'highest value so far, from 0; the longest time under counts the days '
  'in a row below that highest value, and reaching it again ends the run',
  O.drawdown([1, -2, -1, 3, -1, -1, -1, 5]) == (3.0, 3) and
  O.drawdown([-1, -1, 4]) == (2.0, 2) and
  O.drawdown([1, 2, 3]) == (0.0, 0) and O.drawdown([]) == (0.0, 0) and
  O.drawdown([2, -2, 2, -1, 1]) == (2.0, 1) and
  O.drawdown([-1, 0, 0, 0]) == (1.0, 4) and
  O.drawdown([1, -1, -1, -1, 3, -1, 2]) == (3.0, 3) and
  all(O.drawdown(v) == plain_fall(v) for v in (
      [1, -2, -1, 3, -1, -1, -1, 5], [1, -1, -1, -1, 3, -1, 2],
      [0.5, -0.25, 0.25, -1.5, 2.0, -0.5, -0.5, 0.25, 1.0, -3.0])))
se_w = statistics.stdev([-1.0, 1.0] * 15) / math.sqrt(30)
t('H2e: the word on a rule\'s trades, to read only: with 30 or more, IN '
  'LINE above 0, WEAK at or below 0 within two and a half standard '
  'errors, COLLAPSED below by more; TOO FEW with fewer',
  O.word([1.0, -0.5] * 15) == O.IN_LINE and
  O.word([-1.0, 1.0] * 15) == O.WEAK and
  O.word([x - 2.4 * se_w for x in [-1.0, 1.0] * 15]) == O.WEAK and
  O.word([x - 2.6 * se_w for x in [-1.0, 1.0] * 15]) == O.COLLAPSED and
  O.word([5.0] * 29) == O.TOO_FEW and O.word([]) == O.TOO_FEW)
old_se = O.WORD_SE
O.WORD_SE = 0.0
on_the_line = O.word([-1.0, 1.0] * 15)           # a mean of exactly 0
O.WORD_SE = old_se
t('H2e2: a mean exactly on the line is still WEAK, not COLLAPSED',
  on_the_line == O.WEAK)
t('H2f: how two daily series move together is their plain correlation',
  near(O.correlation([1, 2, 3, 4], [2, 4, 6, 8]), 1.0) and
  near(O.correlation([1, 2, 3, 4], [4, 3, 2, 1]), -1.0) and
  near(O.correlation([1, 0, -1, 0], [0, 1, 0, -1]), 0.0) and
  O.correlation([1, 1, 1], [1, 2, 3]) is None and
  O.correlation([1], [2]) is None)

# ---------------------------------------------------------------------
# H3: luck on the observed sessions
# ---------------------------------------------------------------------
rng3 = random.Random(3)
N3 = 150
cond3 = [[rng3.random() < p for _ in range(N3)] for p in (0.5, 0.7, 0.3)]
x3 = [[None if rng3.random() < 0.1 else int(rng3.gauss(0, 150))
       for _ in range(N3)] for _ in range(3)]


def naive_t(cond, xs, k=0):
    v = [xs[(i - k) % len(cond)] for i in range(len(cond)) if cond[i]]
    v = [x for x in v if x is not None]
    return K.t_of(len(v), sum(v), sum(x * x for x in v))


def naive_tog(conds, xss, k=0):
    d_ = len(conds[0])
    tot = []
    for i in range(d_):
        s_ = 0
        for c_, xs_ in zip(conds, xss):
            x_ = xs_[(i - k) % d_]
            if c_[i] and x_ is not None:
                s_ += x_
        tot.append(s_)
    return statistics.mean(tot) / (statistics.stdev(tot) / math.sqrt(d_))


t('H3a: a rule\'s t on the forward days is wave forty-four\'s t over its '
  'trades; under a rotation by k a day is given the result of k days '
  'before, round from the last to the first',
  all(near(O.t_rule(c, x), naive_t(c, x)) for c, x in zip(cond3, x3)) and
  all(near(O.t_rule(c, x, k), naive_t(c, x, k))
      for c, x in zip(cond3, x3) for k in (20, 21, 77, 130)) and
  not near(O.t_rule(cond3[0], x3[0], 20), O.t_rule(cond3[0], x3[0])) and
  near(O.t_rule([True, False, False, True], [5, 7, 9, 11], 1),
       K.t_of(2, 11 + 9, 121 + 81)) and
  near(O.t_rule(cond3[0], x3[0], N3), O.t_rule(cond3[0], x3[0])) and
  O.t_rule([True, False], [None, 4]) is None)
t('H3b: the rules together: each day the sum of the x of the rules that '
  'trade on it, 0 on a day none trades, its mean over its standard error '
  'over every forward day; under a rotation every rule is given the '
  'results of the same other day',
  near(O.t_together(cond3, x3), naive_tog(cond3, x3)) and
  all(near(O.t_together(cond3, x3, k), naive_tog(cond3, x3, k))
      for k in (20, 55, 130)) and
  near(O.t_together(cond3[:1], x3[:1]),
       naive_tog(cond3[:1], x3[:1])) and
  not near(O.t_together(cond3[:1], x3[:1]), O.t_rule(cond3[0], x3[0])))
t('H3c: the rotations are every whole k from 20 to D - 20; a chance is 1 '
  'more than the rotations at or above the own t over 1 more than those '
  'that have a t',
  O.rotations(150) == list(range(20, 131)) and O.rotations(40) == [20] and
  O.rotations(39) == [] and
  near(O.chance(2.0, [1.0, 2.0, 3.0, None, 0.5]), 3.0 / 5.0) and
  near(O.chance(9.0, [1.0, 2.0]), 1.0 / 3.0) and
  near(O.chance(-9.0, [1.0, 2.0]), 1.0) and
  O.chance(None, [1.0]) is None and O.chance(1.0, [None]) is None)
lk3 = O.luck(cond3, x3)
rot3 = list(range(20, 131))
own3 = [naive_t(c, x) for c, x in zip(cond3, x3)]
ch3 = [(1.0 + sum(1 for k in rot3 if naive_t(c, x, k) >= o)) / (1 + len(rot3))
       for c, x, o in zip(cond3, x3, own3)]
tog3 = naive_tog(cond3, x3)
xplant = [200 + (i * 7) % 5 if cond3[0][i] else -200 - (i * 7) % 5
          for i in range(N3)]                    # right on its own days
every = [True] * N3
lkp = O.luck([cond3[0], every], [xplant, x3[0]])
short3 = O.luck([c[:119] for c in cond3], [x[:119] for x in x3])
t('H3d: luck gives each rule its t, its chance and the rotations that '
  'had a t, and the same for the rules together, as worked out day by '
  'day; a rule that is right every day gets the smallest chance there '
  'is, one that trades every day the largest; below 120 forward days '
  'there is no chance',
  lk3['rotations'] == 111 and
  all(near(a[0], o) and near(a[1], c) and a[2] == 111
      for a, o, c in zip(lk3['rules'], own3, ch3)) and
  near(lk3['together'][0], tog3) and
  near(lk3['together'][1],
       (1.0 + sum(1 for k in rot3 if naive_tog(cond3, x3, k) >= tog3))
       / 112.0) and
  near(lkp['rules'][0][1], 1.0 / 112.0) and near(lkp['rules'][1][1], 1.0)
  and short3['rotations'] == 0 and
  all(a[1] is None and a[0] is not None for a in short3['rules']) and
  short3['together'][1] is None and
  O.luck([c[:120] for c in cond3],
         [x[:120] for x in x3])['rotations'] == 81)

# ---------------------------------------------------------------------
# H4: Holm's steps and the judgment
# ---------------------------------------------------------------------
t('H4a: Holm\'s steps: the chances in order from the smallest, the i-th '
  'times the number still to come with it, never falling back, at most '
  '1; a rule without a chance counts 1; five whatever they are',
  all(near(a, b) for a, b in zip(
      O.holm([0.01, 0.5, 0.004, None, 0.03]),
      [0.04, 1.0, 0.02, 1.0, 0.09])) and
  all(near(a, b) for a, b in zip(O.holm([0.02, 0.011, 0.02, 0.9, 0.012]),
                                 [0.06, 0.055, 0.06, 0.9, 0.055])) and
  O.holm([0.5] * 5) == [1.0] * 5 and
  all(near(a, 0.005) for a in O.holm([0.001] * 5)) and
  near(O.holm([0.005, 1, 1, 1, 1])[0], 0.025))


def cand(ch, net=10.0, dbl=5.0):
    return dict(chance=ch, net=net, net_doubled=dbl)


j4 = O.judge([cand(0.005), cand(0.005, net=10.0, dbl=-1.0),
              cand(0.2), cand(None), cand(0.9)], 0.02)
j4b = O.judge([cand(0.004), cand(0.004, net=-3.0, dbl=-8.0),
               cand(0.2), cand(0.5), cand(0.9)], 0.0251)
j4c = O.judge([cand(0.0051), cand(0.3), cand(0.2), cand(0.5), cand(0.9)],
              0.025)
j4d = O.judge([cand(0.9, net=-5, dbl=-9)] * 5, 0.001)
t('H4b: a rule is SHOWN when its adjusted chance is 0.025 or less and its '
  'net result is above 0 as registered and with costs doubled; the five '
  'are SHOWN TOGETHER when their chance together is 0.025 or less and '
  'their net results with costs doubled add to more than 0; anything '
  'else is NOT SHOWN',
  near(j4[0][0], 0.025) and
  j4[1] == [O.SHOWN, O.NOT_SHOWN, O.NOT_SHOWN, O.NOT_SHOWN, O.NOT_SHOWN]
  and j4[2] == O.TOGETHER and
  j4b[1] == [O.SHOWN, O.NOT_SHOWN, O.NOT_SHOWN, O.NOT_SHOWN, O.NOT_SHOWN]
  and j4b[2] == O.NOT_SHOWN and
  j4c[1] == [O.NOT_SHOWN] * 5 and j4c[2] == O.TOGETHER and
  j4d[1] == [O.NOT_SHOWN] * 5 and j4d[2] == O.NOT_SHOWN and
  O.judge([cand(0.9)] * 5, None)[2] == O.NOT_SHOWN)



def row4(name, ch, net, dbl, before=50.0, money_p=0.0001):
    return dict(rule=name, chance_against_luck=ch, net_points=net,
                net_points_costs_doubled=dbl, net_points_before_costs=before,
                money_p=money_p)


rows4 = [row4('a', 0.004, 9.0, 4.0), row4('b', 0.004, 9.0, -4.0),
         row4('c', 0.6, 9.0, 4.0), row4('d', None, 9.0, 4.0),
         row4('e', 0.9, -9.0, -14.0)]


def rep4(rows, together, first=0.9):
    return dict(rules=rows, together=dict(chance_against_luck=together,
                                          t=3.0, net_points_costs_doubled=1))


jr4 = O.judgment(rep4(rows4, 0.01))
t('H4c: the judgment of a read is made from its rules\' chances against '
  'their own luck, never the first question\'s, and from their net '
  'points as registered and with costs doubled, never before costs; it '
  'names the rules SHOWN',
  list(jr4['rules']) == ['a', 'b', 'c', 'd', 'e'] and
  [v['word'] for v in jr4['rules'].values()] ==
  [O.SHOWN, O.NOT_SHOWN, O.NOT_SHOWN, O.NOT_SHOWN, O.NOT_SHOWN] and
  near(jr4['rules']['a']['adjusted_chance'], 0.02) and
  near(jr4['rules']['d']['adjusted_chance'], 1.0) and
  jr4['shown'] == ['a'] and jr4['together'] == O.NOT_SHOWN and
  O.judgment(rep4(rows4[:1] + rows4[2:4], 0.01))['together'] == O.TOGETHER
  and O.judgment(rep4(rows4[:1] + rows4[2:4], 0.03))['together'] ==
  O.NOT_SHOWN and
  O.judgment(rep4([row4('a', 0.9, 9.0, 4.0)] + rows4[2:4],
                  0.01))['shown'] == [])

# ---------------------------------------------------------------------
# H5: the registry, and what its rules need
# ---------------------------------------------------------------------
RULES5 = (('m1030.A@1100-1300:L', 'G1'), ('iv.NH+night.NL@0930-1100:S', 'G1'),
          ('notMon+ytr.NL@1300-1500:L', 'G2'), ('r5.B@eve-0930:L', 'G3'),
          ('ivx.NL@1500-1600:S', 'G3'))


def write_registry(path, rows):
    with open(path, 'w') as fh:
        json.dump(dict(file=O.REGISTRY_FILE, candidates=[
            dict(rule=r, mechanism_group=g) for r, g in rows]), fh)
    return path, hashlib.sha256(open(path, 'rb').read()).hexdigest()


REGF, sha5 = write_registry(os.path.join(WORK, 'registry.json'), RULES5)
frozen_sha = O.REGISTRY_SHA256
refused5 = stopped_with(lambda: O.load_registry(REGF))
O.REGISTRY_SHA256 = sha5                         # the suite's own registry
got5 = O.load_registry(REGF)
edited = os.path.join(WORK, 'edited.json')
with open(edited, 'w') as fh_:
    fh_.write(open(REGF).read().replace('1100-1300', '1100-1330'))
bad_rule, sha_b = write_registry(os.path.join(WORK, 'bad.json'),
                                 (('m1030.A@1000-1300:L', 'G1'),))
twice, sha_t = write_registry(os.path.join(WORK, 'twice.json'),
                              (RULES5[0], RULES5[0]))
t('H5a: the registry is taken only when its sha256 is the frozen one: '
  'the suite\'s file is refused under the frozen number, an edited copy '
  'under any; its rules come back in its order, each a rule of wave '
  'forty-four\'s menu with its group',
  'not the registry the registration holds' in (refused5 or '') and
  [(r, g) for r, _p, g in got5] == list(RULES5) and
  all(K.rule_id(*p) == r for r, p, _g in got5) and
  'not the registry' in (stopped_with(
      lambda: O.load_registry(edited)) or '') and
  'cannot be read' in (stopped_with(
      lambda: O.load_registry(os.path.join(WORK, 'none.json'))) or '') and
  'cannot be read' in (stopped_with(lambda: O.load_registry(None)) or ''))
O.REGISTRY_SHA256 = sha_b
no_rule = stopped_with(lambda: O.load_registry(bad_rule))
O.REGISTRY_SHA256 = sha_t
two = stopped_with(lambda: O.load_registry(twice))
O.REGISTRY_SHA256 = sha5
t('H5b: a name that is no rule of the menu stops the read, and so does a '
  'rule named twice',
  'is no rule of the menu' in (no_rule or '') and
  'one twice' in (two or ''))


def rules_of(*names):
    return [(r, K.parse_rule(r), 'G1') for r in names]


t('H5c: a rule needs the index file for iv, div, ivt and ivr, the three '
  'for ivx, the yield\'s file for dy1 and ytr, the events for notEvent, '
  'and nothing for the rest; a rule on another market\'s prices cannot '
  'be observed',
  O.needs(got5) == {'index', 'indices', 'yield'} and
  O.needs(rules_of('m1030.A@1100-1300:L', 'notMon+r5.NL@1300-1500:L',
                   'night.A@0930-1000:S', 'nrng.B@1000-1100:L')) == set()
  and O.needs(rules_of('notEvent@1000-1600:L')) == {'events'} and
  O.needs(rules_of('ivt.A@1000-1600:L', 'ivr.B@1000-1600:L',
                   'div.A@1000-1600:L')) == {'index'} and
  O.needs(rules_of('ytr.A@1000-1600:L')) == {'yield'} and
  'prices of another market' in (stopped_with(
      lambda: O.needs(rules_of('oGC.A@1000-1600:L'))) or '') and
  'prices of another market' in (stopped_with(
      lambda: O.needs(rules_of('r1.NL+n6E.NH@1000-1600:L'))) or ''))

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
    loc = int((_dt.datetime(d.year, d.month, d.day, tzinfo=_dt.timezone.utc)
               - EPOCH).total_seconds()) + minute * 60
    return _dt.datetime.fromtimestamp(to_utc(loc) + 60,
                                      _dt.timezone.utc).strftime(
                                          '%Y%m%d %H%M%S')


SPAN = weekdays(D(2026, 5, 1), D(2027, 8, 31))
CLOSED = {D(2026, 5, 25), D(2026, 7, 3), D(2026, 9, 7), D(2026, 11, 26),
          D(2026, 12, 25), D(2027, 1, 1), D(2027, 3, 26), D(2027, 5, 31),
          D(2027, 7, 5)}
SHORT = {D(2026, 11, 27), D(2026, 12, 24), D(2027, 1, 18), D(2027, 2, 15)}
T_MIN = list(range(-360, -350)) + list(range(170, 185)) + \
    list(range(500, 1000))


def make(folder, seed, days_, skip=(), px0=20000.0, sd=3.0):
    """One NQ contract file with a bar every minute of the evening's
    first ten, around 03:00 and from 08:20 to 16:39."""
    rng = random.Random(seed)
    px, tick = px0, 0.25
    os.makedirs(folder, exist_ok=True)

    def snap(x):
        return round(round(x / tick) * tick, 9)
    with open(os.path.join(folder, 'NQ 12-27.Last.txt'), 'w') as fh:
        for d in days_:
            if d in CLOSED or d in skip:
                continue
            for mm in T_MIN:
                if d in SHORT and mm >= 780:
                    break
                o = px
                px = snap(px + rng.gauss(0, sd))
                h, lo = snap(max(o, px) + tick), snap(min(o, px) - tick)
                vol = 50 if mm < 570 or mm >= 960 else (
                    3000 if mm == 570 else 900 + rng.randrange(300))
                fh.write('%s;%r;%r;%r;%r;%d\n' % (stamp(d, mm), o, h, lo,
                                                  px, vol))
    return folder


def write_series(path, name, seed, v0, sd, last=D(2027, 8, 31), mult=True):
    rng = random.Random(seed)
    v = v0
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as fh:
        fh.write('observation_date,%s\n' % name)
        for d in weekdays(D(2025, 9, 1), last):
            v = max(0.3, v * math.exp(rng.gauss(0, sd)) if mult
                    else v + rng.gauss(0, sd))
            fh.write('%s,%s\n' % (d.isoformat(), '' if d in CLOSED
                                  else '%.2f' % v))
    return path


# the suite's own scale: short histories and reads a few weeks apart
K.HIST, K.HALF_K, K.QUARTER_K = 40, 21, 31
O.HISTORY_MIN = 100
REGISTERED_READS = collections.OrderedDict(O.READS)
O.READS = collections.OrderedDict((
    (1, '20270108'), (2, '20270205'), (3, '20270305'), (4, '20270402'),
    (5, '20270507'), (6, '20270611'), (7, '20270709'), (8, '20270806')))
NQ = make(os.path.join(WORK, 'NQ'), 45, SPAN)
FRED = os.path.join(WORK, 'fred')
for k_, nm_ in enumerate(('VXNCLS', 'VIXCLS', 'RVXCLS')):
    write_series(os.path.join(FRED, nm_ + '.csv'), nm_, 300 + k_, 25.0, 0.05)
YF = write_series(os.path.join(FRED, 'DGS10.csv'), 'DGS10', 7, 4.0, 0.04,
                  mult=False)
OUT = os.path.join(WORK, 'out')
os.makedirs(OUT)
LEDGER = os.path.join(WORK, 'ledger.json')
OTHER_WAVES = [                                  # already on the ledger
    dict(version=K.W44_VERSION, part='market', market='NQ', at='-'),
    dict(version='MROF-YT-W39-SHADOW-1.0', part='forward', read=1,
         market='NQ', at='-'),
    dict(version='SOME-OTHER-WAVE', part='observe', read=1, market='NQ',
         at='-'),
    dict(version='SOME-OTHER-WAVE', part='ended', at='-')]
with open(LEDGER, 'w') as fh_:
    json.dump(dict(reads=OTHER_WAVES), fh_)


def run(*argv):
    return said_by(lambda: O.main(list(argv), ledger=LEDGER))


def out_of(k):
    return os.path.join(OUT, 'w45_%d.json' % k)


def args(k, folder=None, *more):
    return (folder or NQ, '--read', str(k), '--registry', REGF, '--iv-dir',
            FRED, '--yield', YF, '--out', out_of(k)) + more


def mine(path=None):
    return [r for r in jload(path or LEDGER)['reads']
            if r.get('version') == O.W45_VERSION]


def world(last):
    """Wave forty-four's own board on the same bars, read as the tool
    reads them."""
    rd, _chk = O.read(NQ, O.next_day(last))
    _d, _o, chain = S.build(rd)
    ctx = K.Ctx('NQ', chain, L27.daily_vol(chain), K40.Prices(rd), 0.5,
                {}, {})
    iv = {K.INDEX[mk]: W34.read_iv(os.path.join(FRED, K.INDEX[mk] + '.csv'),
                                   mk) for mk in K.MARKETS}
    return ctx, K.Board(ctx, rd, iv, K43.read_yield(YF))


def apart(ctx, board, rid, last):
    """A rule's forward record worked out apart: its trades from the
    board's own days and the bars' own prices."""
    cond, (a, b), side = K.parse_rule(rid)
    mask = board.mask(cond)
    fwd = [i for i, s_ in enumerate(ctx.ses) if O.FIRST <= s_ <= last]
    gs, rows = [], []
    for i in fwd:
        pa, pb, s_ = ctx.P(i, a), ctx.P(i, b), ctx.vol.get(ctx.ses[i])
        if pa and pb and s_:
            gs.append((pb / pa - 1.0) / s_)
    bench = sum(gs) / len(gs)
    cond_f, xs, ys, ds, hold, hold_d = [], [], [], [], [], []
    for i in fwd:
        pa, pb, s_ = ctx.P(i, a), ctx.P(i, b), ctx.vol.get(ctx.ses[i])
        on = bool(mask >> i & 1)
        cond_f.append(on)
        x = y = None
        hold_d.append(side * (pb - pa) - 0.5 if pa and pb else 0.0)
        if pa and pb:
            hold.append(side * (pb - pa) - 0.5)
            if ctx.full(i) and s_:
                x = K.keep((side * (pb / pa - 1.0) - 0.5 / pa) / s_ -
                           side * bench)
                if on:
                    y = side * (pb - pa) - 0.5
                    ys.append(y)
                    rows.append((ctx.ses[i], y, side * (pb - pa)))
        xs.append(x)
        ds.append(0.0 if y is None else y)
    return dict(fwd=fwd, cond=cond_f, xs=xs, ys=ys, ds=ds, hold=hold,
                hold_d=hold_d, rows=rows)


# ---------------------------------------------------------------------
# H6: the first read, through the command
# ---------------------------------------------------------------------
asked = []
real_ret = K42.Ctx.ret


def spy_ret(self, kind, i):
    asked.append(i)
    return real_ret(self, kind, i)


K42.Ctx.ret = spy_ret
rc1, txt1 = run(*args(1))
K42.Ctx.ret = real_ret
r1 = jload(out_of(1))
ctx1, board1 = world(O.READS[1])
ap1 = collections.OrderedDict((rid, apart(ctx1, board1, rid, O.READS[1]))
                              for rid, _g in RULES5)
first_fwd = ap1[RULES5[0][0]]['fwd'][0]
d1 = len(ap1[RULES5[0][0]]['fwd'])
rows1 = {r['rule']: r for r in r1['rules']}
t('H6a: the read runs, is recorded before it is shown, and its report '
  'says what was read: the observed sessions from 2026-12-08 to the '
  'read\'s last session, the days read before them for states only, the '
  'cost and the files beside',
  rc1 == 0 and r1['wave45'] == O.W45_VERSION and r1['read'] == 1 and
  r1['window'] == [O.FIRST, O.READS[1]] and r1['forward_days'] == d1 and
  r1['first_session'] == ctx1.ses[first_fwd] == '20261208' and
  r1['last_session'] == O.READS[1] and r1['history_days'] == first_fwd and
  r1['round_trip'] == 0.5 and r1['beside'] == ['index', 'indices', 'yield']
  and r1['registry_sha256'] == sha5 and r1['n_rules'] == 5 and
  r1['judged'] is False and r1['judgment'] is None and
  [e.get('read') for e in mine()] == [1] and mine()[0]['n'] == 5 and
  mine()[0]['first'] == '20261208' and mine()[0]['last'] == O.READS[1] and
  'read recorded' in txt1 and
  jload(LEDGER)['reads'][:4] == OTHER_WAVES and
  CX.REFUSE_FROM == '20260701')
t('H6b: no result of a session before 2026-12-08 is computed: a return '
  'is asked only of forward days, and the report holds no earlier day',
  asked and min(asked) == first_fwd and
  max(asked) == ap1[RULES5[0][0]]['fwd'][-1] and
  all(mth >= '202612' for r in r1['rules'] for mth in r['by_month']))
ok6c = True
for rid, _g in RULES5:
    a_, r_ = ap1[rid], rows1[rid]
    n_ = len(a_['ys'])
    deep_, under_ = plain_fall(a_['ds'])
    ok6c = ok6c and r_['trades'] == n_ > 0 and \
        near(r_['net_points'], sum(a_['ys']), 1e-6) and \
        near(r_['net_dollars'], 20 * sum(a_['ys']), 1e-6) and \
        near(r_['net_points_a_trade'], sum(a_['ys']) / n_, 1e-4) and \
        near(r_['net_points_a_year'], sum(a_['ys']) * 252 / d1, 1e-6) and \
        near(r_['net_points_costs_doubled'], sum(a_['ys']) - 0.5 * n_, 1e-6) \
        and near(r_['net_points_before_costs'], sum(a_['ys']) + 0.5 * n_,
                 1e-6) and \
        near(r_['profit_factor'], O.profit_factor(a_['ys']), 1e-3) and \
        near(r_['sharpe'], statistics.mean(a_['ds']) /
             statistics.stdev(a_['ds']) * math.sqrt(252), 1e-3) and \
        near(r_['deepest_fall_points'], deep_, 1e-6) and \
        near(r_['deepest_fall_dollars'], 20 * deep_, 1e-6) and \
        r_['longest_days_under'] == under_ and \
        near(r_['share_of_days_traded'], n_ / float(d1), 1e-3) and \
        near(r_['trades_a_year'], n_ * 252 / float(d1), 1e-3) and \
        sum(v['n'] for v in r_['by_month'].values()) == n_ and \
        near(sum(v['net_points'] for v in r_['by_month'].values()),
             sum(a_['ys']), 1e-6)
t('H6c: each rule\'s trades are those of wave forty-four\'s own board on '
  'the forward days, each worth its side times the stretch\'s move less '
  '0.50 points; its net points and dollars, a trade and a year, with '
  'costs doubled and before costs, its profit factor, Sharpe ratio, '
  'deepest fall, longest time under and trade frequency are those of '
  'that list',
  ok6c and len({r['trades'] for r in r1['rules']}) > 2)
ok6d = True
for rid, _g in RULES5:
    a_, r_ = ap1[rid], rows1[rid]
    wins = [y for y in a_['ys'] if y > 0]
    loss = [y for y in a_['ys'] if y < 0]
    v_ = [x for c, x in zip(a_['cond'], a_['xs']) if c and x is not None]
    hd = [0.0] * d1
    ok6d = ok6d and near(r_['won'], len(wins) / float(len(a_['ys'])), 1e-3) \
        and near(r_['mean_win'], statistics.mean(wins) if wins else None,
                 1e-4) and \
        near(r_['mean_loss'], statistics.mean(loss) if loss else None,
             1e-4) and \
        near(r_['best_trade'], max(a_['ys']), 1e-6) and \
        near(r_['worst_trade'], min(a_['ys']), 1e-6) and \
        r_['word'] == O.word(a_['ys']) and \
        near(r_['mean_x'], sum(v_) / float(len(v_)) / 256, 1e-5) and \
        near(r_['t_x'], naive_t(a_['cond'], a_['xs']), 1e-3) and \
        r_['holding_anyway']['days'] == len(a_['hold']) and \
        near(r_['holding_anyway']['net_points'], sum(a_['hold']), 1e-6) and \
        near(r_['holding_anyway']['net_points_a_year'],
             sum(a_['hold']) * 252 / d1, 1e-6) and \
        near(r_['holding_anyway']['sharpe'], O.sharpe(a_['hold_d']), 1e-3) \
        and \
        r_['chance_against_luck'] is None and \
        r_['side'] == ('long' if rid.endswith(':L') else 'short')
t('H6d: beside: the share of winners, the mean win and loss, the best '
  'and worst trade, the word, the forward mean x and its t with holding '
  'anyway taken over the forward days alone, and holding the stretch '
  'on every forward day; below 120 forward days no chance is given',
  ok6d and r1['rotations'] == 0 and
  r1['together']['chance_against_luck'] is None and
  near(r1['together']['net_points_costs_doubled'],
       sum(sum(a_['ys']) - 0.5 * len(a_['ys']) for a_ in ap1.values()),
       1e-6) and
  any(len(a_['hold']) != d1 for a_ in ap1.values()) and
  near(r1['together']['t'],
       naive_tog([a_['cond'] for a_ in ap1.values()],
                 [a_['xs'] for a_ in ap1.values()]), 1e-3))
pair0 = r1['pairs'][0]
both0 = sum(1 for j in range(d1)
            if all(ap1[r]['cond'][j] and ap1[r]['xs'][j] is not None
                   for r in pair0['rules']))
g1 = r1['groups']['G1']
tot_g1 = [u + v for u, v in zip(ap1[RULES5[0][0]]['ds'],
                                ap1[RULES5[1][0]]['ds'])]
t('H6e: for every pair of rules the share of forward days both trade and '
  'the correlation of their daily results; for every group the sum of '
  'its rules\' daily results, with its net points, Sharpe ratio and '
  'deepest fall',
  len(r1['pairs']) == 10 and
  pair0['rules'] == [RULES5[0][0], RULES5[1][0]] and
  near(pair0['share_of_days_both_trade'], both0 / float(d1), 1e-3) and
  near(pair0['correlation'],
       O.correlation(ap1[RULES5[0][0]]['ds'], ap1[RULES5[1][0]]['ds']),
       1e-3) and
  list(r1['groups']) == ['G1', 'G2', 'G3'] and
  g1['rules'] == [RULES5[0][0], RULES5[1][0]] and
  near(g1['net_points'], sum(tot_g1), 1e-6) and
  near(g1['sharpe'], O.sharpe(tot_g1), 1e-3) and
  near(g1['deepest_fall_points'], plain_fall(tot_g1)[0], 1e-6) and
  g1['longest_days_under'] == plain_fall(tot_g1)[1] and
  r1['groups']['G2']['rules'] == [RULES5[2][0]])
t('H6f: the text says what this is and is not, shows every rule with '
  'what is tracked, and judges nothing at an early read',
  'AN OBSERVATION OF RULES THAT DID NOT PASS' in txt1 and
  'NOTHING HERE IS A QUALIFIED STRATEGY' in txt1 and
  'No order is placed' in txt1 and 'READ 1 DESCRIBES' in txt1 and
  all(rid in txt1 for rid, _g in RULES5) and
  'profit factor' in txt1 and 'Sharpe ratio' in txt1 and
  'deepest fall' in txt1 and 'none yet (120 forward days' in txt1 and
  'THE JUDGMENT' not in txt1 and 'read for states only' in txt1)

# ---------------------------------------------------------------------
# H7: once, in order, and the stops
# ---------------------------------------------------------------------
before7 = open(LEDGER, 'rb').read()
rc_again, txt_again = run(*args(1))
rc_skip, txt_skip = run(*args(3))
rc_bad, txt_bad = run(*(args(2)[:2] + ('9',) + args(2)[3:]))
rc_reg, txt_reg = run(*(args(2)[:4] + (edited,) + args(2)[5:]))
SHORTF = make(os.path.join(WORK, 'NQ_short'), 45,
              [d for d in SPAN if d <= D(2027, 2, 5)])
rc_short, txt_short = run(*args(2, SHORTF))
FEW = make(os.path.join(WORK, 'NQ_few'), 45,
           [d for d in SPAN if d >= D(2026, 9, 1)])
rc_few, txt_few = run(*args(2, FEW))
THIN = make(os.path.join(WORK, 'NQ_thin'), 45, SPAN,
            skip={d for d in SPAN
                  if D(2026, 12, 14) <= d <= D(2027, 1, 22) and
                  d.weekday() in (1, 3)})
rc_thin, txt_thin = run(*args(2, THIN))
HOLE = make(os.path.join(WORK, 'NQ_hole'), 45, SPAN,
            skip={d for d in SPAN if D(2027, 1, 11) <= d <= D(2027, 1, 14)})
rc_hole, txt_hole = run(*args(2, HOLE, '--gaps-ok'))
OLD = make(os.path.join(WORK, 'NQ_old'), 45, SPAN,
           skip={d for d in SPAN if D(2026, 8, 10) <= d <= D(2026, 8, 19)})
rc_old, txt_old = run(*args(2, OLD))
YSHORT = write_series(os.path.join(WORK, 'short', 'DGS10.csv'), 'DGS10', 7,
                      4.0, 0.04, last=D(2027, 2, 2), mult=False)
rc_y, txt_y = run(*(args(2)[:8] + (YSHORT,) + args(2)[9:]))
IVSHORT = os.path.join(WORK, 'ivshort')
for k_, nm_ in enumerate(('VXNCLS', 'VIXCLS', 'RVXCLS')):
    write_series(os.path.join(IVSHORT, nm_ + '.csv'), nm_, 300 + k_, 25.0,
                 0.05, last=D(2027, 2, 2) if nm_ == 'RVXCLS'
                 else D(2027, 8, 31))
rc_iv, txt_iv = run(*(args(2)[:6] + (IVSHORT,) + args(2)[7:]))
rc_noy, txt_noy = run(*(args(2)[:7] + args(2)[9:]))
rc_out, txt_out = run(*(args(2)[:-1] +
                        (os.path.join(WORK, 'no', 'such', 'x.json'),)))
real_read = O.read


def loose_read(path, refuse, stamps_tz='UTC', stamps='end'):
    return real_read(path, '20991231', stamps_tz, stamps)


O.read = loose_read
rc_gate, txt_gate = run(*args(2))
O.read = real_read
t('H7a: a read is made once and the reads are made in order; a read that '
  'is no read, a registry that is not the frozen one, and a report that '
  'cannot be written stop before anything is read',
  rc_again == 2 and 'REFUSED: read 1 has been made' in txt_again and
  rc_skip == 2 and 'read 2 comes next' in txt_skip and
  rc_bad == 2 and 'give --read 1 to 8' in txt_bad and
  rc_reg == 2 and 'not the registry the registration holds' in txt_reg and
  rc_out == 2 and 'cannot be written' in txt_out)
t('H7b: a read stops when the exports do not go past its last session, '
  'when a session after it would be read, when the days before the '
  'window are too few, when too few of the window\'s weekdays are trading '
  'days, and when the exports have a hole reaching into the window '
  '(always) or an older one (unless --gaps-ok)',
  rc_short == 2 and 'do not go past 20270205' in txt_short and
  rc_gate == 2 and 'a session after 20270205 was read' in txt_gate and
  rc_few == 2 and 'trading days before 20261208' in txt_few and
  rc_thin == 2 and 'trading days of the' in txt_thin and
  rc_hole == 2 and 'no cash session between' in txt_hole and
  '--gaps-ok' not in txt_hole and
  rc_old == 2 and 'add --gaps-ok' in txt_old)
t('H7c: a read stops when a file beside that a rule needs is missing or '
  'does not reach the trading day before its last session',
  rc_y == 2 and "the ten-year yield's file holds no value dated" in txt_y
  and rc_iv == 2 and 'RVXCLS.csv holds no value dated' in txt_iv and
  rc_noy == 2 and 'give --yield' in txt_noy)
BREAK_DAYS = weekdays(D(2020, 12, 1), D(2020, 12, 11))
STAMPS = make(os.path.join(WORK, 'NQ_stamps'), 45, SPAN)
with open(os.path.join(STAMPS, 'NQ 12-27.Last.txt'), 'a') as fh_:
    for d_ in BREAK_DAYS:                        # bars inside the daily break
        for mm_ in list(range(570, 960)) + list(range(1020, 1040)):
            fh_.write('%s;%r;%r;%r;%r;%d\n' % (stamp(d_, mm_), 20000.0,
                                               20000.25, 19999.75, 20000.0,
                                               900))
rc_st, txt_st = run(*args(2, STAMPS, '--gaps-ok'))
t('H7c2: a read stops when the time stamps fail wave forty-two\'s gate 1',
  rc_st == 2 and 'the time stamps are not UTC bar ends' in txt_st)
t('H7d: a stop computes nothing, records nothing and uses nothing up',
  open(LEDGER, 'rb').read() == before7 and not os.path.exists(out_of(2)) and
  all('Nothing was' in x or 'REFUSED' in x for x in (
      txt_skip, txt_bad, txt_reg, txt_short, txt_few, txt_thin, txt_hole,
      txt_old, txt_y, txt_iv, txt_noy, txt_out, txt_gate)))
LEDGER3 = os.path.join(WORK, 'ledger3.json')


def run3(*argv):
    return said_by(lambda: O.main(list(argv), ledger=LEDGER3))


YEXACT = write_series(os.path.join(WORK, 'exact', 'DGS10.csv'), 'DGS10', 7,
                      4.0, 0.04, last=D(2027, 2, 4), mult=False)
YDAY = write_series(os.path.join(WORK, 'day', 'DGS10.csv'), 'DGS10', 7,
                    4.0, 0.04, last=D(2027, 2, 3), mult=False)
rc_x1, _txt = run3(*args(1))
rc_xd, txt_xd = run3(*(args(2)[:8] + (YDAY,) + args(2)[9:]))
rc_x2, _txt = run3(*(args(2)[:8] + (YEXACT,) + args(2)[9:]))
t('H7c3: a file beside that ends on the trading day before the read\'s '
  'last session reaches; one that ends a day earlier does not',
  rc_x1 == 0 and rc_xd == 2 and 'holds no value dated 20270204' in txt_xd
  and rc_x2 == 0 and [e.get('read') for e in mine(LEDGER3)] == [1, 2])
EVREG, sha_ev = write_registry(os.path.join(WORK, 'events_reg.json'),
                               (('notEvent@1000-1600:L', 'G1'),
                                ('m1030.A@1100-1300:L', 'G2')))


def write_events(path, last):
    with open(path, 'w') as fh:
        fh.write('date,kind,source\n')
        for kind, dom in (('NFP', 4), ('CPI', 11), ('FOMC', 17)):
            for d_ in weekdays(D(2026, 5, 1), last):
                if d_.day in (dom, dom + 1, dom + 2) and d_.weekday() == 2:
                    fh.write('%s,%s,synthetic\n' % (d_.isoformat(), kind))
    return path


EV_LONG = write_events(os.path.join(WORK, 'events.csv'), D(2027, 8, 31))
EV_SHORT = write_events(os.path.join(WORK, 'events_short.csv'),
                        D(2026, 12, 31))
LEDGER4 = os.path.join(WORK, 'ledger4.json')


def run4(*argv):
    return said_by(lambda: O.main(list(argv), ledger=LEDGER4))


O.REGISTRY_SHA256 = sha_ev
ev_args = (NQ, '--read', '1', '--registry', EVREG, '--out',
           os.path.join(OUT, 'w45_ev.json'))
rc_e0, txt_e0 = run4(*ev_args)
rc_e1, txt_e1 = run4(*(ev_args + ('--events', EV_SHORT)))
rc_e2_, txt_e2_ = run4(*(ev_args + ('--events', EV_LONG)))
O.REGISTRY_SHA256 = sha5
rev = jload(os.path.join(OUT, 'w45_ev.json')) if rc_e2_ == 0 else None
ev_days = {l.split(',')[0].replace('-', '')
           for l in open(EV_LONG).read().split('\n')[1:] if l}
ctx_e, _b = world(O.READS[1])
want_ev = [s_ for i_, s_ in enumerate(ctx_e.ses)
           if O.FIRST <= s_ <= O.READS[1] and s_ not in ev_days and
           ctx_e.full(i_) and ctx_e.P(i_, 600) and ctx_e.P(i_, 960)]
t('H7c4: a rule on the events needs the events file, and one that '
  'reaches the read; with it the rule trades on every full forward day '
  'that is not an event day, and only the files that are needed are '
  'asked for',
  rc_e0 == 2 and 'give --events' in txt_e0 and
  rc_e1 == 2 and 'the events file holds no' in txt_e1 and
  rc_e2_ == 0 and rev['beside'] == ['events'] and
  rev['rules'][0]['trades'] == len(want_ev) > 5 and
  len(want_ev) < rev['forward_days'] - 1 and
  [e.get('read') for e in mine(LEDGER4)] == [1])
rc_old2, _txt = run(*args(2, OLD, '--gaps-ok'))
t('H7e: with --gaps-ok an older hole is read past, and the read is then '
  'made and recorded like any other',
  rc_old2 == 0 and [e.get('read') for e in mine()] == [1, 2] and
  jload(out_of(2))['gaps'] != [] and jload(out_of(2))['read'] == 2)

# ---------------------------------------------------------------------
# H8: the later reads, the judgment and the ending
# ---------------------------------------------------------------------
rcs8 = [run(*args(k))[0] for k in (3, 4, 5, 6, 7)]
r5, r6, r7 = jload(out_of(5)), jload(out_of(6)), jload(out_of(7))
ctx7, board7 = world(O.READS[7])
ap7 = collections.OrderedDict((rid, apart(ctx7, board7, rid, O.READS[7]))
                              for rid, _g in RULES5)
d7 = len(ap7[RULES5[0][0]]['fwd'])
rot7 = O.rotations(d7)
ok8a = True
for rid, _g in RULES5:
    a_ = ap7[rid]
    own_ = naive_t(a_['cond'], a_['xs'])
    ch_ = (1.0 + sum(1 for k in rot7
                     if naive_t(a_['cond'], a_['xs'], k) >= own_)) / \
        (1.0 + len(rot7))
    r_ = [r for r in r7['rules'] if r['rule'] == rid][0]
    ok8a = ok8a and near(r_['chance_against_luck'], ch_, 1e-5) and \
        r_['rotations_with_a_t'] == len(rot7) and \
        near(r_['net_points'], sum(a_['ys']), 1e-6) and \
        near(r_['money_t'], O.money(a_['ys'])['t'], 1e-3) and \
        near(r_['money_p'], O.money(a_['ys'])['p'], 1e-5)
c7, x7 = [a_['cond'] for a_ in ap7.values()], [a_['xs'] for a_ in ap7.values()]
tog7 = naive_tog(c7, x7)
t('H8a: with 120 forward days or more every rule has its chance against '
  'its own luck, counted over every rotation from 20 to D - 20 on the '
  'forward days alone, and the rules together have theirs; the first '
  'question has its t and its chance with 30 trades; the earlier reads '
  'judge nothing',
  rcs8 == [0] * 5 and d7 >= 120 and r7['forward_days'] == d7 and
  r7['rotations'] == len(rot7) == d7 - 39 and ok8a and
  near(r7['together']['chance_against_luck'],
       (1.0 + sum(1 for k in rot7 if naive_tog(c7, x7, k) >= tog7))
       / (1.0 + len(rot7)), 1e-5) and
  r7['judged'] is False and r7['judgment'] is None and
  r5['forward_days'] < 120 and r5['rotations'] == 0 and
  all(r['chance_against_luck'] is None for r in r5['rules']) and
  r6['forward_days'] >= 120 and
  r6['rotations'] == r6['forward_days'] - 39 and
  all(r['chance_against_luck'] is not None for r in r6['rules']) and
  all('judgment' not in e for e in mine()))
rc8, txt8 = run(*args(8))
r8 = jload(out_of(8))
adj8, words8, tog8 = O.judge(
    [dict(chance=r['chance_against_luck'], net=r['net_points'],
          net_doubled=r['net_points_costs_doubled']) for r in r8['rules']],
    r8['together']['chance_against_luck'])
e8 = mine()[-1]
t('H8b: the eighth read judges, once: each rule\'s word by Holm\'s steps '
  'over the five and its net results, and the word together; the '
  'judgment is in the report, in the text and on the ledger with the '
  'read',
  rc8 == 0 and r8['judged'] is True and
  [v['word'] for v in r8['judgment']['rules'].values()] == words8 and
  all(near(v['adjusted_chance'], a, 1e-5)
      for v, a in zip(r8['judgment']['rules'].values(), adj8)) and
  r8['judgment']['together'] == tog8 and
  r8['judgment']['shown'] == [r['rule'] for r, w in zip(r8['rules'], words8)
                              if w == O.SHOWN] and
  set(words8) <= {O.SHOWN, O.NOT_SHOWN} and
  e8['read'] == 8 and e8['judgment']['rules'] == words8 and
  e8['judgment']['together'] == tog8 and
  'THE JUDGMENT, made once, at this read' in txt8 and
  'SHOWN qualifies nothing' in txt8 and 'READ 8 DESCRIBES' not in txt8 and
  [e.get('read') for e in mine()] == list(range(1, 9)))
rc9, txt9 = run(*args(8))
t('H8c: after the eighth read there is no read left to make',
  rc9 == 2 and 'REFUSED: read 8 has been made' in txt9)
LEDGER2 = os.path.join(WORK, 'ledger2.json')


def run2(*argv):
    return said_by(lambda: O.main(list(argv), ledger=LEDGER2))


rc_a, _t = run2(*args(1))
rc_e, txt_e = run2('--end')
rc_e2, txt_e2 = run2('--end')
rc_after, txt_after = run2(*args(2))
m2_ = mine(LEDGER2)
t('H8d: the observation can be ended, once: it is recorded, no later '
  'read is made and no judgment is ever made',
  rc_a == 0 and rc_e == 0 and 'The observation is ended' in txt_e and
  rc_e2 == 2 and 'has been ended' in txt_e2 and
  rc_after == 2 and 'has been ended' in txt_after and
  [e['part'] for e in m2_] == ['observe', 'ended'] and
  m2_[1]['after_reads'] == [1] and all('judgment' not in e for e in m2_))
home_after = open(HOME_LEDGER, 'rb').read() \
    if os.path.exists(HOME_LEDGER) else None
t('H8e: the registered reads are the eight dates, the suite\'s own were '
  'only its scale; nothing was left in the tools\' folder',
  list(REGISTERED_READS.values()) == [
      '20270212', '20270514', '20270813', '20271112', '20280211',
      '20280512', '20280811', '20281110'] and
  frozen_sha in open(os.path.join(HERE, O.REGISTRATION)).read() and
  home_after == home_before)

shutil.rmtree(WORK, ignore_errors=True)
n_ok = sum(1 for _n, ok in OK if ok)
print('%d/%d tests passed' % (n_ok, len(OK)))
sys.exit(0 if n_ok == len(OK) else 1)
