from abc import ABC, abstractmethod
from enum import Enum
from typing import Any, Dict


class Card(ABC):
    """Representation of a base card

    Attributs
    ---------
    name : str
        The card's name
    cost : int
        The card's cost in mana
    rarity : Card.Rarity
        The card's rarity

    Methods
    -------
    get_card_info() -> Dict[str, Any]
        Returns the card informations
    is_playable(available_mana) -> bool
        Returns if the card is playable regarding to the available mana
    play(game_state) -> Dict[str, Any]
        Play the card
    """

    class Rarity(Enum):
        """The rarity types"""

        COMMON = "Common"
        UNCOMMON = "Uncommon"
        RARE = "Rare"
        LEGENDARY = "Legendary"

    def __init__(self, name: str, cost: int, rarity: "Card.Rarity") -> None:
        """
        Parameters
        ----------
        name : str
            The card's name
        cost : int
            The card's cost in mana
        rarity : Card.Rarity
            The card's rarity

        Raises
        ------
        ValueError
            if cost is negative
        """

        if cost < 0:
            raise ValueError("Cost must be a positive number")
        self.name: str = name
        self.cost: int = cost
        self.rarity: Card.Rarity = rarity

    def get_card_info(self) -> Dict[str, Any]:
        """Returns the card informations

        Returns
        -------
        Dict[str, Any]
            The card informations
        """

        return {
            "name": self.name,
            "cost": self.cost,
            "rarity": self.rarity.value
        }

    def is_playable(self, available_mana: int) -> bool:
        """Returns if the card is playable regarding to the available mana

        Parameters
        ----------
        available_mana : int
            The amount of available mana

        Returns
        -------
        bool
            True if the card is playable, False otherwise
        """

        return available_mana >= self.cost

    @abstractmethod
    def play(self, game_state: Dict[str, Any]) -> Dict[str, Any]:
        """Play the card

        Parameters
        ----------
        game_state : Dict[str, Any]
            The state of the game

        Returns
        -------
        Dict[str, Any]
            Informations about the action
        """

        ...
