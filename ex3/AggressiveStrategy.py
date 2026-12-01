from typing import Any, Dict, List
from ex0 import Card, CreatureCard
from .GameStrategy import GameStrategy


class AggressiveStrategy(GameStrategy):
    """Representation of an agressive strategy

    Methods
    -------
    get_strategy_name() -> str
        Returns the strategy name
    execute_turn(hand) -> Dict[str, Any]
        Returns the actions to do based on a specific hand
    prioritize_targets(available_targets) -> List[str]
        Returns targets sorted in descending order of priority
    """

    def get_strategy_name(self) -> str:
        """Returns the strategy name

        Returns
        -------
        str
            The strategy name
        """

        return "AggressiveStrategy"

    def execute_turn(self, hand: List[Card]) -> Dict[str, Any]:
        """Returns the actions to do based on a specific hand

        Parameters
        ----------
        hand : List[Card]
            The hand

        Returns
        -------
        Dict[str, Any]
            The actions to do
        """

        actions: Dict[str, Any] = {
            "cards_played": [],
            "mana_used": 0,
            "targets_attacked": set(),
            "damage_dealt": 0
        }
        for _ in range(2):
            to_play: Card = None
            for card in hand:
                if to_play is None or card.cost < to_play.cost:
                    to_play = card
            if to_play is not None:
                actions["cards_played"].append(to_play)
                actions["mana_used"] += to_play.cost
                hand.remove(to_play)
        to_play: CreatureCard = None
        for card in actions["cards_played"]:
            if (
                isinstance(card, CreatureCard) and
                (to_play is None or card.attack > to_play.attack)
            ):
                to_play = card
        if to_play is not None:
            infos = to_play.attack_target(self.prioritize_targets([
                "Enemy Player"
            ])[0])
            actions["targets_attacked"].add(infos["target"])
            actions["damage_dealt"] += infos["damage_dealt"]
        actions["cards_played"] = [
            card.name
            for card in actions["cards_played"]
        ]
        actions["targets_attacked"] = list(actions["targets_attacked"])
        return actions

    def prioritize_targets(self, available_targets: List[str]) -> List[str]:
        """Returns targets sorted in descending order of priority

        Parameters
        ----------
        available_targets : List[str]
            The available targets

        Returns
        -------
        List[str]
            The sorted targets
        """

        return sorted(
            available_targets,
            key=lambda x: x != "Enemy Player"
        )
