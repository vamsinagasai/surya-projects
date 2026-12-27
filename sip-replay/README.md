# SIP Replay

![Funds marked ahead of or behind the index fund](../docs/sip-replay.png)

The same monthly investment, replayed from every start month since January 2013, in 14 large-cap funds and one Nifty 50 index fund. **It looks at the past and is not investment advice.**

## What the prices say
- Over five years, managed funds beat the index fund in 65% of fund and start month pairs.
- Ranking the funds over five years said almost nothing about the next five: the middle rank link was -0.13 across 48 overlapping pairs, from -0.66 to 0.49.
- The index fund's worst three-year result was -11.7% a year. Its worst ten-year result was 9.8%.

## Decisions worth a look
- **SQL picks the prices** (`sip/monthly.sql`): the first one on or after the 5th of each month.
- **Every start month counts.** One lucky start date can prove anything.

## Limits
- Only funds that still exist are here. Closed and merged ones are missing, which flatters the managed funds.
- Start months overlap, so they are not separate tests.
- Fund categories were redrawn in 2018. Taxes are left out.

Data: [mfapi.in](https://www.mfapi.in/), which republishes AMFI's daily prices.
