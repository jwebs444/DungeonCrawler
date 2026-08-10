"""Input/output adapters for the game engine."""

from __future__ import annotations

from abc import ABC, abstractmethod


class GameInterface(ABC):
    @abstractmethod
    def write(self, message: str) -> None:
        """Display a message to the player."""

    @abstractmethod
    def read(self, message: str) -> str:
        """Read one response from the player."""


class TerminalInterface(GameInterface):
    def write(self, message: str) -> None:
        print(message)

    def read(self, message: str) -> str:
        return input(message)
