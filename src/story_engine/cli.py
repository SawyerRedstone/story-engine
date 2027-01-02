from dotenv import load_dotenv

from story_engine.narrator import NARRATORS, create_narrator
from story_engine.story import advance_story, create_story


def create_player_character() -> tuple[str, str]:
    print("Who will you be playing in this story?")
    name = input("Name?: ")
    pronouns = input("Pronouns?: ")
    # misc = input("Anything else you'd like to share about this character? Leave blank if not: ")
    return name, f"{name}, {pronouns}."


def main() -> None:
    # Load API keys from the .env file.
    load_dotenv(override=True)

    narrator_name = input(f"Pick your narrator from {list(NARRATORS)}: ")
    narrator = create_narrator(narrator_name)

    name, description = create_player_character()
    story = create_story(name, description)
    opening = story.messages[0].content
    print(f"Narrator:\n{opening}")

    # Run the story until the player says 'stop'.
    while True:
        player_message = input("Player:\n")
        if player_message.lower() == "stop":
            break
        narrator_response = advance_story(story, player_message, narrator)
        print(f"Narrator:\n{narrator_response or '[The narrator stays silent.]'}")
