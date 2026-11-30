import requests
import json
from pathlib import Path
from datetime import datetime, timezone

# Official CFPB Consumer Complaint API
API_URL = "https://www.consumerfinance.gov/data-research/consumer-complaints/search/api/v1/"

def fetch_live_data():
    params = {
        "search_term": "fraud",
        "size": 50,
        "sort": "created_date_desc"
    }

    response = requests.get(
        API_URL,
        params=params,
        timeout=30
    )

    response.raise_for_status()

    data = response.json()
    complaints = []

    for item in data["hits"]["hits"]:
        record = item["_source"]

        complaints.append({
            "date": record.get("date_received"),
            "product": record.get("product"),
            "issue": record.get("issue"),
            "state": record.get("state")
        })

    return {
        "last_updated": datetime.now(timezone.utc).isoformat(),
        "source": "CFPB Consumer Complaint Database",
        "complaints": complaints
    }

# Save the latest API results
if __name__ == "__main__":
    data = fetch_live_data()

    folder = Path(__file__).parent

    with open(folder / "live_complaints.json", "w") as file:
        json.dump(data, file, indent=4)

    print("Live data updated successfully!")
    print("Complaints retrieved:", len(data["complaints"]))
