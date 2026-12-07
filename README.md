# Cámara de niebla

*[English below](#english)*

Análisis de la práctica: recuento de trazas por tipo con su tasa e incertidumbre, histograma de longitudes de las $\alpha$, alcance y energía con la regla de Geiger, y flujo de muones. Se puede trabajar en **MATLAB** o en **Python**. Para medir las trazas se usa Fiji (ImageJ): https://imagej.net/software/fiji/downloads

**Carpetas:** elija la de MATLAB o la de Python; las dos hacen lo mismo.
- `matlab/`: los programas de MATLAB (en `matlab/en/`, con los comentarios en inglés).
- `python/`: los mismos programas en Python, como archivos `.py` y como cuadernos de Jupyter `.ipynb` (en `python/en/`, con los comentarios en inglés), y `requirements.txt` con las librerías.
- `datos/`: datos de ejemplo **simulados** para probar el código antes de la práctica.

**Datos de ejemplo** (`datos/`):

- `trazas_ejemplo.csv`: una fila por traza durante 10 minutos: tiempo (s), tipo (1 = α, 2 = β, 3 = μ, 0 = dudosa) y longitud (mm).
- `imagen_trazas_ejemplo.png`: imagen sintética con trazas de los tres tipos y una regla, para practicar en Fiji la escala (*Analyze > Set Scale*) y la medida de longitudes.

Los datos de ejemplo son de **otro sistema** distinto del de la práctica (una fuente de Po-210 de 5,30 MeV y la capa sensible a 250 K), así que sirven para aprender a usar el código, no para el informe.

**Con sus datos:** guárdelos como CSV con una fila de cabecera y el mismo orden de columnas que los de ejemplo, con los nombres de la tabla, en la misma carpeta que el programa que vaya a usar (`matlab/` o `python/`). Si el programa no los encuentra, usa los de ejemplo y lo dice al empezar.

**Descargar:** botón verde «Code» → «Download ZIP» y descomprima la carpeta.

## Opción 1: MATLAB (carpeta `matlab/`)

| Archivo | Para qué |
|---|---|
| `matlab/analisis_camara_niebla.m` | Recuento y tasas, histograma de las $\alpha$, alcance (media de las trazas más largas), corrección por temperatura, energía y flujo de muones. Sus datos: `trazas.csv`; ponga la duración, el área y la temperatura de la capa de su medida. |

**Necesita:** MATLAB R2019a o posterior (usa `readmatrix`), sin toolboxes. Ejecute los programas desde la carpeta `matlab/` (o `matlab/en/`).

## Opción 2: Python (carpeta `python/`, sin MATLAB)

| Archivo | Para qué |
|---|---|
| `python/analisis_camara_niebla.py` y `.ipynb` | El mismo análisis. |
| `python/en/` | Las mismas versiones con los comentarios en inglés. |

**Librerías** (`python/requirements.txt`): numpy, matplotlib y jupyter.

**Instalación (una vez):**
1. Instale Python 3.9 o posterior. Lo más sencillo es [Anaconda](https://www.anaconda.com/download), que ya trae casi todo; también vale Python de [python.org](https://www.python.org/downloads/).
2. Abra una terminal (en Windows, *Anaconda Prompt*), entre en la carpeta `python/` del repositorio e instale las librerías:
   ```
   pip install -r requirements.txt
   ```

**Uso:** los archivos `.py` se ejecutan con `python archivo.py` desde la carpeta `python/`. Los cuadernos `.ipynb` se abren con Jupyter (`jupyter notebook` o `jupyter lab` en la carpeta `python/`), con VS Code o subiéndolos a Google Colab; se ejecutan celda a celda (Mayús + Intro).

---

Física Experimental III · Grado en Física · Universidad de Castilla-La Mancha (Toledo). El guion completo de la práctica está en el Campus Virtual.

<a id="english"></a>
# English: Cloud Chamber

Analysis of the experiment: track counts by type with their rate and uncertainty, histogram of $\alpha$ track lengths, range and energy with the Geiger rule, and muon flux. You can work in **MATLAB** or in **Python**. Fiji (ImageJ) is used to measure the tracks: https://imagej.net/software/fiji/downloads

**Folders:** choose the MATLAB one or the Python one; both do the same.
- `matlab/`: the MATLAB programs (in `matlab/en/`, with comments in English).
- `python/`: the same programs in Python, as `.py` files and as Jupyter notebooks `.ipynb` (in `python/en/`, with comments in English), and `requirements.txt` with the libraries.
- `datos/`: **simulated** sample data to try the code before the lab session.

**Sample data** (`datos/`):

- `trazas_ejemplo.csv`: one row per track over 10 minutes: time (s), type (1 = α, 2 = β, 3 = μ, 0 = unclear) and length (mm).
- `imagen_trazas_ejemplo.png`: synthetic image with tracks of the three types and a ruler, to practise the scale (*Analyze > Set Scale*) and length measurements in Fiji.

The sample data come from **a different system** from the one in the lab session (a 5.30 MeV Po-210 source and the sensitive layer at 250 K), so they are for learning to use the code, not for the report.

**With your data:** save them as CSV files with one header row and the same column order as the sample ones, with the names in the table, in the same folder as the program you are going to use (`matlab/` or `python/`). If the program does not find them, it uses the sample data and says so at the start.

**Download:** green “Code” button → “Download ZIP” and unzip the folder.

## Option 1: MATLAB (`matlab/` folder)

| File | Purpose |
|---|---|
| `matlab/en/cloud_chamber_analysis.m` | Counts and rates, $\alpha$ histogram, range (mean of the longest tracks), temperature correction, energy and muon flux. Your data: `trazas.csv`; set the duration, area and layer temperature of your measurement. |

**Requires:** MATLAB R2019a or later (it uses `readmatrix`), no toolboxes. Run the programs from the `matlab/` folder (or `matlab/en/`).

## Option 2: Python (`python/` folder, without MATLAB)

| File | Purpose |
|---|---|
| `python/en/cloud_chamber_analysis.py` and `.ipynb` | The same analysis. |
| `python/` | Spanish versions. |

**Libraries** (`python/requirements.txt`): numpy, matplotlib and jupyter.

**Installation (once):**
1. Install Python 3.9 or later. The easiest option is [Anaconda](https://www.anaconda.com/download), which already includes almost everything; Python from [python.org](https://www.python.org/downloads/) also works.
2. Open a terminal (on Windows, *Anaconda Prompt*), go into the `python/` folder of the repository and install the libraries:
   ```
   pip install -r requirements.txt
   ```

**Usage:** the `.py` files run with `python file.py` from the `python/` folder. The `.ipynb` notebooks open with Jupyter (`jupyter notebook` or `jupyter lab` in the `python/` folder), with VS Code or by uploading them to Google Colab; run them cell by cell (Shift + Enter).

---

Experimental Physics III · BSc in Physics · University of Castilla-La Mancha (Toledo). The full lab script is on the Virtual Campus.
