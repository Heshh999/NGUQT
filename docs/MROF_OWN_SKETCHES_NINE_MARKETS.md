# MROF — this project's own sketches for nine markets: ninety untested ideas

Written 2026-12-03 at the operator's request: ten sketches of this
project's own for NQ and for each of the eight markets of
`MROF_OTHER_MARKETS_RESEARCH_AND_CANDIDATES.md`, five statistical and
five free-form. **None comes from a paper. None has been tested. Nothing
here is registered or frozen**, and a sketch becomes a rule only in a
registration committed before its data is read. This file holds no
result of this project. **THIS PROJECT DOES NOT AUTHORIZE LIVE
TRADING.**

---

## 0. Read this first

- **What these are.** Guesses reasoned from how each market is built:
  who has to trade, at what hour, against what benchmark. The sketches
  of the research reference had a study behind them; these have none,
  so their odds are lower.
- **What is from memory.** Statements about how a market works (an
  auction's hour, a fixing window, when a report or a weather model
  comes out, where an exchange's day begins) are from memory and are
  checked against the official source before any rule is frozen.
- **Ninety more chances to be fooled.** At one chance in twenty each,
  four or five pass by luck alone. By the odds below about ten should
  pass a first frozen test, so of whatever passes, a good part will be
  luck. The answer is to test few, chosen beforehand (§10), not all.
- **The odds** are this file's guess that the sketch passes a frozen
  test on the operator's history after costs and is not broken on the
  months from 2026-07-01.
- **Words.** *The forecast* is the range forecast: how far a market is
  expected to move, never which way. It has to be built for a market
  before a sketch that uses it can be tested there. *Normal* means the
  usual size of that market's move over that window. All times are New
  York time. **Kind:** S = statistical, F = free-form.
- **Not repeated here:** the ten sketches a market of the research
  reference. Where a sketch below is kin to one of those, it differs in
  its trigger, its horizon or its direction.

## 1. NQ

NQ's own bars have been tested from many sides in this project: the
opening range, the noise area, the last half hour, the VWAP trend,
weakness at the close, levels of every kind, order flow at those
levels, the night against the day, the first minutes after a large
night, busy and quiet hours, the same half hour on earlier days,
liquidity shocks, the turn of the month and its rebalancing, the
weekday, comparisons with ES, compression and expansion, motifs of
turns, and the dealers' side read from price. **So none of the ten
below reads NQ's own chart alone. Each brings information from outside
it:** other markets, the options index, the calendar of other
institutions. None repeats a wave or a study of this repository, as far
as their registrations show.

| # | Kind | Sketch | The rule in one line | Why it might be true | What would kill it | Odds |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | S | The fear premium | when the options index (VXN) implies a day much larger than the forecast does (the gap in its top fifth), hold long from that close to the next close | sellers of insurance are paid most when fear runs ahead of what the market then does | the premium is paid over months, not days; or the gap marks real trouble | 1 in 6 |
| 2 | S | The neighbours' night | add last night's ranges of the yen, gold, crude oil and bitcoin, each against its own normal, to NQ's range forecast (a forecast input, not a trade) | a wild night elsewhere is news NQ has not finished moving on | NQ's own night already holds it: the gap added nothing in wave thirty-six | 2 in 5 |
| 3 | S | The macro vote | at 09:30, score the night's moves of the yen, gold, copper, crude oil and bitcoin as risk-on or risk-off; when the vote is clear and NQ's own night disagrees, trade the first 90 minutes toward the vote | five markets together read the mood better than one | the others take their cue from NQ, not the reverse | 1 in 8 |
| 4 | S | Small caps lead | at 11:00, compare RTY and NQ since the open, each against its normal: NQ up and RTY up more, hold long to 16:00; NQ up and RTY down, stay flat; the mirror image for falls | a rise the small companies share is a broad one, and broad rises last | breadth read from one future is too crude | 1 in 8 |
| 5 | S | The tech fear spread | when VXN is unusually high against VIX (their ratio in its top fifth), hold NQ long against ES short for five days; unusually low, the reverse | fear priced into technology alone tends to be overdone, both ways | the ratio trends with the sector for months; two legs to pay for | 1 in 8 |
| 6 | F | Bitcoin's night | when bitcoin's move from 16:00 to 09:25 is larger than a normal bitcoin night, take NQ that way for its first hour | bitcoin trades while stock traders sleep and shows the same crowd's appetite | bitcoin follows stocks and never leads | 1 in 10 |
| 7 | F | Megacap earnings nights | on evenings when one of the five largest members of the index reports, hold the direction of NQ's 16:00–16:30 move until 09:30 | Europe and Asia have yet to react to the number | the first half hour already overshoots; report dates must come from the companies' own pages | 1 in 10 |
| 8 | F | The day after the Fed | in the session after a Fed decision, trade against the move NQ made from 14:00 to 16:00 on the day | the first reaction is made by the fastest money, not the largest | eight a year: ten years cannot tell it from nothing | 1 in 10 |
| 9 | F | The yen alarm | on a morning after the yen has risen more than two normal nights, sell NQ's first rally after 10:00 and hold to the close | a jump in the yen means positions built on borrowed yen are being closed, and that takes more than one morning | a handful of cases a year | 1 in 12 |
| 10 | F | Treasury auction afternoons | on days of ten-year and thirty-year auctions, follow NQ's move in the five minutes after the 13:00 result until 14:00 | a weak or strong auction moves yields, and shares reprice more slowly than bonds | priced in seconds; auction dates from the Treasury's schedule | 1 in 12 |

## 2. Crude oil

| # | Kind | Sketch | The rule in one line | Why it might be true | What would kill it | Odds |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | S | The stock-market residual | regress crude's half-hour returns on NQ's over 60 days; when crude's two-hour move differs from what NQ's implies by more than two normal sizes, with no oil report in those hours, trade against the difference for two hours | an oil-only lurch without oil news is usually one large order | oil news arrives without a schedule | 1 in 8 |
| 2 | S | Fear after a fall | when the oil index (OVX) implies a day much larger than the forecast and crude has fallen over five days, hold long for three days | insurance is dearest after a selloff and deflates as the price steadies | falls on real oversupply go on | 1 in 8 |
| 3 | S | The two-day shock | after a day whose range beat what the forecast allows 19 days in 20 and which settled in the outer fifth of that range, follow it through the next day session | a shock that settles at its extreme is unfinished | most shocks are complete by the settle | 1 in 8 |
| 4 | S | The night-shift score | count over the last ten days how often the day session went the way of the night before it: seven or more, follow tonight's move in the day session; three or fewer, trade against it | whether nights lead days depends on the kind of news in play, and that changes slowly | the count is noise | 1 in 10 |
| 5 | S | The quiet-morning break | if by 11:00 the session's range is smaller than the forecast expects four days in five, take the first break of that range and hold to 14:30 | a compressed morning stores the day's movement for the afternoon | A, a breakout rule, did not hold here | 1 in 10 |
| 6 | F | Buy the rumour, sell the number | on Wednesdays, when crude has moved more than a normal night since Tuesday 16:30 and the five minutes after the 10:30 report fail to extend that move, trade against it to 14:30 | the industry's own Tuesday estimate is already in the price | the official number often differs | 1 in 8 |
| 7 | F | After the settle | when the 14:00–14:30 move was larger than normal, trade against it from 14:30 to 15:15 | orders tied to the settlement price push into 14:30 and then stop | this market shows no last-half-hour effect to release | 1 in 10 |
| 8 | F | The Sunday reopen | trade against a Sunday 18:00 gap larger than a normal night, until Monday 09:00 | weekend headlines are bought or sold in the thinnest hour of the week | wars and producers' decisions are not noise | 1 in 10 |
| 9 | F | Friday flattening | on Fridays, when the week's move is larger than a normal week, trade against it from 13:30 to 14:30 | few want to carry oil over a weekend of headlines | strong trends run through Fridays | 1 in 10 |
| 10 | F | Follow the stock open | at 09:45, when NQ has moved more than normal since 09:30, take crude the same way until 10:30 | the stock open resets the mood for everything | one market's first minutes say little about another's hour | 1 in 10 |

## 3. Natural gas

| # | Kind | Sketch | The rule in one line | Why it might be true | What would kill it | Odds |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | S | The model-run hours | the two main weather models come out around midday and in the early afternoon; hold the direction of the price move in the midday window into the settle, unless the afternoon window takes back more than half of it | gas reprices when the models speak, and the two usually agree | priced within minutes; the hours must come from the agencies' schedules | 1 in 6 |
| 2 | S | The honest night | when the night's volume is above normal, follow the night's move in the day session; when it is thin, trade against it at 09:00 | a night move on real volume is news; on thin volume it is one trader | night volume is too small to say either | 1 in 8 |
| 3 | S | The steepening curve | when the next contract has gained on the near one five days running, be short the near one for a week; when it has lost five days running, long | the curve moves first as a surplus or a shortage builds, the price after | curve and price move together | 1 in 8 |
| 4 | S | The two-contract vote | by 11:00, when the near contract has moved much more than the next one, follow it to the settle; when both have moved alike, trade against the move | a move at the front alone is weather and cash; a move along the whole curve is fund flow, which fades | too few clean cases | 1 in 8 |
| 5 | S | Winter follows, summer fades | November to March: at 12:00 follow the day's direction to the settle; April to October: at 12:00 trade a move larger than normal back toward the day's average price | winter gas is driven by weather shocks that build; summer gas wanders in a range | the seasons differ less than the story says | 1 in 10 |
| 6 | F | After the settle | when the 14:00–14:30 move was larger than normal, trade against it from 14:30 to 15:15 | the last half hour here is known to run with the day; what pushed into the settle should let go after it | the push was information | 1 in 8 |
| 7 | F | After a storage shock | after a report day whose move from 10:30 to the settle beat two normal days, follow it for two more sessions | a number that large changes the whole season's sums, and that takes days | fully priced the same day | 1 in 8 |
| 8 | F | Half-dollar breaks | on the first daily settle beyond a half-dollar level (3.00, 3.50, 4.00), follow for three days | headlines and stop orders sit at round prices | rare, and mostly noise | 1 in 10 |
| 9 | F | Storage-eve squaring | on Wednesdays, when the week's move is larger than normal, trade against it from 12:00 to 14:30 | positions are cut before Thursday's number | trends ignore the calendar | 1 in 10 |
| 10 | F | Energy sympathy | in the session after crude oil moves more than two normal days, take gas the same way | funds trade energy as one book and adjust gas a day late | the two have little to do with each other | 1 in 12 |

## 4. Gold

| # | Kind | Sketch | The rule in one line | Why it might be true | What would kill it | Odds |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | S | The hidden buyer | each day take the part of gold's move that real yields and the dollar do not explain (FRED's DFII10 and DTWEXBGS); when ten days of that part sum above zero, be long for five days; below, flat | a buyer who does not care about yields, a central bank or Asia, buys for weeks, not days | the unexplained part is noise | 1 in 6 |
| 2 | S | Dollar-clean days | at 10:00, when gold and the dollar are both up by more than a normal morning (gold up, the euro down), hold long to 13:30; both down, short | gold rising against its usual link to the dollar is demand for gold itself | such mornings are rare and already stretched | 1 in 8 |
| 3 | S | The yen twin | regress gold's half-hour returns on the yen's; when gold's two-hour move departs from the yen's by more than two normal sizes, with no release, trade against the gap for two hours | both are havens, bought on the same fear | the two part company for months | 1 in 8 |
| 4 | S | The spent day | on a day without a release, if by 11:00 gold's range since 18:00 already beats what the forecast gives a whole day nine times in ten, trade back toward the day's average price until 13:30 | without news, a day that has used its range has run ahead of its buyers | gold's big days are news days even off the calendar | 1 in 8 |
| 5 | S | Europe failed to sell | gold has tended to rise in Asia's hours and fall in Europe's; when Europe's leg (02:00–08:20) gives back less than half of Asia's gain, hold long from 08:20 to 11:00 | when the usual seller does not appear, New York finds the price too low | it stands on a pattern that may itself be fading | 1 in 10 |
| 6 | F | Shanghai's morning | follow the first half hour after Shanghai's open until 02:00 | the largest physical buyers show their hand at their own open | the open only echoes New York's close | 1 in 8 |
| 7 | F | After the settle | when the 13:00–13:30 move was larger than normal, trade against it from 13:30 to 14:15 | orders tied to the settlement price stop at 13:30 | gold's last half hour runs only weakly with the day | 1 in 10 |
| 8 | F | The 08:20 trapdoor | if gold falls by more than a normal ten minutes in the first ten minutes of New York's session, stay short until 10:00 | New York sells what Asia bought, and starts at its open | opening rules of A's kind did not hold here | 1 in 10 |
| 9 | F | Hundred-dollar handles | on the first daily settle above a round hundred, follow for three days | "gold crosses 4,500" brings the buyers who read headlines | a handful of cases a year | 1 in 10 |
| 10 | F | Fed-day gold | on Fed days, trade against gold's 14:00–15:00 move from 15:00 until 02:00 | Asia reprices the decision in its own hours | eight a year | 1 in 12 |

## 5. Silver

| # | Kind | Sketch | The rule in one line | Why it might be true | What would kill it | Odds |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | S | Silver's overshoot | regress silver's half-hour returns on gold's; when silver's two-hour move exceeds what gold's implies by more than two normal sizes, with no release, trade against the excess for two hours | silver is gold with a thinner market: it overshoots and comes back | news about silver alone (industry, a squeeze) | 1 in 6 |
| 2 | S | Metals in step | at 10:00, when gold, copper and silver have all moved the same way by more than a normal morning, hold silver that way to 13:25 | a move all three share is a flow through the whole group, and silver moves most | by 10:00 the move is already made | 1 in 8 |
| 3 | S | The quiet-morning break | if by 10:30 the range is smaller than the forecast expects four days in five, take the first break and hold to 13:25 | silver stores its movement and lets it go at once | A did not hold here | 1 in 8 |
| 4 | S | The shock's half-life | after a fifteen-minute move more than four times normal, outside release times, trade against it for an hour | a run on stop orders in a thin market overshoots | news without a schedule | 1 in 8 |
| 5 | S | Two masters | measure over five days whether silver's half-hour returns have tracked gold's or copper's more closely; with copper ahead, follow silver's morning after 10:00; with gold ahead, trade against a morning larger than normal | industrial silver trends with the economy; monetary silver wanders with gold | the label changes too fast to use | 1 in 10 |
| 6 | F | After the settle | when the 12:55–13:25 move was larger than normal, trade against it from 13:25 to 14:10 | silver's last half hour runs with the day more than almost any market's; that pressure should let go after the settle | the push was information | 1 in 6 |
| 7 | F | Silver alone | when silver gains more than three normal days in two while gold has barely moved, go short for three days from the first lower settle | a rally gold does not share is a crowd, not a reason | a real squeeze runs far before it turns | 1 in 8 |
| 8 | F | Copper's morning | when copper is up by more than a normal morning at 10:00 and gold is flat, hold silver long to 13:25 | the industrial bid reaches silver late | silver ignores copper on most days | 1 in 10 |
| 9 | F | Shanghai's morning | as gold's line 6 | silver's largest retail market is there | as gold | 1 in 10 |
| 10 | F | Whole-dollar handles | on the first break of a whole dollar in the day session, follow for an hour | stop orders and option strikes sit on whole dollars | noise | 1 in 10 |

## 6. Copper

| # | Kind | Sketch | The rule in one line | Why it might be true | What would kill it | Odds |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | S | The London ring | physical copper is priced off the London exchange's official price, set about 07:30; trade against the move of the hour before it during the hour after it | hedges are placed into that price and stop after it, as at the currency fixes | the New York contract does not feel London's ring | 1 in 8 |
| 2 | S | China's honest night | when volume in Shanghai's hours is above normal, follow that move through London's morning; when it is thin, trade against it at 02:00 | Chinese buying on volume is real demand | New York's volume at night says little about China | 1 in 8 |
| 3 | S | The two-day shock | as crude oil's line 3 | as crude oil | as crude oil | 1 in 8 |
| 4 | S | The relay | when Shanghai's day (20:00–02:00) and London's morning (02:00–08:10) move the same way, each by more than half its normal size, follow in New York's session | two regions agreeing is information; one alone is positioning | New York undoes what the others built | 1 in 10 |
| 5 | S | The dollar leg | when the euro moves by more than one and a half normal hours and copper has not moved, take copper the euro's way for an hour | a move in the dollar reaches the metals late | hour by hour the link is weak | 1 in 10 |
| 6 | F | Shanghai's verdict | follow the first half hour after Shanghai's open until 02:00 | China accepts or rejects what New York did | the open only echoes New York's close | 1 in 8 |
| 7 | F | The London-less hour | trade against the 12:00–13:00 move from 13:00 until Shanghai opens | after London has closed, few are left to make the price | the hour is small either way | 1 in 10 |
| 8 | F | Monday's China read | follow a Sunday 18:00 gap larger than a normal night until 08:10 on Monday | China's figures often come out at weekends, and a gap on them is news | weekend gaps are the noise of a thin market | 1 in 10 |
| 9 | F | The growth scare | in the session after NQ falls by more than one and a half normal days, be short copper to the settle | a fright about growth reaches copper a day late | copper moved the same day | 1 in 10 |
| 10 | F | The China-scare bounce | when copper and crude oil both fall by more than a normal day while NQ is flat, be long copper for two days | frights about China that only commodities feel are usually overdone | sometimes they are right | 1 in 10 |

## 7. The euro

| # | Kind | Sketch | The rule in one line | Why it might be true | What would kill it | Odds |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | S | The spent day | on a day without a central-bank decision, if by 10:00 the range since 02:00 already beats what the forecast gives a whole day nine times in ten, trade back toward the day's average price until 16:00 | the large currencies wander back within the day unless policy has changed | the big days are the ones with real news | 1 in 6 |
| 2 | S | The data-day turn | when the five minutes after an 08:30 release go against the European morning by more than two normal sizes, follow them until 11:00 | a release that reverses the morning has caught everyone the wrong way round | spikes fade by themselves | 1 in 8 |
| 3 | S | The two-year gap | each day compare the euro's move with what the change in the gap between two-year yields implies; when the euro has moved less, trade the shortfall the next day | rates lead currencies by hours to days | day by day the yield gap explains little; needs both yields, from FRED and the ECB | 1 in 10 |
| 4 | S | Cross pressure | regress the euro's half-hour returns on the yen's; when the euro's two-hour move departs by more than two normal sizes with no euro news, trade against it for two hours | flows in the euro-yen cross drag the euro and then let go | euro news without a schedule | 1 in 10 |
| 5 | S | The stock-market tether | in weeks when the euro and NQ have moved together, take the euro the way of any five-minute move in NQ more than three times normal, for half an hour | in such weeks one mood drives both, and shares show it first | the tether is seen only afterwards | 1 in 10 |
| 6 | F | The weekend gap | trade against a Sunday 18:00 gap larger than a normal night, until 02:00 | Sunday evening is the thinnest market of the week | gaps on elections and central banks are news | 1 in 8 |
| 7 | F | The payrolls spike | on payroll Fridays, when the 08:30–08:35 move is more than three times normal, trade against it until 10:00 | the first print is corrected by the detail within the hour | twelve a year | 1 in 10 |
| 8 | F | After the 10:00 cut | currency options expire at 10:00; take the first break of the 09:30–10:00 range after 10:00 and hold to the 11:00 fix | large strikes hold the price until the cut and let go after it | no strike data to say which days matter | 1 in 10 |
| 9 | F | Big figures | the first time in a session the euro comes within ten ticks of a round figure (1.1000, 1.1500), trade against it with a stop just beyond; the second time, trade the break | option barriers are defended once | barriers are private; this is hearsay made into a rule | 1 in 10 |
| 10 | F | The ECB script | on ECB days, when the 08:15–08:45 move was larger than a normal half hour, trade against it from 08:45 to 10:00 | the statement is read first and the press conference corrects it | eight a year | 1 in 12 |

## 8. The yen

The yen future rises when the dollar falls against the yen. This
market's cost is high against its movement (wave twenty-eight's cost
gate left it out), so every line here starts behind.

| # | Kind | Sketch | The rule in one line | Why it might be true | What would kill it | Odds |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | S | The yield tether | each day compare the yen's move with what the change in the ten-year yield (FRED's DGS10) implies; when they part by more than two normal sizes, trade the yen back toward the yield for two days | dollar-yen has followed American yields for years | the tether breaks when Japan's own rates move | 1 in 8 |
| 2 | S | Calm-day carry | on days when the forecast is in its bottom third, be short the yen from 18:00 to 08:00; otherwise flat | the interest gap is earned on quiet days and lost on wild ones, and the forecast can tell them apart | calm days end without warning | 1 in 8 |
| 3 | S | Mrs Watanabe's fade | after dollar-yen moves by more than two normal days in two days with no central-bank decision, trade against it for two days | Japanese households, a very large crowd, buy dips and sell rallies | the yen has trended for months at a time | 1 in 8 |
| 4 | S | The spent day | as the euro's line 1, with the range measured from 18:00 and judged at 08:00 | as the euro | as the euro, and this market's cost | 1 in 8 |
| 5 | S | Stocks' shadow | when NQ falls by more than two normal half hours in half an hour and the yen has not risen in proportion, be long the yen for an hour | the haven bid arrives a little after the fright | it arrives at once | 1 in 10 |
| 6 | F | The yield day into Tokyo | after a New York day in which the ten-year yield rose by more than one and a half normal days, be short the yen from 18:00 to 02:00 | Japanese investors react in their own hours | the move is finished by New York's close | 1 in 8 |
| 7 | F | The intervention fence | when dollar-yen is within half a percent below a round five-yen level where Japan's ministry has stepped in before, and the forecast is high, be long the yen with a stop above the level | the ministry sells dollars near such levels, and traders know it | the level goes in one move; a handful of cases | 1 in 10 |
| 8 | F | The CPI chain | on CPI days, follow the yen's 08:30–08:35 move until 10:00 | the yen is the currency most tied to American rates, and rates take an hour to settle | twelve a year | 1 in 10 |
| 9 | F | Round-yen magnets | the first time in a session dollar-yen comes close to a whole yen, trade against it with a stop beyond; the second time, trade the break | orders and option strikes sit on whole yen | hearsay made into a rule | 1 in 10 |
| 10 | F | After the governor speaks | on Bank of Japan days, trade against the move made between the decision and the governor's press conference, through London's morning | London re-reads what Tokyo decided | eight a year, and the decision has no fixed hour | 1 in 12 |

## 9. Bitcoin

The exports held too few complete sessions for wave twenty-eight; a
sketch here first needs a count of the bars at the hours it uses.

| # | Kind | Sketch | The rule in one line | Why it might be true | What would kill it | Odds |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | S | The liquidation overshoot | after a one-hour move more than four times normal, trade against it for three hours | forced selling of borrowed positions overshoots and then stops | a fall on real news goes on | 1 in 6 |
| 2 | S | Crypto-only momentum | take bitcoin's three-day move less what NQ's move explains; follow that remainder for two days | news about crypto itself spreads slowly | the remainder is noise | 1 in 8 |
| 3 | S | The calm trend | long only while the ten-day move is up and the forecast is below its thirty-day average; out when the forecast jumps | bitcoin's lasting rises are quiet ones; the loud ones end in falls | calm ends without warning | 1 in 8 |
| 4 | S | The coiled spring | after three days running inside what the forecast expects three days in ten, follow the first daily close outside those three days' range for three days | bitcoin's quiet spells end in large moves | the first break is often false | 1 in 8 |
| 5 | S | Who is buying | split the last five days' move into American stock hours and the rest; when the gains came in American hours, be long the next American session; when they came outside and American hours lost, flat | fund buyers act in American hours and keep at it for days | the split flips at random | 1 in 10 |
| 6 | F | The fund fix | the spot funds strike their price from trading between 15:00 and 16:00; in that hour follow the direction bitcoin has gone since 09:30, and from 16:00 to 17:00 trade against it | money entering or leaving the funds has to be traded in that hour, as at the currency fixes | history from 2024 only; the window must be taken from the benchmark's own rules | 1 in 6 |
| 7 | F | Ten-thousand handles | on the first daily close beyond a round ten thousand, follow for three days | headlines bring the buyers who read headlines | few cases | 1 in 10 |
| 8 | F | The weekend box | on Mondays at 09:30, follow the break of the weekend's range to 16:00 | the weekend is a thin market; Monday's money decides | the futures have traded at weekends only since 2026-05-29 | 1 in 10 |
| 9 | F | A bad day for stocks | after NQ closes down by more than one and a half normal days, be short bitcoin from 16:00 to 02:00 | borrowed positions are cut in Asia's hours after a bad American day | bitcoin has already fallen with the shares | 1 in 10 |
| 10 | F | The month's first days | be long the first two trading days of each month | monthly savings plans and model portfolios buy then | three years of funds are too few to tell | 1 in 12 |

## 10. Which of these would be tested, and how

**The few this file would put first**, because each rests on someone
who has to trade at a known hour, or on a tool this project has already
seen work:

| Sketch | Market | Why first |
| --- | --- | --- |
| The fund fix | bitcoin | a forced flow in a fixed hour, the shape of the currency fixes |
| After the settle | silver, natural gas | the other half of an effect a study has measured there |
| The hidden buyer | gold | uses two free series and trades rarely |
| The model-run hours | natural gas | the market's main news has a timetable |
| The spent day | euro | needs only the forecast and one read |
| The liquidation overshoot | bitcoin | a mechanism that is visible when it happens |
| Silver's overshoot | silver | two liquid markets, one simple measure |
| The neighbours' night, the fear premium | NQ | the first is a forecast input, where this project has done best |

**How.** As §7 of the research reference: the sign and the windows
written before the read; one read; the lines of a wave judged together
(Benjamini–Hochberg at 10 %); both halves of the history; costs
doubled; the months from 2026-07-01 as a second look; then a forward
record with no orders. A sketch that needs the forecast waits until the
forecast exists for its market. A sketch that needs an outside calendar
or an official hour takes it from the official source, never from
memory.

**What is not claimed.** That any of these works. By the odds above,
about ten of the ninety would pass a first test; four or five more
would pass by luck if all were tried; and fewer than half of the passes
would be real.
