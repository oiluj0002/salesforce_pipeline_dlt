import os

from dotenv import load_dotenv

from utils.logger import get_logger

load_dotenv()

logger = get_logger(__name__)


def get_task_index() -> int:
    raw_value = os.getenv("CLOUD_RUN_TASK_INDEX", "0")
    try:
        return int(raw_value)
    except ValueError:
        logger.exception(
            "Invalid CLOUD_RUN_TASK_INDEX value: %s. Expected an integer.",
            raw_value,
        )
        raise
