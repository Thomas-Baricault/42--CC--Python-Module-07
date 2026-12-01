from abc import ABC, abstractmethod
from typing import Dict
from ex0.Card import Card


class CardFactory(ABC):
    """Base class for card factories

    Methods
    -------
    get_factory_name() -> str
        Returns the factory name
    get_supported_types() -> Dict
        Returns the supported card types
    create_creature(name_or_power) -> Card
        Create a creature card from its name or power
    create_spell(name_or_power) -> Card
        Create a spell card from its name or power
    create_artifact(name_or_power) -> Card
        Create an artifact card from its name or power
    create_themed_deck(size) -> Dict
        Create a themed deck based on the supported types
    """

    @abstractmethod
    def get_factory_name(self) -> str:
        """Returns the factory name

        Returns
        -------
        str
            The factory name
        """

        ...

    @abstractmethod
    def get_supported_types(self) -> Dict:
        """Returns the supported card types

        Returns
        -------
        Dict
            The supported card types
        """

        ...

    @abstractmethod
    def create_creature(self, name_or_power: str) -> Card:
        """Create a creature card from its name or power

        Parameters
        ----------
        name_or_power : str
            The name or power of the card

        Returns
        -------
        Card
            The created card
        """

        ...

    @abstractmethod
    def create_spell(self, name_or_power: str) -> Card:
        """Create a spell card from its name or power

        Parameters
        ----------
        name_or_power : str
            The name or power of the card

        Returns
        -------
        Card
            The created card
        """

        ...

    @abstractmethod
    def create_artifact(self, name_or_power: str) -> Card:
        """Create an artifact card from its name or power

        Parameters
        ----------
        name_or_power : str
            The name or power of the card

        Returns
        -------
        Card
            The created card
        """

        ...

    @abstractmethod
    def create_themed_deck(self, size: int) -> Dict:
        """Create a themed deck based on the supported types

        Parameters
        ----------
        size : int
            The size of the deck

        Returns
        -------
        Dict
            The created deck
        """

        ...
