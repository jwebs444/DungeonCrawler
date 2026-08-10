"""Validated player-choice helpers."""

from enum import Enum

from character import Party, Profession
from game_interface import GameInterface


class ExplorationChoice(Enum):
    REST = 1
    CONTINUE = 2
    LEAVE = 3


def _read_number(interface: GameInterface, prompt: str, valid: set[int]) -> int:
    while True:
        try:
            choice = int(interface.read(prompt))
        except ValueError:
            interface.write("Please enter a number.")
            continue
        if choice in valid:
            return choice
        interface.write(f"Choose one of: {', '.join(map(str, sorted(valid)))}.")


def rest_continue(player: Party, interface: GameInterface) -> bool:
    if not player.has_supplies():
        interface.write("You are out of supplies and must end the expedition.")
        return False

    if not player.has_movement():
        interface.write("Completely exhausted, you are forced to rest.")
        player.rest()
        _write_rest_result(player, interface)
        return True

    choice = ExplorationChoice(
        _read_number(
            interface,
            "Enter 1 to rest, 2 to continue exploring, or 3 to leave with your treasure\n",
            {choice.value for choice in ExplorationChoice},
        )
    )
    if choice is ExplorationChoice.REST:
        player.rest()
        _write_rest_result(player, interface)
        return True
    return choice is ExplorationChoice.CONTINUE


def _write_rest_result(player: Party, interface: GameInterface) -> None:
    interface.write(f"MP replenished. Total MP: {player.move_point}")
    interface.write(f"HP replenished. Total HP: {player.health}")
    interface.write(f"-1 supplies. Total supplies: {player.supplies}")


def party_selector(interface: GameInterface) -> Profession:
    interface.write("Choose an adventuring party:")
    playable = [profession for profession in Profession if profession is not Profession.UNKNOWN]
    for profession in playable:
        party = Party(profession)
        interface.write(
            f"{profession.value}. {profession.name.title()} "
            f"(MP: {party.move_point}, HP: {party.health}, damage: {party.damage}, "
            f"supplies: {party.supplies}, expertise: {party.expertise})"
        )
    selected = _read_number(
        interface,
        "Enter the number of your party selection\n",
        {profession.value for profession in playable},
    )
    return Profession(selected)
