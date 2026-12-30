# PitWall

PitWall uses machine learning to predict how much slower an F1 car's laps get as its tyres age, then suggests the best lap to pit. (Work in progress.)

## Data

Lap data comes from [tif1](https://tif1.tracinginsights.com). One row is one lap by one driver.

| Column | Meaning |
| --- | --- |
| `LapTimeSeconds` | Lap time in seconds |
| `Compound` | Tyre type |
| `TyreLife` | Tyre age in laps |

## Misleading laps

These laps are slow for reasons other than tyre wear, so I remove them:

- **Lap 1:** cars start from a standstill and get stuck in traffic.
- **Pit laps:** the time includes slowing down for the pits, stopping, or driving back out.
- **Safety car laps:** everyone has to drive slowly.
- **Wet laps:** the track has less grip.