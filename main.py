"""DungeonCrawler command-line entry point."""

from character import Party
from choice_handlers import party_selector
from event_handlers import Game
from game_interface import TerminalInterface


def run() -> int:
    interface = TerminalInterface()
    player = Party(party_selector(interface))
    score = Game(player, interface).start()
    interface.write(f"Final score: {score}")
    return score


if __name__ == "__main__":
    run()
