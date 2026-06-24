# Todo

A small command-line app for managing Google Calendar events and Google Tasks.

It uses Typer for the CLI, Google APIs for calendar/tasks, and a local OpenAI-compatible model to extract event and task details from plain English.

## Setup

1. Install dependencies:

```powershell
uv sync
```

2. Add your Google OAuth client file:

```text
credentials.json
```

This file should stay local and is ignored by git.

3. Start your local AI server.

The app expects an OpenAI-compatible server at:

```text
http://localhost:1234/v1
```

## Usage

Open the interactive app:

```powershell
uv run .\main.py
```

Show calendar events:

```powershell
uv run .\main.py show c
```

Show tasks:

```powershell
uv run .\main.py show t
```

Add a calendar event:

```powershell
uv run .\main.py add c go to the gym with Victor at 11 pm
```

Add a task:

```powershell
uv run .\main.py add t finish the README tomorrow
```

## Notes

- `credentials.json` and `token.json` are ignored by git.
- The first run opens a browser to authorize Google Calendar and Tasks access.
- `token.json` is created automatically after authorization.
