# ============================== DUCKDB SAMPLE ==============================
import duckdb

conn = duckdb.connect("salesforce_pipeline.duckdb")
print("\n--- DuckDB Sample ---")
print(conn.sql("SELECT * FROM salesforce_raw.cases LIMIT 5").show())
print(conn.sql("SELECT * FROM salesforce_raw.accounts LIMIT 5").show())
