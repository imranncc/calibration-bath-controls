function check_study
r = bath_study;
assert(isequal(r(:,1:2),[0 0;0 1;1 0;1 1;3 0;3 1]))
assert(isequaln(r(:,5),[32;14.5;30.75;12.25;NaN;NaN]))
assert(max(abs(r(:,3)-[14.9998;1.4119;15.4725;1.3767;18.1006;2.874]))<5e-5)
end
