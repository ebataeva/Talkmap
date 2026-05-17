#!/usr/bin/env python3
"""Manually save current session to memory."""
import json
import sys
import subprocess
from datetime import datetime
from pathlib import Path
from config import DAILY_DIR

def save_session(content: str, tags: list[str] = None):
    """Save session content to daily log."""
    today = datetime.now().strftime("%Y-%m-%d")
    daily_file = DAILY_DIR / f"{today}.jsonl"

    entry = {
        "timestamp": datetime.now().isoformat(),
        "type": "manual_save",
        "content": content,
        "tags": tags or [],
        "project": "Talkmap"
    }

    with open(daily_file, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")

    print(f"✅ Saved to {daily_file}")
    print(f"📝 Content length: {len(content)} chars")
    if tags:
        print(f"🏷️  Tags: {', '.join(tags)}")

    # Auto-sync to Obsidian
    try:
        sync_script = Path(__file__).parent / "sync_to_obsidian.py"
        subprocess.run(
            ["uv", "run", "python", str(sync_script)],
            capture_output=True,
            timeout=10
        )
        print("✅ Synced to Obsidian")
    except Exception as e:
        print(f"⚠️  Obsidian sync skipped: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python save_session.py 'your content here' [tag1,tag2,...]")
        print("\nExample:")
        print("  python save_session.py 'Fixed bug in user auth' bug,auth")
        sys.exit(1)

    content = sys.argv[1]
    tags = sys.argv[2].split(",") if len(sys.argv) > 2 else []

    save_session(content, tags)
