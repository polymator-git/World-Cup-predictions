import os
from collections import defaultdict

import pandas as pd

# ==========================================
# LOAD DATA
# ==========================================

df = pd.read_csv("data/processed/final_dataset.csv")

df["date"] = pd.to_datetime(df["date"])
df = df.sort_values("date").reset_index(drop=True)

# ==========================================
# DETECT ALL STATS AUTOMATICALLY
# ==========================================

ignore = {
    "date",
    "team",
    "formation",
    "goal",
    "round",
    "group",
    "result",
    "btts",
    "total_goals",
    "goal_difference",
    "over_2_5",
}

stats = []

for col in df.columns:

    if col.endswith("1"):

        base = col[:-1]

        if any(base.startswith(x) for x in ignore):
            continue

        stats.append(base)

print(f"\nDetected {len(stats)} stats:")
print(stats)

# ==========================================
# LEAGUE AVERAGES
# ==========================================

league_avg = {}

for stat in stats:

    league_avg[stat] = (
        df[f"{stat}1"].sum() +
        df[f"{stat}2"].sum()
    ) / (2 * len(df))

# ==========================================
# TEAM HISTORY
# ==========================================

team_history = defaultdict(lambda: defaultdict(list))

# ==========================================
# HELPER
# ==========================================

def get_average(team, stat):

    values = team_history[team][stat][-5:]

    if len(values) == 0:
        return league_avg[stat]

    return sum(values) / len(values)

# ==========================================
# BUILD FEATURES
# ==========================================

feature_rows = []

for _, match in df.iterrows():

    team1 = match["team1"]
    team2 = match["team2"]

    row = {

        "date": match["date"],

        "team1": team1,
        "team2": team2,

    }

    # --------------------------
    # Automatically create
    # rolling averages
    # --------------------------

    for stat in stats:

        row[f"team1_avg_{stat}"] = get_average(team1, stat)
        row[f"team2_avg_{stat}"] = get_average(team2, stat)

    # --------------------------
    # TARGETS
    # --------------------------

    row["result"] = match["result"]
    row["btts"] = match["btts"]
    row["total_goals"] = match["total_goals"]
    row["goal_difference"] = match["goal_difference"]
    row["over_2_5"] = match["over_2_5"]

    feature_rows.append(row)

    # --------------------------
    # Update history
    # --------------------------

    for stat in stats:

        team_history[team1][stat].append(match[f"{stat}1"])
        team_history[team2][stat].append(match[f"{stat}2"])

# ==========================================
# SAVE
# ==========================================

features = pd.DataFrame(feature_rows)

os.makedirs("data/processed", exist_ok=True)

features.to_csv(
    "data/processed/features.csv",
    index=False
)

print("\nCreated", len(features), "training examples.")
print("Saved to data/processed/features.csv")

print(features.head())