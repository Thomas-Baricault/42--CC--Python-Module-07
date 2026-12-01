#!/usr/bin/python3

from . import AggressiveStrategy, FantasyCardFactory, GameEngine

if __name__ == "__main__":
    print()
    print("=== DataDeck Game Engine ===")
    print()

    print("Configuring Fantasy Card Game...")
    GameEngine.configure_engine(
        FantasyCardFactory(),
        AggressiveStrategy()
    )
    print()

    print("Simulating aggressive turn...")
    GameEngine.simulate_turn()
    print()

    print("Game Report:")
    print(GameEngine.get_engine_status())
    print()

    print("Abstract Factory + Strategy Pattern: Maximum flexibility achieved!")
