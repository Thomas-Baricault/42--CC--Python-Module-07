from copy import copy
from random import choice, randint
from typing import Any, Dict, List
from ex0 import Card
from .CardFactory import CardFactory
from .GameStrategy import GameStrategy


class GameEngine:
    """A class that can simulate a card game

    Static Methods
    --------------
    configure_engine(factory, strategy) -> None
        Configure the engine
    simulate_turn() -> None
        Simulate a game turn
    get_engine_status() -> Dict[str, Any]
        Returns the actual game status
    """

    __turns: int = 0
    __factory: CardFactory = None
    __strategy: GameStrategy = None
    __hand: List[Card] = []
    __total_damage: int = 0
    __cards_created: int = 0

    @staticmethod
    def configure_engine(factory: CardFactory, strategy: GameStrategy) -> None:
        """Configure the engine

        Parameters
        ----------
        factory : CardFactory
            The card factory used to generate the cards
        strategy : GameStrategy
            The strategy used by the autoplayer
        """

        deck = factory.create_themed_deck(randint(3, 10))
        GameEngine.__turns = 0
        GameEngine.__factory = factory
        GameEngine.__strategy = strategy
        GameEngine.__hand = [
            copy(deck[choice(list(deck.keys()))])
            for _ in range(randint(3, 5))
        ]
        GameEngine.__total_damage = 0
        GameEngine.__cards_created = len(GameEngine.__hand)
        print("Factory:", GameEngine.__factory.get_factory_name())
        print("Strategy:", GameEngine.__strategy.get_strategy_name())
        print("Available types:", GameEngine.__factory.get_supported_types())

    @staticmethod
    def simulate_turn() -> None:
        """Simulate a game turn"""

        data = [card.get_card_info() for card in GameEngine.__hand]
        data = [f"{card['name']} ({card['cost']})" for card in data]
        print(f"Hand: [{', '.join(data)}]")
        print()
        print("Turn execution:")
        print("Strategy:", GameEngine.__strategy.get_strategy_name())
        actions = GameEngine.__strategy.execute_turn(GameEngine.__hand)
        print("Actions:", actions)
        GameEngine.__total_damage += actions["damage_dealt"]

    @staticmethod
    def get_engine_status() -> Dict[str, Any]:
        """Returns the actual game status

        Returns
        Dict[str, Any]
            The game status
        """

        return {
            "turns_simulated": GameEngine.__turns,
            "strategy_used": GameEngine.__strategy.get_strategy_name(),
            "total_damage": GameEngine.__total_damage,
            "cards_created": GameEngine.__cards_created
        }
