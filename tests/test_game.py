from character import Enemy, Party, Profession
from choice_handlers import party_selector, rest_continue
from dungeon_room import Room
from event_handlers import Game
from game_interface import GameInterface


class ScriptedInterface(GameInterface):
    def __init__(self, responses=()):
        self.responses = iter(responses)
        self.messages = []

    def write(self, message: str) -> None:
        self.messages.append(message)

    def read(self, message: str) -> str:
        self.messages.append(message)
        return next(self.responses)


def test_party_selector_recovers_from_invalid_input():
    interface = ScriptedInterface(["not a number", "9", "1"])
    assert party_selector(interface) is Profession.MERCENARY
    assert "Please enter a number." in interface.messages


def test_rest_never_makes_supplies_negative():
    player = Party(Profession.MERCENARY)
    player.supplies = 0
    player.move_point = 0
    interface = ScriptedInterface()
    assert rest_continue(player, interface) is False
    assert player.supplies == 0


def test_leaving_search_does_not_enter_a_dungeon(monkeypatch):
    player = Party(Profession.MERCENARY)
    interface = ScriptedInterface(["3"])
    game = Game(player, interface)
    monkeypatch.setattr(game, "_search_for_entrance", lambda: False)
    score = game.start()
    assert score == 0
    assert any("before a dungeon is found" in message for message in interface.messages)
    assert not any("new room" in message for message in interface.messages)


def test_surviving_combat_awards_room_loot():
    player = Party(Profession.MERCENARY)
    interface = ScriptedInterface()
    game = Game(player, interface)
    game._handle_room(Room(Enemy(5, 1), 250))
    assert player.is_alive()
    assert player.health == 49
    assert player.treasure == 250

