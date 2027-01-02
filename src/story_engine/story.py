import json
from dataclasses import asdict
from datetime import datetime
from pathlib import Path

from story_engine.context import select_knowledge
from story_engine.narrator import Narrator
from story_engine.scenario import load_scenario
from story_engine.schemas import Message, Scenario, Story


def advance_story(story: Story, player_message: str, narrator: Narrator) -> str | None:
    """Add the player's message, get the narrator's reply, and save the story."""
    # Add the player's response to story.
    story.messages.append(Message("player", player_message))
    # Try to get the narrator's response and add it to story if the attempt was successful.
    narrator_response = narrator.narrate(story.messages, select_knowledge(story))
    if narrator_response:
        story.messages.append(Message("narrator", narrator_response))
    save_story(story)
    return narrator_response


def create_story(character_name: str, character_description: str) -> Story:
    scenario = load_scenario("scenarios/magic_school.toml")

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    story = Story(
        scenario=scenario,
        messages=[],
        player_character=character_description,
        save_path=f"saves/{timestamp}.json",
    )

    # Add player character's name to the opening.
    formatted_opening = story.scenario.opening.replace("{name}", character_name)
    story.messages.append(Message("narrator", formatted_opening))

    return story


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


def get_stories() -> list[Story]:
    # Order saves to get most recently updated first.
    files = Path("saves").iterdir()
    story_paths = sorted(files, key=lambda path: path.stat().st_mtime, reverse=True)

    stories = []
    for path in story_paths:
        stories.append(load_story(path))
    return stories


def load_story(path: Path) -> Story:
    json_string = path.read_text(encoding="utf-8")
    story_data = json.loads(json_string)

    scenario = Scenario(**story_data["scenario"])
    messages = [Message(**message) for message in story_data["messages"]]
    player_character = story_data["player_character"]
    save_path = story_data["save_path"]
    return Story(
        scenario=scenario,
        messages=messages,
        player_character=player_character,
        save_path=save_path,
    )
