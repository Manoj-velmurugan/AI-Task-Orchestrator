from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)

# Load ML model
model = joblib.load("/home/manoj23/ml-model/task_router_model.pkl")

def rule_based(task_size):
    if task_size <= 1024:
        return "LOCAL"
    elif task_size <= 10240:
        return "EDGE"
    else:
        return "CLOUD"

def get_latency(node):
    if node == "LOCAL":
        return 5
    elif node == "EDGE":
        return 30
    else:
        return 200

@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        task_size = int(request.form["task_size"])
        priority = int(request.form["priority"])
        mode = request.form["mode"]

        if mode == "rule":
            node = rule_based(task_size)
        elif mode == "ml":
            df = pd.DataFrame([[task_size, priority]],
                              columns=["taskSize", "priority"])
            pred = model.predict(df)[0]
            node = {0: "LOCAL", 1: "EDGE", 2: "CLOUD"}[pred]
        else:
            import random
            node = random.choice(["LOCAL", "EDGE", "CLOUD"])

        latency = get_latency(node)

        result = {
            "node": node,
            "latency": latency,
            "mode": mode.upper()
        }

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
