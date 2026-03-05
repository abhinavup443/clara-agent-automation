import os
import subprocess
import json

onboard_folder="data/onboarding_calls"

for file in os.listdir(onboard_folder):

    path=os.path.join(onboard_folder,file)

    updates=subprocess.check_output(
        ["python3","scripts/extract_onboarding_updates.py",path]
    )

    updates=json.loads(updates)

    account=file.split("_")[0]

    v1=f"outputs/accounts/{account}/v1/memo.json"

    patch_file="patch.json"

    json.dump(updates,open(patch_file,"w"))

    updated=subprocess.check_output(
        ["python3","scripts/apply_patch.py",v1,patch_file]
    )

    updated=json.loads(updated)

    os.makedirs(f"outputs/accounts/{account}/v2",exist_ok=True)

    json.dump(updated,open(f"outputs/accounts/{account}/v2/memo.json","w"),indent=2)

print("Onboarding pipeline complete")