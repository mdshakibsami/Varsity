clc;
clear;
close all;

% Original signal 
t = 0:0.001:1;
f = 5;
x = sin(2*pi*f*t);

% Quantization 
L = 8;
x_min = -1;
x_max = 1;

Delta = (x_max - x_min)/(L-1);
xq = Delta * round(x/Delta);

% Error calculation 
e = x - xq;

% Mean Squared Error
MSE = mean(e.^2);

disp(['MSE = ', num2str(MSE)]);

%  Plot 
figure('Color','w','Position',[100 100 800 600]);

subplot(3,1,1);
plot(t,x,'b','LineWidth',1.2);
title('Original Signal');
grid on;

subplot(3,1,2);
stairs(t,xq,'r','LineWidth',1.2);
title('Quantized Signal');
grid on;

subplot(3,1,3);
plot(t,e,'k','LineWidth',1.2);
title(['Quantization Error (MSE = ', num2str(MSE),')']);
xlabel('Time'); ylabel('Error');
grid on;

sgtitle('Quantization Error Analysis','FontWeight','bold');