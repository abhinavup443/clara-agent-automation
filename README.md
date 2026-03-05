# Clara AI Automation Pipeline

## Overview

This project implements a zero-cost automation workflow that converts demo and onboarding calls into AI voice agent configurations.

The pipeline simulates the real onboarding automation used in Clara Answers.

Demo Call → Structured Memo → Agent Spec (v1)  
Onboarding Call → Update Memo → Agent Spec (v2)

---

## Project Structure

clara-agent-automation  
├── scripts  
│   ├── extract_demo_data.py  
│   ├── generate_agent_prompt.py  
│   ├── extract_onboarding_updates.py  
│   ├── apply_patch.py  
│   ├── generate_changelog.py  
│   ├── run_demo_batch.py  
│   └── run_onboarding_batch.py  

├── data  
│   ├── demo_calls  
│   └── onboarding_calls  

├── outputs  
│   └── accounts  

├── workflows  

└── README.md

---

## How the System Works

### Pipeline A — Demo Call

1. Demo transcript is ingested  
2. Key business information is extracted  
3. A structured account memo is created  
4. An AI agent prompt configuration is generated  
5. Results are stored as version v1

---

### Pipeline B — Onboarding Update

1. Onboarding transcript is processed  
2. Updates are extracted  
3. Existing memo is patched  
4. Updated memo is generated  
5. Stored as v2

---

## Running the Pipeline

Navigate to the project directory:

cd clara-agent-automation

Run demo pipeline:

python3 scripts/run_demo_batch.py

Run onboarding pipeline:

python3 scripts/run_onboarding_batch.py

---

## Outputs

Generated files are stored in:

outputs/accounts/{account_id}

Each account contains:

v1 → Demo configuration  
v2 → Updated configuration after onboarding

---

## Key Design Decisions

• No paid APIs used  
• Missing data is flagged instead of guessed  
• Versioned updates preserve configuration history  
• System designed to be reproducible

---

## Future Improvements

• Visual workflow using n8n  
• Automatic diff viewer for v1 → v2  
• Dashboard to view account configurations