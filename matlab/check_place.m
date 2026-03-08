function check_place
[kp,ki,p] = place_bath(4,.25,.88,.94);
assert(max(abs(sort(p)-[.88;.94])) < 1e-10)
assert(kp>0 && ki>0)
a = exp(-.25/4);
wrong = eig([a-(1-a)*kp 1-a;-ki 1]);
assert(max(abs(sort(wrong)-[.88;.94])) > .01)
end
