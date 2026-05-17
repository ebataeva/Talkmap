"""Configuration for Talkmap memory system."""
from pathlib import Path

# Base paths
PROJECT_ROOT = Path.home() / "Brain" / "Projects" / "Talkmap"
DAILY_DIR = PROJECT_ROOT / "daily"
KNOWLEDGE_DIR = PROJECT_ROOT / "knowledge"
CONCEPTS_DIR = KNOWLEDGE_DIR / "concepts"
CONNECTIONS_DIR = KNOWLEDGE_DIR / "connections"

# Ensure directories exist
DAILY_DIR.mkdir(parents=True, exist_ok=True)
KNOWLEDGE_DIR.mkdir(parents=True, exist_ok=True)
CONCEPTS_DIR.mkdir(parents=True, exist_ok=True)
CONNECTIONS_DIR.mkdir(parents=True, exist_ok=True)

# Model configuration
COMPILE_MODEL = "claude-sonnet-4-20250514"
FALLBACK_MODEL = "claude-3-5-sonnet-20241022"
