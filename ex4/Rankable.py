from abc import ABC, abstractmethod
from typing import Dict


class Rankable(ABC):
    """Base class for rankable entities

    Methods
    -------
    calculate_rating() -> int
        Calculate the entity rating
    update_wins(wins) -> None
        Update the number of wins the entity has
    update_losses(losses) -> None
        Update the number of losses the entity has
    get_rank_info() -> Dict
        Returns the rank informations of the entity
    """

    @abstractmethod
    def calculate_rating(self) -> int:
        """Calculate the entity rating

        Returns
        -------
        int
            The entity rating
        """

        ...

    @abstractmethod
    def update_wins(self, wins: int) -> None:
        """Update the number of wins the entity has

        Parameters
        ----------
        wins : int
            The new number of wins
        """

        ...

    @abstractmethod
    def update_losses(self, losses: int) -> None:
        """Update the number of losses the entity has

        Parameters
        ----------
        losses : int
            The new number of losses
        """

        ...

    @abstractmethod
    def get_rank_info(self) -> Dict:
        """Returns the rank informations of the entity

        Returns
        -------
        Dict
            The entity informations
        """

        ...
