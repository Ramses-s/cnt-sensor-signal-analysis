# Análisis de señales de un sensor resistivo de nanotubos de carbono

[English](README.md) · **Español**

Propuse desarrollar un sensor resistivo de nanotubos de carbono como proyecto final de Física en la UNAM\\
El laboratorio proporcionó los materiales y me apoyó con la preparación y el seguimiento experimental. 
Aquí presento la parte de análisis de datos que trabajé en Python:

## ¿Cómo distinguir un pico aislado de un cambio sostenido?

Una lectura muy alta puede parecer importante por su magnitud. Para decidir si conviene conservarla, también importa lo que ocurre justo antes y después. En esta demostración se genera una señal con dos cambios graduales y seis picos aislados. Así se conoce de antemano la forma que el filtro debería recuperar.

![Datos simulados. En gris aparece la lectura con ruido, en verde la señal filtrada y en naranja las muestras marcadas.](synthetic_response.png)

El filtro de Hampel identificó los seis picos y marcó dos muestras adicionales. Tras aplicar una mediana móvil, la raíz del error cuadrático medio (RMSE) pasó de 0.02736 a 0.00648 en unidades relativas. Los dos falsos positivos ilustran por qué revisaría las lecturas marcadas antes de descartarlas en un experimento.

[Ver el análisis paso a paso](sensor_analysis.ipynb) · [Consultar el código](sensor_signal.py)

## Alcance de la versión pública

Para resguardar el trabajo del laboratorio, separé el método de análisis de los datos del ensayo. Toda la serie, la gráfica y los parámetros de este ejemplo son simulados. El informe, los registros experimentales y los detalles de fabricación quedan fuera del repositorio. Estas métricas describen el filtro en la simulación y no permiten estimar la sensibilidad del dispositivo.

## Reproducción

Desde la carpeta del proyecto, con Python 3.11 o 3.12, estos comandos regeneran la gráfica y muestran el error antes y después del filtrado.

```bash
python -m pip install -r requirements.txt
python sensor_signal.py
```
