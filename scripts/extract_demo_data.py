import json
import re
import sys
import uuid

def extract_demo(transcript):

    data = {
        "account_id": str(uuid.uuid4())[:8],
        "company_name": None,
        "business_hours": {},
        "office_address": None,
        "services_supported": [],
        "emergency_definition": [],
        "questions_or_unknowns": [],
        "notes": "Extracted from demo call"
    }

    company = re.search(r"from ([A-Za-z ]+)", transcript)

    if company:
        data["company_name"] = company.group(1)

    if "sprinkler" in transcript.lower():
        data["services_supported"].append("sprinkler repair")

    if "alarm" in transcript.lower():
        data["services_supported"].append("fire alarm service")

    if "leak" in transcript.lower():
        data["emergency_definition"].append("sprinkler leak")

    if not data["business_hours"]:
        data["questions_or_unknowns"].append("business hours missing")

    return data


if __name__ == "__main__":

    file = sys.argv[1]

    with open(file) as f:
        transcript = f.read()

    print(json.dumps(extract_demo(transcript)))