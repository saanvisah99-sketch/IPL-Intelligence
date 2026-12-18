
import json
from pathlib import Path
from collections import Counter

raw_folder = Path("data/raw")
outcome_counts = Counter()
examples = {}

for file_path in raw_folder.rglob("*.json"):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        info = data.get("info", {})
        outcome = info.get("outcome", {})

        if outcome.get("winner"):
            result_type = "winner_recorded"
        elif "result" in outcome:
            result_type = str(outcome["result"])
        elif "method" in outcome:
            result_type = "method_without_winner"
        else:
            result_type = "no_winner_or_result_field"

        outcome_counts[result_type] += 1
        examples.setdefault(result_type, []).append({
            "match_id": file_path.stem,
            "date": (info.get("dates") or [""])[0],
            "teams": info.get("teams", []),
            "outcome": outcome,
        })

    except (json.JSONDecodeError, OSError) as error:
        print(f"Could not read {file_path}: {error}")

print("OUTCOME CATEGORY COUNTS")
print("-" * 40)

for category, count in outcome_counts.most_common():
    print(f"{category}: {count}")

print("\nEXAMPLES WITHOUT A RECORDED WINNER")
print("-" * 40)

for category, count in outcome_counts.items():
    if category != "winner_recorded":
        print(f"\nCategory: {category}")
        for example in examples[category][:5]:
            print(example)
