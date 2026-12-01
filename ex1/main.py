#!/usr/bin/python3

from ex0 import Card, CreatureCard
from . import ArtifactCard, Deck, SpellCard


def format_card_name(card: Card) -> str:
    info = card.get_card_info()
    return f"{info['name']} ({info['type']})"


if __name__ == "__main__":
    print()
    print("=== DataDeck Deck Builder ===")
    print()

    print("Building deck with different card types...")
    deck = Deck()
    deck.add_card(SpellCard("Lightning Bolt", 3, Card.Rarity.COMMON,
                            SpellCard.EffectType.DAMAGE))
    deck.add_card(ArtifactCard("Mana Crystal", 2, Card.Rarity.COMMON, 5,
                               "Permanent: +1 mana per turn"))
    deck.add_card(CreatureCard("Fire Dragon", 5, Card.Rarity.LEGENDARY, 7, 5))
    print("Deck stats:", deck.get_deck_stats())
    print()

    print("Drawing and playing cards:")
    print()

    game_state = {"mana": 10}
    for _ in range(3):
        card = deck.draw_card()
        print("Drew:", format_card_name(card))
        print("Play result:", card.play(game_state))
        print()

    print("Polymorphism in action: Same interface, different card behaviors!")
