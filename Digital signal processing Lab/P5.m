clc;
clear;
close all;

% Continuous signal 
t = 0:0.0005:1;        
f = 30;               
x = sin(2*pi*f*t);

%  Sampling rates
fs1 = 100;             % Above Nyquist
fs2 = 60;              % Nyquist borderline
fs3 = 40;              % Below Nyquist (aliasing case)

% Sampled signals
t1 = 0:1/fs1:1;
x1 = sin(2*pi*f*t1);

t2 = 0:1/fs2:1;
x2 = sin(2*pi*f*t2);

t3 = 0:1/fs3:1;
x3 = sin(2*pi*f*t3);

% Plot
figure('Color','w','Position',[100 100 800 700]);

subplot(4,1,1);
plot(t,x,'LineWidth',1.2); %plot
title('Original Continuous Signal (f = 30 Hz)');
grid on;

subplot(4,1,2);
stem(t1,x1,'filled','LineWidth',1.2);
title('Above Nyquist Sampling (fs = 200 Hz)');
grid on;

subplot(4,1,3);
stem(t2,x2,'filled','LineWidth',1.2);
title('Nyquist / Borderline Sampling (fs = 60 Hz)');
grid on;

subplot(4,1,4);
stem(t3,x3,'filled','LineWidth',1.2);
title('Below Nyquist → ALIASING (fs = 40 Hz)');
grid on;

sgtitle('Aliasing Demonstration','FontWeight','bold');