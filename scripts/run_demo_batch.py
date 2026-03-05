import os
import subprocess
import json

demo_folder = "data/demo_calls"

for file in os.listdir(demo_folder):

    path = os.path.join(demo_folder,file)

    memo = subprocess.check_output(
        ["python3","scripts/extract_demo_data.py",path]
    )

    memo=json.loads(memo)

    account=memo["account_id"]

    os.makedirs(f"outputs/accounts/{account}/v1",exist_ok=True)

    memo_path=f"outputs/accounts/{account}/v1/memo.json"

    json.dump(memo,open(memo_path,"w"),indent=2)

    agent=subprocess.check_output(
        ["python3","scripts/generate_agent_prompt.py",memo_path]
    )

    agent=json.loads(agent)

    json.dump(agent,open(f"outputs/accounts/{account}/v1/agent_spec.json","w"),indent=2)

print("Demo pipeline complete")