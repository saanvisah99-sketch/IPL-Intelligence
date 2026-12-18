
import pandas as pd
from pathlib import Path

# Load the processed datasets
matches_path = Path("data/processed/matches.csv")
deliveries_path = Path("data/processed/deliveries.csv")

matches = pd.read_csv(matches_path)
deliveries = pd.read_csv(deliveries_path)

print("=" * 50)
print("IPL DATASET VALIDATION")
print("=" * 50)

# 1. Dataset sizes
print("\n1. DATASET SIZES")
print("Matches:", matches.shape)
print("Deliveries:", deliveries.shape)

# 2. Check duplicate records
print("\n2. DUPLICATE CHECKS")
print("Duplicate match IDs:", matches["match_id"].duplicated().sum())

delivery_keys = [
    "match_id", "innings", "over", "ball_in_over"
]
print(
    "Duplicate delivery keys:",
    deliveries.duplicated(subset=delivery_keys).sum()
)

# 3. Check missing values
print("\n3. MISSING VALUES")
print("Matches missing winner:", matches["winner"].isna().sum())
print("Deliveries missing batter:", deliveries["batter"].isna().sum())
print("Deliveries missing bowler:", deliveries["bowler"].isna().sum())
print("Deliveries missing total runs:", deliveries["total_runs"].isna().sum())

# 4. Check run values
print("\n4. RUNS CHECK")
print("Negative total runs:", (deliveries["total_runs"] < 0).sum())
print("Total runs recorded:", deliveries["total_runs"].sum())
print("Batter runs recorded:", deliveries["batter_runs"].sum())

# 5. Season overview
print("\n5. MATCHES BY SEASON")
print(matches["season"].value_counts(dropna=False).sort_index().to_string())

# 6. Innings run totals
print("\n6. RUNS BY INNINGS")
innings_runs = deliveries.groupby(
    ["match_id", "innings"]
)["total_runs"].sum()

print(innings_runs.groupby("innings").agg(
    ["count", "mean", "min", "max"]
).round(2).to_string())

# 7. Top run-scoring batters
print("\n7. TOP 10 BATTERS BY RECORDED RUNS")
top_batters = (
    deliveries.groupby("batter")["batter_runs"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)
print(top_batters.to_string())

# 8. Top bowlers by recorded wickets
print("\n8. TOP 10 BOWLERS BY RECORDED DISMISSALS")
top_bowlers = (
    deliveries[deliveries["is_wicket"] == 1]
    .groupby("bowler")["is_wicket"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)
print(top_bowlers.to_string())

print("\nVALIDATION FINISHED")
