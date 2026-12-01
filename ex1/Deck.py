from random import randint
from typing import Any, Dict, List
from ex0.Card import Card


class Deck:
    """Representation of a deck of cards

    Methods
    -------
    add_card(card) -> None
        Add a card to the deck
    remove_card(card_name) -> bool
        Remove a card from the deck
    shuffle() -> None
        Shuffle the deck
    draw_card() -> Card
        Draw a card from the deck
    get_deck_stats() -> Dict[str, Any]
        Returns the deck statistics
    """

    def __init__(self) -> None:
        self.__cards: List[Card] = []

    def add_card(self, card: Card) -> None:
        """Add a card to the deck

        Parameters
        ----------
        card : Card
            The card to add
        """

        self.__cards.append(card)

    def remove_card(self, card_name: str) -> bool:
        """Remove a card from the deck

        Parameters
        ----------
        card_name : str
            The card name

        Returns
        -------
        bool
            True if the card was removed successfully, False otherwise
        """

        for card in self.__cards:
            if card.name == card_name:
                self.__cards.remove(card)
                return True
        return False

    def shuffle(self) -> None:
        """Shuffle the deck"""

        cards: List[Card] = []
        while len(self.__cards) > 0:
            cards.append(self.__cards.pop(randint(0, len(self.__cards) - 1)))
        self.__cards = cards

    def draw_card(self) -> Card:
        """Draw a card from the deck

        Returns
        -------
        Card
            The card drawn
        """

        if len(self.__cards) == 0:
            return None
        return self.__cards.pop(0)

    def get_deck_stats(self) -> Dict[str, Any]:
        """Returns the deck statistics

        Returns
        -------
        Dict[str, Any]
            The deck statistics
        """

        stats = {
            "total_cards": 0,
            "creatures": 0,
            "spells": 0,
            "artifacts": 0,
            "avg_cost": 0
        }
        for card in self.__cards:
            info = card.get_card_info()
            stats["total_cards"] += 1
            if info["type"] == "Creature":
                stats["creatures"] += 1
            elif info["type"] == "Spell":
                stats["spells"] += 1
            elif info["type"] == "Artifact":
                stats["artifacts"] += 1
            stats["avg_cost"] += info["cost"]
        if stats["total_cards"] > 0:
            stats["avg_cost"] /= stats["total_cards"]
        return stats
