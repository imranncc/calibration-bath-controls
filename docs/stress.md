# Counterexamples and decision limits

Run `python3 -B -m examples.limits`. Each cold run lasts 60 s at target 0.4. The grid uses conditional integration, bath time constants of 2, 4 and 7 s, transport of 0, 1 and 3 s, and probe lags of 0 and 1 s. Sampling is every 0.25 s. The probe filters the available state before transport. Zero lag bypasses the filter. This grid is deterministic and has no probability weights.

## ADR 8 · Proposed · Require an observed tail

An isolated final point can satisfy the original entry metric. The grid requires four elapsed seconds between final entry and the final observation. Run test_dwell to see the three-second rejection and exact four-second acceptance. A late real recovery can therefore remain unconfirmed. Extend the experiment to distinguish it from oscillation.

The worst IAE for both designs occurred with a 2 s bath, 3 s transport and 1 s probe. Baseline PI reached 12.009 normalized seconds and the placed design reached 14.242. Four and five cases respectively failed confirmation. These results support retaining baseline PI for comparison. They cannot establish global stability.

## Two ways a good trace can mislead

* A +0.1 calibration step at 60 s in a separate 120 s experiment leaves a reading of 0.4 while the true level approaches 0.3. Inspect both channels before interpreting tracking.
* For the nominal bath with no filter, search forward for peak excess above 0.1. At 0.25 s sampling both policies pass 1.75 s delay and miss 2 s. At 0.125 s the first miss is 1.875 s. These are adjacent sampled points. The clock changes the controller update too. No continuous delay margin or monotonicity follows.

Stop if traces are nonfinite, a grid cell disappears or the event time moves. Reproduce one tuple via envelope.stress before changing any gains.
