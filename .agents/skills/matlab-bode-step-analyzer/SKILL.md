---
name: matlab-bode-step-analyzer
description: "MATLAB Bode & Step-Response Automated Analyzer. Use when the user asks to automate matlab bode & step-response automated analyzer, run matlab simulink workflows (matlab.engine, control.bode, stepinfo), or generate validated engineering outputs (bode_margins.json, step_metrics.csv)."
license: MIT
compatibility: "Antigravity, Claude Code, OpenAI Codex (Python 3.10+)"
metadata:
  track: matlab_simulink
  author: hmp30072003-byte
  version: "1.0.0"
---

# MATLAB Bode & Step-Response Automated Analyzer

## Purpose
Control engineers repeatedly export transfer-function frequency and time-domain margins manually when tuning PID and lead-lag compensators across plant variants.

## Engineering Context
Computes gain margin, phase margin, crossover frequencies, rise time, overshoot, and settling time via MATLAB Control System Toolbox or an exact complex-frequency/RK4 Python mock engine during CI.

## Step-by-Step Usage Instructions
1. **Inspect inputs and references**: Read `references/api-cheatsheet.md` and
   `examples/sample-input.json` before invoking the script.
2. **Validate in dry-run / mock mode first**: Run `analyze_transfer_function.py` with `--dry-run`
   to verify parameter bounds, schema compliance, and expected output files without
   consuming floating CAE/MATLAB licenses.
3. **Execute live backend (when licensed tool is available)**: Omit `--dry-run` only
   after confirming an active host license and backing up target project files.
4. **Audit outputs**: Inspect generated JSON/CSV artifacts and report pass/fail margins.

## CLI Argument Specifications
Script path: `scripts/analyze_transfer_function.py`

| Flag | Description |
| --- | --- |
| `--num` | CLI parameter for `analyze_transfer_function.py` |
| `--den` | CLI parameter for `analyze_transfer_function.py` |
| `--freq-min` | CLI parameter for `analyze_transfer_function.py` |
| `--freq-max` | CLI parameter for `analyze_transfer_function.py` |
| `--dry-run` | CLI parameter for `analyze_transfer_function.py` |
| `--output` | CLI parameter for `analyze_transfer_function.py` |

Example invocation:
```bash
python .agents/skills/matlab-bode-step-analyzer/scripts/analyze_transfer_function.py --num "25" --den "1,4,25" --dry-run --output ./out
```

## Expected Outputs
- `bode_margins.json`
- `step_metrics.csv`

## Safety Boundaries
- Always start with `--dry-run` when validating untrusted inputs or running in CI.
- Never overwrite source CAD/FEA/Simulink model files in place; write artifacts to a
  dedicated `--output` directory.
- Reject non-physical parameters (negative loads, zero denominators, inverted
  temperature bounds) before invoking external engine APIs.
- Never embed proprietary license keys, server hostnames, or credentials in outputs.
