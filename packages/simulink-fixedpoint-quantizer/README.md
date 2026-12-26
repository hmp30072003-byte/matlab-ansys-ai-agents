# Fixed-Point Word-Length & Overflow Quantization Auditor

An Open Agent Skills (`agentskills.io`) compliant engineering automation skill for
**MATLAB SIMULINK** workflows, compatible with **Google Antigravity**, **Claude Code**,
and **OpenAI Codex**.

## Problem Statement
Converting floating-point Simulink filters to Q15/Q31 fixed-point for DSP targets often introduces limit cycles or silent saturation.

## Engineering Context
Evaluates dynamic range, recommends integer/fractional bit splits (Qm.n), and measures SQNR degradation on test vectors.

Key integrated APIs and concepts:
- `Fixed-Point Designer`
- `fi`
- `fxpOptimizationOptions`

## Architecture

```mermaid
flowchart LR
    U[Engineer / Coding Agent] -->|Prompt triggers SKILL.md| S[".agents/skills/simulink-fixedpoint-quantizer/SKILL.md"]
    S -->|CLI + JSON/Args| P["scripts/audit_fixed_point.py"]
    P -->|--dry-run| M["Deterministic Python Physics / Mock Kernel"]
    P -->|live mode| E["Vendor API (Fixed-Point Designer, fi)"]
    M --> O["Structured Artifacts (quantization_report.json)"]
    E --> O
    O --> T["pytest CI Verification"]
```

## Quick Install

### Google Antigravity
Copy `.agents/skills/simulink-fixedpoint-quantizer` into your project `.agents/skills/` or global
`~/.gemini/antigravity/skills/` directory:
```bash
cp -r .agents/skills/simulink-fixedpoint-quantizer ~/.gemini/antigravity/skills/simulink-fixedpoint-quantizer
```

### Claude Code
Copy the skill folder into your repository's `.claude/skills/` or user
`~/.claude/skills/` directory:
```bash
mkdir -p .claude/skills && cp -r .agents/skills/simulink-fixedpoint-quantizer .claude/skills/simulink-fixedpoint-quantizer
```

### OpenAI Codex
Codex natively discovers `.agents/skills/<skill-name>/SKILL.md` at the repository
root or under `$CODEX_HOME/skills/`:
```bash
mkdir -p ~/.codex/skills && cp -r .agents/skills/simulink-fixedpoint-quantizer ~/.codex/skills/simulink-fixedpoint-quantizer
```

## Usage Example

```bash
python .agents/skills/simulink-fixedpoint-quantizer/scripts/audit_fixed_point.py --input .agents/skills/simulink-fixedpoint-quantizer/examples/sample-input.json --dry-run --output ./out
```

Run the license-free CI test suite:
```bash
pytest -v
```

## Repository Structure
- `.agents/skills/simulink-fixedpoint-quantizer/SKILL.md` — Open Agent Skills specification and safety boundaries
- `.agents/skills/simulink-fixedpoint-quantizer/scripts/audit_fixed_point.py` — Parameterized Python CLI with `--dry-run`
- `.agents/skills/simulink-fixedpoint-quantizer/references/api-cheatsheet.md` — API & parameter reference table
- `.agents/skills/simulink-fixedpoint-quantizer/examples/` — Sample inputs, outputs, and prompt walkthrough
- `tests/` — `pytest` unit test suite running without proprietary licenses
- `.github/workflows/ci.yml` — Automated linting, `SKILL.md` schema check, and `pytest` CI

## License
MIT License — see [LICENSE](LICENSE).
