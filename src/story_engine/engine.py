from story_engine.narrator import GeminiNarrator, Narrator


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


def main() -> None:
    print("Testing...")
    narrator = GeminiNarrator()
    game_loop(narrator)
