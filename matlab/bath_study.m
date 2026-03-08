function rows = bath_study
% Columns are delay in seconds, guard flag, IAE, peak excess, settling time.
rows = zeros(6,5);
ref = [repmat(1.6,1,80) repmat(.4,1,160)];
i = 0;
for d = [0 4 12]
    for guard = [false true]
        t = bath_loop(ref,.25,4,1.2,.4,d,guard);
        e = t(81:end,4)-.4;
        last = find(abs(e)>.02,1,'last');
        if isempty(last)
            last = 0;
        end
        settled = (last+1)*.25;
        if last==numel(e)
            settled = NaN;
        end
        i = i+1;
        rows(i,:) = [d*.25 guard sum(abs(e))*.25 max([0;e]) settled];
    end
end
end
