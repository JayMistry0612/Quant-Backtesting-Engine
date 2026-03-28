# 📈 Quant Backtesting Engine

## Overview

A modular backtesting engine that simulates trading strategies on historical data with realistic execution assumptions and performance metrics.

---

## Features

* Event-based simulation using historical data
* Moving Average Crossover strategy
* Realistic execution:

  * Signal at (t-1)
  * Execution at (t) open
* Capital-based position sizing
* Transaction cost modeling
* Performance metrics:

  * Sharpe Ratio
  * Max Drawdown
  * Win Rate
* Equity curve tracking

---

## Tech Stack

* Python
* Pandas, NumPy
* Matplotlib

---

## Project Structure

```
src/
  strategy.py
  portfolio.py
  metrics.py
  config.py
main.py
data/
```

---

## What I Learned

* Backtesting methodology and pitfalls
* Avoiding lookahead bias
* Trade execution modeling
* Risk metrics and evaluation
* Importance of equity curve over raw PnL

---

## Key Insights

* Strategy logic is simple; execution correctness is hard
* Small mistakes (timing, cost, position sizing) distort results
* Backtesting must reflect real market constraints

---

## Future Improvements

* Multi-strategy support
* Parameter optimization
* Advanced slippage modeling
