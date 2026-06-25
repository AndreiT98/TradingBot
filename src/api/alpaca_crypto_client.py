from alpaca.data import CryptoBarsRequest
from alpaca.data.historical import CryptoHistoricalDataClient
from alpaca.data.timeframe import TimeFrame
import datetime

from src.Strategies.strategies_implementation import EmaRsiCross
from src.api.alpaca_trading_client import AlpacaTradingClient
from src.api.crypto_data import CryptoData


class AlpacaCryptoClient:
    #here we dont need api key and secret, the data is also limited from what ive seen tough
    def __init__(self):
        self.client = CryptoHistoricalDataClient()

    def get_crypto_bars(self, symbol: str, start_date: datetime, end_date: datetime, timeframe: TimeFrame):
        params = CryptoBarsRequest(
                        symbol_or_symbols=symbol,
                        timeframe=timeframe,
                        start=start_date,
                        end=end_date
                 )
        try:
            response = self.client.get_crypto_bars(params)
            print("succesfully retrieved Crypto data!")
            dataframe = response.df.reset_index()
            return dataframe

            # some old logic.. not sure right now if i need it anymore or not
            # bars = response.df.reset_index().to_dict(orient="records")
            # bars_list = [CryptoData(**bar) for bar in bars]
            # return bars_list
        except Exception as e:
            print(e)

    # not sure if we need more methods/api endpoints?? gotta discuss with colleagues