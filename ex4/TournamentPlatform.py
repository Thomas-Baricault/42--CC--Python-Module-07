from copy import copy
from typing import Any, Dict, List
from .TournamentCard import TournamentCard


class TournamentPlatform:
    """A class to manage a tournament between cards

    Methods
    -------
    register_card(card) -> str
        Register a new card in the tournament
    create_match(card1_id, card2_id) -> Dict[str, Any]
        Simulate a match between 2 cards
    get_leaderboard() -> List[TournamentCard]
        Returns the leaderboard of the tournament
    generate_tournament_report() -> Dict[str, Any]
        Returns the tournament report
    """

    def __init__(self) -> None:
        self.__matches_played: int = 0
        self.__cards: Dict[str, TournamentCard] = {}

    def register_card(self, card: TournamentCard) -> str:
        """Register a new card in the tournament

        Parameters
        ----------
        card : TournamentCard
            The card to register

        Returns
        -------
        str
            The card id in the tournament
        """

        prefix = card.name.split(' ')[-1].lower()
        n = 1
        while True:
            id = f"{prefix}_{n:03d}"
            if id not in self.__cards:
                break
            n += 1
        self.__cards[id] = card
        return id

    def create_match(self, card1_id: str, card2_id: str) -> Dict[str, Any]:
        """Simulate a match between 2 cards

        Parameters
        ----------
        card1_id : str
            The id of the first card
        card2_id : str
            The id of the second card

        Returns
        -------
        Dict[str, Any]
            informations about the result of the match
        """

        card1 = copy(self.__cards[card1_id])
        card2 = copy(self.__cards[card2_id])
        while True:
            if (card2.defend(card1.attack(card2.name)["damage"])["still_alive"]
                    is False):
                break
            if (card1.defend(card2.attack(card1.name)["damage"])["still_alive"]
                    is False):
                card1_id, card2_id = card2_id, card1_id
                break
        self.__cards[card1_id].update_wins(self.__cards[card1_id].wins + 1)
        self.__cards[card2_id].update_losses(self.__cards[card2_id].losses + 1)
        self.__matches_played += 1
        return {
            "winner": card1_id,
            "loser": card2_id,
            "winner_rating": self.__cards[card1_id].rating,
            "loser_rating": self.__cards[card2_id].rating
        }

    def get_leaderboard(self) -> List[TournamentCard]:
        """Returns the leaderboard of the tournament

        Returns
        -------
        List[TournamentCard]
            The leaderboard
        """

        return sorted(
            self.__cards.values(),
            key=lambda x: x.rating,
            reverse=True
        )

    def generate_tournament_report(self) -> Dict[str, Any]:
        """Returns the tournament report

        Returns
        -------
        Dict[str, Any]
            The tournament report
        """

        total_cards = len(self.__cards)
        if total_cards == 0:
            avg = 0
        else:
            avg = sum([
                card.rating
                for card in self.__cards.values()
            ]) / total_cards
        return {
            "total_cards": len(self.__cards),
            "matches_played": self.__matches_played,
            "avg_rating": int(avg),
            "platform_status": "active"
        }
