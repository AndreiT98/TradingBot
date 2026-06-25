from src.Strategies.base_strategy import BaseStrategy
from src.api.crypto_data import CryptoData
import pandas as pd


class EmaRsiStrategy(BaseStrategy):
    #class is deprecated, dont think its needed no more
    def __init__(
            self,
            bars_list: list[CryptoData],
            ema_short: int,
            ema_long: int,
            rsi_period: int,
            rsi_overbought: float,
            rsi_oversold: float,

    ):
        self.bars_list = bars_list
        self.ema_short = ema_short
        self.ema_long = ema_long
        self.rsi_period = 14
        rsi_overbought: float = 70.0,
        rsi_oversold: float = 30.0,

        self.create_dataframe_from_bars()


    def create_dataframe_from_bars(self) -> None:
        self.bars_df = pd.DataFrame([vars(bar) for bar in self.bars_list])

    def add_ema(self) -> None:
        self.bars_df[f"ema_{self.ema_short}"] = (
            self.bars_df["close"].ewm(span=self.ema_short, adjust=False).mean()
        )
        self.bars_df[f"ema_{self.ema_long}"] = (
            self.bars_df["close"].ewm(span=self.ema_long, adjust=False).mean()
        )

    def _add_rsi(self) -> None:
        delta = self.bars_df.diff()
        gain = delta.clip(lower=0)
        loss = -delta.clip(upper=0)

        avg_gain = gain.rolling(self.rsi_period).mean()
        avg_loss = loss.rolling(self.rsi_period).mean()

        rs = avg_gain / avg_loss
        self.bars_df["rsi"] = 100 - (100 / (1 + rs))

