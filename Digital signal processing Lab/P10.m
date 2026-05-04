clc;
clear;
close all;

% Signal 
N = 32;
n = 0:N-1;

x = sin(2*pi*5*n/N);

% FFT 
X_fft = fft(x);

%  Manual DFT 
X_dft = zeros(1,N);

for k = 0:N-1
    for n = 0:N-1
        X_dft(k+1) = X_dft(k+1) + x(n+1)*exp(-1j*2*pi*k*n/N);
    end
end

%  Frequency axis
f = 0:N-1;

% Plot
figure('Color','w','Position',[100 100 800 600]);

subplot(3,1,1);
stem(f, abs(X_fft), 'filled', 'LineWidth', 1.2);
title('Magnitude Spectrum (FFT)');
xlabel('Frequency Index k');
ylabel('|X[k]|');
grid on;

subplot(3,1,2);
stem(f, abs(X_dft), 'filled', 'LineWidth', 1.2);
title('Magnitude Spectrum (Manual DFT)');
xlabel('Frequency Index k');
ylabel('|X[k]|');
grid on;

subplot(3,1,3);
stem(f, abs(X_fft - X_dft), 'filled', 'LineWidth', 1.2);
title('Error (FFT - DFT)');
xlabel('Frequency Index k');
ylabel('Error');
grid on;

sgtitle('DFT vs FFT Comparison');