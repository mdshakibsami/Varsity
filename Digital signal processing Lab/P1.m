clc;
clear;
close all;

n = -10:10;

% Signals
u = n >= 0;                 % Unit step
d = n == 0;                 % Unit impulse
r = n .* (n >= 0);          % Ramp signal

x_sin = sin(0.3*pi*n);      % Sine wave
x_cos = cos(0.5*pi*n);      % Cosine wave

figure('Color','w','Position',[10 5 1000 800]);

% ---------------- Unit Step ----------------
subplot(5,1,1);
stem(n,u,'filled','LineWidth',1.3);
title('Unit Step Signal u[n]','FontWeight','bold');
xlabel('n'); ylabel('Amplitude');
grid on;
ylim([-1.8 1.8]);

% ---------------- Impulse ----------------
subplot(5,1,2);
stem(n,d,'filled','LineWidth',1.3);
title('Unit Impulse \delta[n]','FontWeight','bold');
xlabel('n'); ylabel('Amplitude');
grid on;
ylim([-1.8 1.8]);

% ---------------- Ramp ----------------
subplot(5,1,3);
stem(n,r,'filled','LineWidth',1.3);
title('Ramp Signal r[n]','FontWeight','bold');
xlabel('n'); ylabel('Amplitude');
grid on;


% ---------------- Sine ----------------
subplot(5,1,4);
stem(n,x_sin,'filled','LineWidth',1.3);
title('Sine Signal x[n] = sin(0.3\pin)','FontWeight','bold');
xlabel('n'); ylabel('Amplitude');
grid on;
ylim([-1.8 1.8]);

% ---------------- Cosine ----------------
subplot(5,1,5);
stem(n,x_cos,'filled','LineWidth',1.3);
title('Cosine Signal x[n] = cos(0.5\pin)','FontWeight','bold');
xlabel('n'); ylabel('Amplitude');
grid on;
ylim([-1.8 1.8]);

% Overall title
sgtitle('Basic Discrete-Time Signals','FontSize',14,'FontWeight','bold');