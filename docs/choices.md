# Design choices

## ADR 1 · Proposed · Hold power exactly

Euler stepping is easy to extend to nonlinear losses. At a three-time-constant step from cold it predicts 3 at full power. The exact hold gives 0.95021 and stays inside the physical range without clipping the state. Use the exponential update while the plant remains a single linear lag. Reopen for variable heat loss and compare converged numerical solutions against the current coarse-step test.

## ADR 2 · Proposed · Separate probe bias from transport

A fitted single lag is compact but absorbs measurement dynamics. Four one-second holds give 4.000 s directly and 6.670 s through the sampled probe. Keep the probe in the identification demo and use a queue for latency in the feedback study. This makes the first stale sample predictable but leaves combined effects untested. Revisit with separate step and timestamp measurements.

## ADR 3 · Proposed · Gate integration by direction

Plain PI allows a direct comparison. Freezing on every clipped sample could also prevent unwinding. Conditional integration allows an inward correction at either rail without adding a back-calculation gain. At release with zero delay, the first power drops to zero and recovery IAE falls by about 13.59 normalized seconds. A step can still cross a rail before the guard acts. Reopen for coarser sampling or persistent oscillation. Compare back-calculation on the same horizon before changing policy.
