"""Unit tests for motorcad-demagnetization-checker in mock/dry-run mode."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
from types import ModuleType


def _load_target() -> ModuleType:
    script_path = (
        Path(__file__).resolve().parent.parent
        / ".agents"
        / "skills"
        / "motorcad-demagnetization-checker"
        / "scripts"
        / "check_magnet_demag.py"
    )
    spec = importlib.util.spec_from_file_location("skill_target", script_path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


target = _load_target()


def test_validate_engineering_inputs_rejects_invalid_load() -> None:
    """Ensure negative nominal_load fails physical validation."""
    errors = target.validate_engineering_inputs({"nominal_load": -0.5, "safety_factor_target": 1.5})
    assert errors


def test_engineering_kernel_outputs_physical_metrics() -> None:
    """Verify kernel computes positive thermal margin at baseline load."""
    res = target.evaluate_engineering_kernel(target.DEFAULT_PARAMETERS)
    assert res["peak_temp_c"] > target.DEFAULT_PARAMETERS["ambient_temp_c"]
    assert res["gate_passed"] is True


def test_cli_dry_run_mode(tmp_path: Path) -> None:
    """Verify --dry-run executes cleanly without proprietary licenses."""
    sample_in = tmp_path / "input.json"
    sample_in.write_text(json.dumps({"nominal_load": 0.9, "safety_factor_target": 1.4}), encoding="utf-8")
    out_dir = tmp_path / "out"
    rc = target.main(["--input", str(sample_in), "--output", str(out_dir), "--dry-run"])
    assert rc == 0
    assert any(out_dir.iterdir())
