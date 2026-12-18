
import pandas as pd

matches = pd.read_csv("data/processed/matches.csv")
deliveries = pd.read_csv("data/processed/deliveries.csv")

# 1. Matches without a recorded winner
print("=" * 55)
print("MATCHES WITHOUT A RECORDED WINNER")
print("=" * 55)

missing_winner = matches[
    matches["winner"].isna() | (matches["winner"].astype(str).str.strip() == "")
]

print("Number of matches:", len(missing_winner))

print(
    missing_winner[
        ["match_id", "date", "season", "team1", "team2", "venue"]
    ].to_string(index=False)
)

# 2. Matches with innings numbered above 2
print("\n" + "=" * 55)
print("MATCHES WITH MORE THAN TWO RECORDED INNINGS")
print("=" * 55)

innings_counts = deliveries.groupby("match_id")["innings"].nunique()
unusual_ids = innings_counts[innings_counts > 2].index

print("Number of matches:", len(unusual_ids))

if len(unusual_ids) > 0:
    unusual = deliveries[deliveries["match_id"].isin(unusual_ids)]

    summary = unusual.groupby(
        ["match_id", "innings", "batting_team"]
    )["total_runs"].sum().reset_index()

    print(summary.to_string(index=False))
else:
    print("No matches with more than two innings found.")

# 3. Check match IDs that do not match between the files
print("\n" + "=" * 55)
print("MATCH ID CONSISTENCY")
print("=" * 55)

match_ids = set(matches["match_id"].astype(str))
delivery_ids = set(deliveries["match_id"].astype(str))

print("Match IDs without deliveries:", len(match_ids - delivery_ids))
print("Delivery match IDs absent from matches.csv:", len(delivery_ids - match_ids))

print("\nDIAGNOSTICS COMPLETE")
