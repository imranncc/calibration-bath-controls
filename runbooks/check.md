# Diagnose a changed trace

Run the three README commands in a clean checkout. Record Python version, clock, delay in ticks, and the first differing sample. Stop on invalid input, import errors or a failed assertion. Do not substitute measured data.

If the direct fit differs from four seconds, check the power scale and elapsed time. If only the filtered fit differs, confirm that the probe consumes endpoints and resets to zero.

For a recovery discrepancy inspect the switch directly.

```sh
python3 -B -c 'from feedback import simulate; from guard import conditional; print(list(simulate([1.6]*80+[.4], allow=conditional))[-1])'
```

Expect time 20.25 s and power zero. Compare with the same call without the allow argument. Plain power should be one. Check the old integral and the pre-hold measurement before changing gains. If only settling differs, verify the band and the 40 s cutoff. Keep unsettled rows visible.

Discard the experiment and restart from a clean reviewed copy to recover. The examples persist no state. Never connect this simulation to a device.
