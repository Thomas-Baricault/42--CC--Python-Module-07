from typing import Any, Dict
from .Card import Card


class CreatureCard(Card):
    """Representation of a creature card

    Attributs
    ---------
    attack : int
        The creature's attack power
    health : int
        The creature's health

    Methods
    -------
    get_card_info() -> Dict[str, Any]
        Returns the card informations
    play(game_state) -> Dict[str, Any]
        Play the card
    attack_target(target) -> Dict[str, Any]
        Attack a target
    """

    def __init__(self, name: str, cost: int, rarity: Card.Rarity, attack: int,
                 health: int) -> None:
        """
        Parameters
        ----------
        name : str
            The card's name
        cost : int
            The card's cost in mana
        rarity : Card.Rarity
            The card's rarity
        attack : int
            The creature's attack power
        health : int
            The creature's health

        Raises
        ------
        ValueError
            if attack or health is negative
        """

        if attack < 0:
            raise ValueError("Attack must be a positive number")
        if health < 0:
            raise ValueError("Health must be a positive number")
        super().__init__(name, cost, rarity)
        self.attack: int = attack
        self.health: int = health

    def get_card_info(self) -> Dict[str, Any]:
        """Returns the card informations

        Returns
        -------
        Dict[str, Any]
            The card informations
        """

        info = super().get_card_info()
        info.update({
            "type": "Creature",
            "attack": self.attack,
            "health": self.health
        })
        return info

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

        game_state["mana"] -= self.cost
        return {
            "card_player": self.name,
            "mana_used": self.cost,
            "effect": "Creature summoned to battlefield"
        }

    def attack_target(self, target: str) -> Dict[str, Any]:
        """Attack a target

        Parameters
        ----------
        target : str
            The target

        Returns
        -------
        Dict[str, Any]
            Informations about the action
        """

        return {
            "attacker": self.name,
            "target": target,
            "damage_dealt": self.attack,
            "combat_resolved": True
        }
