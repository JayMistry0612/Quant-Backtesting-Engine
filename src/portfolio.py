class Portfolio:
    def __init__(self, capital, transaction_cost):
        self.capital = capital
        self.position = 0
        self.entry_price = 0
        self.transaction_cost = transaction_cost
        self.pnl = []
        self.equity_curve = []

    def execute_trade(self, signal, current):
        if signal == 'buy' and self.position == 0:
            self.entry_price = current['Open']
            self.position = self.capital / self.entry_price

        elif signal == 'sell' and self.position != 0:
            exit_price = current['Open']

            gross = self.position * (exit_price - self.entry_price)
            cost = (
                self.transaction_cost * self.entry_price * self.position +
                self.transaction_cost * exit_price * self.position
            )

            profit = gross - cost
            self.capital += profit
            print('Entry Price:', self.entry_price, 'Exit Price:', exit_price, 'Profit:', profit)
            self.pnl.append(profit)
            self.position = 0

    def update_equity(self, current):
        if self.position != 0:
            unrealized = self.position * (current['Close'] - self.entry_price)
            equity = self.capital + unrealized
        else:
            equity = self.capital

        self.equity_curve.append(equity)

    def close_final_position(self, last_price):
        if self.position != 0:
            gross = self.position * (last_price - self.entry_price)
            cost = (
                self.transaction_cost * self.entry_price * self.position +
                self.transaction_cost * last_price * self.position
            )

            profit = gross - cost
            self.capital += profit
            self.pnl.append(profit)
            self.position = 0