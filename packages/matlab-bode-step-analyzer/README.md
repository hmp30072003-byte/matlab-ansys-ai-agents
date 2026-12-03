# MATLAB Bode & Step-Response Automated Analyzer

An Open Agent Skills (`agentskills.io`) compliant engineering automation skill for
**MATLAB SIMULINK** workflows, compatible with **Google Antigravity**, **Claude Code**,
and **OpenAI Codex**.

## Problem Statement
Control engineers repeatedly export transfer-function frequency and time-domain margins manually when tuning PID and lead-lag compensators across plant variants.

## Engineering Context
Computes gain margin, phase margin, crossover frequencies, rise time, overshoot, and settling time via MATLAB Control System Toolbox or an exact complex-frequency/RK4 Python mock engine during CI.

Key integrated APIs and concepts:
- `matlab.engine`
- `control.bode`
- `stepinfo`
- `margin`

## Architecture

```mermaid
flowchart LR
    U[Engineer / Coding Agent] -->|Prompt triggers SKILL.md| S[".agents/skills/matlab-bode-step-analyzer/SKILL.md"]
    S -->|CLI + JSON/Args| P["scripts/analyze_transfer_function.py"]
    P -->|--dry-run| M["Deterministic Python Physics / Mock Kernel"]
    P -->|live mode| E["Vendor API (matlab.engine, control.bode)"]
    M --> O["Structured Artifacts (bode_margins.json, step_metrics.csv)"]
    E --> O
    O --> T["pytest CI Verification"]
```

## Quick Install

### Google Antigravity
Copy `.agents/skills/matlab-bode-step-analyzer` into your project `.agents/skills/` or global
`~/.gemini/antigravity/skills/` directory:
```bash
cp -r .agents/skills/matlab-bode-step-analyzer ~/.gemini/antigravity/skills/matlab-bode-step-analyzer
```

### Claude Code
Copy the skill folder into your repository's `.claude/skills/` or user
`~/.claude/skills/` directory:
```bash
mkdir -p .claude/skills && cp -r .agents/skills/matlab-bode-step-analyzer .claude/skills/matlab-bode-step-analyzer
```

### OpenAI Codex
Codex natively discovers `.agents/skills/<skill-name>/SKILL.md` at the repository
root or under `$CODEX_HOME/skills/`:
```bash
mkdir -p ~/.codex/skills && cp -r .agents/skills/matlab-bode-step-analyzer ~/.codex/skills/matlab-bode-step-analyzer
```

## Usage Example

```bash
python .agents/skills/matlab-bode-step-analyzer/scripts/analyze_transfer_function.py --num "25" --den "1,4,25" --dry-run --output ./out
```

Run the license-free CI test suite:
```bash
pytest -v
```

## Repository Structure
- `.agents/skills/matlab-bode-step-analyzer/SKILL.md` — Open Agent Skills specification and safety boundaries
- `.agents/skills/matlab-bode-step-analyzer/scripts/analyze_transfer_function.py` — Parameterized Python CLI with `--dry-run`
- `.agents/skills/matlab-bode-step-analyzer/references/api-cheatsheet.md` — API & parameter reference table
- `.agents/skills/matlab-bode-step-analyzer/examples/` — Sample inputs, outputs, and prompt walkthrough
- `tests/` — `pytest` unit test suite running without proprietary licenses
- `.github/workflows/ci.yml` — Automated linting, `SKILL.md` schema check, and `pytest` CI

## License
MIT License — see [LICENSE](LICENSE).
