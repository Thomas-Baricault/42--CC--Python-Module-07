from abc import ABC, abstractmethod
from typing import Dict


class Combatable(ABC):
    """Base class for combatable entities

    Methods
    -------
    get_combat_stats() -> Dict
        Returns the combat statistics of the entity
    attack(target) -> Dict
        Simulate an attack against a target
    defend(incoming_damage) -> Dict
        Simulate a defense against incoming damage
    """

    @abstractmethod
    def get_combat_stats(self) -> Dict:
        """Returns the combat statistics of the entity

        Returns
        -------
        Dict
            The combat statistics
        """

        ...

    @abstractmethod
    def attack(self, target: str) -> Dict:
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

        ...

    @abstractmethod
    def defend(self, incoming_damage: int) -> Dict:
        """Simulate a defense against incoming damage

        Parameters
        ----------
        incoming_damage : int
            The incoming damage

        Returns
        -------
        Dict
            Informations about the action
        """

        ...
