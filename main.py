import dlt
from dlt.destinations import filesystem

from app.extract import fetch_salesforce_data, fetch_salesforce_table_name
from config.cloud_run import get_task_index
from config.salesforce import get_sf_credentials
from utils.logger import get_logger

logger = get_logger()

if __name__ == "__main__":
    try:
        logger.info("Starting Salesforce pipeline execution.")
        pipeline = dlt.pipeline(
            pipeline_name="salesforce_pipeline",
            destination=filesystem(),
            dataset_name="salesforce_raw",
        )

        sf = get_sf_credentials()
        index = get_task_index()
        logger.info("Using task index: [%s]", index)

        load_info = pipeline.run(
            dlt.resource(
                fetch_salesforce_data(sf, index),
                name=fetch_salesforce_table_name(index),
                write_disposition="append",
                file_format="parquet",
            ),
        )
        logger.info("Pipeline load completed: %s", load_info)

    except Exception:
        logger.exception("Unhandled error during pipeline execution.")
        raise
