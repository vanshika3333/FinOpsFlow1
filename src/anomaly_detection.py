
import duckdb
import pandas as pd
from sklearn.ensemble import IsolationForest

# Connect to DuckDB
con = duckdb.connect("data/processed/finopsflow.duckdb")

# Fetch cloud billing data
df = con.execute("""
    SELECT billing_date, provider, service, resource_id, cost
    FROM cloud_billing
""").fetchdf()

con.close()

# Check whether data exists
if len(df) < 5:
    raise ValueError("Not enough records for anomaly detection.")

# Train Isolation Forest model
model = IsolationForest(
    contamination=0.2,
    random_state=42
)

df["prediction"] = model.fit_predict(df[["cost"]])

# Convert predictions into readable labels
df["anomaly_status"] = df["prediction"].map({
    1: "Normal",
    -1: "Anomaly"
})

# Display results
print("\nCLOUD COST ANOMALY DETECTION")
print(df[[
    "provider",
    "service",
    "resource_id",
    "cost",
    "anomaly_status"
]].to_string(index=False))

# Display anomaly summary
print("\nANOMALY SUMMARY")
print(df["anomaly_status"].value_counts())

# Save results
df.to_csv("data/processed/anomaly_results.csv", index=False)

print("\nResults saved to data/processed/anomaly_results.csv")
