
import pandas as pd

matches = pd.read_csv("data/processed/matches.csv")

print("MATCHES BY RESULT TYPE")
print(matches["result_type"].value_counts(dropna=False).to_string())

print("\nTIED MATCHES AND SUPER OVER WINNERS")
ties = matches[matches["result_type"] == "tie"]

print(
    ties[["date", "team1", "team2", "eliminator_winner"]]
    .head(10)
    .to_string(index=False)
)

print("\nNO-RESULT MATCHES")
no_results = matches[matches["result_type"] == "no result"]

print(
    no_results[["date", "team1", "team2"]]
    .head(10)
    .to_string(index=False)
)
