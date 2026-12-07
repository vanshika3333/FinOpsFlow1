
import duckdb

# Connect to our database
con = duckdb.connect("data/processed/finopsflow.duckdb")

# Display all records
print("CLOUD BILLING DATA:")
print(con.execute("SELECT * FROM cloud_billing").fetchdf())

# Display total cost by provider
print("\nTOTAL COST BY PROVIDER:")
print(con.execute("""
    SELECT provider, SUM(cost) AS total_cost
    FROM cloud_billing
    GROUP BY provider
""").fetchdf())

con.close()
