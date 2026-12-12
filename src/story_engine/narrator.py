"""
The AI stuff goes here, like AnthropicNarrator for Claude API,
ManualNarrator for a narrator that just sends messages via input() (aka if I want to pretend to be AI for testing),
FakeNarrator for basic tests with a built-in response, etc.
"""

from typing import Protocol

from google import genai
from google.genai.interactions import ModelParam  # Adds ModelParam for type checkers.

from story_engine.convo_data import Context


class Narrator(Protocol):
    """
    Define the Protocol so anything with a narrate() function gets treated as a Narrator by type checkers.
    """

    def narrate(self, context: Context) -> str | None: ...


class ManualNarrator:
    """
    This narrator "narrates" whatever is manually inputted.
    This makes it easier to test without paying API costs.
    """

    def narrate(self, context: Context) -> str | None:
        return input()


class FakeNarrator:
    """
    Manually inputting too much work? This narrator doesn't even do that.
    It just returns the same message every time. Use for very basic tests.
    """

    def narrate(self, context: Context) -> str | None:
        return "Yes, I am real narrator. Want to go skateboards?"


class GeminiNarrator:
    """
    Free AI narrator for testing.
    """

    def __init__(self, model: ModelParam = "gemini-3.5-flash-lite") -> None:
        # The Client object is used to make requests.
        self.client = genai.Client()
        self.model: ModelParam = model

    def narrate(self, context: Context) -> str | None:
        # Format the input for gemini's API.
        formatted_history = []
        for message in context.recent_messages:
            message_type = "user_input" if message.role == "player" else "model_output"
            formatted_history.append(
                {
                    "type": message_type,
                    "content": [{"type": "text", "text": message.content}],
                }
            )

        interaction = self.client.interactions.create(
            model=self.model,
            input=formatted_history,
            store=False,
            system_instruction=context.rules,
        )
        return interaction.output_text


NARRATORS = {
    "gemini": GeminiNarrator,
    "manual": ManualNarrator,
    "fake": FakeNarrator,
}
