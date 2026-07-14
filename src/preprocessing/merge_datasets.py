import os
import json
import pandas as pd

# ==========================
# PATHS
# ==========================

MATCH_DIR = "data/raw/fifa"
RESULTS_FILE = "data/raw/results/worldcup_results.json"

# ==========================
# HELPER FUNCTIONS
# ==========================

def stat(match, key, team):
    return match["stats"][key][0 if team == 1 else 1]


def phase_in(match, key, team):
    return match["phases_in"][key][0 if team == 1 else 1]


def phase_out(match, key, team):
    return match["phases_out"][key][0 if team == 1 else 1]


# ==========================
# LOAD MATCH STATS
# ==========================

stats_rows = []

for filename in os.listdir(MATCH_DIR):

    if not filename.endswith(".json"):
        continue

    with open(os.path.join(MATCH_DIR, filename), "r") as f:
        match = json.load(f)

    row = {

        "date": match["date"],
        "team1": match["team1"],
        "team2": match["team2"],

        # -----------------
        # ATTACK
        # -----------------

        "xg1": stat(match,"xg",1),
        "xg2": stat(match,"xg",2),

        "shots1": stat(match,"shots",1),
        "shots2": stat(match,"shots",2),

        "shots_on_target1": stat(match,"shots_sub",1),
        "shots_on_target2": stat(match,"shots_sub",2),

        "crosses1": stat(match,"crosses",1),
        "crosses2": stat(match,"crosses",2),

        "line_breaks1": stat(match,"line_breaks",1),
        "line_breaks2": stat(match,"line_breaks",2),

        "def_line_breaks1": stat(match,"def_line_breaks",1),
        "def_line_breaks2": stat(match,"def_line_breaks",2),

        "receptions1": stat(match,"receptions",1),
        "receptions2": stat(match,"receptions",2),

        "ball_prog1": stat(match,"ball_prog",1),
        "ball_prog2": stat(match,"ball_prog",2),

        # -----------------
        # POSSESSION
        # -----------------

        "possession1": stat(match,"possession",1),
        "possession2": stat(match,"possession",2),

        "passes1": stat(match,"passes",1),
        "passes2": stat(match,"passes",2),

        "pass_pct1": stat(match,"pass_pct",1),
        "pass_pct2": stat(match,"pass_pct",2),

        # -----------------
        # DEFENCE
        # -----------------

        "pressures1": stat(match,"pressures",1),
        "pressures2": stat(match,"pressures",2),

        "pressures_success1": stat(match,"pressures_sub",1),
        "pressures_success2": stat(match,"pressures_sub",2),

        "forced_turnovers1": stat(match,"forced_turnovers",1),
        "forced_turnovers2": stat(match,"forced_turnovers",2),

        "second_balls1": stat(match,"second_balls",1),
        "second_balls2": stat(match,"second_balls",2),

        # -----------------
        # PHYSICAL
        # -----------------

        "distance1": stat(match,"distance",1),
        "distance2": stat(match,"distance",2),

        "sprint_distance1": stat(match,"sprint_dist",1),
        "sprint_distance2": stat(match,"sprint_dist",2),

        # -----------------
        # BUILD-UP PHASES
        # -----------------

        "build_up_unopp1": phase_in(match,"build_up_unopp",1),
        "build_up_unopp2": phase_in(match,"build_up_unopp",2),

        "build_up_opp1": phase_in(match,"build_up_opp",1),
        "build_up_opp2": phase_in(match,"build_up_opp",2),

        "progression1": phase_in(match,"progression",1),
        "progression2": phase_in(match,"progression",2),

        "final_third1": phase_in(match,"final_third",1),
        "final_third2": phase_in(match,"final_third",2),

        "long_ball1": phase_in(match,"long_ball",1),
        "long_ball2": phase_in(match,"long_ball",2),

        "transition1": phase_in(match,"att_transition",1),
        "transition2": phase_in(match,"att_transition",2),

        "counter1": phase_in(match,"counter",1),
        "counter2": phase_in(match,"counter",2),

        "set_piece1": phase_in(match,"set_piece",1),
        "set_piece2": phase_in(match,"set_piece",2),

        # -----------------
        # DEFENSIVE PHASES
        # -----------------

        "high_press1": phase_out(match,"high_press",1),
        "high_press2": phase_out(match,"high_press",2),

        "mid_press1": phase_out(match,"mid_press",1),
        "mid_press2": phase_out(match,"mid_press",2),

        "low_press1": phase_out(match,"low_press",1),
        "low_press2": phase_out(match,"low_press",2),

        "high_block1": phase_out(match,"high_block",1),
        "high_block2": phase_out(match,"high_block",2),

        "mid_block1": phase_out(match,"mid_block",1),
        "mid_block2": phase_out(match,"mid_block",2),

        "low_block1": phase_out(match,"low_block",1),
        "low_block2": phase_out(match,"low_block",2),

        "recovery1": phase_out(match,"recovery",1),
        "recovery2": phase_out(match,"recovery",2),

        "def_transition1": phase_out(match,"def_transition",1),
        "def_transition2": phase_out(match,"def_transition",2),

        "counter_press1": phase_out(match,"counter_press",1),
        "counter_press2": phase_out(match,"counter_press",2),

        # -----------------
        # FORMATION
        # -----------------

        "formation1": match["formation"][0],
        "formation2": match["formation"][1],
    }

    stats_rows.append(row)

stats_df = pd.DataFrame(stats_rows)

# ==========================
# LOAD RESULTS
# ==========================

with open(RESULTS_FILE, "r") as f:
    results = json.load(f)

results_rows = []

for match in results["matches"]:

    # Skip fixtures that don't have results yet
    if "score" not in match:
        continue

    if "ft" not in match["score"]:
        continue

    if match["score"]["ft"] is None:
        continue

    goals1 = match["score"]["ft"][0]
    goals2 = match["score"]["ft"][1]

    if goals1 > goals2:
        result = "Home Win"
    elif goals1 < goals2:
        result = "Away Win"
    else:
        result = "Draw"

    results_rows.append({

        "date": match["date"],
        "team1": match["team1"],
        "team2": match["team2"],

        "goals1": goals1,
        "goals2": goals2,

        "round": match["round"],
        "group": match.get("group", ""),

        "result": result,
        "btts": int(goals1 > 0 and goals2 > 0),
        "total_goals": goals1 + goals2,
        "goal_difference": goals1 - goals2,
        "over_2_5": int(goals1 + goals2 >= 3)

    })

results_df = pd.DataFrame(results_rows)

# ==========================
# MERGE
# ==========================

merged = stats_df.merge(
    results_df,
    on=["date","team1","team2"],
    how="inner"
)

print(merged.head())
print(f"\nMerged {len(merged)} matches")

merged.to_csv(
    "data/processed/final_dataset.csv",
    index=False
)

print("\nSaved to data/processed/final_dataset.csv")