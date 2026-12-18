import pandas as pd

matches = pd.read_csv("data/processed/matches.csv")

print("\n========== MATCH OUTCOME COLUMNS ==========")

print(matches[["winner", "result_type", "eliminator_winner"]].head(15))

print("\n========== RESULT TYPE COUNTS ==========")

print(matches["result_type"].value_counts(dropna=False))

print("\n========== MATCHES WITH BOTH WINNERS ==========")

both_winners = matches[
    matches["winner"].notna()
    & matches["eliminator_winner"].notna()
]

print(both_winners[
    ["winner", "result_type", "eliminator_winner"]
])

print("\n========== BLANK WINNER VALUES ==========")

print("Blank winner rows:", matches["winner"].fillna("").str.strip().eq("").sum())

print(
    "Blank eliminator winner rows:",
    matches["eliminator_winner"].fillna("").str.strip().eq("").sum()
)