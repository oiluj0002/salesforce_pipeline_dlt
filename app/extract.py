from typing import TypedDict

import yaml
from simple_salesforce import Salesforce

from utils.logger import get_logger

logger = get_logger()


class TablesConfig(TypedDict):
    object: str
    fields: list[str]
    date_filter: str


def _load_yaml():
    try:
        with open("tables.yaml", "r") as file:
            data = yaml.safe_load(file)
            if not data or "tables" not in data:
                raise ValueError("Invalid YAML: missing 'tables' key.")
            return data
    except FileNotFoundError:
        logger.exception("tables.yaml file not found.")
        raise
    except yaml.YAMLError:
        logger.exception("Failed to parse YAML in tables.yaml.")
        raise
    except Exception:
        logger.exception("Unexpected error while loading tables.yaml.")
        raise


def _fetch_salesforce_config() -> list[TablesConfig]:
    data = _load_yaml()
    tables = data.get("tables", {})
    if not isinstance(tables, dict) or not tables:
        raise ValueError("Invalid configuration: 'tables' is empty or malformed.")
    return list(tables.values())


def fetch_salesforce_table_name(index: int = 0) -> str:
    data = _load_yaml()
    tables = list(data["tables"].keys())

    if index >= len(tables):
        logger.error(
            "Index out of range while fetching table name: index=%s, total=%s",
            index,
            len(tables),
        )
        raise IndexError(f"Index {index} is out of range for tables configuration.")

    logger.info("Selected table: [%s]", tables[index])
    return tables[index]


def fetch_salesforce_data(sf: Salesforce, index: int = 0):
    tables = _fetch_salesforce_config()

    if index >= len(tables):
        logger.error(
            "Index out of range while fetching data: index=%s, total=%s",
            index,
            len(tables),
        )
        raise IndexError(f"Index {index} is out of range for tables configuration.")

    object_name = tables[index]["object"]
    fields = tables[index]["fields"]

    query = f"SELECT {', '.join(fields)} FROM {object_name}"
    logger.info(
        "Executing Salesforce query in object [%s] with number of fields: %s",
        object_name,
        len(fields),
    )

    try:
        result = sf.query(query)
        yield result["records"]

        while not result["done"]:
            logger.info("Fetching next batch of records...")
            result = sf.query_more(result["nextRecordsUrl"], True)
            yield result["records"]
    except Exception:
        logger.exception(
            "Failed to execute Salesforce query: object [%s]",
            object_name,
        )
        raise
