from story_engine.convo_data import Context, Message
from story_engine.narrator import NARRATORS, Narrator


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
        context = Context(recent_messages=tuple(history))
        print("Narrator:")
        narrator_response = narrator.narrate(context)
        if narrator_response:
            print(narrator_response)
            history.append(Message("narrator", narrator_response))
        else:
            print("[The narrator stays silent.]")


def select_narrator() -> Narrator:
    narrator_name = input(f"Pick your narrator from {list(NARRATORS)}: ")
    # Create an instance of that narrator, or crash if no narrator with that name is found.
    return NARRATORS[narrator_name]()


def main() -> None:
    narrator = select_narrator()
    game_loop(narrator)
