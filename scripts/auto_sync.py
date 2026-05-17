#!/usr/bin/env python3
"""Auto-sync hook for Talkmap → Obsidian."""
import subprocess
import sys
from pathlib import Path

def main():
    """Run sync after each save."""
    sync_script = Path(__file__).parent / "sync_to_obsidian.py"
    
    try:
        result = subprocess.run(
            ["uv", "run", "python", str(sync_script)],
            capture_output=True,
            text=True,
            timeout=10
        )
        
        if result.returncode == 0:
            print("✅ Synced to Obsidian")
        else:
            print(f"⚠️  Sync warning: {result.stderr}", file=sys.stderr)
            
    except Exception as e:
        print(f"⚠️  Sync failed: {e}", file=sys.stderr)


if __name__ == "__main__":
    main()
