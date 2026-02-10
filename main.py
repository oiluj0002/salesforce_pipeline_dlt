import dlt

from app.fetch import fetch_salesforce_cases
from config.auth import get_sf_credentials

if __name__ == "__main__":
    pipeline = dlt.pipeline(
        pipeline_name="salesforce_cases_pipeline",
        destination="duckdb",
        dataset_name="salesforce_raw",
    )

    load_info = pipeline.run(fetch_salesforce_cases(get_sf_credentials()))
    print(load_info)

    # ============================== DUCKDB SAMPLE ==============================
    import duckdb

    conn = duckdb.connect("salesforce_cases_pipeline.duckdb")
    print("\n--- DuckDB Sample ---")
    print(conn.sql("SELECT * FROM salesforce_raw.salesforce_cases LIMIT 5").show())
