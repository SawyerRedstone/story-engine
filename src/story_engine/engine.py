def game_loop():
    player_response = ""
    while player_response.lower() != "stop":
        player_response = input()

        # Later this should call the narrator function.
        print(f"I see you said {player_response}. Clever.")


def main():
    game_loop()