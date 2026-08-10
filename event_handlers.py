"""Core expedition, dungeon, and combat game loop."""

from random import randint

from character import Enemy, Party
from choice_handlers import rest_continue
from dungeon_room import Room
from game_interface import GameInterface


class Game:
    def __init__(self, player: Party, interface: GameInterface):
        self.player = player
        self.interface = interface

    def start(self) -> int:
        """Play one expedition and return the final treasure score."""
        dungeon_found = self._search_for_dungeon()
        if dungeon_found:
            self._explore_dungeon()
        else:
            self.interface.write("The expedition ends before a dungeon is found.")
        return self.player.treasure

    def _search_for_entrance(self) -> bool:
        dungeon_chance = randint(1, 10)
        if dungeon_chance > 6:
            self.interface.write("You have found a dungeon!")
            return True
        if dungeon_chance > 2 and self.player.expertise:
            self.interface.write("Your expertise helps you find a dungeon!")
            return True
        return False

    def _search_for_dungeon(self) -> bool:
        while self.player.has_supplies():
            if not self.player.has_movement() and not rest_continue(self.player, self.interface):
                return False
            self.player.spend_mp()
            self.interface.write(
                f"Searching for a dungeon (-1 MP; {self.player.move_point} remaining)."
            )
            if self._search_for_entrance():
                return True
            if not rest_continue(self.player, self.interface):
                return False
        return False

    def _explore_dungeon(self) -> None:
        keep_exploring = True
        while keep_exploring and self.player.is_alive() and self.player.has_supplies():
            if not self.player.has_movement() and not rest_continue(self.player, self.interface):
                break
            self._handle_room(Room.random())
            if not self.player.is_alive():
                self.player.lose_treasure()
                break
            keep_exploring = rest_continue(self.player, self.interface)

    def _handle_room(self, room: Room) -> None:
        self.player.spend_mp()
        self.interface.write(
            f"You enter a new room (-1 MP; {self.player.move_point} remaining)."
        )
        if room.monster is not None:
            self._handle_combat(room.monster)

        loot = room.loot_value
        if loot == 900:
            self.interface.write("You found a valuable artifact.")
            if self.player.expertise:
                self.interface.write("Your expertise helps you find the perfect buyer.")
                loot += 200

        if self.player.is_alive():
            self.player.add_loot(loot)
            self.interface.write(
                f"You recover treasure worth {loot}; total treasure: {self.player.treasure}."
            )
            self.interface.write(
                f"Party status: {self.player.health} HP, {self.player.move_point} MP."
            )
        else:
            self.interface.write("Your party has fallen and lost all its treasure.")

    def _handle_combat(self, monster: Enemy) -> None:
        self.interface.write("The undead rise from their tombs and attack!")
        while self.player.is_alive() and monster.is_alive():
            self.player.lose_hp(monster.damage)
            self.interface.write(
                f"The undead deal {monster.damage}; your party has {self.player.health} HP."
            )
            if not self.player.is_alive():
                break
            monster.lose_hp(self.player.damage)
            self.interface.write(
                f"Your party deals {self.player.damage}; the undead have {monster.health} HP."
            )
