from abc import abstractmethod, ABC
import pandas as pd

class BaseStrategy(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def generate_signal(self, df: pd.DataFrame, has_position):
        """
        All strategies must implement this method.
        Should return 'ENTRY_SHORT or ENTRY_LONG', 'HOLD'
        or 'EXIT_LONG' or 'EXIT_SHORT'
        """
        pass
