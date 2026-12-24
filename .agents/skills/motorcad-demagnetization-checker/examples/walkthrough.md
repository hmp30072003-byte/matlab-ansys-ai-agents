# Prompt Walkthrough: Motor-CAD Permanent Magnet Irreversible Demagnetization Checker

## Example User Prompt
> "Use `motorcad-demagnetization-checker` to validate baseline parameters in dry-run mode, inspect
> the margins, and summarize whether the design gate passes."

## Agent Execution Flow
1. Agent triggers `motorcad-demagnetization-checker` based on `SKILL.md` description match.
2. Agent executes:
   ```bash
   python .agents/skills/motorcad-demagnetization-checker/scripts/check_magnet_demag.py --input .agents/skills/motorcad-demagnetization-checker/examples/sample-input.json --dry-run --output ./out
   ```
3. Agent parses the JSON output (`examples/sample-output.json` schema) and
   presents key engineering metrics, safety margins, and any flagged violations.
