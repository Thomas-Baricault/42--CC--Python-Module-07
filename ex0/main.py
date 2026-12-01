#!/usr/bin/python3

from . import CreatureCard

if __name__ == "__main__":
    print()
    print("=== DataDeck Card Foundation ===")
    print()
    print("Testing Abstract Base Class Design:")
    print()

    fire_dragon = CreatureCard("Fire Dragon", 5, CreatureCard.Rarity.LEGENDARY,
                               7, 5)
    print("CreatureCard Info:")
    print(fire_dragon.get_card_info())
    print()

    game_state = {"mana": 6}
    print(f"Playing Fire Dragon with {game_state['mana']} mana available:")
    print("Playable:", fire_dragon.is_playable(game_state['mana']))
    print("Play result:", fire_dragon.play(game_state))
    print()

    goblin_warrior = CreatureCard("Goblin Warrior", 2,
                                  CreatureCard.Rarity.COMMON, 2, 1)
    print("Fire Dragon attacks Goblin Warrior:")
    print("Attack result:", fire_dragon.attack_target(goblin_warrior.name))
    print()

    game_state["mana"] = 3
    print(f"Testing insufficient mana ({game_state['mana']} available):")
    print("Playable:", fire_dragon.is_playable(game_state['mana']))
    print()

    print("Abstract pattern successfully demonstrated!")
