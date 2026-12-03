# Prompt Walkthrough: MATLAB Bode & Step-Response Automated Analyzer

## Example User Prompt
> "Use `matlab-bode-step-analyzer` to validate baseline parameters in dry-run mode, inspect
> the margins, and summarize whether the design gate passes."

## Agent Execution Flow
1. Agent triggers `matlab-bode-step-analyzer` based on `SKILL.md` description match.
2. Agent executes:
   ```bash
   python .agents/skills/matlab-bode-step-analyzer/scripts/analyze_transfer_function.py --num "25" --den "1,4,25" --dry-run --output ./out
   ```
3. Agent parses the JSON output (`examples/sample-output.json` schema) and
   presents key engineering metrics, safety margins, and any flagged violations.
