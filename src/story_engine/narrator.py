"""
The AI stuff goes here, like AnthropicNarrator for Claude API,
ManualNarrator for a narrator that just sends messages via input() (aka if I want to pretend to be AI for testing),
FakeNarrator for basic tests with a built-in response, etc.
"""

from typing import Protocol

from google import genai
from google.genai.interactions import ModelParam  # Adds ModelParam for type checkers.


class Narrator(Protocol):
    """
    Define the Protocol so anything with a narrate() function gets treated as a Narrator by type checkers.
    """

    def narrate(self, context: str) -> str | None: ...


class ManualNarrator:
    """
    This narrator "narrates" whatever is manually inputted.
    This makes it easier to test without paying API costs.
    """

    def narrate(self, context: str) -> str | None:
        return input()


class FakeNarrator:
    """
    Manually inputting too much work? This narrator doesn't even do that.
    It just returns the same message every time. Use for very basic tests.
    """

    def narrate(self, context: str) -> str | None:
        return "Yes, I am real narrator. Want to go skateboards?"


class GeminiNarrator:
    """
    Free AI narrator for testing.
    """

    def __init__(self, model: ModelParam = "gemini-3.5-flash-lite") -> None:
        # The Client object is used to make requests.
        self.client = genai.Client()
        self.model: ModelParam = model

    def narrate(self, context: str) -> str | None:
        interaction = self.client.interactions.create(
            model=self.model,
            input=context,
            store=False,
            system_instruction="You are the narrator of an interactive novel. "
            "Write in 3rd person, with the user as one of the characters. "
            "Do not play as the user. They'll tell you what they do; you just add it to the story.",
        )
        return interaction.output_text


NARRATORS = {
    "gemini": GeminiNarrator,
    "manual": ManualNarrator,
    "fake": FakeNarrator,
}
