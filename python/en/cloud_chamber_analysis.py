# Cloud chamber: track counting, range and energy of the alphas, muon flux
# Experimental Physics III - UCLM. Python version of cloud_chamber_analysis.m
# Requires: numpy, matplotlib
import os
import numpy as np
import matplotlib.pyplot as plt

CARPETAS = ['.', '..', os.path.join('..', 'datos'),
            os.path.join('..', '..'), os.path.join('..', '..', 'datos')]


def buscar(*nombres):
    """First file that exists: your data and, if they are not there, the sample data"""
    for nombre in nombres:
        for carpeta in CARPETAS:
            ruta = os.path.join(carpeta, nombre)
            if os.path.exists(ruta):
                return ruta
    raise FileNotFoundError(nombres[0])


# --- Measurement data (replace them with yours)
t_total = 600     # length of the video (s)
A = 40            # area of the measurement region (cm^2)
T_capa = 250      # temperature of the sensitive layer (K)
n_largas = 5      # number of longest alpha tracks averaged for the range
T0 = 288          # K

fichero = buscar('trazas.csv', 'trazas_ejemplo.csv')
print('Data:', fichero)
t, tipo, long = np.loadtxt(fichero, delimiter=',', skiprows=1, unpack=True)

# --- 1. Classification and counting
nombres = ['unclear', 'alpha', 'beta', 'muon']
for k in range(4):
    N = np.sum(tipo == k)
    print(f'{nombres[k]:8s} N = {N:4d}   rate = ({N/t_total:.3f} +/- {np.sqrt(N)/t_total:.3f}) 1/s')

# --- 2. Range and energy of the alphas
la = np.sort(long[tipo == 1])[::-1]
plt.figure()
plt.hist(la, bins=np.arange(0, la.max() + 4, 2))
plt.xlabel('track length (mm)'); plt.ylabel('number of tracks')
plt.title('Alpha tracks')
plt.show()
largas = la[:n_largas]
Rc, dR = largas.mean() / 10, largas.std(ddof=1) / 10     # range in the layer (cm)
R0 = Rc * T0 / T_capa                                     # eq. (3): R = R0*T/T0
E = (R0 / 0.318)**(2 / 3)                                 # Geiger rule
dE = 2 / 3 * E * dR / Rc
print(f'Range in the layer: R = ({Rc:.2f} +/- {dR:.2f}) cm')
print(f'Range at 288 K: R_0 = {R0:.2f} cm  ->  E = ({E:.2f} +/- {dE:.2f}) MeV')

# --- 3. Muon flux
Nmu = np.sum(tipo == 3)
Phi = Nmu / (A * t_total / 60)
dPhi = np.sqrt(Nmu) / (A * t_total / 60)
print(f'Muon flux: ({Phi:.2f} +/- {dPhi:.2f}) cm^-2 min^-1  (reference: ~1)')
