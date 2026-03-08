function trace = bath_loop(ref,h,tau,kp,ki,d,guard)
% Columns are time, pre-hold reading, power, end level and next integral.
validateattributes(ref,{'double'},{'vector','real','finite','nonempty'})
validateattributes(d,{'double'},{'scalar','integer','nonnegative','finite'})
validateattributes([kp ki],{'double'},{'numel',2,'real','finite','nonnegative'})
validateattributes([h tau],{'double'},{'numel',2,'real','positive','finite'})
validateattributes(guard,{'logical'},{'scalar'})
b = -expm1(-h/tau);
n = numel(ref);
trace = zeros(n,5);
y = zeros(n+1,1);
I = 0;
for k = 1:n
    m = y(max(1,k-d));
    e = ref(k)-m;
    raw = kp*e+I;
    u = min(1,max(0,raw));
    blocked = (raw>=1 && e>0) || (raw<=0 && e<0);
    if ~guard || ~blocked
        I = I+h*ki*e;
    end
    y(k+1) = (1-b)*y(k)+b*u;
    trace(k,:) = [k*h m u y(k+1) I];
end
end
