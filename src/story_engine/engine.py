from dataclasses import dataclass
from typing import Literal

from story_engine.narrator import NARRATORS, Narrator


@dataclass(frozen=True)
class Message:
    role: Literal["narrator", "player"]
    content: str


def game_loop(narrator: Narrator) -> None:
    # Store full conversation history.
    history: list[Message] = []

    # Run the game loop until the player says "stop".
    while True:
        player_message = input("Player: \n")
        if player_message.lower() == "stop":
            break
        history.append(Message("player", player_message))
        # TODO: change context to contain the full context, not just history.
        # Context should have world building, then player info, then summary, then last few lines of history.
        context = history
        print("Narrator:")
        narrator_response = narrator.narrate(context)
        if narrator_response:
            print(narrator_response)
            history.append(Message("narrator", narrator_response))
        else:
            print("[The narrator stays silent.]")

def select_narrator() -> Narrator:
    model_name = input(f"Pick your model from {list(NARRATORS)}: ")
    # Create an instance of that model, or crash if the narrator doesn't exist.
    return NARRATORS[model_name]()


def main() -> None:
    narrator = select_narrator()
    game_loop(narrator)
