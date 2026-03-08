function [kp,ki,poles] = place_bath(tau,h,p,q)
% Match the two closed-loop poles before clipping, using the old integral.
validateattributes([tau h],{'double'},{'numel',2,'real','positive','finite'})
validateattributes([p q],{'double'},{'numel',2,'real','>',0,'<',1})
a = exp(-h/tau);
b = -expm1(-h/tau);
kp = (1+a-p-q)/b;
ki = (1-p)*(1-q)/(h*b);
if kp < 0
    error('bath:gain','Requested poles require negative proportional gain')
end
poles = eig([a-b*kp b;-h*ki 1]);
end
