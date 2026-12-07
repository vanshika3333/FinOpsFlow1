
import pandas as pd
import duckdb
import glob
import os

# Find AWS and Azure CSV files
files = glob.glob("data/raw/*/*.csv")

# Combine both datasets
df = pd.concat(
    [pd.read_csv(file) for file in files],
    ignore_index=True
)

# Create processed folder if it doesn't exist
os.makedirs("data/processed", exist_ok=True)

# Connect to DuckDB
con = duckdb.connect("data/processed/finopsflow.duckdb")

# Store combined data in DuckDB
con.register("billing_df", df)
con.execute("""
    CREATE OR REPLACE TABLE cloud_billing AS
    SELECT * FROM billing_df
""")

# Verify the data
result = con.execute("""
    SELECT provider, COUNT(*) AS total_records,
           SUM(cost) AS total_cost
    FROM cloud_billing
    GROUP BY provider
""").fetchdf()

print("Data successfully loaded into DuckDB!")
print(result)

con.close()
