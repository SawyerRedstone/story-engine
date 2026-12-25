# Immerse

Immerse yourself in a story of your own design, with an AI storyteller that narrates the events and other characters around you.

Immerse is still in very early development.

## Current features

- Play in an example scenario, Elvicio Academy, to experience a world of magic and fame. This scenario is saved in an easy to read TOML file.
- Pick from a selection of narrators. Currently this includes the AI Gemini and two additional non-AI narrators for testing.
- Reread your stories at any time from the files created automatically as you play.

## Setup

To get started with Immerse, you'll need to install [uv](https://docs.astral.sh/uv/). You'll also need a Gemini API key to try out the AI narrator.

Once you have your API key and cloned the repository, create a `.env` file containing your key, like so:
`GEMINI_API_KEY = your-key-here`

You can then run the code by typing `uv run story-engine` into your terminal. From there, it will ask the narrator you'd like to pick. The Gemini narrator has a free tier, so it's recommended to pick `gemini` if you have the API key. Type `stop` to end the story.

## Future plans

- Resume saved stories to continue where you left off.
- Track important stats such as relationships and inventories.
- Keep the story moving forward by building plot hooks based on the story up until that point.
- Add a language immersion mode that makes the stories gradually switch into your chosen language based on what you've learned so far. 

## License

[AGPL-3.0-or-later](LICENSE)
