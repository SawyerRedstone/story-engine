"""
Narrators continue the story for the player.
Often the narrator will be AI, but other narrators exist for easy testing.
"""

from typing import Any, Protocol

from google import genai
from google.genai.interactions import ModelParam  # Adds ModelParam for type checkers.

from story_engine.schemas import Message


class Narrator(Protocol):
    """
    Define the Protocol so anything with a narrate() function gets treated as a Narrator by type checkers.
    """

    def narrate(
        self, messages: list[Message], knowledge: dict[str, Any]
    ) -> str | None: ...


class ManualNarrator:
    """
    This narrator "narrates" whatever is manually inputted.
    This makes it easier to test without paying API costs.
    """

    def narrate(self, messages: list[Message], knowledge: dict[str, Any]) -> str | None:
        return input()


class FakeNarrator:
    """
    Manually inputting too much work? This narrator doesn't even do that.
    It just returns the same message every time. Use for very basic tests.
    """

    def narrate(self, messages: list[Message], knowledge: dict[str, Any]) -> str | None:
        return "I sure am a narrator!"


class GeminiNarrator:
    """Narrator that uses Google's Gemini API, with free options for easy testing."""

    def __init__(self, model: ModelParam = "gemini-3.5-flash-lite") -> None:
        # The Client object is used to make requests.
        self.client = genai.Client()
        self.model: ModelParam = model

    def narrate(self, messages: list[Message], knowledge: dict[str, Any]) -> str | None:
        instructions = self.format_instructions(knowledge)

        # Format the input for gemini's API.
        formatted_history = []
        for message in messages:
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
            system_instruction=instructions,
        )
        return interaction.output_text

    @staticmethod
    def format_instructions(knowledge: dict[str, Any]) -> str:
        formatted_list = []
        for key, value in knowledge.items():
            formatted_list.append(f"{key}: {value}")
        return "\n".join(formatted_list)


NARRATORS = {
    "gemini": GeminiNarrator,
    "manual": ManualNarrator,
    "fake": FakeNarrator,
}


def create_narrator(narrator_name: str) -> Narrator:
    """Create an instance of the chosen narrator, or crash if no narrator with that name is found."""
    return NARRATORS[narrator_name]()
