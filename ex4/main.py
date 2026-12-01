#!/usr/bin/python3

from typing import List
from . import TournamentCard, TournamentPlatform

if __name__ == "__main__":
    print()
    print("=== DataDeck Tournament Platform ===")
    print()

    platform = TournamentPlatform()

    print("Registering Tournament Cards...")
    print()
    cards: List[TournamentCard] = [
        TournamentCard(
            "Fire Dragon",
            5,
            TournamentCard.Rarity.LEGENDARY,
            10,
            7,
            2
        ),
        TournamentCard(
            "Ice Wizard",
            4,
            TournamentCard.Rarity.RARE,
            8,
            5,
            4
        )
    ]
    for i in range(len(cards)):
        card = cards[i]
        cards[i] = platform.register_card(card)
        print(f"{card.name} (ID: {cards[i]}):")
        print("- Interfaces: [Card, Combatable, Rankanble]")
        print("- Rating:", card.rating)
        print("- Record:", f"{card.wins}-{card.losses}")
        print()

    print("Creating tournament match...")
    print("Match result:", platform.create_match(*cards))
    print()

    print("Tournament Leaderboard:")
    for i, card in enumerate(platform.get_leaderboard()):
        print(f"{i + 1}. {card.name} - Rating: {card.rating}",
              f"({card.wins}-{card.losses})")
    print()

    print("Platform Report:")
    print(platform.generate_tournament_report())
    print()

    print("=== Tournament Platform Successfully Deployed! ===")
    print("All abstract patterns working together harmoniously!")
