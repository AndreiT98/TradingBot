import pandas as pd
import talib

from src.Strategies.base_strategy import BaseStrategy


class EmaRsiCross(BaseStrategy):
    def __init__(self, ema_fast_len, ema_slow_len, rsi_len, rsi_upper, rsi_lower):
        super().__init__("EMA_RSI_Cross_Strategy")
        self.ema_fast_len = ema_fast_len
        self.ema_slow_len = ema_slow_len
        self.rsi_len = rsi_len
        self.rsi_upper = rsi_upper
        self.rsi_lower = rsi_lower

    def generate_signal(self, df: pd.DataFrame, has_position: str = None):
        max_period = max(self.ema_fast_len, self.ema_slow_len, self.rsi_len + 1)
        if len(df) < max_period:
            print(f"Nicht genug Daten!")
            return "HOLD"

        close_prices = df['close'].values
        df['ema_fast'] = talib.EMA(close_prices, timeperiod=self.ema_fast_len)
        df['ema_slow'] = talib.EMA(close_prices, timeperiod=self.ema_slow_len)
        df['rsi'] = talib.RSI(close_prices, timeperiod=self.rsi_len)
        curr = df.iloc[-1]
        prev = df.iloc[-2]

        long_cross = (prev['ema_fast'] <= prev['ema_slow']) and (curr['ema_fast'] >= curr['ema_slow'])
        short_cross = (prev['ema_fast'] >= prev['ema_slow']) and (curr['ema_fast'] <= curr['ema_slow'])

        if not has_position:
            if long_cross and curr['rsi'] < self.rsi_lower:
                return "ENTRY_LONG"
            if short_cross and curr['rsi'] > self.rsi_upper:
                return "ENTRY_SHORT"
        elif has_position == 'long':
            if short_cross or curr['rsi'] > self.rsi_upper:
                return "EXIT_LONG"
        elif has_position == 'short':
            if long_cross or curr['rsi'] < self.rsi_lower:
                return "EXIT_SHORT"
        return "HOLD"