# Workflow Runner (Config-Driven Automation | Zapier-Style)

A Python workflow runner that executes business automations defined in YAML.
This project demonstrates a "Zapier replacement" style approach: configuration-first workflows, step-based execution, structured logs, and retry handling.

---

## What this can automate (examples)
- HTTP/API -> Transform -> Output CSV
- Webhook-style JSON input -> Field mapping -> Output file
- Retryable workflows for unstable APIs
- Lead intake -> Google Sheets output (optional; requires credentials)

---

## Key Features
- YAML-defined workflows (workflows/) — change automation logic without editing Python
- Profiles / client configs (profiles/) — per-client settings (keep secrets out of Git)
- Step-based runner (src/steps/) — modular steps (HTTP, transform, output, sheets)
- Structured logs (outputs/logs/) — every run writes an auditable log file
- Retries (src/utils/retry.py) — controlled retries for network/API calls
- Deterministic outputs (outputs/) — example CSV outputs produced by workflows

---

## Project Structure
- workflows/   : YAML workflows (automation recipes)
- profiles/    : per-client settings (use placeholders for public portfolio)
- inputs/      : sample input payloads (JSON)
- outputs/     : generated outputs + logs (proof of runs)
- src/         : runner + step implementations

---

## Requirements
- Windows + PowerShell
- Python 3.x installed
- Internet connection for HTTP demo workflows

---

## Setup (PowerShell) — Step by Step

1) Go to the project folder
   cd "C:\Users\Hp\Desktop\workflow-runner"

2) Create and activate a virtual environment
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1

   If activation is blocked, run once:
   Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned

   Then re-open PowerShell and activate again:
   cd "C:\Users\Hp\Desktop\workflow-runner"
   .\.venv\Scripts\Activate.ps1

3) Install dependencies
   python -m pip install --upgrade pip
   python -m pip install -r profiles\requirements.txt

---

## Run Examples

A) HTTP Demo -> Output CSV
   python -m src.runner --workflow workflows\http_demo.yaml --profile profiles\clientA.yaml --input inputs\sample_lead.json

   Expected:
   - Log file created in outputs/logs/
   - CSV created/updated in outputs/ (example: outputs/http_demo.csv)

B) HTTP Retry Demo (retries + failure handling)
   python -m src.runner --workflow workflows\http_retry_fail_demo.yaml --profile profiles\clientA.yaml --input inputs\sample_lead.json

   Expected:
   - Log shows retry attempts (e.g., Retry 1/3)
   - Output may be written depending on workflow configuration

C) Lead -> Google Sheets (optional; requires credentials)
   python -m src.runner --workflow workflows\lead_to_sheets.yaml --profile profiles\clientA.yaml --input inputs\sample_lead.json

   Notes:
   - Requires proper Google credentials configuration.
   - Do not commit credentials or tokens into a public repository.

---

## Inputs and Outputs

Input:
- Example input file: inputs/sample_lead.json
- Represents a typical webhook/event payload (lead form submission, CRM lead, etc.)

Outputs:
- Logs: outputs/logs/run_*.log
- Files: outputs/*.csv (example: outputs/http_demo.csv, outputs/leads_output.csv)

---

## Logs (what clients care about)
Logs provide traceability and debugging:
- start/end timestamp
- each step status (OK/FAIL)
- error messages if a step fails
- retry attempts when enabled

Open logs here: outputs/logs/

---

## Configuration (Profiles)
profiles/clientA.yaml typically contains:
- endpoints / URLs for HTTP steps
- output filenames/paths
- Google Sheets settings (sheet id/range)
- timeout and retry options (if configured)

IMPORTANT: Secrets Policy
Do not commit real API keys, OAuth tokens, or Google credential JSON files.
For public portfolio, create profiles/clientA.public.yaml with REDACTED placeholders.

---

## Troubleshooting

pip not recognized:
  python -m pip --version
  python -m pip install -r profiles\requirements.txt

venv activation blocked:
  Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned

Module not found:
  .\.venv\Scripts\Activate.ps1
  python -m pip install -r profiles\requirements.txt

---

## Why this project is valuable (client value)
- Config-driven design (workflows editable without changing code)
- Structured logs for audit/debugging
- Retry handling for network reliability
- Modular steps for rapid customization per client
