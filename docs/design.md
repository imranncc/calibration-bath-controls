# Discrete controller design

## ADR 6 · Proposed · Design against the actual hold

Let a = exp(−h/τ), b = 1−a. For proportional feedback the local pole is a−bKp and the candidate steady output is rKp/(1+Kp). A bounded heater can conceal a pole outside the unit disk. These formulas apply before clipping.

Carry the previous integral into the current power. With constant reference, the homogeneous matrix has rows [a−bKp, b] and [−hKi, 1]. Matching its trace and determinant to poles p,q gives Kp = (1+a−p−q)/b and Ki = (1−p)(1−q)/(hb). For 0.88 and 0.94 at 0.25 s, the gains are about 1.97094 and 0.47535 per second respectively. The output recurrence test uses measured successive errors independently of the gain calculation.

The three positive Jury margins are h b Ki, 4−2b(1+Kp)+h b Ki and b(1+Kp−hKi). Treat a minimum within 1e−10 of zero as a numerical boundary. At unit Kp and 0.25 s, Ki of 7.99, 8 and 8.01 cross it. Zero Ki retains a neutral unused integral state. Use the scalar P test for that reduced system. Delays add states and invalidate this certificate.

## ADR 7 · Proposed · Make the integral timing explicit

For increments A e[k]+B e[k−1], both conventions have A+B = hKi. The stored-integral design has A = Kp. Backward integration gives B = −Kp. Halving h and keeping the same pair doubles effective Ki. velocity.retime reconstructs the gains before changing the clock. This preserves gain units but does not preserve discrete poles.

At reference 0.4 over 60 s, P used 13.582 full-power seconds and never entered the final band permanently within the trace. Plain PI used 24.651 and the placed design used 24.809. Keep PI as the reference until the faster nominal response is justified under plant variation.

```sh
python3 -B -m unittest test_proportional test_tuning test_velocity test_stability test_tradeoff
```
