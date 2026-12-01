from enum import Enum
from random import randint
from typing import Any, Dict, List
from ex0.Card import Card


class SpellCard(Card):
    """Representation of a spell card

    Attributs
    ---------
    effect_type : SpellCard.EffectType
        The spell effect type

    Methods
    -------
    get_card_info() -> Dict[str, Any]
        Returns the card informations
    play(game_state) -> Dict[str, Any]
        Play the card
    resolve_effects(targets) -> Dict[str, Any]
        Resolve the spell effect
    """

    class EffectType(Enum):
        """The spell effect types"""

        DAMAGE = "damage"
        HEAL = "heal"
        BUFF = "buff"
        DEBUFF = "debuff"

    def __init__(self, name: str, cost: int, rarity: Card.Rarity,
                 effect_type: "SpellCard.EffectType") -> None:
        """
        Parameters
        ----------
        name : str
            The card's name
        cost : int
            The card's cost in mana
        rarity : Card.Rarity
            The card's rarity
        effect_type : SpellCard.EffectType
            The spell effect type
        """

        super().__init__(name, cost, rarity)
        self.effect_type: SpellCard.EffectType = effect_type

    def get_card_info(self) -> Dict[str, Any]:
        """Returns the card informations

        Returns
        -------
        Dict[str, Any]
            The card informations
        """

        info = super().get_card_info()
        info.update({
            "type": "Spell",
            "effect_type": self.effect_type.value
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
            "effect": self.resolve_effects([])["effect"]
        }

    def resolve_effects(self, targets: List[str]) -> Dict[str, Any]:
        """Resolve the spell effect

        Parameters
        ----------
        targets : List[str]
            The targets of the spell

        Returns
        -------
        Dict[str, Any]
            Informations about the action
        """

        n = randint(1, 3)
        if self.effect_type == SpellCard.EffectType.DAMAGE:
            effect = f"Deal {n} damage to target"
        elif self.effect_type == SpellCard.EffectType.HEAL:
            effect = f"Restore {n} health to target"
        elif self.effect_type == SpellCard.EffectType.BUFF:
            effect = f"Target gains {n} attack"
        elif self.effect_type == SpellCard.EffectType.DEBUFF:
            effect = f"Target loses {n} attack"
        return {
            "spell": self.name,
            "targets": targets,
            "effect": effect
        }
