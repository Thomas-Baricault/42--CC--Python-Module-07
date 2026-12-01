from typing import Any, Dict
from ex0 import Card
from ex2 import Combatable
from .Rankable import Rankable


class TournamentCard(Card, Combatable, Rankable):
    """Representation of a tournament card

    Attributs
    ---------
    health : int
        The card's health
    damage : int
        The card's attack damage
    shield : int
        The card's defend shield
    wins : int
        The number of wins the card has
    losses : int
        The number of losses the card has
    rating : int
        The curent card rating

    Methods
    -------
    get_card_info() -> Dict[str, Any]
        Returns the card informations
    get_combat_stats() -> Dict[str, Any]
        Returns the combat statistics of the card
    get_rank_info() -> Dict[str, Any]:
        Returns the rank informations of the entity
    play(game_state) -> Dict[str, Any]
        Play the card
    attack(target) -> Dict[str, Any]
        Simulate an attack against a target
    defend(incoming_damage) -> Dict[str, Any]
        Simulate a defense against incoming damage
    calculate_rating() -> int
        Calculate the entity rating
    update_wins(wins) -> None
        Update the number of wins the entity has
    update_losses(losses) -> None
        Update the number of losses the entity has
    get_tournament_state() -> Dict[str, Any]
        Returns the tournament state of the card
    """

    def __init__(self, name: str, cost: int, rarity: Card.Rarity, health: int,
                 damage: int, shield: int) -> None:
        """
        Parameters
        ----------
        name : str
            The card's name
        cost : int
            The card's cost in mana
        rarity : Card.Rarity
            The card's rarity
        health : int
            The card's health
        damage : int
            The card's attack damage
        shield : int
            The card's defend shield

        Raises
        ------
        ValueError
            if health is less than 1 or if damage or shield is negative
        """

        if health <= 0:
            raise ValueError("Health must be greater than 0")
        if damage < 0:
            raise ValueError("Damage must be a positive number")
        if shield < 0:
            raise ValueError("Shield must be a positive number")
        super().__init__(name, cost, rarity)
        self.health: int = health
        self.damage: int = damage
        self.shield: int = shield
        self.wins: int = 0
        self.losses: int = 0
        self.rating: int = self.calculate_rating()

    def get_card_info(self) -> Dict[str, Any]:
        """Returns the card informations

        Returns
        -------
        Dict[str, Any]
            The card informations
        """

        info = super().get_card_info()
        info.update({
            "type": "Tournament",
            "rating": self.rating,
            "wins": self.wins,
            "losses": self.losses
        })
        info.update(self.get_combat_stats())
        info.update(self.get_rank_info())
        return info

    def get_combat_stats(self) -> Dict[str, Any]:
        """Returns the combat statistics of the card

        Returns
        -------
        Dict[str, Any]
            The combat statistics
        """

        return {
            "health": self.health,
            "damage": self.damage,
            "shield": self.shield
        }

    def get_rank_info(self) -> Dict[str, Any]:
        """Returns the rank informations of the card

        Returns
        -------
        Dict[str, Any]
            The card informations
        """

        return {
            "rating": self.rating,
            "wins": self.wins,
            "losses": self.losses
        }

    def play(self, game_state: Dict) -> Dict[str, Any]:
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

        game_state["mana"] -= self.cost
        return {
            "card_player": self.name,
            "mana_used": self.cost,
            "effect": "Tournament card summoned to battlefield"
        }

    def attack(self, target: str) -> Dict[str, Any]:
        """Simulate an attack against a target

        Parameters
        ----------
        target : str
            The target to attack

        Returns
        -------
        Dict
            Informations about the action
        """

        return {
            "attacker": self.name,
            "target": target,
            "damage": self.damage
        }

    def defend(self, incoming_damage: int) -> Dict[str, Any]:
        """Simulate a defense against incoming damage

        Parameters
        ----------
        incoming_damage : int
            The incoming damage

        Returns
        -------
        Dict[str, Any]
            Informations about the action
        """

        taken = max(0, incoming_damage - self.shield)
        self.health = max(0, self.health - taken)
        return {
            "defender": self.name,
            "damage_taken": taken,
            "damage_blocked": min(self.shield, incoming_damage),
            "still_alive": self.health > 0
        }

    def calculate_rating(self) -> int:
        """Calculate the card rating

        Returns
        -------
        int
            The card rating
        """

        rarities = [
            Card.Rarity.COMMON,
            Card.Rarity.UNCOMMON,
            Card.Rarity.RARE,
            Card.Rarity.LEGENDARY
        ]
        return max(
            0,
            1000 +
            50 * (rarities.index(self.rarity) + 1) +
            16 * (self.wins - self.losses)
        )

    def update_wins(self, wins: int) -> None:
        """Update the number of wins the card has

        Parameters
        ----------
        wins : int
            The new number of wins
        """

        self.wins = wins
        self.rating = self.calculate_rating()

    def update_losses(self, losses: int) -> None:
        """Update the number of losses the card has

        Parameters
        ----------
        losses : int
            The new number of losses
        """

        self.losses = losses
        self.rating = self.calculate_rating()

    def get_tournament_state(self) -> Dict[str, Any]:
        """Returns the tournament state of the card

        Returns
        -------
        Dict[str, Any]
            The card informations
        """

        return self.get_rank_info()
