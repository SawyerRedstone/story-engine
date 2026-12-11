from story_engine.narrator import NARRATORS, Narrator


def game_loop(narrator: Narrator) -> None:
    # Run the game loop until the player says "stop".
    while True:
        player_message = input("Player: \n")
        if player_message.lower() == "stop":
            break
        # TODO: change context to contain the full context, not just player's message.
        # Context should have world building, then player info, then summary, then last few lines of history.
        context = player_message
        print("Narrator:")
        narrator_response = narrator.narrate(context)
        if narrator_response:
            print(narrator_response)
        else:
            print("[The narrator stays silent.]")

def select_narrator() -> Narrator:
    model_name = input(f"Pick your model from {list(NARRATORS)}: ")
    # Create an instance of that model, or crash if the narrator doesn't exist.
    return NARRATORS[model_name]()


def main() -> None:
    narrator = select_narrator()
    game_loop(narrator)
