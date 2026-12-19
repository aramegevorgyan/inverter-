#!/usr/bin/env python3
"""Educational CMOS inverter transient model (not a foundry PDK)."""
import argparse
import csv
import json
from pathlib import Path

PERIOD = 2e-9
EDGE = 100e-12  # 0-to-100% input ramp
CAP = 4e-15
WP, WN, L = 350e-9, 200e-9, 30e-9
VTN, VTP = 0.35, 0.35
KPN, KPP = 220e-6, 110e-6  # illustrative A/V^2, not calibrated SAED values
SCENARIOS = {
    "nominal": (1.05, 1.0),
    "low_supply_weak": (0.945, 0.70),
    "high_supply_strong": (1.155, 1.30),
}


def mos_current(vgs, vds, threshold, beta):
    """Drain-current magnitude for a long-channel square-law MOSFET."""
    overdrive = max(vgs - threshold, 0.0)
    vds = max(vds, 0.0)
    if vds < overdrive:
        return beta * (overdrive * vds - vds * vds / 2)
    return beta * overdrive * overdrive / 2


def input_voltage(t, supply):
    phase = (t - 0.25e-9) % PERIOD
    if phase < EDGE:
        return supply * phase / EDGE
    if phase < PERIOD / 2:
        return supply
    if phase < PERIOD / 2 + EDGE:
        return supply * (1 - (phase - PERIOD / 2) / EDGE)
    return 0.0


def simulate(supply=1.05, strength=1.0, step=0.25e-12):
    def slope(t, out):
        out = min(supply, max(0.0, out))
        vin = input_voltage(t, supply)
        up = mos_current(supply-vin, supply-out, VTP, strength*KPP*WP/L)
        down = mos_current(vin, out, VTN, strength*KPN*WN/L)
        return (up-down)/CAP

    rows = []
    y = supply
    for i in range(round(4e-9/step)+1):
        t = i*step
        rows.append((t, input_voltage(t, supply), y))
        k1 = slope(t, y)
        k2 = slope(t+step/2, y+step*k1/2)
        k3 = slope(t+step/2, y+step*k2/2)
        k4 = slope(t+step, y+step*k3)
        y = min(supply, max(0.0, y+step*(k1+2*k2+2*k3+k4)/6))
    return rows


def crossing(rows, column, level, direction, begin, end):
    for a, b in zip(rows, rows[1:]):
        if not begin <= a[0] <= end:
            continue
        ya, yb = a[column], b[column]
        if (direction == 1 and ya < level <= yb) or (direction == -1 and ya > level >= yb):
            return a[0] + (b[0]-a[0])*(level-ya)/(yb-ya)
    raise ValueError("Threshold crossing not found")


def evaluate(rows, vdd):
    rise, fall = (0.2e-9, 0.8e-9), (1.2e-9, 1.8e-9)
    def x(col, frac, direction, window):
        return crossing(rows, col, frac*vdd, direction, *window)
    tphl = (x(2, .5, -1, rise)-x(1, .5, 1, rise))*1e12
    tplh = (x(2, .5, 1, fall)-x(1, .5, -1, fall))*1e12
    tr = (x(2, .9, 1, fall)-x(2, .1, 1, fall))*1e12
    tf = (x(2, .1, -1, rise)-x(2, .9, -1, rise))*1e12
    def out_at(t):
        return min(rows, key=lambda r: abs(r[0]-t))[2]
    voh, vol = out_at(0.1e-9), out_at(0.9e-9)
    return {
        "vdd_V": vdd, "VOH_V": voh, "VOL_V": vol,
        "tPHL_ps": tphl, "tPLH_ps": tplh, "mean_delay_ps": (tphl+tplh)/2,
        "rise_10_90_ps": tr, "fall_90_10_ps": tf,
        "logic_pass": voh >= .9*vdd and vol <= .1*vdd,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="results", type=Path)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    summary = {}
    for name, (vdd, strength) in SCENARIOS.items():
        rows = simulate(vdd, strength)
        result = evaluate(rows, vdd)
        summary[name] = result
        with (args.out / (name + ".csv")).open("w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["time_s", "input_V", "output_V"])
            writer.writerows(rows)
        assert result["logic_pass"], name
    (args.out / "summary.json").write_text(json.dumps(summary, indent=2)+"\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
