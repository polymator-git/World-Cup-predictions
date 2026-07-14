# FIFA World Cup Match Outcome Prediction

An end-to-end machine learning pipeline that predicts FIFA World Cup match outcomes using advanced FIFA match statistics and rolling team performance metrics.

---

## Overview

This project predicts the result of a football match (Home Win, Draw, Away Win) using machine learning models trained on advanced FIFA performance data.

The complete pipeline was built from scratch, including data preprocessing, feature engineering, model training, and evaluation.

---

## Dataset

The project uses official FIFA World Cup 2026 match data consisting of:

- 70 completed matches
- 34 advanced performance statistics per team
- Match results and metadata

Statistics include:

- Expected Goals (xG)
- Shots & Shots on Target
- Possession
- Passes & Pass Accuracy
- Ball Progression
- Line Breaks
- Pressures
- Forced Turnovers
- Recoveries
- Sprint Distance
- Build-up Play
- Transition Play
- Set Pieces
- Defensive Blocks
- Counter Presses
- and more

---

## Feature Engineering

Rather than using raw match statistics directly, the model learns from each team's recent form.

For every match, rolling averages from each team's previous five matches are computed automatically for every statistical category.

Examples include:

- Average xG
- Average Shots
- Average Possession
- Average Pass Accuracy
- Average Pressures
- Average Build-up Play
- Average Sprint Distance
- Average Recoveries

This results in over **70 engineered features** for every training example.

---

## Models

Implemented and evaluated:

- XGBoost Classifier
- PyTorch Feed-Forward Neural Network

Target classes:

- Home Win
- Draw
- Away Win

---

## Technologies

- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- PyTorch

---

## Future Improvements

- Team Elo/FIFA rankings
- Hyperparameter optimization
- Historical World Cup and international match data
- Tournament simulation
- Interactive prediction dashboard
