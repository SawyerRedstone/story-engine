from dataclasses import dataclass
from typing import Literal

from story_engine.scenario import Scenario


@dataclass(frozen=True)
class Message:
    role: Literal["narrator", "player"]
    content: str


@dataclass
class Story:
    """Here belongs any data related to a player's current run of a scenario."""

    scenario: Scenario
    messages: list[Message]
    player: str = "Casper Hyde, he/him"  # TODO: Remove default and get actual details, and add to context.
