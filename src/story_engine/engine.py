from datetime import datetime
from typing import Any

from dotenv import load_dotenv

from story_engine.narrator import NARRATORS, Narrator
from story_engine.scenario import load_scenario
from story_engine.story import Message, Story, save_story


def select_knowledge(story: Story) -> dict[str, Any]:
    """Return everything the narrator should know right now."""
    knowledge = {}
    # Potential rules to add:
    # - "Do not play as the user. They'll tell you what they do; you just add it to the story."
    # - How to deal with NSFW content.
    knowledge["rules"] = (
        "You are the narrator of an interactive novel. "
        "Write in 3rd person, with the user as one of the characters. "
        "Stop when it is the player's turn to act. "
        "Only one beat per turn."
        # "End every turn with a hook."
    )
    knowledge["player_character"] = story.player_character

    # TODO: Change this to only add sections based on keywords.
    knowledge |= story.scenario.narrator_knowledge

    return knowledge


def run_story(story: Story, narrator: Narrator) -> None:
    """Run the story until the player says 'stop'."""
    while True:
        player_message = input("Player: \n")
        if player_message.lower() == "stop":
            break
        story.messages.append(Message("player", player_message))
        print("Narrator:")
        narrator_response = narrator.narrate(story.messages, select_knowledge(story))
        if narrator_response:
            print(narrator_response)
            story.messages.append(Message("narrator", narrator_response))
        else:
            print("[The narrator stays silent.]")
        save_story(story)


def select_narrator() -> Narrator:
    narrator_name = input(f"Pick your narrator from {list(NARRATORS)}: ")
    # Create an instance of that narrator, or crash if no narrator with that name is found.
    return NARRATORS[narrator_name]()


def create_player_character() -> tuple[str, str]:
    print("Who will you be playing in this story?")
    name = input("Name?: ")
    pronouns = input("Pronouns?: ")
    # misc = input("Anything else you'd like to share about this character? Leave blank if not: ")
    return name, f"{name}, {pronouns}."


def create_story() -> Story:
    character_name, character_description = create_player_character()
    scenario = load_scenario("scenarios/magic_school.toml")

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    story = Story(
        scenario=scenario,
        messages=[],
        player_character=character_description,
        save_path=f"saves/{timestamp}.json",
    )
    formatted_opening = story.scenario.opening.replace("{name}", character_name)

    # Display the opening scene with the player's character name inserted.
    print(f"Narrator: {formatted_opening}")
    story.messages.append(Message("narrator", formatted_opening))

    return story


def main() -> None:
    # Load API keys from the .env file.
    load_dotenv(override=True)

    narrator = select_narrator()
    # TODO: Check if player wants to resume a story instead of always creating a new one.
    story = create_story()

    # story = continue_story()
    run_story(story, narrator)
