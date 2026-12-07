% Camara de niebla: recuento de trazas, alcance y energia de las alfa, flujo de muones
% Fisica Experimental III - UCLM
% Lee trazas.csv, con una fila de cabecera y una fila por traza:
%   t (s), tipo (1 = alfa, 2 = beta, 3 = muon, 0 = dudosa), longitud (mm)
% La longitud solo hace falta en las alfa (medida en Fiji); en las demas puede dejarla en 0.
% Si no esta, usa los datos de ejemplo: simulados, con una fuente de Po-210 (5,30 MeV).
clear; close all;

t_total = 600;      % duracion del video (s)
A = 40;             % area de la zona de medida (cm^2)
T_capa = 250;       % temperatura de la capa sensible (K)
n_largas = 5;       % numero de trazas alfa mas largas que se promedian para el alcance
T0 = 288;           % K

fichero = 'trazas.csv';
if ~isfile(fichero)
    fichero = fullfile('..', 'datos', 'trazas_ejemplo.csv');
end
fprintf('Datos: %s\n', fichero);
D = readmatrix(fichero);
tipo = D(:,2);  long = D(:,3);

%% 1. Clasificacion y recuento
nombres = {'dudosas', 'alfa', 'beta', 'muon'};
for k = 0:3
    N = sum(tipo == k);
    fprintf('%-8s N = %4d   tasa = (%.3f +/- %.3f) 1/s\n', nombres{k+1}, N, N/t_total, sqrt(N)/t_total);
end

%% 2. Alcance y energia de las alfa
la = sort(long(tipo == 1), 'descend');
figure;
histogram(la, 'BinWidth', 2);
xlabel('longitud de la traza (mm)'); ylabel('numero de trazas');
title('Trazas alfa');
Rc = mean(la(1:min(n_largas, numel(la)))) / 10;     % alcance en la capa (cm)
dR = std(la(1:min(n_largas, numel(la)))) / 10;
R0 = Rc * T0 / T_capa;                                % ec. (3): R = R0*T/T0
E = (R0 / 0.318)^(2/3);                               % regla de Geiger
dE = (2/3) * E * dR / Rc;
fprintf('Alcance en la capa: R = (%.2f +/- %.2f) cm\n', Rc, dR);
fprintf('Alcance a 288 K: R_0 = %.2f cm  ->  E = (%.2f +/- %.2f) MeV\n', R0, E, dE);

%% 3. Flujo de muones
Nmu = sum(tipo == 3);
Phi = Nmu / (A * t_total/60);
dPhi = sqrt(Nmu) / (A * t_total/60);
fprintf('Flujo de muones: (%.2f +/- %.2f) cm^-2 min^-1  (referencia: ~1)\n', Phi, dPhi);
