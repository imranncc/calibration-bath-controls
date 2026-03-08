# Calibration bath feedback lab

How quickly can a bath return to its setpoint after the heater has been pinned at full power? This small simulation lets you isolate two effects that can look alike on a temperature trace. A slow probe makes the bath appear sluggish. A controller can also keep demanding heat after the target drops.

Use Python 3.9 or later from the repository root. The examples run offline with the standard library.

```sh
python3 -B -m examples.baseline
python3 -B -m examples.recovery
python3 -B -m unittest -v
```

The baseline estimates a 4.000 s time constant from the bath and 6.670 s from the filtered observation. For a one-step check, run `python3 -B -c 'from bath import advance; print(advance(0, 1, 4, 4))'`. The result should be about 0.6321.

## Read the recovery experiment

A fictional heater receives an unreachable request for 20 s. At the switch, the reference falls from 1.6 to 0.4 on a scale where full power sustains 1. The report scores the next 40 s. Lower integrated absolute error (IAE) means less cumulative deviation.

| Delay (s) | Plain PI, IAE (s) | Conditional PI, IAE (s) | Conditional settling (s) |
| ---: | ---: | ---: | ---: |
| 0 | 14.9998 | 1.4119 | 14.50 |
| 1 | 15.4725 | 1.3767 | 12.25 |
| 3 | 18.1006 | 2.8740 | unsettled |

At zero delay the plain controller keeps the heater on after the switch. The conditional controller cuts power immediately. At three seconds both traces finish outside the band. A small error area alone cannot establish settling.

## Follow one sample

```text
reference ──► subtract ──► PI ──► clamp ──► bath ──► end sample
                 ▲                          │
                 └──── previous state ◄─────┘
                       plus sensor delay
```

[Model and API](docs/model.md) explains the clock. [Design choices](docs/choices.md) gives the competing models and [diagnosis](runbooks/check.md) shows how to reproduce a discrepancy. To try a different sample rate, run `python3 -B -c 'from sweep import compare; print(list(compare(.5, (0, 2, 6))))'`.

All quantities are synthetic. There is no device interface, physiological model, measured calibration, continuous stability guarantee or clinical use.

## Challenge the design

Run `python3 -B -m examples.limits` to test what changes when the plant, clock or sensor differs from the design model. For a 0.4 target, placing the two poles reduces nominal IAE from 1.0431 to 0.7415 s. Across 18 combinations per design, the placed controller misses the four-second confirmation rule five times and the baseline PI misses it four times. Keep both policies in view.

| Question | Experiment |
| --- | --- |
| How far can the linear model extrapolate? | [Nonlinear loss and identification](docs/identification.md) |
| Why does a clock change alter integral action? | [PI design and stability](docs/design.md) |
| Can a settled measurement hide an error? | [Stress cases and limits](docs/stress.md) |
| Can another runtime reproduce the state? | [MATLAB checks and trace comparison](docs/native.md) |
| How would a block model align samples? | [Simulink specification](docs/blocks.md) |

For the independent base MATLAB implementation, start in the repository root and run `addpath('matlab'); check_hold; check_fit; check_place; check_loop; check_study; disp(bath_study)`. It needs no controller toolbox. The Simulink design remains unverified.
