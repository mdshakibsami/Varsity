clc;
clear;
close all;

% Original signal 
t = 0:0.001:1;
f = 5;
x = sin(2*pi*f*t);

% Bit settings
bits = [2, 4, 8];

x_min = -1;
x_max = 1;

figure('Color','w','Position',[100 100 900 700]);

for i = 1:length(bits)
    
    B = bits(i);
    L = 2^B;   % number of levels
    
    % Step size
    Delta = (x_max - x_min)/(L-1);
    
    % Quantization
    xq = Delta * round(x/Delta);
    
    % Error
    e = x - xq;
    MSE = mean(e.^2);
    
    % Plot original vs quantized
    subplot(3,1,i);
    plot(t,x,'b','LineWidth',1.2); hold on;
    stairs(t,xq,'r','LineWidth',1.2);
    grid on;
    
    title([num2str(B),'-bit Quantization | MSE = ', num2str(MSE)]);
    legend('Original','Quantized');
    xlabel('Time'); ylabel('Amplitude');
end

sgtitle('Effect of Bit Resolution on Signal Quality','FontWeight','bold');