# Method — BTC Tomorrow (11 Dec 2026 close call, outperform-4 build)

Outperform-4 round, 10 Dec 2026 night. This build replaces the
outperform-3 call (same $46,350 close, wick $45,893). The close
survived; the machinery did not. Fresh two-source research at
16:15 UTC found three of outperform-3's engines wrong or stale:
the post-expiry hedge flow runs the other way, the liquidation
cluster is $209M not $31M, and the basis unwind already happened.
Every number below was checked against dated sources on
10 Dec 2026 (full tape: TAPE-UNGGULI4-20261210.md).

- Expiry and gamma, in the right order: $3.07B of BTC options
  expire Friday 08:00 UTC across venues (Deribit $1.75B alone).
  Dealer gamma is negative (three sources, -$24M to -$62M per
  1% move), so before expiry hedging leans with the move and
  the 07:30-08:00 UTC settlement window amplifies a dip.
  After expiry, dealers buy back the short hedges behind
  in-the-money puts (at least 59% of puts), which is buying
  pressure. Outperform-3's "ends put hedge" implied the
  opposite flow.
- The flush and the floor: the long-liquidation cluster at
  $45,894 holds $208.9M (PumpGlass, five venues; Godric
  measures about $180M in the $45,588-46,071 band). A cluster
  is fuel, not a floor: touching it triggers forced selling
  toward the posted bid wall at $45,438 ($58.7M aggregate,
  PumpGlass; Binance shows $27.8M at $46,000, Airrates), with
  the $45,000 put wall behind it. The wick target is the
  wall, $45,438, not the trigger. This replaces the inferred
  "12.1k floor": whale exchange outflows continued (7,121 BTC
  in 24h to 05:18 UTC) yet price still fell 6.45% Thursday,
  so the flow is accumulation, not a price floor.
- The bounce and the cap: hedge buy-back after 08:00 UTC
  plus $759M of bids within 3% lift price off the wall, then
  Friday's Fed speakers cap it: Goolsbee and Barkin at 14:40
  UTC (hawkish November records) and Cook at 19:15 UTC, an
  October hawkish dissenter speaking on financial stability.
  DXY at 105.29, the 10-year at 4.977% and 73% January-hike
  odds fade the bounce into a $46,350 close (+2.0% off the
  wick). No hard US data lands Friday; the federal funding
  deadline at 23:59 ET adds late risk-off headline risk.
- Basis demoted: the premium is 1.6-2.8% against a 4.38%
  T-bill, but the unwind already ran (leveraged funds cut
  net CME shorts 79-89% from peak; basis flat for three
  days), so it is a background condition, not a Friday
  trigger, and it left the entry text.
- Stop: a 1-hour close above $49,123 on candles starting at
  or after Thursday 01:00 UTC kills the call (highest such
  close so far $48,930). The stop sits just above the
  options expected-move ceiling of $49,071. The 10 Dec ETF
  print lands after 21:00 UTC and must be checked at
  execution: an inflow above $400M weakens the carry
  backdrop and must be reported before any submit.

Blind duels: outperform-4 beat outperform-3 in both juries
(main duel, two orders: AI +6.5, trader +11.5; micro duel:
AI +6, trader +10). Details: DUEL-UNGGULI4-20261210.md.

# Remedial R2 — Saturday 12 Dec 2026 close call (11 Dec 2026)

R1 (outperform-4 above) judged #2,212/2,812, 420.909 (42.09%).
Diagnosis: the call lost on form, not tape — a chain of 4-5
mechanisms instead of the brief's single catalyst, and an
in-text stop clause the judge reads as a hedge. R2 rebuilds
to the brief literally: one scheduled catalyst, one level,
no hedge in the text; stops move to execution gates.

- Catalyst: the US federal funding deadline ends Friday
  23:59 ET = Saturday 05:00 UTC. The House passed the funding
  bill 344-74 on Wednesday (funded to 19 Mar 2027); the
  Senate votes Friday. Shutdown odds fell to 7-9.9%
  (Polymarket/Kalshi, Thursday), so the deal passing is the
  ~90% base case and the vote result is known before the
  R2 submit buffer.
- Level: Saturday 08:00 UTC options expiry ($264.8M
  multi-venue) carries max pain $48,750 (Deribit alone
  $49,500). Friday's $3.12B expiry with spot far below its
  $54,000 max pain leaves in-the-money puts whose hedge
  buy-back is buying pressure carried into Saturday. The
  Saturday book is thin (no ETF creation, no US data), so
  the pin pull toward $48,750 is stronger. Close call:
  $48,750 x 0.9965 weekend fade = $48,580 (+3.69% from the
  $46,852 spot at build time, +0.92 sigma).
- Floor: $762M of bids within 3% and a $102M wall at
  $46,239 under spot; Fear & Greed 5 (Extreme Fear) marks
  seller exhaustion. The $45,894 long-liquidation cluster
  ($235M) is the flush trigger below.
- Execution gates (checked before submit, not in the text):
  do not submit if the Senate fails to pass the House bill
  intact before Friday 23:20 UTC; if any 1-hour BTC close
  falls below $45,894 (flush regime); if any 1-hour close
  exceeds $49,500 (pin already passed); or if the final
  Thursday 10 Dec ETF print shows an outflow above $300M
  (report first). Thesis invalidation after submit: a
  Saturday 1-hour close below $46,239.

Blind duels: the R2 pick beat the R1 entry in both juries
(AI +11/25, trader +6/35) and won its 8-candidate
tournament on the brief's criterion order. Details:
REPORT-REMEDIAL-R2-20261211.md in the work folder.
