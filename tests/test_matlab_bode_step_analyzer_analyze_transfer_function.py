"""Unit tests for matlab-bode-step-analyzer in mock/dry-run mode."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
from types import ModuleType

import pytest


def _load_target() -> ModuleType:
    script_path = (
        Path(__file__).resolve().parent.parent
        / ".agents"
        / "skills"
        / "matlab-bode-step-analyzer"
        / "scripts"
        / "analyze_transfer_function.py"
    )
    spec = importlib.util.spec_from_file_location("skill_target", script_path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


target = _load_target()


def test_second_order_bode_margins() -> None:
    """Verify stable margins for standard underdamped 2nd-order plant."""
    margins = target.compute_bode_margins([25.0], [1.0, 4.0, 25.0], freq_min=0.1, freq_max=200.0)
    assert margins["dc_gain"] == pytest.approx(1.0, rel=1e-4)
    assert margins["gain_crossover_rad_s"] is not None
    assert margins["phase_margin_deg"] is not None
    assert margins["phase_margin_deg"] > 30.0


def test_closed_loop_step_metrics() -> None:
    """Verify RK4 closed-loop step settles near steady-state dc/(1+dc)."""
    metrics, trace = target.simulate_closed_loop_step([25.0], [1.0, 4.0, 25.0], t_end=8.0, dt=0.01)
    assert len(trace) > 100
    assert metrics["final_value"] == pytest.approx(0.5, abs=0.02)
    assert metrics["overshoot_pct"] >= 0.0
    assert metrics["settling_time_2pct_s"] > 0.0


def test_cli_dry_run_creates_artifacts(tmp_path: Path) -> None:
    """Verify CLI --dry-run exits 0 and writes JSON and CSV artifacts."""
    exit_code = target.main(["--num", "10", "--den", "1,3,10", "--dry-run", "--output", str(tmp_path)])
    assert exit_code == 0
    bode_file = tmp_path / "bode_margins.json"
    step_file = tmp_path / "step_metrics.csv"
    assert bode_file.exists()
    assert step_file.exists()
    payload = json.loads(bode_file.read_text(encoding="utf-8"))
    assert payload["dry_run"] is True
    assert payload["backend"] == "python-control-mock"


def test_invalid_denominator_raises() -> None:
    """Verify zero denominator triggers explicit ValueError."""
    with pytest.raises(ValueError):
        target.compute_bode_margins([1.0], [0.0, 0.0])
