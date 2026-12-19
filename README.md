# CMOS inverter — UFAR Project S3

**Arame Gevorgyan** | Supervisor: Sevak Ghukasyan | Academic year 2026–2027

This project studies a complementary MOS inverter (NOT gate) as a digital standard cell. It includes a transistor-level SPICE example, an executable educational transient model, and a template for subsequent characterization using the authorized Synopsys SAED 32/28 nm PDK.

## Reference configuration

| Parameter | Value |
|---|---:|
| Nominal supply | 1.05 V |
| Supply range | 0.945–1.155 V |
| Nominal frequency | 500 MHz |
| Input ramp (0–100%) | 100 ps |
| Output capacitance | 4 fF |
| PMOS / NMOS width | 350 / 200 nm |
| Channel length | 30 nm |

The widths are a starting point from the instructor-supplied inverter presentation (Izabela Mkrtchyan, slides 3–5). No prior student measurement is presented as a new result.

## Operation

The PMOS source and bulk connect to VDD; the NMOS source and bulk connect to ground. Both gates connect to IN, both drains to OUT. With IN low, the PMOS charges OUT; with IN high, the NMOS discharges OUT.

| IN | OUT |
|---:|---:|
| 0 | 1 |
| 1 | 0 |

## Run the demonstration

Requires Python 3. No third-party packages.

```sh
python3 simulate.py
python3 -m unittest -v
```

The first command generates three waveform CSVs and a JSON summary in `results/`. The tests check cutoff, logic levels, positive timing intervals, and time-step convergence.

The educational simulator integrates capacitor current using RK4, a square-law MOSFET current approximation, and an ideal 4 fF load. It uses illustrative threshold and mobility coefficients. The nominal result and two voltage/drive-strength sensitivity cases are **not foundry PVT characterization**. The model omits leakage, parasitics, short-channel effects, process-specific parameters and explicit temperature dependence.

![Educational simulated input/output waveforms](waveforms.svg)

## SPICE

`inverter.sp` is a self-contained SPICE netlist with generic Level-1 device models; it can be run with a compatible SPICE simulator. It was not executed in the preparation environment.

```sh
hspice inverter.sp > inverter.lis
```

`saed_inverter.sp.template` must be adapted to the installed, authorized SAED library path, corner names and device interfaces. Use TT (1.05 V, 25°C), SS (0.945 V, 125°C) and FF (1.155 V, −40°C) from the course reference. Run separate cases and inspect actual HSPICE measurements; do not treat the educational output as SAED data. Licensed model files are deliberately excluded.

## Reference material

- Université Française en Arménie. (2026). *L2 Project S3 2026–2027: Individual report guidelines.*
- Mkrtchyan, I. (n.d.). *Design of digital standard library cells* [Instructor-provided student presentation].
- Galstyan, N. (n.d.). *Design of digital standard library cells* [Instructor-provided student presentation].

The demonstration code is a newly prepared implementation, based on the reference circuit and assignment scope.

To recreate the supplied waveform plot, install Matplotlib, run the simulator,
and execute `python3 make_chart.py`. `sample_results.json` records the
reference run of the educational model.
