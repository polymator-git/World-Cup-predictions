import json
import os
import pandas as pd

DATA_DIR = "data/raw/fifa"

rows = []

files = sorted(os.listdir(DATA_DIR))

for file in files:

    if not file.endswith(".json"):
        continue

    path = os.path.join(DATA_DIR, file)

    with open(path) as f:
        m = json.load(f)

    row = {
        "date": m["date"],

        "team1": m["team1"],
        "team2": m["team2"],

        "xg1": m["stats"]["xg"][0],
        "xg2": m["stats"]["xg"][1],

        "pos1": m["stats"]["possession"][0],
        "pos2": m["stats"]["possession"][1],

        "shots1": m["stats"]["shots"][0],
        "shots2": m["stats"]["shots"][1],

        "sot1": m["stats"]["shots_sub"][0],
        "sot2": m["stats"]["shots_sub"][1],

        "passes1": m["stats"]["passes"][0],
        "passes2": m["stats"]["passes"][1],

        "passpct1": m["stats"]["pass_pct"][0],
        "passpct2": m["stats"]["pass_pct"][1],

        "formation1": m["formation"][0],
        "formation2": m["formation"][1]
    }

    rows.append(row)

df = pd.DataFrame(rows)

print(df.head())

os.makedirs("data/processed", exist_ok=True)

df.to_csv("data/processed/matches.csv", index=False)

print()
print("Saved:", len(df), "matches")