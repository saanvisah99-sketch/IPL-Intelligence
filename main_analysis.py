
import pandas as pd
import ast
import os

# ==========================================
# IPL INTELLIGENCE - MAIN ANALYSIS
# ==========================================

print("\n======================================")
print("       IPL INTELLIGENCE")
print("       COMPLETE DATA ANALYSIS")
print("======================================")

os.makedirs("data/processed", exist_ok=True)

matches = pd.read_csv("data/processed/matches.csv")
deliveries = pd.read_csv("data/processed/deliveries.csv")


# ==========================================
# STANDARDIZE TEAM NAMES
# ==========================================

team_mapping = {
    "Royal Challengers Bangalore": "Royal Challengers Bengaluru",
    "Kings XI Punjab": "Punjab Kings",
    "Delhi Daredevils": "Delhi Capitals",
    "Rising Pune Supergiants": "Rising Pune Supergiant"
}

team_columns = [
    "team1", "team2", "winner",
    "toss_winner", "eliminator_winner"
]

for column in team_columns:
    matches[column] = matches[column].replace(team_mapping)

deliveries["batting_team"] = deliveries["batting_team"].replace(
    team_mapping
)


# ==========================================
# STANDARDIZE VENUE NAMES
# ==========================================

venue_mapping = {
    "M.Chinnaswamy Stadium": "M Chinnaswamy Stadium, Bengaluru",
    "M Chinnaswamy Stadium": "M Chinnaswamy Stadium, Bengaluru",
    "M Chinnaswamy Stadium, Bengaluru": "M Chinnaswamy Stadium, Bengaluru",

    "Arun Jaitley Stadium": "Arun Jaitley Stadium, Delhi",
    "Arun Jaitley Stadium, Delhi": "Arun Jaitley Stadium, Delhi",

    "Wankhede Stadium": "Wankhede Stadium, Mumbai",
    "Wankhede Stadium, Mumbai": "Wankhede Stadium, Mumbai",

    "Brabourne Stadium": "Brabourne Stadium, Mumbai",

    "Punjab Cricket Association IS Bindra Stadium":
        "Punjab Cricket Association IS Bindra Stadium, Mohali",

    "Punjab Cricket Association IS Bindra Stadium, Mohali, Chandigarh":
        "Punjab Cricket Association IS Bindra Stadium, Mohali"
}

matches["venue"] = (
    matches["venue"]
    .astype("string")
    .str.strip()
    .replace(venue_mapping)
)


# ==========================================
# BASIC DATA PREPARATION
# ==========================================

matches["effective_winner"] = matches["winner"].fillna(
    matches["eliminator_winner"]
)

deliveries["batter_runs"] = pd.to_numeric(
    deliveries["batter_runs"], errors="coerce"
).fillna(0)

deliveries["total_runs"] = pd.to_numeric(
    deliveries["total_runs"], errors="coerce"
).fillna(0)

deliveries["over"] = pd.to_numeric(
    deliveries["over"], errors="coerce"
)

deliveries["is_wicket"] = pd.to_numeric(
    deliveries["is_wicket"], errors="coerce"
).fillna(0)

matches["result_type"] = (
    matches["result_type"].fillna("").astype(str).str.strip().str.lower()
)


# ==========================================
# HELPER FUNCTIONS
# ==========================================

def save_result(df, filename):
    df.to_csv(
        f"data/processed/{filename}.csv",
        index=False
    )
    print(f"Saved: {filename}.csv")


def print_result(title, df, rows=None):
    print(f"\n{title}")
    print("-" * 70)

    if rows is not None:
        print(df.head(rows).to_string(index=False))
    else:
        print(df.to_string(index=False))


def parse_wickets(value):
    if pd.isna(value):
        return []

    try:
        result = ast.literal_eval(str(value))

        if isinstance(result, list):
            return [str(x).strip().lower() for x in result]

        return [str(result).strip().lower()]

    except (ValueError, SyntaxError):
        return [str(value).strip().lower()]


CREDITED_WICKETS = {
    "bowled",
    "caught",
    "caught and bowled",
    "lbw",
    "stumped",
    "hit wicket"
}


# ==========================================
# ANALYSIS 1: OVERALL IPL STATISTICS
# ==========================================

def overall_analysis():

    print("\n========== ANALYSIS 1: OVERALL IPL ==========")

    team_wins = (
        matches["effective_winner"]
        .value_counts()
        .reset_index()
    )

    team_wins.columns = ["team", "total_wins"]

    print_result("TOP 10 TEAMS BY WINS", team_wins, 10)

    top_batters = deliveries.groupby("batter").agg(
        total_runs=("batter_runs", "sum")
    ).reset_index()

    top_batters = top_batters.sort_values(
        "total_runs", ascending=False
    )

    print_result("TOP 10 BATTERS", top_batters, 10)

    bowling_data = deliveries.copy()

    bowling_data["parsed_wickets"] = (
        bowling_data["wicket_types"].apply(parse_wickets)
    )

    bowling_data = bowling_data.explode("parsed_wickets")

    bowling_data["credited_wicket"] = (
        bowling_data["parsed_wickets"].isin(CREDITED_WICKETS)
    )

    top_bowlers = bowling_data.groupby("bowler").agg(
        wickets=("credited_wicket", "sum")
    ).reset_index()

    top_bowlers = top_bowlers.sort_values(
        "wickets", ascending=False
    )

    print_result("TOP 10 BOWLERS", top_bowlers, 10)

    save_result(team_wins, "overall_team_wins")
    save_result(top_batters, "overall_top_batters")
    save_result(top_bowlers, "overall_top_bowlers")


# ==========================================
# ANALYSIS 2: SEASON-WISE ANALYSIS
# ==========================================

def season_analysis():

    print("\n========== ANALYSIS 2: SEASON ANALYSIS ==========")

    season_matches = matches.groupby("season").agg(
        matches_played=("match_id", "nunique")
    ).reset_index()

    match_runs = deliveries.groupby("match_id").agg(
        total_runs=("total_runs", "sum"),
        total_wickets=("is_wicket", "sum")
    ).reset_index()

    season_data = matches[
        ["match_id", "season"]
    ].merge(match_runs, on="match_id", how="left")

    season_data = season_data.groupby("season").agg(
        total_runs=("total_runs", "sum"),
        total_wickets=("total_wickets", "sum")
    ).reset_index()

    season_analysis_data = season_matches.merge(
        season_data, on="season", how="left"
    )

    season_analysis_data["average_runs_per_match"] = (
        season_analysis_data["total_runs"] /
        season_analysis_data["matches_played"]
    ).round(2)

    print_result("SEASON-WISE STATISTICS", season_analysis_data)

    highest_scoring = season_analysis_data.loc[
        season_analysis_data["total_runs"].idxmax()
    ]

    print("\nHighest scoring season:", highest_scoring["season"])
    print("Total runs:", highest_scoring["total_runs"])

    seasonal_wins = matches.dropna(
        subset=["effective_winner"]
    ).groupby(
        ["season", "effective_winner"]
    ).size().reset_index(name="wins")

    seasonal_wins = seasonal_wins.sort_values(
        ["season", "wins"],
        ascending=[True, False]
    )

    seasonal_wins = seasonal_wins.drop_duplicates("season")

    seasonal_wins = seasonal_wins.rename(
        columns={"effective_winner": "team"}
    )

    print_result("MOST WINS BY TEAM PER SEASON", seasonal_wins)

    save_result(season_analysis_data, "season_analysis")
    save_result(seasonal_wins, "season_team_wins")


# ==========================================
# ANALYSIS 3: TEAM PERFORMANCE
# ==========================================

def team_analysis():

    print("\n========== ANALYSIS 3: TEAM PERFORMANCE ==========")

    teams = pd.unique(
        pd.concat([
            matches["team1"],
            matches["team2"]
        ]).dropna()
    )

    results = []

    for team in teams:

        played = matches[
            (matches["team1"] == team) |
            (matches["team2"] == team)
        ]

        total_matches = played["match_id"].nunique()

        wins = (
            played["effective_winner"] == team
        ).sum()

        no_results = (
            played["result_type"] == "no result"
        ).sum()

        tied = (
            (played["result_type"] == "tie") &
            played["effective_winner"].isna()
        ).sum()

        losses = total_matches - wins - tied - no_results

        decided_matches = total_matches - tied - no_results

        win_percentage = (
            wins / decided_matches * 100
            if decided_matches else 0
        )

        results.append({
            "team": team,
            "matches_played": total_matches,
            "wins": wins,
            "losses": losses,
            "tied_matches": tied,
            "no_results": no_results,
            "win_percentage": round(win_percentage, 2)
        })

    team_data = pd.DataFrame(results)

    team_data = team_data.sort_values(
        "wins", ascending=False
    )

    print_result("TEAM PERFORMANCE", team_data)

    save_result(team_data, "team_analysis")


# ==========================================
# ANALYSIS 4: TOSS IMPACT
# ==========================================

def toss_analysis():

    print("\n========== ANALYSIS 4: TOSS IMPACT ==========")

    valid = matches.dropna(
        subset=["toss_winner", "effective_winner"]
    ).copy()

    valid["toss_winner_won_match"] = (
        valid["toss_winner"] == valid["effective_winner"]
    )

    toss_team = valid.groupby("toss_winner").agg(
        tosses_won=("match_id", "count"),
        matches_won=("toss_winner_won_match", "sum")
    ).reset_index()

    toss_team["win_percentage"] = (
        toss_team["matches_won"] /
        toss_team["tosses_won"] * 100
    ).round(2)

    toss_team = toss_team.sort_values(
        "win_percentage", ascending=False
    )

    print_result("TOSS WINNER SUCCESS BY TEAM", toss_team)

    decision = valid.groupby("toss_decision").agg(
        total_matches=("match_id", "count"),
        toss_winner_match_wins=(
            "toss_winner_won_match", "sum"
        )
    ).reset_index()

    decision["win_percentage"] = (
        decision["toss_winner_match_wins"] /
        decision["total_matches"] * 100
    ).round(2)

    print_result("TOSS DECISION ANALYSIS", decision)

    total = len(valid)
    won = valid["toss_winner_won_match"].sum()

    print("\nOVERALL TOSS IMPACT")
    print("Matches:", total)
    print("Toss winner won:", won)
    print("Toss winner lost:", total - won)

    print(
        "Success percentage:",
        round(won / total * 100, 2) if total else 0
    )

    save_result(toss_team, "toss_team_analysis")
    save_result(decision, "toss_decision_analysis")


# ==========================================
# ANALYSIS 5: BATTING ANALYSIS
# ==========================================

def batting_analysis():

    print("\n========== ANALYSIS 5: BATTING ==========")

    batting = deliveries.groupby("batter").agg(
        total_runs=("batter_runs", "sum"),
        delivery_records=("batter_runs", "count"),
        fours=("batter_runs", lambda x: (x == 4).sum()),
        sixes=("batter_runs", lambda x: (x == 6).sum())
    ).reset_index()

    batting["boundaries"] = (
        batting["fours"] + batting["sixes"]
    )

    batting = batting.sort_values(
        "total_runs", ascending=False
    )

    print_result("TOP 20 BATTERS", batting, 20)

    save_result(batting, "batting_analysis")


# ==========================================
# ANALYSIS 6: BOWLING ANALYSIS
# ==========================================

def bowling_analysis():

    print("\n========== ANALYSIS 6: BOWLING ==========")

    data = deliveries.copy()

    data["parsed_wickets"] = (
        data["wicket_types"].apply(parse_wickets)
    )

    wicket_data = data.explode("parsed_wickets")

    wicket_data["credited_wicket"] = (
        wicket_data["parsed_wickets"].isin(CREDITED_WICKETS)
    )

    wickets = wicket_data.groupby("bowler").agg(
        wickets=("credited_wicket", "sum")
    )

    delivery_counts = data.groupby("bowler").agg(
        delivery_records=("match_id", "count")
    )

    bowling = wickets.join(delivery_counts).reset_index()

    bowling = bowling.sort_values(
        "wickets", ascending=False
    )

    print_result("TOP 20 BOWLERS", bowling, 20)

    save_result(bowling, "bowling_analysis")


# ==========================================
# ANALYSIS 7: VENUE ANALYSIS
# ==========================================

def venue_analysis():

    print("\n========== ANALYSIS 7: VENUE ANALYSIS ==========")

    venue_matches = matches.groupby("venue").agg(
        matches_played=("match_id", "nunique")
    ).reset_index()

    match_runs = deliveries.groupby("match_id").agg(
        total_runs=("total_runs", "sum")
    ).reset_index()

    venue_data = matches[
        ["match_id", "venue"]
    ].merge(match_runs, on="match_id", how="left")

    venue_runs = venue_data.groupby("venue").agg(
        total_runs=("total_runs", "sum")
    ).reset_index()

    venue = venue_matches.merge(
        venue_runs, on="venue", how="left"
    )

    venue["average_runs_per_match"] = (
        venue["total_runs"] /
        venue["matches_played"]
    ).round(2)

    venue = venue[venue["matches_played"] >= 10]

    venue = venue.sort_values(
        "average_runs_per_match", ascending=False
    )

    print_result("VENUE PERFORMANCE", venue, 20)

    save_result(venue, "venue_analysis")


# ==========================================
# ANALYSIS 8: MATCH RESULT ANALYSIS
# ==========================================

def match_result_analysis():

    print("\n========== ANALYSIS 8: MATCH RESULTS ==========")

    first_innings = deliveries[
        deliveries["innings"] == 1
    ].groupby("match_id").agg(
        first_innings_team=("batting_team", "first")
    ).reset_index()

    results = matches.merge(
        first_innings, on="match_id", how="left"
    )

    results["result_category"] = "Unresolved"

    valid_results = (
        results["effective_winner"].notna() &
        results["first_innings_team"].notna() &
        results["result_type"].ne("no result")
    )

    results.loc[
        valid_results &
        (
            results["effective_winner"] ==
            results["first_innings_team"]
        ),
        "result_category"
    ] = "Defended total"

    results.loc[
        valid_results &
        (
            results["effective_winner"] !=
            results["first_innings_team"]
        ),
        "result_category"
    ] = "Chased successfully"

    results.loc[
        results["result_type"] == "tie",
        "result_category"
    ] = "Tied"

    results.loc[
        results["result_type"] == "no result",
        "result_category"
    ] = "No result"

    result_counts = (
        results["result_category"]
        .value_counts()
        .reset_index()
    )

    result_counts.columns = ["result", "matches"]

    print_result("CHASING VS DEFENDING", result_counts)

    def get_margin(value, margin_type):

        if pd.isna(value):
            return None

        try:
            parsed = ast.literal_eval(str(value))

            if isinstance(parsed, dict):
                return parsed.get(margin_type)

        except (ValueError, SyntaxError):
            pass

        return None

    results["runs_margin"] = results["outcome_by"].apply(
        lambda x: get_margin(x, "runs")
    )

    results["wickets_margin"] = results["outcome_by"].apply(
        lambda x: get_margin(x, "wickets")
    )

    print("\nRun-margin results:", results["runs_margin"].notna().sum())
    print("Wicket-margin results:", results["wickets_margin"].notna().sum())

    print("\nWINNING MARGIN SUMMARY")
    print(
        results[["runs_margin", "wickets_margin"]]
        .describe()
        .round(2)
    )

    save_result(results, "match_result_analysis")
    save_result(result_counts, "chasing_vs_defending")


# ==========================================
# ANALYSIS 9: PLAYER PERFORMANCE
# ==========================================

def player_analysis():

    print("\n========== ANALYSIS 9: PLAYER PERFORMANCE ==========")

    player_match = deliveries.groupby(
        ["match_id", "batter"]
    ).agg(
        runs_scored=("batter_runs", "sum")
    ).reset_index()

    player_match = player_match.merge(
        matches[["match_id", "season"]],
        on="match_id",
        how="left"
    )

    player = player_match.groupby("batter").agg(
        matches_batted=("match_id", "nunique"),
        total_runs=("runs_scored", "sum"),
        highest_score=("runs_scored", "max"),
        thirty_plus_scores=("runs_scored", lambda x: (x >= 30).sum()),
        fifty_plus_scores=("runs_scored", lambda x: (x >= 50).sum()),
        hundred_plus_scores=("runs_scored", lambda x: (x >= 100).sum())
    ).reset_index()

    player["thirty_plus_percentage"] = (
        player["thirty_plus_scores"] /
        player["matches_batted"] * 100
    ).round(2)

    player = player.sort_values(
        "total_runs", ascending=False
    )

    print_result("TOP 20 PLAYER PERFORMANCE", player, 20)

    season_player = player_match.groupby(
        ["season", "batter"]
    ).agg(
        total_runs=("runs_scored", "sum"),
        matches_batted=("match_id", "nunique")
    ).reset_index()

    season_player = season_player.sort_values(
        ["season", "total_runs"],
        ascending=[True, False]
    )

    print_result("SEASON-WISE PLAYER PERFORMANCE", season_player, 20)

    save_result(player, "player_performance")
    save_result(season_player, "season_player_analysis")


# ==========================================
# ANALYSIS 10: MATCH PHASE ANALYSIS
# ==========================================

def phase_analysis():

    print("\n========== ANALYSIS 10: MATCH PHASES ==========")

    def get_phase(over):

        if pd.isna(over):
            return "Unknown"

        if 0 <= over <= 5:
            return "Powerplay"

        elif 6 <= over <= 14:
            return "Middle Overs"

        elif 15 <= over <= 19:
            return "Death Overs"

        return "Other"

    data = deliveries.copy()

    data["phase"] = data["over"].apply(get_phase)

    phase = data.groupby("phase").agg(
        total_runs=("total_runs", "sum"),
        batter_runs=("batter_runs", "sum"),
        total_wickets=("is_wicket", "sum"),
        delivery_records=("match_id", "count")
    ).reset_index()

    phase = phase[
        phase["phase"].isin([
            "Powerplay",
            "Middle Overs",
            "Death Overs"
        ])
    ]

    phase["run_percentage"] = (
        phase["total_runs"] /
        phase["total_runs"].sum() * 100
    ).round(2)

    phase = phase.sort_values(
        "total_runs", ascending=False
    )

    print_result("PHASE-WISE PERFORMANCE", phase)

    save_result(phase, "phase_analysis")


# ==========================================
# RUN ALL ANALYSES
# ==========================================

if __name__ == "__main__":

    overall_analysis()
    season_analysis()
    team_analysis()
    toss_analysis()
    batting_analysis()
    bowling_analysis()
    venue_analysis()
    match_result_analysis()
    player_analysis()
    phase_analysis()

    print("\n======================================")
    print(" ALL 10 ANALYSES COMPLETED SUCCESSFULLY")
    print("======================================")
    print("All result files are in data/processed/")
