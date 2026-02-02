import pandas as pd
import matplotlib.pyplot as plt

# Load comparison results
data = pd.read_csv("results_comparison.csv")

# ---------- LINE PLOT: Latency vs Task ID ----------
plt.figure(figsize=(10, 6))

plt.plot(data["taskId"], data["ruleLatency"], label="Rule-Based", marker="o")
plt.plot(data["taskId"], data["mlLatency"], label="ML-Based", marker="s")
plt.plot(data["taskId"], data["randomLatency"], label="Random", marker="^")

plt.xlabel("Task ID")
plt.ylabel("Latency (ms)")
plt.title("Latency Comparison: Rule vs ML vs Random")
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.savefig("latency_comparison_line.png")
plt.show()

# ---------- BAR PLOT: Average Latency ----------
avg_rule = data["ruleLatency"].mean()
avg_ml = data["mlLatency"].mean()
avg_random = data["randomLatency"].mean()

plt.figure(figsize=(7, 5))
plt.bar(
    ["Rule-Based", "ML-Based", "Random"],
    [avg_rule, avg_ml, avg_random]
)

plt.ylabel("Average Latency (ms)")
plt.title("Average Latency Comparison")
plt.grid(axis="y")

plt.tight_layout()
plt.savefig("latency_comparison_bar.png")
plt.show()
