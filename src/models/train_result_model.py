import pandas as pd

df = pd.read_csv("data/processed/features.csv")

print(df.head())
print(df.shape)
X = df.drop(columns=[
    "date",
    "team1",
    "team2",
    "result",
    "btts",
    "total_goals",
    "goal_difference",
    "over_2_5"
])


y = df["result"]


from xgboost import XGBClassifier
from sklearn.preprocessing import LabelEncoder


encoder = LabelEncoder()
y = encoder.fit_transform(df["result"])
split = int(len(df) * 0.7)

X_train = X[:split]
X_test = X[split:]

y_train = y[:split]
y_test = y[split:]

from xgboost import XGBClassifier

model = XGBClassifier(
    n_estimators=100,
    max_depth=2,
    learning_rate=0.1,
    random_state=42,
    eval_metric="mlogloss"
)

model.fit(X_train, y_train)
predictions = model.predict(X_test)

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

print("Accuracy:")
print(accuracy_score(y_test, predictions))

print("\nClassification Report")
print(classification_report(y_test, predictions))

print("\nConfusion Matrix")
print(confusion_matrix(y_test, predictions))




