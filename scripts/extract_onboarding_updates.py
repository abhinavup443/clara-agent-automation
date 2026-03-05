import json
import re
import sys

def extract_updates(transcript):

    updates = {}

    hours = re.search(r"(\d+) to (\d+)", transcript)

    if hours:
        updates["business_hours"] = {
            "start": hours.group(1),
            "end": hours.group(2)
        }

    if "pipe burst" in transcript.lower():
        updates["emergency_definition"] = ["sprinkler pipe burst"]

    return updates


if __name__ == "__main__":

    file = sys.argv[1]

    with open(file) as f:
        transcript = f.read()

    print(json.dumps(extract_updates(transcript)))