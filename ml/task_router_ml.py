import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib

# ---------------- LOAD DATA ----------------
data = pd.read_csv("results_rule_based.csv")

# ---------------- ENCODE OUTPUT ----------------
# LOCAL=0, EDGE=1, CLOUD=2
label_map = {"LOCAL": 0, "EDGE": 1, "CLOUD": 2}
data["label"] = data["selectedNode"].map(label_map)

# ---------------- FEATURES & TARGET ----------------
X = data[["taskSize", "priority"]]
y = data["label"]

# ---------------- TRAIN-TEST SPLIT ----------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ---------------- MODEL ----------------
model = DecisionTreeClassifier(max_depth=3)
model.fit(X_train, y_train)

# ---------------- EVALUATION ----------------
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print("Model Accuracy:", accuracy)

# ---------------- SAVE MODEL ----------------
joblib.dump(model, "task_router_model.pkl")
print("Model saved as task_router_model.pkl")

# ---------------- TEST PREDICTION ----------------
def predict_execution(task_size, priority):
    input_df = pd.DataFrame(
        [[task_size, priority]],
        columns=["taskSize", "priority"]
    )
    prediction = model.predict(input_df)[0]
    reverse_map = {0: "LOCAL", 1: "EDGE", 2: "CLOUD"}
    return reverse_map[prediction]


print("\nSample Predictions:")
print("Task size 5000 ->", predict_execution(5000, 1))
print("Task size 15000 ->", predict_execution(15000, 2))
	
