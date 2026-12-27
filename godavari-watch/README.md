# Godavari Watch

![The September 2024 flood, forecast against what happened](../docs/godavari-watch.png)

A 7-day forecast of the Godavari's flow just upstream of Rajahmundry, from the river and rain at six places in its basin. **A student project, not a flood warning.**

## Results
Average miss in the rainy season (June to October) from 2022 on, in cubic metres a second:

| Days ahead | Model | Same as today | Real flow inside the 80% range |
|---|---|---|---|
| 1 | 695 | 1,322 | 76% |
| 3 | 1,927 | 3,457 | 81% |
| 7 | 3,880 | 5,947 | 81% |

## Decisions worth a look
- **Time order is respected.** Learn on 1997 to 2018, choose on 2019 to 2021, grade on 2022 onwards. A test changes the future and checks that today's clues stay the same.
- **Each day ahead picks its own model** (a straight-line model, trees, or their average) from the choosing years only.
- **The range is measured, not assumed.** It comes from misses in the choosing years.

## Limits
- The flow is from GloFAS, a computer model of rivers, not a gauge. Its own mistakes are not counted here.
- Future rain is not used, because past forecasts of rain were not available to learn from.
- It learned from the ERA5 rain record but reads a faster forecast feed when live. That gap has not been measured.
- Dam releases are invisible to it.

Data: [Open-Meteo](https://open-meteo.com/) (CC BY 4.0), Copernicus GloFAS and ERA5.
