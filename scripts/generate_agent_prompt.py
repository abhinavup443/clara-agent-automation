import json
import sys

def generate_prompt(account):

    company = account.get("company_name","Unknown Company")

    prompt = f"""
You are Clara, the AI dispatcher for {company}.

BUSINESS HOURS FLOW

1. Greet caller
2. Ask purpose
3. Collect name
4. Collect phone number
5. Determine if emergency

If emergency transfer immediately.

If non emergency route to dispatcher.

If transfer fails apologize and inform callback.

AFTER HOURS FLOW

1. Greet caller
2. Ask purpose
3. Confirm emergency

If emergency collect name phone number and address immediately.

Transfer to on call technician.

If transfer fails apologize and assure urgent follow up.

If non emergency collect request and confirm next day follow up.
"""

    agent = {
        "agent_name": f"{company}_dispatcher",
        "voice_style": "professional friendly",
        "system_prompt": prompt,
        "version": "v1"
    }

    return agent


if __name__ == "__main__":

    memo = sys.argv[1]

    with open(memo) as f:
        data = json.load(f)

    agent = generate_prompt(data)

    print(json.dumps(agent))