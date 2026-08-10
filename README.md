# DungeonCrawler

DungeonCrawler is a turn-based command-line adventure written in Python. Choose
an adventuring profession, manage movement and supplies, search for a dungeon,
fight randomized enemies, and decide when to leave with your treasure.

## Highlights

- Three professions with distinct health, movement, damage, supply, and expertise traits
- Randomized dungeon discovery, enemies, combat, and loot
- Resource-management decisions around resting and continuing
- Game logic separated from terminal input/output for testability
- Validated player input and deterministic unit tests for core game paths

## Run the game

DungeonCrawler uses only the Python standard library and supports Python 3.10 or
newer.

```bash
python main.py
```

## Test

Install the development dependency and run the suite:

```bash
python -m pip install -r requirements-dev.txt
pytest
```

## Project structure

- `character.py` defines parties, professions, enemies, health, and resources.
- `dungeon_room.py` creates randomized rooms, enemies, and loot.
- `event_handlers.py` owns the expedition, exploration, and combat loops.
- `choice_handlers.py` validates player decisions.
- `game_interface.py` separates the game engine from terminal input/output.

## Roadmap

- Add named enemy and room types
- Add seeded runs and a persistent high-score table
- Build a browser interface on top of the game interface abstraction

