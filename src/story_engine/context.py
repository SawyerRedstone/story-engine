from typing import Any

from story_engine.schemas import Story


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
    )
    knowledge["player_character"] = story.player_character

    # TODO: Change this to only add sections based on keywords.
    knowledge |= story.scenario.narrator_knowledge

    return knowledge
