#!/usr/bin/env python3
"""Sync Talkmap memory to Obsidian vault."""
import json
import sys
from datetime import datetime, timedelta
from pathlib import Path
from collections import defaultdict

# Paths
TALKMAP_DAILY = Path.home() / "Brain" / "Projects" / "Talkmap" / "daily"
OBSIDIAN_PROJECT = Path.home() / "Brain" / "Projects" / "Talkmap"


def load_jsonl_entries(days_back=7):
    """Load entries from .jsonl files."""
    entries_by_date = defaultdict(list)
    
    for day_offset in range(days_back):
        date = datetime.now() - timedelta(days=day_offset)
        date_str = date.strftime("%Y-%m-%d")
        jsonl_file = TALKMAP_DAILY / f"{date_str}.jsonl"
        
        if jsonl_file.exists():
            with open(jsonl_file, 'r', encoding='utf-8') as f:
                for line in f:
                    if line.strip():
                        entry = json.loads(line)
                        entries_by_date[date_str].append(entry)
    
    return entries_by_date


def create_daily_note(date_str, entries):
    """Create or update daily note in Obsidian."""
    daily_dir = OBSIDIAN_PROJECT / "daily"
    daily_dir.mkdir(exist_ok=True)
    
    note_path = daily_dir / f"{date_str}.md"
    
    # Build content
    lines = [
        f"# Talkmap Daily — {date_str}",
        "",
        f"**Project:** Talkmap",
        f"**Date:** {date_str}",
        "",
        "## Sessions",
        ""
    ]
    
    for entry in entries:
        timestamp = entry.get('timestamp', '')
        time_only = timestamp.split('T')[1][:8] if 'T' in timestamp else ''
        content = entry.get('content', '')
        tags = entry.get('tags', [])
        entry_type = entry.get('type', 'manual_save')
        
        lines.append(f"### {time_only} — {entry_type}")
        lines.append("")
        lines.append(content)
        lines.append("")
        
        if tags:
            tag_str = " ".join([f"#{tag}" for tag in tags])
            lines.append(f"**Tags:** {tag_str}")
            lines.append("")
    
    lines.append("---")
    lines.append("")
    lines.append("[[Projects/Talkmap/README|← Back to Talkmap]]")
    
    # Write file
    with open(note_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))
    
    return note_path


def main():
    days = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    
    print(f"📚 Syncing last {days} days to Obsidian...")
    
    entries_by_date = load_jsonl_entries(days)
    
    if not entries_by_date:
        print("❌ No entries found")
        return
    
    synced = 0
    for date_str, entries in sorted(entries_by_date.items(), reverse=True):
        note_path = create_daily_note(date_str, entries)
        print(f"✅ {date_str}: {len(entries)} entries → {note_path.name}")
        synced += 1
    
    print(f"\n✨ Synced {synced} daily notes to Obsidian")


if __name__ == "__main__":
    main()
