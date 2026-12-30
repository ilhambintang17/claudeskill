---
name: run
description: Launch the project's app and confirm a change works in the real thing. Use when the user asks to run, start, open or screenshot the app, or to check a change beyond unit tests.
---

# Run the app

1. Find how the project starts: README, `package.json` scripts, `Makefile`, `pyproject.toml`, compose file. Never invent a command.
2. Start long-running servers in the background and wait for the ready line.
3. Exercise the feature itself: click the UI, call the endpoint, or run the CLI with real input.
4. Report what you observed, with the command used. Stop the processes you started.
