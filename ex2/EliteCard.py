from typing import Any, Dict, List
from ex0.Card import Card
from .Combatable import Combatable
from .Magical import Magical


class EliteCard(Card, Combatable, Magical):
    """Representation of an elite card which has combatable and magical
    capacities

    Attributs
    ---------
    health : int
        The elite's health
    combat_type : str
        The elite's combat type
    damage : int
        The elite's attack damage
    shield : int
        The elite's defend shield
    total_mana : int
        The elite's total mana

    Methods
    -------
    get_card_info() -> Dict[str, Any]
        Returns the card informations
    get_combat_stats() -> Dict[str, Any]
        Returns the combat statistics of the elite
    get_magic_stats() -> Dict[str, Any]
        Returns the magical statistics of the elite
    play(game_state) -> Dict[str, Any]
        Play the card
    attack(target) -> Dict[str, Any]
        Simulate an attack against a target
    defend(incoming_damage) -> Dict[str, Any]
        Simulate a defense against incoming damage
    cast_spell(spell_name, targets) -> Dict[str, Any]
        Simulate a spell cast against multiple targets
    channel_mana(amount) -> Dict[str, Any]
        Channel a quantity of mana
    """

    def __init__(self, name: str, cost: int, rarity: Card.Rarity, health: int,
                 combat_type: str, damage: int, shield: int,
                 total_mana: int) -> None:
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
            The elite's health
        combat_type : str
            The elite's combat type
        damage : int
            The elite's attack damage
        shield : int
            The elite's defend shield
        total_mana : int
            The elite's total mana

        Raises
        ------
        ValueError
            if health is less than 1 or if damage or shield or total_mana is
            negative
        """

        if health <= 0:
            raise ValueError("Health must be greater than 0")
        if damage < 0:
            raise ValueError("Damage must be a positive number")
        if shield < 0:
            raise ValueError("Shield must be a positive number")
        if total_mana < 0:
            raise ValueError("Total mana must be a positive number")
        super().__init__(name, cost, rarity)
        self.health: int = health
        self.combat_type: str = combat_type
        self.damage: int = damage
        self.shield: int = shield
        self.total_mana: int = total_mana

    def get_card_info(self) -> Dict[str, Any]:
        """Returns the card informations

        Returns
        -------
        Dict[str, Any]
            The card informations
        """

        info = super().get_card_info()
        info.update({
            "type": "Elite Card"
        })
        info.update(self.get_combat_stats())
        info.update(self.get_magic_stats())
        return info

    def get_combat_stats(self) -> Dict[str, Any]:
        """Returns the combat statistics of the elite

        Returns
        -------
        Dict[str, Any]
            The combat statistics
        """

        return {
            "health": self.health,
            "combat_type": self.combat_type,
            "damage": self.damage,
            "shield": self.shield
        }

    def get_magic_stats(self) -> Dict[str, Any]:
        """Returns the magical statistics of the elite

        Returns
        -------
        Dict[str, Any]
            The combat statistics
        """

        return {
            "total_mana": self.total_mana
        }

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
            "effect": "Elite summoned to battlefield"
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
            "damage": self.damage,
            "combat_type": self.combat_type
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

    def cast_spell(self, spell_name: str,
                   targets: List[str]) -> Dict[str, Any]:
        """Simulate a spell cast against multiple targets

        Parameters
        ----------
        spell_name : str
            The spell name
        targets : List
            The targets

        Returns
        -------
        Dict[str, Any]
            Informations about the action
        """

        return {
            "caster": self.name,
            "spell": spell_name,
            "targets": targets,
            "mana_used": self.cost
        }

    def channel_mana(self, amount: int) -> Dict[str, Any]:
        """Channel a quantity of mana

        Parameters
        ----------
        amount : int
            The amount of mana to channel

        Returns
        -------
        Dict[str, Any]
            Informations about the action
        """

        self.total_mana += amount
        return {
            "channeled": amount,
            "total_mana": self.total_mana
        }
