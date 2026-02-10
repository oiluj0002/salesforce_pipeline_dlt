import os

from dotenv import load_dotenv
from simple_salesforce import Salesforce

load_dotenv()


def get_sf_credentials():
    sf = Salesforce(
        consumer_key=os.getenv("SALESFORCE_CONSUMER_KEY"),
        consumer_secret=os.getenv("SALESFORCE_CONSUMER_SECRET"),
        domain=os.getenv("SALESFORCE_DOMAIN"),
    )
    return sf
