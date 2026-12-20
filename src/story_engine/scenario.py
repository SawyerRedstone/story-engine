import tomllib
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class Scenario:
    title: str
    opening: str
    # TODO: Give each section a keyword that says when narrator should see it.
    narrator_knowledge: dict[str, Any]


def load_scenario(path: str, character_name: str) -> Scenario:
    with open(path, "rb") as scenario_file:
        data = tomllib.load(scenario_file)

    # Add the player's chosen name to the opening.
    data["opening"] = data["opening"].replace("{name}", character_name)
    # TODO: Make sure none of the necessary keys (like "characters") is missing.
    narrator_knowledge = {
        key: val
        for key, val in data.items()
        if key in {"genre", "tone", "player_character_role", "characters"}
    }
    # TODO: Make sure no custom sections share names with official sections.
    narrator_knowledge |= data["custom_sections"]
    return Scenario(data["title"], data["opening"], narrator_knowledge)
