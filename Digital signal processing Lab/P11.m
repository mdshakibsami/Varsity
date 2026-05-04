clc;
clear;
close all;

%  Signal 
N = 64;
n = 0:N-1;

% Composite signal (3 frequencies)
x = sin(2*pi*5*n/N) + 0.7*sin(2*pi*12*n/N) + 0.5*sin(2*pi*20*n/N);

% FFT 
X = fft(x);

% Frequency axis 
f = 0:N-1;

% Plot
figure('Color','w','Position',[100 100 800 600]);

subplot(2,1,1);
stem(n, x, 'filled','LineWidth',1.2); %time-domain
title('Composite Signal (Time Domain)');
xlabel('n'); ylabel('Amplitude');
grid on;

subplot(2,1,2);
stem(f, abs(X), 'filled','LineWidth',1.2); 
title('Magnitude Spectrum');
xlabel('Frequency Index k'); ylabel('|X[k]|');
grid on;

sgtitle('Frequency Spectrum Analysis','FontWeight','bold');