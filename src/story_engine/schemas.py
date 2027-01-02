from dataclasses import dataclass
from typing import Any, Literal


@dataclass(frozen=True)
class Scenario:
    title: str
    opening: str
    # TODO: Give each section a keyword that says when narrator should see it.
    narrator_knowledge: dict[str, Any]


@dataclass(frozen=True)
class Message:
    role: Literal["narrator", "player"]
    content: str


@dataclass
class Story:
    """Here belongs any data related to a player's current run of a scenario."""

    scenario: Scenario
    messages: list[Message]
    player_character: str
    save_path: str
