clc;
clear;
close all;

% Parameters
fs = 1000;                 % Sampling frequency
t = 0:1/fs:1;              % Time vector

%  Stationary Signal 
x1 = sin(2*pi*50*t);       % Constant frequency (50 Hz)

% Non-Stationary Signal
x2 = sin(2*pi*50*t);       % First part (50 Hz)

% Add second frequency after 0.5 sec
x2(t >= 0.5) = x2(t >= 0.5) + sin(2*pi*120*t(t >= 0.5));

% Plot Time Signals
figure('Color','w','Position',[100 100 900 700]);

subplot(2,2,1);
plot(t, x1, 'LineWidth',1.2);
title('Stationary Signal (Time Domain)');
xlabel('Time (s)'); ylabel('Amplitude');
grid on;

subplot(2,2,2);
plot(t, x2, 'LineWidth',1.2);
title('Non-Stationary Signal (Time Domain)');
xlabel('Time (s)'); ylabel('Amplitude');
grid on;

% STFT / Spectrogram
subplot(2,2,3);
spectrogram(x1, 128, 120, 128, fs, 'yaxis');
title('Spectrogram (Stationary Signal)');

subplot(2,2,4);
spectrogram(x2, 128, 120, 128, fs, 'yaxis');
title('Spectrogram (Non-Stationary Signal)');

sgtitle('Short-Time Fourier Transform (STFT Analysis)','FontWeight','bold');