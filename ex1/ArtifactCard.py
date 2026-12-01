from typing import Any, Dict
from ex0.Card import Card


class ArtifactCard(Card):
    """Representation of an artifact card

    Attributs
    ---------
    durability : int
        The artifact's durability
    effect : str
        The artifact's effect

    Methods
    -------
    get_card_info() -> Dict[str, Any]
        Returns the card informations
    play(game_state) -> Dict[str, Any]
        Play the card
    """

    def __init__(self, name: str, cost: int, rarity: Card.Rarity,
                 durability: int, effect: str) -> None:
        """
        Parameters
        ----------
        name : str
            The card's name
        cost : int
            The card's cost in mana
        rarity : Card.Rarity
            The card's rarity
        durability : int
            The artifact's durability
        effect : str
            The artifact's effect

        Raises
        ------
        ValueError
            if durability is negative
        """

        if durability < 0:
            raise ValueError("Durability must be a positive number")
        super().__init__(name, cost, rarity)
        self.durability: int = durability
        self.effect: str = effect

    def get_card_info(self) -> Dict[str, Any]:
        """Returns the card informations

        Returns
        -------
        Dict[str, Any]
            The card informations
        """

        info = super().get_card_info()
        info.update({
            "type": "Artifact",
            "durability": self.durability,
            "effect": self.effect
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
            "effect": self.effect
        }

    def activate_ability(self) -> Dict[str, Any]:
        """Activate the ability of the artifact

        Returns
        -------
        Dict[str, Any]
            Informations about the action
        """

        if self.durability == 0:
            return {
                "artifact": self.name,
                "status": "destroyed"
            }
        self.durability -= 1
        return {
            "artifact": self.name,
            "effect": self.effect,
            "durability": self.durability
        }
