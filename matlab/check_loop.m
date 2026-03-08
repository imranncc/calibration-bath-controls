function check_loop
ref = [1.6*ones(1,80) .4*ones(1,160)];
plain = bath_loop(ref,.25,4,1.2,.4,0,false);
held = bath_loop(ref,.25,4,1.2,.4,0,true);
assert(plain(81,3)==1 && held(81,3)==0)
lagged = bath_loop(ref,.25,4,1.2,.4,4,true);
assert(all(lagged(1:5,2)==0) && lagged(6,2)==lagged(1,4))
assert(abs(.25*sum(abs(held(81:end,4)-.4))-1.4119)<5e-5)
end
