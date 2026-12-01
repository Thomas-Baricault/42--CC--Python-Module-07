from abc import ABC, abstractmethod
from typing import Dict, List


class GameStrategy(ABC):
    """The base class for game strategies

    Methods
    -------
    get_strategy_name() -> str
        Returns the strategy name
    execute_turn(hand) -> Dict
        Returns the actions to do based on a specific hand
    prioritize_targets(available_targets) -> List
        Returns targets sorted in descending order of priority
    """

    @abstractmethod
    def get_strategy_name(self) -> str:
        """Returns the strategy name

        Returns
        -------
        str
            The strategy name
        """

        ...

    @abstractmethod
    def execute_turn(self, hand: List) -> Dict:
        """Returns the actions to do based on a specific hand

        Parameters
        ----------
        hand : List
            The hand

        Returns
        -------
        Dict
            The actions to do
        """

        ...

    @abstractmethod
    def prioritize_targets(self, available_targets: List) -> List:
        """Returns targets sorted in descending order of priority

        Parameters
        ----------
        available_targets : List
            The available targets

        Returns
        -------
        List
            The sorted targets
        """

        ...
