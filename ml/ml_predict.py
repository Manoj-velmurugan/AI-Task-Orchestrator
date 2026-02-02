import sys
import pandas as pd
import joblib

# Arguments from C++
task_size = int(sys.argv[1])
priority = int(sys.argv[2])

# Load trained model
model = joblib.load("/home/manoj23/ml-model/task_router_model.pkl")

# Prepare input
input_df = pd.DataFrame(
    [[task_size, priority]],
    columns=["taskSize", "priority"]
)

# Predict
prediction = model.predict(input_df)[0]

reverse_map = {0: "LOCAL", 1: "EDGE", 2: "CLOUD"}
result = reverse_map[prediction]

# Write result to file (C++ will read this)
with open("/home/manoj23/ml-model/ml_result.txt", "w") as f:
    f.write(result)
