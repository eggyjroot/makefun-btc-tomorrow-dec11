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
