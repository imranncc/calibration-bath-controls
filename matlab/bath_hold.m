function y = bath_hold(u,h,tau)
% End samples for a cold bath with piecewise constant power.
validateattributes(u,{'double'},{'vector','nonempty','real','finite','>=',0,'<=',1})
validateattributes(h,{'double'},{'scalar','finite','real','positive'})
validateattributes(tau,{'double'},{'scalar','finite','real','positive'})
b = -expm1(-h/tau);
y = filter(b,[1 b-1],u);
end
