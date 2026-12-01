#!/usr/bin/python3

from . import EliteCard

if __name__ == "__main__":
    print()
    print("=== DataDeck Ability System ===")
    print()

    print("EliteCard capabilities:")
    print("- Card:", [
        "play",
        "get_card_info",
        "is_playable"
    ])
    print("- Combatable:", [
        "attack",
        "defend",
        "get_combat_stats"
    ])
    print("- Magical:", [
        "cast_spell",
        "channel_mana",
        "get_magic_stats"
    ])
    print()

    arcane_warrior = EliteCard("Arcane Warrior", 4, EliteCard.Rarity.LEGENDARY,
                               5, "melee", 5, 3, 4)
    info = arcane_warrior.get_card_info()

    print(f"Playing {info['name']} ({info['type']}):")
    print()

    print("Combat phase:")
    print("Attack result:", arcane_warrior.attack('Enemy'))
    print("Defense result:", arcane_warrior.defend(5))
    print()

    print("Magic phase:")
    print("Spell cast:", arcane_warrior.cast_spell("Fireball",
                                                   ["Enemy1", "Enemy2"]))
    print("Mana channel:", arcane_warrior.channel_mana(3))
    print()

    print("Multiple interface implementation successful!")
