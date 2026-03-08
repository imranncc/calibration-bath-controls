function check_fit
u = [1 0 .2 .7 .8 .1 .3];
[t,g,r] = fit_bath(u,.8*bath_hold(u,.5,3),.5);
assert(max(abs([t-3,g-.8,r])) < 1e-10)
try
    fit_bath([0 0],[0 0],1);
    error('bath:miss','Flat data accepted')
catch err
    assert(strcmp(err.identifier,'bath:rank'))
end
end
