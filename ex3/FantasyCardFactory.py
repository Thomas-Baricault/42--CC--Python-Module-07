from copy import copy
from random import randint
from typing import Dict, List
from ex0 import Card, CreatureCard
from ex1 import ArtifactCard, SpellCard
from .CardFactory import CardFactory


class FantasyCardFactory(CardFactory):
    """Representation of a card factory with a fantasy card theme

    Methods
    -------
    get_factory_name() -> str
        Returns the factory name
    get_supported_types() -> Dict[str, List[str]]
        Returns the supported card types
    create_creature(name_or_power) -> CreatureCard
        Create a creature card from its name or power
    create_spell(name_or_power) -> SpellCard
        Create a spell card from its name or power
    create_artifact(name_or_power) -> ArtifactCard
        Create an artifact card from its name or power
    create_themed_deck(size) -> Dict[str, Card]
        Create a themed deck based on the supported types
    """

    __cards: Dict[str, Card] = {
        "dragon": CreatureCard(
            "Fire Dragon",
            5,
            Card.Rarity.LEGENDARY,
            7,
            5
        ),
        "goblin": CreatureCard(
            "Goblin Warrior",
            2,
            CreatureCard.Rarity.COMMON,
            2,
            1
        ),
        "lightning_bolt": SpellCard(
            "Lightning Bolt",
            3,
            Card.Rarity.COMMON,
            SpellCard.EffectType.DAMAGE
        ),
        "mana_ring": ArtifactCard(
            "Mana Ring",
            2,
            Card.Rarity.COMMON,
            5,
            "Permanent: +1 mana per turn"
        )
    }

    def get_factory_name(self) -> str:
        """Returns the factory name

        Returns
        -------
        str
            The factory name
        """

        return "FantasyCardFactory"

    def get_supported_types(self) -> Dict[str, List[str]]:
        """Returns the supported card types

        Returns
        -------
        Dict[str, List[str]]
            The supported card types
        """

        supported = {
            "creatures": [],
            "spells": [],
            "artifacts": []
        }
        for id, card in FantasyCardFactory.__cards.items():
            supported[card.get_card_info()["type"].lower() + 's'].append(id)
        return supported

    def create_creature(self, name_or_power: str) -> CreatureCard:
        """Create a creature card from its name or power

        Parameters
        ----------
        name_or_power : str
            The name or power of the card

        Returns
        -------
        CreatureCard
            The created card
        """

        return copy(self.__get_card("creatures", name_or_power))

    def create_spell(self, name_or_power: str) -> SpellCard:
        """Create a spell card from its name or power

        Parameters
        ----------
        name_or_power : str
            The name or power of the card

        Returns
        -------
        SpellCard
            The created card
        """

        return copy(self.__get_card("spells", name_or_power))

    def create_artifact(self, name_or_power: str) -> ArtifactCard:
        """Create an artifact card from its name or power

        Parameters
        ----------
        name_or_power : str
            The name or power of the card

        Returns
        -------
        ArtifactCard
            The created card
        """

        return copy(self.__get_card("artifacts", name_or_power))

    def create_themed_deck(self, size: int) -> Dict[str, Card]:
        """Create a themed deck based on the supported types

        Parameters
        ----------
        size : int
            The size of the deck

        Returns
        -------
        Dict[str, Card]
            The created deck
        """

        set = list(FantasyCardFactory.__cards.keys())
        deck: Dict[str, Card] = {}
        for _ in range(size):
            if len(set) == 0:
                break
            id = set.pop(randint(0, len(set) - 1))
            for creator in (
                self.create_creature,
                self.create_spell,
                self.create_artifact
            ):
                deck[id] = creator(id)
                if deck[id] is not None:
                    break
        return deck

    def __get_card(self, type: str, id: str) -> Card:
        set = self.get_supported_types()[type]
        if id in set:
            return FantasyCardFactory.__cards[id]
        return None
