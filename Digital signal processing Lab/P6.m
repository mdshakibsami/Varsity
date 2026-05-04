clc;
clear;
close all;

% Original "continuous" signal 
t = 0:0.001:1;           % fine time axis
f = 5;
x = sin(2*pi*f*t);

% Sampling 
fs = 12;                 % sampling frequency
ts = 0:1/fs:1;           % sampled time
xs = sin(2*pi*f*ts);     % sampled signal

% Reconstruction 
t_recon = t;  % same as original time axis

x_recon = interp1(ts, xs, t_recon, 'spline');

% Plot 
figure('Color','w','Position',[100 100 800 600]);

subplot(3,1,1);
plot(t,x,'LineWidth',1.2);
title('Original Continuous Signal');
grid on;

subplot(3,1,2);
stem(ts,xs,'filled','LineWidth',1.2);
title('Sampled Signal');
grid on;

subplot(3,1,3);
plot(t,x,'b','LineWidth',1.2); hold on;
plot(t_recon,x_recon,'g--','LineWidth',1.2);
title('Reconstructed Signal (Interpolation)');
legend('Original','Reconstructed');
grid on;

sgtitle('Signal Reconstruction using interp1','FontWeight','bold');