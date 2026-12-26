# Time series and forecasting

> Using measurements taken over time to say what will probably happen next, and how wrong you are likely to be.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 25 minutes | [Statistics](statistics.md), [Data analysis](data_analysis.md) | [DSC401](../../03_majors/data_science/year_4/DSC401_time_series_analysis_and_forecasting/README.md), [DAN402](../../03_majors/data_analysis/year_4/DAN402_forecasting_for_business_decisions/README.md) |

## What it is and why it exists

A tea stall sells more on rainy days and weekends. The owner has to buy milk the day before. Buy too little and customers leave. Buy too much and it spoils. The decision needs a guess about tomorrow.

A **time series** is a list of values in time order: sales per day, requests per second, temperature per hour. A **forecast** is a statement about values that have not happened yet. The number of steps ahead is the **horizon**.

What makes this different from other prediction is that order matters. Yesterday tells you something about today, so you cannot shuffle the rows, and you may only use what was known at the time.

A forecast is useful only if it changes a decision, such as how much to order, how many servers to run or how many staff to roster. Start from that decision. It tells you the horizon, the level of detail and which kind of error hurts.

## How it works

### Look at the parts

Most series can be read as a sum or product of a few parts:

- **Trend:** a long rise or fall.
- **Seasonality:** a pattern that repeats with a fixed period, such as each day or week. A series can have several.
- **Events:** festivals, sales, outages. Many, such as Diwali, fall on a different date each year.
- **Noise:** what is left that you cannot explain.

Always plot first. A missing week, a unit change or a one-off spike is obvious to the eye and ruins a model quietly.

### Baselines first

A **baseline** is a very simple forecast that any model must beat.

| Method | Forecast | Works for |
|---|---|---|
| Mean | The average of the past | Series with no trend or season |
| Naive | The last value | Random-walk-like series, such as many prices |
| Seasonal naive | The value from the same point last season | Strong weekly or yearly patterns |
| Drift | The last value plus the average past change | Steady trends |

### Exponential smoothing

The idea: average the past, giving recent values more weight. The simplest form keeps one number, the **level**:

`new level = alpha × latest value + (1 - alpha) × old level`

With `alpha` near 1 the forecast follows the newest value. Near 0 it is slow and smooth. The **Holt-Winters** method keeps three things: a level, a trend and one seasonal adjustment for each position in the season. Each has its own smoothing number. The forecast is level plus trend times the horizon, plus the matching seasonal adjustment.

### ARIMA in one paragraph

ARIMA is the other classic family. Exponential smoothing describes trend and season. ARIMA describes **autocorrelation**, how a value relates to earlier values. **AR** (autoregressive) predicts from past values. **I** (integrated) means you first take differences between neighbouring values, to remove changes in level. **MA** (moving average) predicts from past forecast errors. A series whose statistical behaviour does not depend on when you look is called **stationary**, and differencing is a way to get closer to that.

### Global models and foundation models

You can also turn forecasting into ordinary regression: the inputs are past values, calendar facts and known future events such as planned discounts, and the output is the next value. Gradient boosted trees are common here. One model trained across thousands of products can borrow patterns between them.

Since 2023, **time series foundation models** have appeared. Like language models, they are trained in advance on a great many series, and can forecast a new one without training on it. Examples are TimesFM from Google Research (version 3.0, August 2026) and the Chronos family from Amazon (Chronos-3, December 2026). They are a useful strong baseline. Test them on your own data, and read the licence: the TimesFM 3.0 weights are for non-commercial, non-production use.

### Backtesting

You cannot wait a year to learn whether a model works. A **backtest** replays the past: pretend it is an earlier date, forecast, compare with what happened, then move the date forward and repeat. This is called **rolling-origin** evaluation or time series cross-validation.

```mermaid
flowchart LR
    A["Fold 1: train weeks 1 to 6"] --> A2["Test week 7"]
    B["Fold 2: train weeks 1 to 7"] --> B2["Test week 8"]
    C["Fold 3: train weeks 1 to 8"] --> C2["Test week 9"]
    A2 --> S["Average the errors, and look at the worst"]
    B2 --> S
    C2 --> S
```

### Measuring error

| Measure | Meaning | Note |
|---|---|---|
| **MAE** | Average size of the miss, in the series' units | Easy to explain |
| **RMSE** | Square root of the average squared miss | Punishes large misses more |
| **MAPE** | Average miss as a percentage of the actual value | Breaks when actuals are zero or near zero |
| **MASE** | MAE divided by the training error of a naive method | Below 1 means a smaller miss than the naive method had in training |

## Worked example

Twelve weeks of made-up daily orders, three methods, six backtest folds. The smoothing numbers are chosen again inside every training window, so the test week never influences them. The MASE here is scaled by the seasonal naive method, because the data has a weekly pattern.

```python
import random
from itertools import product
from statistics import mean

rng = random.Random(3)
WEEK = [100, 95, 98, 105, 130, 170, 150]      # example: orders, Monday to Sunday
# 12 weeks of daily data: a weekly shape, slow growth and noise
series = [round(WEEK[d % 7] + 0.6 * d + rng.gauss(0, 8)) for d in range(84)]
M = 7                                         # season length, and the forecast horizon

def naive(train):
    return [train[-1]] * M

def seasonal_naive(train):
    return train[-M:]

def smooth(train, alpha, beta, gamma):
    """Additive Holt-Winters. Returns the next week's forecast and the squared one-step errors."""
    trend = (mean(train[M:2 * M]) - mean(train[:M])) / M
    level = mean(train[:M]) + (M - 1) / 2 * trend             # level at the end of week one
    season = [y - (level + (i - (M - 1)) * trend) for i, y in enumerate(train[:M])]
    squared = 0.0
    for t in range(M, len(train)):
        y, s = train[t], season[t % M]
        squared += (y - (level + trend + s)) ** 2             # forecast made before seeing y
        previous_level, previous_trend = level, trend
        level = alpha * (y - s) + (1 - alpha) * (previous_level + previous_trend)
        trend = beta * (level - previous_level) + (1 - beta) * previous_trend
        season[t % M] = gamma * (y - previous_level - previous_trend) + (1 - gamma) * s
    ahead = [level + h * trend + season[(len(train) + h - 1) % M] for h in range(1, M + 1)]
    return ahead, squared

def holt_winters(train):
    grid = product([0.05, 0.2, 0.5], [0.0, 0.05, 0.2], [0.05, 0.2, 0.5])
    best = min(grid, key=lambda p: smooth(train, *p)[1])      # fitted on the training data only
    return smooth(train, *best)[0]

models = [("naive", naive), ("seasonal naive", seasonal_naive), ("holt-winters", holt_winters)]
origins = range(42, len(series) - M + 1, M)                   # six cut-off points
errors = {name: [] for name, _ in models}
scales = []
for cut in origins:
    train, test = series[:cut], series[cut:cut + M]           # the future is never visible
    scales.append(mean(abs(train[t] - train[t - M]) for t in range(M, cut)))
    for name, model in models:
        errors[name].append(mean(abs(y - f) for y, f in zip(test, model(train))))

print("train days", list(origins))
for name, per_week in errors.items():
    mase = mean(e / s for e, s in zip(per_week, scales))
    print(f"{name:<15} MAE {mean(per_week):5.1f}   MASE {mase:4.2f}   worst week {max(per_week):5.1f}")
wins = sum(h < s for h, s in zip(errors["holt-winters"], errors["seasonal naive"]))
print(f"holt-winters beat seasonal naive in {wins} of {len(origins)} weeks")
```

Output:

```text
train days [42, 49, 56, 63, 70, 77]
naive           MAE  35.7   MASE 3.57   worst week  40.9
seasonal naive  MAE  10.1   MASE 1.02   worst week  15.9
holt-winters    MAE   9.5   MASE 0.96   worst week  13.5
holt-winters beat seasonal naive in 3 of 6 weeks
```

The naive method is useless here because it ignores the week. Holt-Winters is slightly better on average than copying last week, and wins only half the weeks. The data was built with random noise of standard deviation 8, so even a perfect model would still miss by about 6 orders a day on average. A one-line baseline is a serious competitor, and six folds are too few to be sure of a small difference.

## Where it is used

- **Retail and food:** stock and purchase orders per item and shop.
- **Operations:** call volumes, delivery demand, staff rosters.
- **Software:** capacity planning, and alerting when a metric leaves its expected range.
- **Energy:** electricity demand and solar or wind output by the hour.
- **Finance:** cash needs and budgets. Forecasting market prices well enough to profit is a much harder problem.

Storing and querying this kind of data is covered in [NoSQL, search, vector and time-series databases](../03_cs_core/nosql_and_choosing_a_database.md).

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Seasonal naive | Nothing to train, easy to explain | No trend, repeats last week's oddities |
| Exponential smoothing | Fast, good on single regular series | Limited use of outside causes |
| ARIMA | Models how values depend on each other | Harder to configure and explain |
| Regression or boosted trees | Uses prices, holidays, many series together | Feature work and leakage risks |
| Foundation model | No training, strong starting point | Heavier to run, harder to explain, licence terms |
| Forecasting daily, then adding up | One model for all reports | Errors in trend add up over long horizons |

**Give a range, not only a number.** A **prediction interval** says, for example, "between 140 and 175 with 80% probability". The order for perishable milk and the order for dry sugar should pick different points in that range, because running out and wasting cost different amounts.

## Common mistakes

1. **Random train and test split.** The model sees the future. Split by time.
2. **Leakage through features.** Using a value that would not be known at forecast time, such as the same day's footfall to forecast the same day's sales.
3. **Forecasting sales when you wanted demand.** A sold-out day records low sales and high demand. The model learns to order less.
4. **No baseline.** A 12% error sounds good until copying last week gives 10%.
5. **Choosing the model and reporting its error on the same weeks.** The score is too optimistic. Keep a final period untouched.
6. **Judging by one test period.** One quiet week proves little.
7. **Ignoring calendar effects.** Festivals, pay days and holidays move demand more than the model's fine details.

## What strong engineers know

- **The horizon changes the problem.** A method that wins for tomorrow may lose for next quarter. Evaluate at the horizon the decision uses, with the data delay the real system will have.
- **Some things cannot be forecast.** There is a floor of noise. When errors stop improving across very different methods, spend effort on making the decision tolerate error, for example with more frequent deliveries.
- **Aggregates are easier than details.** A city's total is steadier than one item in one shop. Forecast at the level where you act, and check that the parts add up to the totals people already trust.
- **Forecasts change the future.** If a forecast of high demand leads to a discount or a bigger order, the outcome is no longer what was forecast. Log what actions were taken, or you will judge the model wrongly.
- **Monitor the bias, not only the size of the error.** A forecast that is wrong by 10% in both directions is usable. One that is low by 10% every day empties the shelves, and is usually easy to correct once seen.

## Practice

1. **Add the drift method (30 min).** Add it to `models`. *Done when* you can explain why it still loses on weekly data.
2. **Add an interval (1.5 hours).** Use the spread of past errors to give a low and high value for each day. *Done when* you have counted how often the true value fell inside, and compared it with the rate you claimed.
3. **Use real data (3 hours).** Take a daily public dataset, or your own step counts, and repeat the backtest. *Done when* you can state which method you would use, at which horizon, and how sure you are.

## Check yourself

<details><summary>1. Why is a random 80/20 split wrong for a time series?</summary>

Training rows would come from after some test rows, so the model uses knowledge from the future. The score will be better than what you get in real use.
</details>

<details><summary>2. Daily sales are often zero for a slow item. Why not report MAPE?</summary>

The percentage error divides by the actual value, which is zero. Use MAE or a scaled error such as MASE.
</details>

<details><summary>3. A model has MASE 1.3 on a weekly series scaled by the seasonal naive method. What does it mean?</summary>

Its average miss is 30% larger than the typical seasonal naive miss on the training data. It is probably not worth using in its current form.
</details>

<details><summary>4. What happens to Holt-Winters when alpha is close to 1?</summary>

The level follows the latest value closely and reacts to every bit of noise.
</details>

<details><summary>5. Your forecast is accurate on average but the shop still runs out on Saturdays. What would you check?</summary>

Errors by weekday, whether past Saturday sales were capped by stock, and whether the order uses the middle of the forecast when it should use a higher point of the range.
</details>

## Watch and read

- [Forecasting: Principles and Practice, third edition](https://otexts.com/fpp3/), Rob Hyndman and George Athanasopoulos. A free textbook, and the best next step. Examples are in R.
- [FPP3: time series cross-validation](https://otexts.com/fpp3/tscv.html). The rolling-origin idea in a page.
- [TimesFM repository](https://github.com/google-research/timesfm). A foundation model you can read and try.
- [Chronos repository](https://github.com/amazon-science/chronos-forecasting). Another family, with examples.

## Sources

Checked December 2026.

- [FPP3: simple forecasting methods](https://otexts.com/fpp3/simple-methods.html)
- [FPP3: evaluating point forecast accuracy](https://otexts.com/fpp3/accuracy.html)
- [FPP3: time series cross-validation](https://otexts.com/fpp3/tscv.html)
- [FPP3: Holt-Winters' seasonal method](https://otexts.com/fpp3/holt-winters.html)
- [FPP3: ARIMA models](https://otexts.com/fpp3/arima.html)
- [FPP3: stationarity and differencing](https://otexts.com/fpp3/stationarity.html)
- [FPP3: prediction intervals](https://otexts.com/fpp3/prediction-intervals.html)
- [A decoder-only foundation model for time-series forecasting](https://arxiv.org/abs/2310.10688) (the TimesFM paper, 2023)
- [TimesFM on GitHub](https://github.com/google-research/timesfm) (version 3.0 and licence)
- [Chronos on GitHub](https://github.com/amazon-science/chronos-forecasting) (Chronos-3)

_Last reviewed: 2026-12_
