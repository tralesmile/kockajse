# ESPN's BPI against the price on heavy favourites

Built by bpi_study.py. "price" is the chance the live rule ranks on; the odds are US closing moneylines.

## mens-college-basketball: 8140 favourites with a projection

Log loss: price 0.3843, BPI alone 0.3907. Projections changed after game day: 3% (a BPI far better than the price would mean it saw the result).

### Won against price, by how BPI differs

| Price chance | BPI against price | Games | Won | Priced | Gap (points) |
|---|---|---|---|---|---|
| 70%-85% | BPI 10+ below price | 305 | 75.1% | 77.0% | -1.9 ± 2.4 |
| 70%-85% | BPI 3 to 10 below | 787 | 77.1% | 77.6% | -0.5 ± 1.5 |
| 70%-85% | within 3 | 1443 | 78.7% | 78.1% | +0.7 ± 1.1 |
| 70%-85% | BPI 3 to 10 above | 1455 | 79.8% | 77.5% | +2.3 ± 1.1 |
| 70%-85% | BPI 10+ above | 249 | 78.7% | 75.5% | +3.2 ± 2.7 |
| 85%-93% | BPI 10+ below price | 82 | 82.9% | 89.2% | -6.3 ± 3.4 |
| 85%-93% | BPI 3 to 10 below | 443 | 90.1% | 88.9% | +1.2 ± 1.5 |
| 85%-93% | within 3 | 1147 | 89.8% | 89.3% | +0.5 ± 0.9 |
| 85%-93% | BPI 3 to 10 above | 493 | 91.7% | 88.3% | +3.4 ± 1.4 |
| 85%-93% | BPI 10+ above | 1 | 100.0% | 85.1% | +14.9 ± 35.6 |
| 93%-100% | BPI 10+ below price | 20 | 85.0% | 95.0% | -10.0 ± 4.9 |
| 93%-100% | BPI 3 to 10 below | 238 | 94.1% | 95.9% | -1.8 ± 1.3 |
| 93%-100% | within 3 | 1377 | 98.0% | 96.5% | +1.5 ± 0.5 |
| 93%-100% | BPI 3 to 10 above | 50 | 90.0% | 94.0% | -4.0 ± 3.3 |

### Out of season: log loss gain from adding BPI (x0.0001, positive is better)

| Test season | Games | BPI weight | Gain |
|---|---|---|---|
| 2025 | 2822 | +0.478 | -10.3 |
| 2026 | 2825 | +0.345 | -7.4 |
| all tested | 5647 | - | -8.9 ± 7.8 |

### The day's single, all seasons

| Rule | Days | Won | Win rate | Days with another pick | Wins there: rule v live |
|---|---|---|---|---|---|
| price (the live rule) | 434 | 402 | 92.6% | 0 | - |
| quarter BPI | 434 | 398 | 91.7% | 65 | 59 v 63 |
| half BPI | 434 | 403 | 92.9% | 123 | 115 v 114 |
| lower of the two | 434 | 399 | 91.9% | 87 | 78 v 81 |
| veto: BPI 10+ points below price | 432 | 400 | 92.6% | 9 | 9 v 9 |
| veto: BPI below price | 412 | 378 | 91.7% | 184 | 165 v 170 |
| walk-forward fit | 434 | 403 | 92.9% | 68 | 62 v 61 |

### The day's single, seasons after the first (the fit is out of sample)

| Rule | Days | Won | Win rate | Days with another pick | Wins there: rule v live |
|---|---|---|---|---|---|
| price (the live rule) | 289 | 269 | 93.1% | 0 | - |
| quarter BPI | 289 | 265 | 91.7% | 40 | 34 v 38 |
| half BPI | 289 | 268 | 92.7% | 78 | 70 v 71 |
| lower of the two | 289 | 264 | 91.3% | 62 | 53 v 58 |
| veto: BPI 10+ points below price | 287 | 267 | 93.0% | 4 | 4 v 4 |
| veto: BPI below price | 272 | 251 | 92.3% | 128 | 113 v 117 |
| walk-forward fit | 289 | 270 | 93.4% | 68 | 62 v 61 |

## nba: 1541 favourites with a projection

Log loss: price 0.4597, BPI alone 0.4758. Projections changed after game day: 100% (a BPI far better than the price would mean it saw the result).

### Won against price, by how BPI differs

| Price chance | BPI against price | Games | Won | Priced | Gap (points) |
|---|---|---|---|---|---|
| 70%-85% | BPI 10+ below price | 166 | 75.9% | 76.9% | -1.0 ± 3.3 |
| 70%-85% | BPI 3 to 10 below | 344 | 79.1% | 77.3% | +1.7 ± 2.3 |
| 70%-85% | within 3 | 424 | 79.2% | 77.1% | +2.1 ± 2.0 |
| 70%-85% | BPI 3 to 10 above | 206 | 79.6% | 77.1% | +2.5 ± 2.9 |
| 70%-85% | BPI 10+ above | 16 | 81.2% | 76.4% | +4.9 ± 10.6 |
| 85%-93% | BPI 10+ below price | 37 | 97.3% | 87.8% | +9.4 ± 5.4 |
| 85%-93% | BPI 3 to 10 below | 115 | 87.8% | 87.9% | -0.1 ± 3.0 |
| 85%-93% | within 3 | 166 | 91.0% | 87.9% | +3.0 ± 2.5 |
| 85%-93% | BPI 3 to 10 above | 55 | 94.5% | 88.3% | +6.2 ± 4.3 |
| 93%-100% | BPI 3 to 10 below | 4 | 100.0% | 94.6% | +5.4 ± 11.3 |
| 93%-100% | within 3 | 8 | 100.0% | 93.7% | +6.3 ± 8.6 |

### Out of season: log loss gain from adding BPI (x0.0001, positive is better)

| Test season | Games | BPI weight | Gain |
|---|---|---|---|
| 2025 | 530 | +0.311 | +1.8 |
| 2026 | 530 | +0.224 | -19.5 |
| all tested | 1060 | - | -8.8 ± 13.2 |

### The day's single, all seasons

| Rule | Days | Won | Win rate | Days with another pick | Wins there: rule v live |
|---|---|---|---|---|---|
| price (the live rule) | 436 | 373 | 85.6% | 0 | - |
| quarter BPI | 436 | 373 | 85.6% | 44 | 35 v 35 |
| half BPI | 436 | 375 | 86.0% | 71 | 60 v 58 |
| lower of the two | 436 | 373 | 85.6% | 83 | 72 v 72 |
| veto: BPI 10+ points below price | 430 | 368 | 85.6% | 38 | 31 v 33 |
| veto: BPI below price | 303 | 251 | 82.8% | 128 | 102 v 113 |
| walk-forward fit | 436 | 374 | 85.8% | 28 | 23 v 22 |

### The day's single, seasons after the first (the fit is out of sample)

| Rule | Days | Won | Win rate | Days with another pick | Wins there: rule v live |
|---|---|---|---|---|---|
| price (the live rule) | 292 | 243 | 83.2% | 0 | - |
| quarter BPI | 292 | 245 | 83.9% | 27 | 22 v 20 |
| half BPI | 292 | 245 | 83.9% | 47 | 40 v 38 |
| lower of the two | 292 | 242 | 82.9% | 62 | 53 v 54 |
| veto: BPI 10+ points below price | 286 | 239 | 83.6% | 31 | 26 v 27 |
| veto: BPI below price | 187 | 148 | 79.1% | 86 | 67 v 77 |
| walk-forward fit | 292 | 244 | 83.6% | 28 | 23 v 22 |

