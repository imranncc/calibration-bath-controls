function [tau,gain,rms] = fit_bath(u,y,h)
% Fit a zero-initial-state first-order plant by QR least squares.
validateattributes(h,{'double'},{'scalar','positive','real','finite'})
validateattributes(y,{'double'},{'vector','real','finite','nonempty'})
validateattributes(u,{'double'},{'vector','real','finite','numel',numel(y)})
y = y(:);
X = [[0;y(1:end-1)] u(:)];
if rank(X) < 2
    error('bath:rank','Excite both columns')
end
c = X\y;
if c(1)<=0 || c(1)>=1 || c(2)<=0
    error('bath:model','Expected a decaying lag with positive gain')
end
tau = -h/log(c(1));
gain = c(2)/(1-c(1));
rms = sqrt(mean((X*c-y).^2));
end
