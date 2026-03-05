import json
import sys

old = json.load(open(sys.argv[1]))
new = json.load(open(sys.argv[2]))

changes = []

for key in new:
    if key not in old:
        changes.append(f"Added {key}")
    elif new[key] != old[key]:
        changes.append(f"Updated {key}")

print("\n".join(changes))