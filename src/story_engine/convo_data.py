from dataclasses import dataclass
from typing import Literal


@dataclass(frozen=True)
class Message:
    role: Literal["narrator", "player"]
    content: str


@dataclass(frozen=True)
class Context:
    recent_messages: tuple[Message, ...]
    setting: str = ""
    player: str = ""
    summary: str = ""
    rules: str = (
        "You are the narrator of an interactive novel. "
        "Write in 3rd person, with the user as one of the characters. "
        "Do not play as the user. They'll tell you what they do; you just add it to the story. "
        "Stop when it is the player's turn to act."
    )
