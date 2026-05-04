clc;
clear;
close all;

% Original signal
x = [1 2 3 4];
n = 0:length(x)-1;

% Time reversal (x[-n])
x_rev = fliplr(x);

% Even component
x_even = (x + x_rev) / 2;

% Odd component
x_odd = (x - x_rev) / 2;

% Verification
x_reconstructed = x_even + x_odd;

% ---------------- Plot ----------------
figure('Color','w','Position',[10 0 1000 900]);

subplot(4,1,1);
stem(n,x,'filled','LineWidth',1.3);
title('Original Signal x[n]');
grid on;

subplot(4,1,2);
stem(n,x_even,'filled','LineWidth',1.3);
title('Even Component x_e[n]');
grid on;

subplot(4,1,3);
stem(n,x_odd,'filled','LineWidth',1.3);
title('Odd Component x_o[n]');
grid on;

subplot(4,1,4);
stem(n,x_reconstructed,'filled','LineWidth',1.3);
title('Reconstructed x_e[n] + x_o[n]');
grid on;

sgtitle('Even and Odd Decomposition','FontWeight','bold');