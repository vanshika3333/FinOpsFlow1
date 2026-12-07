import duckdb
import pandas as pd
import matplotlib.pyplot as plt
import os

# Connect to database
con = duckdb.connect("data/processed/finopsflow.duckdb")

# Fetch cloud spending by provider
provider_data = con.execute("""
    SELECT provider, SUM(cost) AS total_cost
    FROM cloud_billing
    GROUP BY provider
""").fetchdf()

# Fetch spending by service
service_data = con.execute("""
    SELECT service, SUM(cost) AS total_cost
    FROM cloud_billing
    GROUP BY service
    ORDER BY total_cost DESC
""").fetchdf()

con.close()

# Create dashboard folder if it doesn't exist
os.makedirs("dashboards", exist_ok=True)

# Chart 1: Cloud provider comparison
plt.figure(figsize=(8, 5))
plt.bar(provider_data["provider"], provider_data["total_cost"])
plt.title("Cloud Spending: AWS vs Azure")
plt.xlabel("Cloud Provider")
plt.ylabel("Total Cost (USD)")
plt.tight_layout()
plt.savefig("dashboards/provider_comparison.png")
plt.show()

# Chart 2: Service-wise spending
plt.figure(figsize=(9, 5))
plt.bar(service_data["service"], service_data["total_cost"])
plt.title("Cloud Spending by Service")
plt.xlabel("Cloud Service")
plt.ylabel("Total Cost (USD)")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig("dashboards/service_cost.png")
plt.show()

print("Both cost charts generated successfully!")