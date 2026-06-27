import json
from typing import List, Dict, Any

def load_entries_from_json(filepath: str) -> List[Dict[str, Any]]:
    """Loads health diary entries from a JSON file."""
    try:
        with open(filepath, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: File not found at {filepath}")
        return []
    except json.JSONDecodeError:
        print(f"Error: Could not decode JSON from {filepath}")
        return []

def save_analysis_to_json(data: Dict[str, Any], filepath: str):
    """Saves analysis results to a JSON file."""
    try:
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=4)
        print(f"Analysis saved to {filepath}")
    except IOError:
        print(f"Error: Could not write to file at {filepath}")
