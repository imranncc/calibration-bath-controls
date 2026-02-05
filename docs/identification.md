# Identify a bath without fitting the validation interval

## ADR 4 · Proposed · Keep the nonlinear reference

For held input u, the nonlinear bath follows τ dy/dt = u − y − c y². Set c = 0.8. The positive equilibrium is s = 2u/(1+√(1+4cu)). Writing z = y−s gives τ dz/dt = −(1+2cs)z − cz². Separating variables gives the exact update in losses.py. The zero-loss case must match the linear hold. Splitting one hold must preserve its endpoint.

The tangent at base power 0.5 uses slope m = 1+2cs, gain 1/m and lag τ/m. At 20 s, demand at most 0.005 absolute error in both directions. The largest contiguous passing radius on the 0.01 grid is 0.15. Compare the next increment yourself.

```sh
python3 -B -c 'from tangent import mismatch; print([(u,mismatch(.5,u,20)) for u in (.35,.65,.34,.66)])'
```

A tangent is cheaper to analyze. Keep the exact response for extrapolation. Recompute the radius if the operating point, tolerance or horizon changes. It says nothing about intermediate peaks.

## ADR 5 · Proposed · Test the fit on future samples

Use regression.fit(power, levels, dt) with normalized, aligned end samples starting from cold. The two columns are the preceding level and current power. Fit a and b in y[k+1] = a y[k] + b u[k]. Return −dt/log(a), b/(1−a) and one-step RMS. Reject rank loss and nondecaying poles. The scaled determinant threshold rejects nearly collinear inputs. The small normal-equation solve is inspectable but sensitive to conditioning. Prefer QR for noisy experiments.

validation.holdout trains on a prefix and carries one boundary state into a free rollout. A 0.15 shift in the unseen half leaves the fit unchanged and raises validation RMS to 0.15. Replacing predicted states with observations hides this drift.

deadtime.infer ranks input shifts from zero through maximum with cold prehistory. Discard invalid fits and reject tied errors within 1e−8. The repeated nine-sample excitation in test_deadtime.py recovers two ticks. Validation here selects the lag. Reserve a third interval before claiming generalization.

```sh
python3 -B -m unittest test_losses test_tangent test_regression test_validation test_deadtime
```
