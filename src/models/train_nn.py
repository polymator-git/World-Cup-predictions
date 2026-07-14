import pandas as pd
import torch
import torch.nn as nn

from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# -----------------------
# Load Dataset
# -----------------------

df = pd.read_csv("data/processed/features.csv")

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

# -----------------------
# Encode labels
# -----------------------

encoder = LabelEncoder()
y = encoder.fit_transform(y)

# -----------------------
# Scale Features
# -----------------------

scaler = StandardScaler()
X = scaler.fit_transform(X)

# -----------------------
# Train/Test Split
# -----------------------

split = int(len(X) * 0.7)

X_train = torch.tensor(X[:split], dtype=torch.float32)
X_test = torch.tensor(X[split:], dtype=torch.float32)

y_train = torch.tensor(y[:split], dtype=torch.long)
y_test = torch.tensor(y[split:], dtype=torch.long)

# -----------------------
# Neural Network
# -----------------------

class MatchPredictor(nn.Module):

    def __init__(self, input_size):

        super().__init__()

        self.net = nn.Sequential(

            nn.Linear(input_size, 64),
            nn.ReLU(),

            nn.Dropout(0.3),

            nn.Linear(64, 32),
            nn.ReLU(),

            nn.Dropout(0.3),

            nn.Linear(32, 16),
            nn.ReLU(),

            nn.Linear(16, 3)

        )

    def forward(self, x):

        return self.net(x)


model = MatchPredictor(X_train.shape[1])

criterion = nn.CrossEntropyLoss()

optimizer = torch.optim.Adam(
    model.parameters(),
    lr=0.001
)

# -----------------------
# Training
# -----------------------

epochs = 300

for epoch in range(epochs):

    model.train()

    optimizer.zero_grad()

    outputs = model(X_train)

    loss = criterion(outputs, y_train)

    loss.backward()

    optimizer.step()

    if epoch % 25 == 0:

        print(
            f"Epoch {epoch:3d} | Loss = {loss.item():.4f}"
        )

# -----------------------
# Testing
# -----------------------

model.eval()

with torch.no_grad():

    predictions = model(X_test)

    predictions = torch.argmax(predictions, dim=1)

accuracy = accuracy_score(
    y_test,
    predictions
)

print("\nAccuracy:", accuracy)

print("\nClassification Report")

print(classification_report(
    y_test,
    predictions
))

print("\nConfusion Matrix")

print(confusion_matrix(
    y_test,
    predictions
))