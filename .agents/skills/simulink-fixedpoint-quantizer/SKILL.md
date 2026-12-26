---
name: simulink-fixedpoint-quantizer
description: "Fixed-Point Word-Length & Overflow Quantization Auditor. Use when the user asks to automate fixed-point word-length & overflow quantization auditor, run matlab simulink workflows (Fixed-Point Designer, fi, fxpOptimizationOptions), or generate validated engineering outputs (quantization_report.json)."
license: MIT
compatibility: "Antigravity, Claude Code, OpenAI Codex (Python 3.10+)"
metadata:
  track: matlab_simulink
  author: hmp30072003-byte
  version: "1.0.0"
---

# Fixed-Point Word-Length & Overflow Quantization Auditor

## Purpose
Converting floating-point Simulink filters to Q15/Q31 fixed-point for DSP targets often introduces limit cycles or silent saturation.

## Engineering Context
Evaluates dynamic range, recommends integer/fractional bit splits (Qm.n), and measures SQNR degradation on test vectors.

## Step-by-Step Usage Instructions
1. **Inspect inputs and references**: Read `references/api-cheatsheet.md` and
   `examples/sample-input.json` before invoking the script.
2. **Validate in dry-run / mock mode first**: Run `audit_fixed_point.py` with `--dry-run`
   to verify parameter bounds, schema compliance, and expected output files without
   consuming floating CAE/MATLAB licenses.
3. **Execute live backend (when licensed tool is available)**: Omit `--dry-run` only
   after confirming an active host license and backing up target project files.
4. **Audit outputs**: Inspect generated JSON/CSV artifacts and report pass/fail margins.

## CLI Argument Specifications
Script path: `scripts/audit_fixed_point.py`

| Flag | Description |
| --- | --- |
| `--coeffs` | CLI parameter for `audit_fixed_point.py` |
| `--word-length` | CLI parameter for `audit_fixed_point.py` |
| `--signed` | CLI parameter for `audit_fixed_point.py` |
| `--dry-run` | CLI parameter for `audit_fixed_point.py` |
| `--output` | CLI parameter for `audit_fixed_point.py` |

Example invocation:
```bash
python .agents/skills/simulink-fixedpoint-quantizer/scripts/audit_fixed_point.py --input .agents/skills/simulink-fixedpoint-quantizer/examples/sample-input.json --dry-run --output ./out
```

## Expected Outputs
- `quantization_report.json`

## Safety Boundaries
- Always start with `--dry-run` when validating untrusted inputs or running in CI.
- Never overwrite source CAD/FEA/Simulink model files in place; write artifacts to a
  dedicated `--output` directory.
- Reject non-physical parameters (negative loads, zero denominators, inverted
  temperature bounds) before invoking external engine APIs.
- Never embed proprietary license keys, server hostnames, or credentials in outputs.
