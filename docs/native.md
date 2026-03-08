# Independent base MATLAB checks

Run in a fresh writable copy from the project root. Base MATLAB supplies filter, matrix division, eig and writematrix. The native examples cover held response, joint estimation by QR, pole placement, delayed PI with optional gating, and the six recovery scores. Nonlinear and uncertainty studies currently use Python.

```matlab
addpath('matlab')
check_hold
check_fit
check_place
check_loop
check_study
disp(bath_study)
out = tempname;
mkdir(out)
disp(out)
for d = [0 4 12]
    for g = [false true]
        r = [1.6*ones(1,80) .4*ones(1,160)];
        t = bath_loop(r,.25,4,1.2,.4,d,g);
        writematrix(t,fullfile(out,sprintf('trace%d%d.csv',d,g)))
    end
end
```

Use `python3 -B -m examples.parity DIRECTORY` with the printed directory. Each filename joins tick count and guard bit. Each headerless row holds end time, reading, power, end level and integral. Reject missing samples, extra columns, nonfinite fields or any absolute difference above 1e−10. Keep outputs outside the source tree.

The study matrix reports delay seconds, guard bit, IAE, peak excess and final band entry. NaN represents an unsettled trace in that matrix only. The first pair should report 32 and 14.5 seconds. Both three-second cases should report NaN.

## ADR 9 · Proposed · Keep two numerical paths

MATLAB uses a digital filter and matrix solve. Python uses an exponential step and scalar sums. Comparing sampled states catches hidden integral drift even when clipping makes outputs identical. Both use the same model assumptions, so agreement cannot establish physical fidelity. Recheck parity after numerical or timing changes. See blocks.md for the proposed graphical model.
