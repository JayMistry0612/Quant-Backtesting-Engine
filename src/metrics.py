import numpy as np

def win_rate(pnl):
    if not pnl:
        return 0
    wins = [p for p in pnl if p > 0]
    return len(wins) / len(pnl)

def max_drawdown(equity_curve):
    equity = np.array(equity_curve)
    peak = np.maximum.accumulate(equity)
    drawdown = (equity - peak) / peak
    return drawdown.min()

def sharpe_ratio(equity_curve):
    returns = np.diff(equity_curve) / equity_curve[:-1]
    if np.std(returns) == 0:
        return 0
    return (np.mean(returns) / np.std(returns)) * np.sqrt(252)