import os

from dotenv import load_dotenv
from simple_salesforce import Salesforce

from utils.logger import get_logger

load_dotenv()

logger = get_logger(__name__)


def get_sf_credentials():
    consumer_key = os.getenv("SALESFORCE_CONSUMER_KEY")
    consumer_secret = os.getenv("SALESFORCE_CONSUMER_SECRET")
    domain = os.getenv("SALESFORCE_DOMAIN")

    missing = []
    if not consumer_key:
        missing.append("SALESFORCE_CONSUMER_KEY")
    if not consumer_secret:
        missing.append("SALESFORCE_CONSUMER_SECRET")
    if not domain:
        missing.append("SALESFORCE_DOMAIN")

    if missing:
        logger.error(
            "Missing required Salesforce environment variables: %s", ", ".join(missing)
        )
        raise ValueError(
            f"Missing Salesforce environment variables: {', '.join(missing)}"
        )

    try:
        sf = Salesforce(
            consumer_key=consumer_key,
            consumer_secret=consumer_secret,
            domain=domain,
        )
        logger.info("Salesforce client initialized successfully for domain=%s", domain)
        return sf
    except Exception:
        logger.exception("Failed to initialize Salesforce client.")
        raise
