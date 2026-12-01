"""
The AI stuff goes here, like AnthropicNarrator for Claude API,
ManualNarrator for a narrator that just sends messages via input() (aka if I want to pretend to be AI for testing),
FakeNarrator for basic tests with a built-in response, etc.
"""

# Make all narrator classes have type Narrator for type checking.
from typing import Protocol


class Narrator(Protocol):
    """
    Define the Protocol so anything with a narrate() function can be a Narrator.
    """

    def narrate(self, context: str) -> str: ...


class ManualNarrator:
    """
    This narrator "narrates" whatever is manually inputted.
    This makes it easier to test without paying API costs.
    """

    def narrate(self, context: str) -> str:
        return input()


class FakeNarrator:
    """
    Manually inputting too much work? This narrator doesn't even do that.
    It just returns the same message every time. Use for very basic tests.
    """

    def narrate(self, context: str) -> str:
        return "Yes, I am real narrator. Want to go skateboards?"
