# 03_python · ¿Cuánto depende Chile de Argentina como mercado emisor?

**Caso simulado:** analista de datos de un hotel urbano que arma el presupuesto del próximo año. Datos reales y oficiales (SIET, Sernatur, agosto 2026).

## Qué hay en la carpeta

| Archivo | Qué contiene |
|---|---|
| `turismo_chile_dependencia_y_coyuntura.ipynb` | Notebook con el análisis completo y sus gráficos |
| `cells_notebook.py` y `ejecutar_notebook.py` | Código fuente de las celdas y script que ejecuta el notebook y guarda el `.ipynb` con sus salidas |
| `graficos/` | Los 4 gráficos del análisis (`grafico_1.png` a `grafico_4.png`) |
| `segmentacion_hotel_urbano.py` | Entradas por el aeropuerto de Santiago por mercado, enero-julio 2025 y 2026 |
| `segmentacion_hotel_urbano_ene_jul.csv` y `segmentacion_hotel_urbano_estacionalidad.csv` | Resultados de la segmentación |
| `respuestas.md` y `recomendaciones.md` | Respuestas al encargo y recomendaciones |
| `requirements.txt` | Versiones de las librerías |

## Resultado central

Argentina pasó de 32,1 % de las llegadas en 2022 a 47,6 % en 2025. Aportó el 100,4 % del aumento de 2025 y explica el 109,9 % de la caída de enero-julio 2026. Sin Argentina, las llegadas crecen 4,0 %. El rango ilustrativo para 2026 es de 4,88 a 5,10 millones de llegadas (no es un pronóstico).

## Cómo reproducirlo

Desde esta carpeta:

```
pip install -r requirements.txt
jupyter notebook turismo_chile_dependencia_y_coyuntura.ipynb
```

El notebook lee `../datos_oficiales/siet/` y `../datos_oficiales/llegadas_mensuales_nacional.csv`, así que hay que respetar el árbol de carpetas. En Google Colab, sube los CSV y cambia la ruta `D` del inicio del notebook.

## Límites

Muestra cuánto y cuándo cambió cada país, no por qué. "Resto" significa todo menos Argentina (incluye Brasil y Bolivia). La segmentación del hotel usa las entradas por el aeropuerto como aproximación: llegar por el aeropuerto no es alojarse en el hotel. Los escenarios son ejercicios ilustrativos.

Volver al [README principal](../README.md).
