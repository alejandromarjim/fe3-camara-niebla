% Cloud chamber: track counting, range and energy of the alphas, muon flux
% Experimental Physics III - UCLM
% Reads trazas.csv, with one header row and one row per track:
%   t (s), type (1 = alpha, 2 = beta, 3 = muon, 0 = unclear), length (mm)
% The length is only needed for the alphas (measured in Fiji); for the others it can be left as 0.
% If it is not there, it uses the sample data: simulated, with a Po-210 source (5.30 MeV).
clear; close all;

t_total = 600;      % length of the video (s)
A = 40;             % area of the measurement region (cm^2)
T_capa = 250;       % temperature of the sensitive layer (K)
n_largas = 5;       % number of longest alpha tracks averaged for the range
T0 = 288;           % K

fichero = 'trazas.csv';
if ~isfile(fichero)
    fichero = fullfile('..', '..', 'datos', 'trazas_ejemplo.csv');
end
fprintf('Data: %s\n', fichero);
D = readmatrix(fichero);
tipo = D(:,2);  long = D(:,3);

%% 1. Classification and counting
nombres = {'unclear', 'alpha', 'beta', 'muon'};
for k = 0:3
    N = sum(tipo == k);
    fprintf('%-8s N = %4d   rate = (%.3f +/- %.3f) 1/s\n', nombres{k+1}, N, N/t_total, sqrt(N)/t_total);
end

%% 2. Range and energy of the alphas
la = sort(long(tipo == 1), 'descend');
figure;
histogram(la, 'BinWidth', 2);
xlabel('track length (mm)'); ylabel('number of tracks');
title('Alpha tracks');
Rc = mean(la(1:min(n_largas, numel(la)))) / 10;     % range in the layer (cm)
dR = std(la(1:min(n_largas, numel(la)))) / 10;
R0 = Rc * T0 / T_capa;                                % eq. (3): R = R0*T/T0
E = (R0 / 0.318)^(2/3);                               % Geiger rule
dE = (2/3) * E * dR / Rc;
fprintf('Range in the layer: R = (%.2f +/- %.2f) cm\n', Rc, dR);
fprintf('Range at 288 K: R_0 = %.2f cm  ->  E = (%.2f +/- %.2f) MeV\n', R0, E, dE);

%% 3. Muon flux
Nmu = sum(tipo == 3);
Phi = Nmu / (A * t_total/60);
dPhi = sqrt(Nmu) / (A * t_total/60);
fprintf('Muon flux: (%.2f +/- %.2f) cm^-2 min^-1  (reference: ~1)\n', Phi, dPhi);
