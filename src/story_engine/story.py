import json
from dataclasses import asdict, dataclass
from pathlib import Path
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
    player_character: str
    save_path: str


def save_story(story: Story) -> None:
    # Create `saves` folder if one doesn't already exist.
    folder = Path("saves")
    folder.mkdir(exist_ok=True)

    # Turn the current story data into a dict and save it to a file.
    story_dict = asdict(story)
    with open(story.save_path, "w", encoding="utf-8") as f:
        json.dump(story_dict, f, indent=4, ensure_ascii=False)
