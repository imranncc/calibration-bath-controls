function check_hold
y = bath_hold([1 1 0],log(2),1);
assert(max(abs(y-[.5 .75 .375])) < 1e-12)
assert(abs(bath_hold(1,6,2)-(1-exp(-3))) < 1e-12)
end
