from story_engine.narrator import GeminiNarrator, Narrator


def game_loop(narrator: Narrator) -> None:
    # Run the game loop until the player says "stop".
    while True:
        player_message = input("Player: \n")
        if player_message.lower() == "stop":
            break
        # Narrator responds. TODO: Change argument to actual context, not just the player's message.
        print("Narrator:")
        print(narrator.narrate(player_message))


def main() -> None:
    print("Testing...")
    narrator = GeminiNarrator()
    game_loop(narrator)
