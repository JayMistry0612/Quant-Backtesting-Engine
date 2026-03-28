import pandas as pd
import matplotlib.pyplot as plt

from src.strategy import generate_signal
from src.portfolio import Portfolio
from src.metrics import sharpe_ratio, max_drawdown, win_rate
from src.config import INITIAL_CAPITAL, TRANSACTION_COST


def main():
    data = pd.read_parquet("data/lt_data.parquet")

    portfolio = Portfolio(INITIAL_CAPITAL, TRANSACTION_COST)

    for i in range(2, len(data)):
        current = data.iloc[i]
        prev = data.iloc[i-1]
        prev_prev = data.iloc[i-2]

        signal = generate_signal(prev, prev_prev)
        portfolio.execute_trade(signal, current)
        portfolio.update_equity(current)

    portfolio.close_final_position(data.iloc[-1]['Close'])

    print("Sharpe Ratio:", sharpe_ratio(portfolio.equity_curve))
    print("Max Drawdown:", max_drawdown(portfolio.equity_curve))
    print("Total PnL:", sum(portfolio.pnl))
    print("Average PnL:", sum(portfolio.pnl)/len(portfolio.pnl) if portfolio.pnl else 0)
    print("Trades:", len(portfolio.pnl))
    print("Win Rate:", win_rate(portfolio.pnl))

    plt.plot(portfolio.equity_curve)
    plt.title("Equity Curve")
    plt.show()


if __name__ == "__main__":
    main()