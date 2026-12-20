"""Offline scorer. Input JSON is data, never executed."""
import argparse
import json
from pathlib import Path


def score(rows):
    if not isinstance(rows, list) or not rows:
        raise ValueError("expected a nonempty JSON array")
    result = {"total": len(rows), "decoded": 0, "timeouts": 0, "errors": 0,
              "positive": 0, "hits": 0, "negative": 0, "false_activations": 0}
    seen = set()
    for row in rows:
        if not isinstance(row, dict) or set(row) != {"id", "expected", "status", "predicted"}:
            raise ValueError("invalid row fields")
        key, expected, status, predicted = (row[k] for k in ("id", "expected", "status", "predicted"))
        if not isinstance(key, str) or not key or key in seen:
            raise ValueError("empty or duplicate id")
        seen.add(key)
        if type(expected) is not bool or status not in ("decoded", "timeout", "error"):
            raise ValueError("invalid expected or status")
        result["positive" if expected else "negative"] += 1
        if status != "decoded":
            if predicted is not None:
                raise ValueError("failed attempt must have null prediction")
            result["timeouts" if status == "timeout" else "errors"] += 1
        else:
            if type(predicted) is not bool:
                raise ValueError("decoded attempt requires a boolean prediction")
            result["decoded"] += 1
            if predicted:
                result["hits" if expected else "false_activations"] += 1
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        summary = score(json.loads(args.input.read_text(encoding="utf-8-sig")))
    except (OSError, ValueError) as err:
        parser.exit(2, f"Invalid input: {err}\n")
    print(json.dumps(summary, indent=2))
