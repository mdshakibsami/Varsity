clc;
clear;
close all;

x = [1 2 3 4];
n = 0:length(x)-1;

% Scaling
x_scale = 2 * x;

% Right shift (x[n-2])
n_right = n + 2;
x_right = x;

% Left shift (x[n+2])
n_left = n - 2;
x_left = x;

% Reverse
x_rev = fliplr(x);
n_rev = -fliplr(n);

figure('Color','w','Position',[10 5 1000 800]);

subplot(5,1,1);
stem(n,x,'filled','LineWidth',1.3);
title('Original x[n]'); grid on; ylim([0 9]);

subplot(5,1,2);
stem(n,x_scale,'filled','LineWidth',1.3);
title('Scaled 2x[n]'); grid on; ylim([0 9]);

subplot(5,1,3);
stem(n_right,x_right,'filled','LineWidth',1.3);
title('Right Shift x[n-2]'); grid on; ylim([0 9]);

subplot(5,1,4);
stem(n_left,x_left,'filled','LineWidth',1.3);
title('Left Shift x[n+2]'); grid on; ylim([0 9]);

subplot(5,1,5);
stem(n_rev,x_rev,'filled','LineWidth',1.3);
title('Reversed x[-n]'); grid on; ylim([0 9]);

sgtitle('Signal Operations','FontWeight','bold');