from typing import Any

from story_engine.narrator import NARRATORS, Narrator
from story_engine.scenario import load_scenario
from story_engine.story import Message, Story


def select_knowledge(story: Story) -> dict[str, Any]:
    """
    Return a dict of all relevant information for the narrator to know right now.
    """
    knowledge = {}
    # Potential rules to add:
    # - "Do not play as the user. They'll tell you what they do; you just add it to the story.""
    # - How to deal with NSFW content.
    knowledge["rules"] = (
        "You are the narrator of an interactive novel. "
        "Write in 3rd person, with the user as one of the characters. "
        "Stop when it is the player's turn to act. "
        "Only one beat per turn."
    )
    knowledge["player"] = story.player

    # TODO: Change this to only add sections based on keywords.
    knowledge |= story.scenario.narrator_knowledge

    return knowledge


def run_story(story: Story, narrator: Narrator) -> None:
    # Display the opening scene.
    # TODO: change {name} to show player name.
    print(f"Narrator: {story.scenario.opening}")
    story.messages.append(Message("narrator", story.scenario.opening))

    # Run the story until the player says "stop".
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


def select_narrator() -> Narrator:
    narrator_name = input(f"Pick your narrator from {list(NARRATORS)}: ")
    # Create an instance of that narrator, or crash if no narrator with that name is found.
    return NARRATORS[narrator_name]()


def main() -> None:
    narrator = select_narrator()
    scenario = load_scenario("scenarios/magic_school.toml")
    run_story(Story(scenario, messages=[]), narrator)
