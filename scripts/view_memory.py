#!/usr/bin/env python3
"""View saved memory entries."""
import json
from datetime import datetime, timedelta
from pathlib import Path
from config import DAILY_DIR

def view_memory(days: int = 7):
    """View memory entries from last N days."""
    entries = []
    
    for i in range(days):
        date = datetime.now() - timedelta(days=i)
        daily_file = DAILY_DIR / f"{date.strftime('%Y-%m-%d')}.jsonl"
        
        if daily_file.exists():
            with open(daily_file, "r", encoding="utf-8") as f:
                for line in f:
                    if line.strip():
                        entries.append(json.loads(line))
    
    if not entries:
        print(f"📭 No entries found in last {days} days")
        return
    
    print(f"📚 Found {len(entries)} entries in last {days} days\n")
    
    for entry in sorted(entries, key=lambda x: x["timestamp"], reverse=True):
        timestamp = datetime.fromisoformat(entry["timestamp"])
        print(f"⏰ {timestamp.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"📝 {entry['content'][:100]}{'...' if len(entry['content']) > 100 else ''}")
        if entry.get("tags"):
            print(f"🏷️  {', '.join(entry['tags'])}")
        print()

if __name__ == "__main__":
    import sys
    days = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    view_memory(days)
