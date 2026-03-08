# Proposed Simulink realization

This is an unexecuted specification for an independent model. The runnable reference is bath_loop.m. Use a discrete fixed step of 0.25 s, double precision, start 0 and stop 59.75 s. Initialize bath, integral and delay states to zero. No external input file is needed.

| Block | Signal contract |
| --- | --- |
| Step | 1.6 until time 20 s, then 0.4 |
| Integer Delay | Input is current bath state. Use 4 or 12 ticks, bypass at zero |
| Sum | Error equals reference minus delayed reading |
| Gain and Sum | Raw equals 1.2 times error plus integral state |
| Saturation | Clamp raw to [0,1] |
| Logical Operator and Switch | When enabled, hold integral if raw ≥ 1 and error > 0 or raw ≤ 0 and error < 0 |
| Integral Unit Delay | Store either held state or old state plus 0.1 times error |
| Bath Unit Delay | Store a times old level plus (1−a) times clamped power, a = exp(−0.25/4) |

Log the pre-delay input to each Unit Delay as its next state. Export 240 rows with clock shifted by +0.25 s, reading, power, next level and next integral, in that order. Disable decimation. Compare with examples.parity using the naming convention in native.md. At row 81 the zero-delay plain and guarded powers must be one and zero. Failure at row two usually indicates a state logging offset. Reject a model that matches only final values.

Prefer a new block model over importing binary diagrams. Verify six traces and record solver settings on a Simulink-equipped machine before claiming equivalence.
