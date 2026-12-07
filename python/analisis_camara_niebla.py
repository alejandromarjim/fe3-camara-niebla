# Camara de niebla: recuento de trazas, alcance y energia de las alfa, flujo de muones
# Fisica Experimental III - UCLM. Version en Python de analisis_camara_niebla.m
# Necesita: numpy, matplotlib
import os
import numpy as np
import matplotlib.pyplot as plt

CARPETAS = ['.', '..', os.path.join('..', 'datos'),
            os.path.join('..', '..'), os.path.join('..', '..', 'datos')]


def buscar(*nombres):
    """Primer archivo que exista: sus datos y, si no estan, los de ejemplo"""
    for nombre in nombres:
        for carpeta in CARPETAS:
            ruta = os.path.join(carpeta, nombre)
            if os.path.exists(ruta):
                return ruta
    raise FileNotFoundError(nombres[0])


# --- Datos de la medida (cambielos por los suyos)
t_total = 600     # duracion del video (s)
A = 40            # area de la zona de medida (cm^2)
T_capa = 250      # temperatura de la capa sensible (K)
n_largas = 5      # numero de trazas alfa mas largas que se promedian para el alcance
T0 = 288          # K

fichero = buscar('trazas.csv', 'trazas_ejemplo.csv')
print('Datos:', fichero)
t, tipo, long = np.loadtxt(fichero, delimiter=',', skiprows=1, unpack=True)

# --- 1. Clasificacion y recuento
nombres = ['dudosas', 'alfa', 'beta', 'muon']
for k in range(4):
    N = np.sum(tipo == k)
    print(f'{nombres[k]:8s} N = {N:4d}   tasa = ({N/t_total:.3f} +/- {np.sqrt(N)/t_total:.3f}) 1/s')

# --- 2. Alcance y energia de las alfa
la = np.sort(long[tipo == 1])[::-1]
plt.figure()
plt.hist(la, bins=np.arange(0, la.max() + 4, 2))
plt.xlabel('longitud de la traza (mm)'); plt.ylabel('numero de trazas')
plt.title('Trazas alfa')
plt.show()
largas = la[:n_largas]
Rc, dR = largas.mean() / 10, largas.std(ddof=1) / 10     # alcance en la capa (cm)
R0 = Rc * T0 / T_capa                                     # ec. (3): R = R0*T/T0
E = (R0 / 0.318)**(2 / 3)                                 # regla de Geiger
dE = 2 / 3 * E * dR / Rc
print(f'Alcance en la capa: R = ({Rc:.2f} +/- {dR:.2f}) cm')
print(f'Alcance a 288 K: R_0 = {R0:.2f} cm  ->  E = ({E:.2f} +/- {dE:.2f}) MeV')

# --- 3. Flujo de muones
Nmu = np.sum(tipo == 3)
Phi = Nmu / (A * t_total / 60)
dPhi = np.sqrt(Nmu) / (A * t_total / 60)
print(f'Flujo de muones: ({Phi:.2f} +/- {dPhi:.2f}) cm^-2 min^-1  (referencia: ~1)')
