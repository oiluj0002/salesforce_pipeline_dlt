import dlt
from simple_salesforce import Salesforce


@dlt.resource(table_name="salesforce_cases", write_disposition="replace")
def fetch_salesforce_cases(sf: Salesforce):
    query = "SELECT CaseNumber, CreatedDate, ClosedDate, CreatedById FROM Case LIMIT 1"
    print("Executing Salesforce query...")

    result = sf.query(query)

    yield result["records"]

    while not result["done"]:
        print("Fetching next batch of records...")
        result = sf.query_more(result["nextRecordsUrl"], True)
        yield result["records"]
