#!/bin/bash
# Quick command to save memory from Claude Code
# Usage: /save-memory "your note here" [tags]

cd ~/Brain/Projects/Talkmap
uv run python scripts/save_session.py "$1" "${2:-}"
