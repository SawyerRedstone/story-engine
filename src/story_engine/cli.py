from dotenv import load_dotenv

from story_engine.narrator import NARRATORS, create_narrator
from story_engine.story import advance_story, create_story, get_stories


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

    print("Would you like to start a new story or load a previous one?")
    choice = input("Type 'new' or 'load': ")
    while choice not in ("new", "load"):
        choice = input("That isn't an option. Type 'new' or 'load'.")
    if choice == "new":
        name, description = create_player_character()
        story = create_story(name, description)
        opening = story.messages[0].content
        print(f"Narrator:\n{opening}")
    else:
        print("Which story would you like to continue?")
        stories = get_stories()
        for i, story in enumerate(stories, start=1):
            # TODO: Maybe add something later so it doesn't crash if no player message exists, e.g. after an undo.
            # TODO: Change code to find last message by player instead of assuming it's at index -2.
            last_player_message = story.messages[-2]
            print(f"{i}: {last_player_message.content}")
        story_index = int(input("Type the save number here: ")) - 1
        story = stories[story_index]

    # Run the story until the player says 'stop'.
    while True:
        player_message = input("Player:\n")
        if player_message.lower() == "stop":
            break
        narrator_response = advance_story(story, player_message, narrator)
        print(f"Narrator:\n{narrator_response or '[The narrator stays silent.]'}")
