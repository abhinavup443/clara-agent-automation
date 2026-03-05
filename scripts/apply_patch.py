import json
import sys

memo_file = sys.argv[1]
patch_file = sys.argv[2]

with open(memo_file) as f:
    memo = json.load(f)

with open(patch_file) as f:
    patch = json.load(f)

for key in patch:
    memo[key] = patch[key]

memo["notes"] = "Updated after onboarding"

print(json.dumps(memo))