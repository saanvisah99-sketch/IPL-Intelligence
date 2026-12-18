import pandas as pd

matches = pd.read_csv("data/processed/matches.csv")

# Select tied matches
tied_matches = matches[
    matches["result_type"].str.lower().eq("tie")
]

print("\n========== TIED MATCHES ==========")

print(
    tied_matches[
        [
            "match_id",
            "season",
            "team1",
            "team2",
            "winner",
            "result_type",
            "eliminator_winner"
        ]
    ].to_string(index=False)
)

print("\n========== TIED MATCH SUMMARY ==========")

print("Total tied matches:", len(tied_matches))

print(
    "Tied matches with eliminator winner:",
    tied_matches["eliminator_winner"].fillna("").str.strip().ne("").sum()
)