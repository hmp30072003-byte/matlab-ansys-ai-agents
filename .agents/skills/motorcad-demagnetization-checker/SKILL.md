---
name: motorcad-demagnetization-checker
description: "Motor-CAD Permanent Magnet Irreversible Demagnetization Checker. Use when the user asks to automate motor-cad permanent magnet irreversible demagnetization checker, run ansys cae workflows (ansys.motorcad.core, calc_demag), or generate validated engineering outputs (demag_safety_report.json)."
license: MIT
compatibility: "Antigravity, Claude Code, OpenAI Codex (Python 3.10+)"
metadata:
  track: ansys_cae
  author: hmp30072003-byte
  version: "1.0.0"
---

# Motor-CAD Permanent Magnet Irreversible Demagnetization Checker

## Purpose
High-temperature short-circuit faults can irreversibly demagnetize NdFeB rotor poles if knee-point flux margins are not checked automatically.

## Engineering Context
Models Br(T) and Hcj(T) thermal derating for N42SH/N48H/N52 grades and computes minimum reverse flux margin under 3-phase fault peak current.

## Step-by-Step Usage Instructions
1. **Inspect inputs and references**: Read `references/api-cheatsheet.md` and
   `examples/sample-input.json` before invoking the script.
2. **Validate in dry-run / mock mode first**: Run `check_magnet_demag.py` with `--dry-run`
   to verify parameter bounds, schema compliance, and expected output files without
   consuming floating CAE/MATLAB licenses.
3. **Execute live backend (when licensed tool is available)**: Omit `--dry-run` only
   after confirming an active host license and backing up target project files.
4. **Audit outputs**: Inspect generated JSON/CSV artifacts and report pass/fail margins.

## CLI Argument Specifications
Script path: `scripts/check_magnet_demag.py`

| Flag | Description |
| --- | --- |
| `--grade` | CLI parameter for `check_magnet_demag.py` |
| `--temp-c` | CLI parameter for `check_magnet_demag.py` |
| `--fault-ka-m` | CLI parameter for `check_magnet_demag.py` |
| `--dry-run` | CLI parameter for `check_magnet_demag.py` |
| `--output` | CLI parameter for `check_magnet_demag.py` |

Example invocation:
```bash
python .agents/skills/motorcad-demagnetization-checker/scripts/check_magnet_demag.py --input .agents/skills/motorcad-demagnetization-checker/examples/sample-input.json --dry-run --output ./out
```

## Expected Outputs
- `demag_safety_report.json`

## Safety Boundaries
- Always start with `--dry-run` when validating untrusted inputs or running in CI.
- Never overwrite source CAD/FEA/Simulink model files in place; write artifacts to a
  dedicated `--output` directory.
- Reject non-physical parameters (negative loads, zero denominators, inverted
  temperature bounds) before invoking external engine APIs.
- Never embed proprietary license keys, server hostnames, or credentials in outputs.
