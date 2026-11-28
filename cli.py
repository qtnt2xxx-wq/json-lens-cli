import json
import sys
from typing import Any, Dict, List, Tuple

def validate_json(content: str) -> Tuple[bool, str, Any]:
    try:
        data = json.loads(content)
        return True, "Valid JSON", data
    except json.JSONDecodeError as e:
        return False, f"JSONDecodeError at line {e.lineno}, col {e.colno}: {e.msg}", None

def get_stats(data: Any) -> Dict[str, Any]:
    if isinstance(data, dict):
        return {
            "type": "object",
            "keys_count": len(data.keys()),
            "keys": list(data.keys())[:10]
        }
    elif isinstance(data, list):
        return {
            "type": "array",
            "items_count": len(data),
            "sample_item_type": type(data[0]).__name__ if data else "empty"
        }
    else:
        return {
            "type": type(data).__name__,
            "value": str(data)[:50]
        }

def main():
    if len(sys.argv) < 2:
        print("Usage: python -m json_lens.cli <file.json>")
        sys.exit(1)
    
    filepath = sys.argv[1]
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print(f"Error reading file: {e}")
        sys.exit(1)
        
    valid, msg, data = validate_json(content)
    print(f"Status: {msg}")
    if valid:
        stats = get_stats(data)
        print("Stats:", json.dumps(stats, indent=2))

if __name__ == "__main__":
    main()
