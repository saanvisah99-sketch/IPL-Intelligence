
import json
from pathlib import Path

data_folder = Path("data/raw")
json_files = sorted(data_folder.rglob("*.json"))

if not json_files:
    raise FileNotFoundError("No JSON match files found.")

with json_files[0].open("r", encoding="utf-8") as file:
    match = json.load(file)

info = match.get("info", {})

print("MATCH INFORMATION")
print("-" * 30)

print("Teams:", info.get("teams"))
print("Dates:", info.get("dates"))
print("Venue:", info.get("venue"))
print("Toss:", info.get("toss"))
print("Outcome:", info.get("outcome"))

print("\nINNINGS INFORMATION")
print("-" * 30)

for innings in match.get("innings", []):
    print("Batting team:", innings.get("team"))

    overs = innings.get("overs", [])
    print("Number of recorded overs:", len(overs))

    if overs:
        deliveries = overs[0].get("deliveries", [])
        print("Deliveries in first recorded over:", len(deliveries))

        if deliveries:
            print("First delivery:")
            print(json.dumps(deliveries[0], indent=2))
