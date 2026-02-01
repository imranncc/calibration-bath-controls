# Model and interfaces

The bath obeys dy/dt = (u − y)/τ with normalized rise y and heater fraction u in [0, 1]. During a hold of h seconds the gap to u decays by exp(−h/τ). The bath owns no hidden state. Call `bath.advance(level, power, dt, tau)` with finite inputs and positive times. Invalid ranges raise ValueError.

`identify.estimate(start, end, power, seconds)` inverts a partial rise or fall. It divides negative elapsed time by log(1 − fraction travelled). A flat trace, endpoint at equilibrium or motion away from the target cannot identify a finite positive lag. The estimate assumes a known asymptote and noiseless samples.

`probe.sense(levels, dt, lag)` holds each supplied value for a whole interval starting from a cold reading. The baseline feeds it bath endpoints. This is a discrete filter experiment. The feedback experiment instead uses pure transport delay.

## Feedback clock

`feedback.simulate(targets, kp=1.2, ki=.4, dt=.25, tau=4, sensor=iter, allow=...)` yields one Sample per reference. Each run starts with zero heat and integral. Gains are proportional and per second respectively. Use a finite iterable of finite references. Values above one deliberately request overload.

1. Read y[k−d] using cold prehistory. A sensor consumes exactly one state per tick. Pass `latency.delay(d)` for a nonnegative integer d.
2. Form e = reference − reading and raw = kp × e + I[k].
3. For plain PI always update I[k+1] = I[k] + ki × dt × e. Pass `allow=guard.conditional` to freeze the update when raw is at or beyond a rail and error points outward.
4. Apply raw clipped to [0, 1] for one hold. Emit time in seconds, pre-hold measurement, applied power, end level and updated integral. Each simulation owns its delay buffer.

## Measurement contract

`metrics.score(samples, target, dt, band=.02)` returns right-endpoint IAE in normalized seconds, positive peak excess above target and the earliest sampled time after the last band violation. The absolute band includes its boundary. The first sample is at dt. A final violation returns None. A single final in-band sample qualifies, so always report the horizon.

`sweep.compare(dt, ticks)` accepts 0.125, 0.25, 0.5 or 1 s and emits delay in seconds, policy and the three scores in input order. The recovery example writes CSV to stdout, rounds area and peak to four decimal places and maps None to unsettled. The peak excludes the switch instant.
