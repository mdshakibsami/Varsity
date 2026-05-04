clc;
clear;
close all;

% Original signal 
t = 0:0.001:1;
f = 5;
x = sin(2*pi*f*t);

% Quantizer setup
L = 6;                         % number of levels
x_min = -1;
x_max = 1;

Delta = (x_max - x_min) / (L-1);   % step size

% Quantization 
xq = Delta * round(x / Delta);

% Plot 
figure('Color','w','Position',[100 100 800 600]);

subplot(2,1,1);
plot(t,x,'LineWidth',1.5);
title('Original Signal (Sine Wave)');
xlabel('Time'); ylabel('Amplitude');
grid on;

subplot(2,1,2);
plot(t,x,'b','LineWidth',1.2); hold on;
stairs(t,xq,'r','LineWidth',1.5);
title('Quantized Signal (Uniform Quantizer)');
xlabel('Time'); ylabel('Amplitude');
legend('Original','Quantized');
grid on;

sgtitle('Uniform Quantization','FontWeight','bold');