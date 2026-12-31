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


def continue_story() -> Story:
    """Load a story to continue playing."""

    print("Which story would you like to continue?")

    # Order saves to get most recently updated first.
    files = Path("saves").iterdir()
    sorted_files = sorted(files, key=lambda path: path.stat().st_mtime, reverse=True)

    # Load each file into a list.
    story_dicts = []
    for file in sorted_files:
        json_string = file.read_text(encoding="utf-8")
        data = json.loads(json_string)
        story_dicts.append(data)

    # Display the last player message in each story.
    for i, story_dict in enumerate(story_dicts, 1):
        # TODO: Maybe add something later so it doesn't crash if no player message exists, e.g. after an undo.
        last_player_message = story_dict["messages"][-2]
        print(f"{i}: {last_player_message['content']}")

    story_index = int(input("Type the save number here: ")) - 1

    data = story_dicts[story_index]
    scenario = Scenario(**data["scenario"])
    messages = [Message(**message) for message in data["messages"]]
    player_character = data["player_character"]
    save_path = data["save_path"]
    return Story(
        scenario=scenario,
        messages=messages,
        player_character=player_character,
        save_path=save_path,
    )
