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
    """Write the story to its save file as JSON, replacing older versions."""
    story_path = Path(story.save_path)

    # Create the folder the save goes in if one doesn't already exist.
    folder = story_path.parent
    folder.mkdir(exist_ok=True)

    # Turn the story into a JSON-formatted string and write it to the save file.
    story_dict = asdict(story)
    json_text = json.dumps(story_dict, indent=4, ensure_ascii=False)
    story_path.write_text(json_text, encoding="utf-8")
