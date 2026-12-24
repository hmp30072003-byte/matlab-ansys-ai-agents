# Motor-CAD Permanent Magnet Irreversible Demagnetization Checker

An Open Agent Skills (`agentskills.io`) compliant engineering automation skill for
**ANSYS CAE** workflows, compatible with **Google Antigravity**, **Claude Code**,
and **OpenAI Codex**.

## Problem Statement
High-temperature short-circuit faults can irreversibly demagnetize NdFeB rotor poles if knee-point flux margins are not checked automatically.

## Engineering Context
Models Br(T) and Hcj(T) thermal derating for N42SH/N48H/N52 grades and computes minimum reverse flux margin under 3-phase fault peak current.

Key integrated APIs and concepts:
- `ansys.motorcad.core`
- `calc_demag`

## Architecture

```mermaid
flowchart LR
    U[Engineer / Coding Agent] -->|Prompt triggers SKILL.md| S[".agents/skills/motorcad-demagnetization-checker/SKILL.md"]
    S -->|CLI + JSON/Args| P["scripts/check_magnet_demag.py"]
    P -->|--dry-run| M["Deterministic Python Physics / Mock Kernel"]
    P -->|live mode| E["Vendor API (ansys.motorcad.core, calc_demag)"]
    M --> O["Structured Artifacts (demag_safety_report.json)"]
    E --> O
    O --> T["pytest CI Verification"]
```

## Quick Install

### Google Antigravity
Copy `.agents/skills/motorcad-demagnetization-checker` into your project `.agents/skills/` or global
`~/.gemini/antigravity/skills/` directory:
```bash
cp -r .agents/skills/motorcad-demagnetization-checker ~/.gemini/antigravity/skills/motorcad-demagnetization-checker
```

### Claude Code
Copy the skill folder into your repository's `.claude/skills/` or user
`~/.claude/skills/` directory:
```bash
mkdir -p .claude/skills && cp -r .agents/skills/motorcad-demagnetization-checker .claude/skills/motorcad-demagnetization-checker
```

### OpenAI Codex
Codex natively discovers `.agents/skills/<skill-name>/SKILL.md` at the repository
root or under `$CODEX_HOME/skills/`:
```bash
mkdir -p ~/.codex/skills && cp -r .agents/skills/motorcad-demagnetization-checker ~/.codex/skills/motorcad-demagnetization-checker
```

## Usage Example

```bash
python .agents/skills/motorcad-demagnetization-checker/scripts/check_magnet_demag.py --input .agents/skills/motorcad-demagnetization-checker/examples/sample-input.json --dry-run --output ./out
```

Run the license-free CI test suite:
```bash
pytest -v
```

## Repository Structure
- `.agents/skills/motorcad-demagnetization-checker/SKILL.md` — Open Agent Skills specification and safety boundaries
- `.agents/skills/motorcad-demagnetization-checker/scripts/check_magnet_demag.py` — Parameterized Python CLI with `--dry-run`
- `.agents/skills/motorcad-demagnetization-checker/references/api-cheatsheet.md` — API & parameter reference table
- `.agents/skills/motorcad-demagnetization-checker/examples/` — Sample inputs, outputs, and prompt walkthrough
- `tests/` — `pytest` unit test suite running without proprietary licenses
- `.github/workflows/ci.yml` — Automated linting, `SKILL.md` schema check, and `pytest` CI

## License
MIT License — see [LICENSE](LICENSE).
