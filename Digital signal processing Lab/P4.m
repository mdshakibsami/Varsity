clc;
clear;
close all;

% Continuous time signal
t = 0:0.001:1;        % very fine time (approx continuous)
f = 5;               % signal frequency = 5 Hz
x = sin(2*pi*f*t);

% Nyquist rate
fs1 = 2*f;           % Nyquist
t1 = 0:1/fs1:1;
x1 = sin(2*pi*f*t1);

% Above Nyquist
fs2 = 10*f;
t2 = 0:1/fs2:1;
x2 = sin(2*pi*f*t2);

% Below Nyquist
fs3 = 1.5*f;
t3 = 0:1/fs3:1;
x3 = sin(2*pi*f*t3);

% ---------------- Plot ----------------
figure('Color','w','Position',[10 5 1000 900]);

% Continuous signal
subplot(4,1,1);
plot(t,x,'LineWidth',1.2);
title('Continuous Signal');
grid on;

% Nyquist
subplot(4,1,2);
stem(t1,x1,'filled','LineWidth',1.2);
title('Nyquist Rate Sampling (fs = 2f)');
grid on;

% Above Nyquist
subplot(4,1,3);
stem(t2,x2,'filled','LineWidth',1.2);
title('Above Nyquist (fs > 2f)');
grid on;

% Below Nyquist
subplot(4,1,4);
stem(t3,x3,'filled','LineWidth',1.2);
title('Below Nyquist (Aliasing)');
grid on;

sgtitle('Sampling Theorem Demonstration','FontWeight','bold');