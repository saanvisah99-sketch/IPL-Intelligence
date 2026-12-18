
import json
import csv
from pathlib import Path

# Define folders
RAW_FOLDER = Path("data/raw")
PROCESSED_FOLDER = Path("data/processed")

# Create processed folder if it does not exist
if PROCESSED_FOLDER.exists() and not PROCESSED_FOLDER.is_dir():
    raise NotADirectoryError(
        f"{PROCESSED_FOLDER} exists but is not a folder. "
        "Rename or remove that file, then run the script again."
    )

PROCESSED_FOLDER.mkdir(parents=True, exist_ok=True)

# Find all JSON match files
json_files = sorted(RAW_FOLDER.rglob("*.json"))

print(f"Found {len(json_files)} JSON files.")

matches = []
deliveries = []
errors = []

# Process each match file
for file_path in json_files:
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        info = data.get("info", {})
        match_id = file_path.stem

        # Extract match information
        teams = info.get("teams", [])
        dates = info.get("dates", [])
        toss = info.get("toss", {})
        outcome = info.get("outcome", {})

        
        winner = outcome.get("winner", "")
        result_type = outcome.get("result", "win" if winner else "unknown")
        eliminator_winner = outcome.get("eliminator", "")


        outcome_by = ""
        if "by" in outcome:
            outcome_by = json.dumps(outcome["by"])

        
        match_row = {
            "match_id": match_id,
            "date": dates[0] if dates else "",
            "season": info.get("season", ""),
            "venue": info.get("venue", ""),
            "team1": teams[0] if len(teams) > 0 else "",
            "team2": teams[1] if len(teams) > 1 else "",
            "toss_winner": toss.get("winner", ""),
            "toss_decision": toss.get("decision", ""),
            "winner": winner,
            "result_type": result_type,
            "eliminator_winner": eliminator_winner,
            "outcome_by": outcome_by,
        }


        matches.append(match_row)

        # Extract delivery information
        innings_list = data.get("innings", [])

        for innings_number, innings in enumerate(innings_list, start=1):
            batting_team = innings.get("team", "")

            for over_data in innings.get("overs", []):
                over_number = over_data.get("over", "")

                for ball_number, delivery in enumerate(
                    over_data.get("deliveries", []), start=1
                ):
                    runs = delivery.get("runs", {})
                    extras = delivery.get("extras", {})
                    wickets = delivery.get("wickets", [])

                    delivery_row = {
                        "match_id": match_id,
                        "innings": innings_number,
                        "batting_team": batting_team,
                        "over": over_number,
                        "ball_in_over": ball_number,
                        "batter": delivery.get("batter", ""),
                        "bowler": delivery.get("bowler", ""),
                        "non_striker": delivery.get("non_striker", ""),
                        "batter_runs": runs.get("batter", 0),
                        "total_runs": runs.get("total", 0),
                        "extras": sum(extras.values()),
                        "is_wicket": int(bool(wickets)),
                        "wicket_types": "|".join(
                            wicket.get("kind", "") for wicket in wickets
                        ),
                    }

                    deliveries.append(delivery_row)

    except (json.JSONDecodeError, OSError, TypeError, ValueError) as error:
        errors.append((str(file_path), str(error)))


# Define CSV columns

match_columns = [
    "match_id", "date", "season", "venue",
    "team1", "team2", "toss_winner", "toss_decision",
    "winner", "result_type", "eliminator_winner", "outcome_by",
]


delivery_columns = [
    "match_id", "innings", "batting_team", "over",
    "ball_in_over", "batter", "bowler", "non_striker",
    "batter_runs", "total_runs", "extras",
    "is_wicket", "wicket_types",
]

# Save matches.csv
matches_file = PROCESSED_FOLDER / "matches.csv"

with open(matches_file, "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.DictWriter(file, fieldnames=match_columns)
    writer.writeheader()
    writer.writerows(matches)

# Save deliveries.csv
deliveries_file = PROCESSED_FOLDER / "deliveries.csv"

with open(deliveries_file, "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.DictWriter(file, fieldnames=delivery_columns)
    writer.writeheader()
    writer.writerows(deliveries)

# Print summary
print("\nDATASET BUILD COMPLETE")
print("-" * 40)
print(f"Matches saved: {len(matches)}")
print(f"Deliveries saved: {len(deliveries)}")
print(f"Files with errors: {len(errors)}")
print(f"\nMatches file: {matches_file}")
print(f"Deliveries file: {deliveries_file}")

if errors:
    print("\nFirst 10 errors:")
    for file_name, error_message in errors[:10]:
        print(f"{file_name}: {error_message}")
