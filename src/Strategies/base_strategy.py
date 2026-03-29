class BaseStrategy():
    def prepare_dataframe(self):
        """indikatoren, spalten, etc.."""
        raise NotImplementedError()

    def calculate_signals(self):
        raise NotImplementedError()
