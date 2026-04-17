from sklearn.tree import DecisionTreeClassifier
import pickle

# Dataset
X = [
    [25, 30000],
    [35, 60000],
    [45, 80000]
]

y = [0, 1, 1]

# Train model
model = DecisionTreeClassifier()
model.fit(X, y)

# Save model
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model saved successfully!")