from alpaca.data import TimeFrame

from datetime import datetime, timedelta, timezone

from Strategies.strategies_implementation import EmaRsiCross
from api.alpaca_crypto_client import AlpacaCryptoClient
from api.alpaca_trading_client import AlpacaTradingClient


if __name__ == "__main__":
    API_KEY = ""
    API_SECRET = ""
    SYMBOL = "BTC/USD"
    crypto_data_client = AlpacaCryptoClient()
    trading_client = AlpacaTradingClient(API_KEY, API_SECRET)

    #Diese Werte bei der Strategie wurden so gewählt zwecks Testing, damit man was sehen kann...
    #Man kann diese natürlich anpassen
    strategy = EmaRsiCross(ema_fast_len=9, ema_slow_len=21, rsi_len=14, rsi_upper=85, rsi_lower=15)
    start_date = datetime.now(timezone.utc) - timedelta(minutes=300)
    end_date = datetime.now(timezone.utc)

    df = crypto_data_client.get_crypto_bars(SYMBOL, start_date, end_date, TimeFrame.Minute) #auch hier, statt Minuten, vll Tage oder Stunden

    if df is not None and not df.empty:
        pos = None # Variable steht für position, die wir in alpaca haben
        side = None # long oder short
        try:
            pos = trading_client.get_specific_position(SYMBOL.replace("/", ""))
            side = pos["side"].lower()
        except Exception:
            side = None

        signal = strategy.generate_signal(df, side)
        if signal == "ENTRY_LONG" and not side:
            print(f"Öffne long Position für {SYMBOL}")
            trading_client.place_order(type="market", symbol=SYMBOL, side="buy", time_in_force="gtc", notional="100")
        elif signal == "EXIT_LONG" and side == "long":
            print(f"Schließe long Position für {SYMBOL}")
            trading_client.close_position(SYMBOL.replace("/", ""))
        elif signal == "ENTRY_SHORT" and not side:
            print(f"Öffne short Position für {SYMBOL}")
            trading_client.place_order(type="market", symbol=SYMBOL, side="sell", time_in_force="gtc", notional="100")
        elif signal == "EXIT_SHORT" and side == "short":
            print(f"Schließe short Position für {SYMBOL}")
            trading_client.close_position(SYMBOL.replace("/", ""))
        elif signal == "HOLD":
            print("Es wird keine Position geschlossen/geöffnet")
    else:
        print("Keine Daten empfangen.")
