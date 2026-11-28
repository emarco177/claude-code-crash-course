# Claude Code Hooks Tutorial

Learn how to automate your workflow using Claude Code hooks.

## What are Claude Code Hooks?

Claude Code hooks allow you to automatically execute commands at specific points during your coding session. They're configured in a local `.claude/settings.json` file and can trigger custom scripts, validation tools, or notifications when certain events occur.

## Local Project Configuration

This project uses a **local** `.claude/settings.json` file that only affects this repository, not your global Claude Code settings.

## Hook Example: Sound Notifications

This branch has a `Stop` hook that plays a sound whenever Claude Code finishes responding. It lives in the project
settings file, `.claude/settings.json`:

```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "uv run --project \"$CLAUDE_PROJECT_DIR\" \"$CLAUDE_PROJECT_DIR\"/play_sound.py"
          }
        ]
      }
    ]
  }
}
```

`$CLAUDE_PROJECT_DIR` is set by Claude Code to the project's root, so the hook works on any machine and from any
folder inside the project.

## Setup

Requires [uv](https://docs.astral.sh/uv/) and Python 3.12 or 3.13.

```bash
uv sync
uv run play_sound.py   # you should hear "ulala"
```

`uv sync` installs [pygame](https://pypi.org/project/pygame/) (defined in `pyproject.toml`), which plays the sound
the same way on macOS, Windows and Linux.

## Try It Out

1. Start `claude` in this folder.
2. Ask it anything.
3. When Claude finishes, you hear the sound.

Run `/hooks` inside Claude Code to see the hook and where it is configured.

## Learn more

Hooks can run at many points of a session (before or after a tool runs, when you submit a prompt, when Claude stops,
and more). The full list of events and options: https://code.claude.com/docs/en/hooks
