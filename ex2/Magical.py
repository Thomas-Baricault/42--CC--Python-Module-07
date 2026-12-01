from abc import ABC, abstractmethod
from typing import Dict, List


class Magical(ABC):
    """Base class for magical entities

    Methods
    -------
    get_magic_stats() -> Dict
        Returns the magical statistics of the entity
    cast_spell(spell_name, targets) -> Dict
        Simulate a spell cast against multiple targets
    channel_mana(amount) -> Dict
        Channel a quantity of mana
    """

    @abstractmethod
    def get_magic_stats(self) -> Dict:
        """Returns the magical statistics of the entity

        Returns
        -------
        Dict
            The combat statistics
        """

        ...

    @abstractmethod
    def cast_spell(self, spell_name: str, targets: List) -> Dict:
        """Simulate a spell cast against multiple targets

        Parameters
        ----------
        spell_name : str
            The spell name
        targets : List
            The targets

        Returns
        -------
        Dict
            Informations about the action
        """

        ...

    @abstractmethod
    def channel_mana(self, amount: int) -> Dict:
        """Channel a quantity of mana

        Parameters
        ----------
        amount : int
            The amount of mana to channel

        Returns
        -------
        Dict
            Informations about the action
        """

        ...
