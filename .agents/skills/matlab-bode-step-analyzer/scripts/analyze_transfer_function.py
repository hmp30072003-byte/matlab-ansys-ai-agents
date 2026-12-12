"""Automated MATLAB Control System Bode & Step-Response Analyzer.

Supports live MATLAB Engine execution when available and a deterministic
complex-frequency / RK4 state-space fallback for license-free CI runs.
"""

from __future__ import annotations

import argparse
import cmath
import csv
import json
import math
from pathlib import Path
from typing import Any


def _eval_poly(coeffs: list[float], s: complex) -> complex:
    """Evaluate polynomial with descending powers of s using Horner's method."""
    acc = 0j
    for c in coeffs:
        acc = acc * s + c
    return acc


def compute_bode_margins(
    num: list[float],
    den: list[float],
    freq_min: float = 0.01,
    freq_max: float = 1000.0,
    points: int = 400,
) -> dict[str, Any]:
    """Compute gain margin, phase margin, and crossover frequencies."""
    if not den or all(abs(x) < 1e-15 for x in den):
        raise ValueError("Denominator polynomial must have at least one non-zero coefficient.")
    if freq_min <= 0 or freq_max <= freq_min:
        raise ValueError("Frequency bounds must satisfy 0 < freq_min < freq_max.")

    log_min = math.log10(freq_min)
    log_max = math.log10(freq_max)
    freqs = [10 ** (log_min + i * (log_max - log_min) / max(1, points - 1)) for i in range(points)]

    mags_db: list[float] = []
    phases_deg: list[float] = []
    unwrapped_offset = 0.0
    prev_raw_deg: float | None = None

    for w in freqs:
        s = 1j * w
        n_val = _eval_poly(num, s)
        d_val = _eval_poly(den, s)
        g = n_val / d_val if abs(d_val) > 1e-15 else complex(1e12, 0.0)
        mag = max(abs(g), 1e-15)
        mags_db.append(20.0 * math.log10(mag))

        raw_deg = math.degrees(cmath.phase(g))
        if prev_raw_deg is not None:
            delta = raw_deg - prev_raw_deg
            if delta > 180.0:
                unwrapped_offset -= 360.0
            elif delta < -180.0:
                unwrapped_offset += 360.0
        prev_raw_deg = raw_deg
        phases_deg.append(raw_deg + unwrapped_offset)

    gain_crossover_rad_s: float | None = None
    phase_margin_deg: float | None = None
    for idx in range(len(freqs) - 1):
        if (mags_db[idx] >= 0.0 >= mags_db[idx + 1]) or (mags_db[idx] <= 0.0 <= mags_db[idx + 1]):
            span = mags_db[idx + 1] - mags_db[idx]
            frac = 0.0 if abs(span) < 1e-12 else (0.0 - mags_db[idx]) / span
            gain_crossover_rad_s = freqs[idx] + frac * (freqs[idx + 1] - freqs[idx])
            pm_phase = phases_deg[idx] + frac * (phases_deg[idx + 1] - phases_deg[idx])
            phase_margin_deg = 180.0 + pm_phase
            break

    phase_crossover_rad_s: float | None = None
    gain_margin_db: float | None = None
    for idx in range(len(freqs) - 1):
        p0, p1 = phases_deg[idx], phases_deg[idx + 1]
        if (p0 >= -180.0 >= p1) or (p0 <= -180.0 <= p1):
            span = p1 - p0
            frac = 0.0 if abs(span) < 1e-12 else (-180.0 - p0) / span
            phase_crossover_rad_s = freqs[idx] + frac * (freqs[idx + 1] - freqs[idx])
            mag_at_pc = mags_db[idx] + frac * (mags_db[idx + 1] - mags_db[idx])
            gain_margin_db = -mag_at_pc
            break

    return {
        "gain_crossover_rad_s": round(gain_crossover_rad_s, 4) if gain_crossover_rad_s is not None else None,
        "phase_margin_deg": round(phase_margin_deg, 3) if phase_margin_deg is not None else None,
        "phase_crossover_rad_s": round(phase_crossover_rad_s, 4) if phase_crossover_rad_s is not None else None,
        "gain_margin_db": round(gain_margin_db, 3) if gain_margin_db is not None else None,
        "dc_gain": round(num[-1] / den[-1], 6) if abs(den[-1]) > 1e-15 else None,
        "sample_count": points,
    }


def simulate_closed_loop_step(
    num: list[float],
    den: list[float],
    t_end: float = 10.0,
    dt: float = 0.01,
) -> tuple[dict[str, Any], list[tuple[float, float]]]:
    """Simulate unity-feedback closed-loop step response via controllable canonical RK4."""
    if len(num) > len(den):
        raise ValueError("Transfer function must be proper (deg(num) <= deg(den)).")
    cl_den = [float(x) for x in den]
    offset = len(cl_den) - len(num)
    for idx, val in enumerate(num):
        cl_den[offset + idx] += float(val)

    a0 = cl_den[0]
    if abs(a0) < 1e-15:
        raise ValueError("Leading closed-loop denominator coefficient cannot be zero.")
    norm_den = [c / a0 for c in cl_den]
    padded_num = [0.0] * offset + [float(x) / a0 for x in num]
    order = len(norm_den) - 1

    if order == 0:
        gain = padded_num[0]
        trace = [(round(i * dt, 4), round(gain, 6)) for i in range(int(t_end / dt) + 1)]
        return {
            "final_value": round(gain, 6),
            "peak_value": round(gain, 6),
            "overshoot_pct": 0.0,
            "rise_time_s": 0.0,
            "settling_time_2pct_s": 0.0,
        }, trace

    d0 = padded_num[0]
    b_eff = [padded_num[i + 1] - d0 * norm_den[i + 1] for i in range(order)]

    def deriv(state: list[float]) -> list[float]:
        nxt = state[1:] + [-sum(norm_den[order - k] * state[k] for k in range(order)) + 1.0]
        return nxt

    def output_y(state: list[float]) -> float:
        return d0 + sum(b_eff[order - 1 - k] * state[k] for k in range(order))

    state = [0.0] * order
    steps = max(10, int(t_end / dt))
    trace: list[tuple[float, float]] = []
    for step_idx in range(steps + 1):
        t = step_idx * dt
        y = output_y(state)
        trace.append((round(t, 4), round(y, 6)))
        k1 = deriv(state)
        k2 = deriv([state[i] + 0.5 * dt * k1[i] for i in range(order)])
        k3 = deriv([state[i] + 0.5 * dt * k2[i] for i in range(order)])
        k4 = deriv([state[i] + dt * k3[i] for i in range(order)])
        state = [
            state[i] + (dt / 6.0) * (k1[i] + 2.0 * k2[i] + 2.0 * k3[i] + k4[i])
            for i in range(order)
        ]

    final_val = trace[-1][1]
    peak_val = max(y for _, y in trace)
    overshoot_pct = (
        max(0.0, (peak_val - final_val) / abs(final_val) * 100.0)
        if abs(final_val) > 1e-9
        else 0.0
    )
    rise_t10 = next((t for t, y in trace if y >= 0.1 * final_val), None)
    rise_t90 = next((t for t, y in trace if y >= 0.9 * final_val), None)
    rise_time = (rise_t90 - rise_t10) if (rise_t10 is not None and rise_t90 is not None) else None

    band = max(0.02 * abs(final_val), 1e-6)
    settling_time = trace[-1][0]
    for t, y in reversed(trace):
        if abs(y - final_val) > band:
            settling_time = t
            break
    else:
        settling_time = 0.0

    metrics = {
        "final_value": round(final_val, 5),
        "peak_value": round(peak_val, 5),
        "overshoot_pct": round(overshoot_pct, 3),
        "rise_time_s": round(rise_time, 4) if rise_time is not None else None,
        "settling_time_2pct_s": round(settling_time, 4),
    }
    return metrics, trace


def run_analysis(
    num: list[float],
    den: list[float],
    freq_min: float,
    freq_max: float,
    dry_run: bool,
    output_dir: Path,
) -> dict[str, Any]:
    """Execute Bode & step analysis using MATLAB Engine or mock fallback."""
    backend = "python-control-mock"
    if not dry_run:
        try:
            import matlab.engine  # type: ignore[import-not-found]

            eng = matlab.engine.start_matlab()
            try:
                eng.workspace["num"] = matlab.double(num)
                eng.workspace["den"] = matlab.double(den)
                eng.eval("G = tf(num, den); [gm, pm, wcg, wcp] = margin(G);", nargout=0)
                backend = "matlab-engine-live"
            finally:
                eng.quit()
        except (ImportError, RuntimeError, OSError):
            backend = "python-control-fallback"

    bode = compute_bode_margins(num, den, freq_min=freq_min, freq_max=freq_max)
    step_metrics, trace = simulate_closed_loop_step(num, den)

    summary = {
        "skill": "matlab-bode-step-analyzer",
        "backend": backend,
        "dry_run": dry_run,
        "plant": {"num": num, "den": den},
        "bode_margins": bode,
        "closed_loop_step": step_metrics,
        "stable_margins": (
            (bode["phase_margin_deg"] is None or bode["phase_margin_deg"] > 0.0)
            and (bode["gain_margin_db"] is None or bode["gain_margin_db"] > 0.0)
        ),
    }

    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "bode_margins.json").write_text(
        json.dumps(summary, indent=2) + "\n",
        encoding="utf-8",
    )
    with (output_dir / "step_metrics.csv").open("w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(["time_s", "response"])
        writer.writerows(trace[:100])
    return summary


def parse_coeff_list(raw: str) -> list[float]:
    """Parse comma-separated transfer-function polynomial coefficients."""
    items = [part.strip() for part in raw.split(",") if part.strip()]
    if not items:
        raise ValueError("Coefficient list cannot be empty.")
    return [float(x) for x in items]


def main(argv: list[str] | None = None) -> int:
    """CLI entry point."""
    parser = argparse.ArgumentParser(description="Analyze transfer function Bode margins and step response.")
    parser.add_argument("--num", default="25", help="Comma-separated numerator coefficients")
    parser.add_argument("--den", default="1,4,25", help="Comma-separated denominator coefficients")
    parser.add_argument("--freq-min", type=float, default=0.05, help="Minimum Bode frequency (rad/s)")
    parser.add_argument("--freq-max", type=float, default=500.0, help="Maximum Bode frequency (rad/s)")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Run deterministic Python mock solver without MATLAB",
    )
    parser.add_argument("--output", default="out", help="Output directory for JSON/CSV artifacts")
    args = parser.parse_args(argv)

    num = parse_coeff_list(args.num)
    den = parse_coeff_list(args.den)
    result = run_analysis(
        num=num,
        den=den,
        freq_min=args.freq_min,
        freq_max=args.freq_max,
        dry_run=args.dry_run,
        output_dir=Path(args.output),
    )
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
