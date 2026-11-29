# 01_excel · Estacionalidad, controles y escenarios 2026

**Pregunta:** ¿cómo cambia la demanda durante el año y qué pasaría con distintos escenarios para 2026?
**Caso simulado:** analista de datos de un tour operador que debe fijar cupos y contratar guías. Los datos son reales y oficiales (SIET, Sernatur, publicación de agosto 2026); el encargo es simulado.

## Qué hay en la carpeta

| Archivo | Qué contiene |
|---|---|
| `Turismo_Chile_coyuntura_y_mercados_para_publicar.xlsx` | 7 hojas con solo fórmulas: Inicio, Datos, Estacionalidad, Coyuntura, Mercados, Resumen y Escenarios |
| `Turismo_Chile_coyuntura_y_mercados_(TD_QUERY)_para_publicar.xlsx` | Lo anterior más Series_ancho y PQ_Series (Power Query) y TDSeries (tablas dinámicas con segmentaciones) |
| `Turismo_Chile_coyuntura_y_mercados (Macros)_para_publicar.xlsm` | Todo lo anterior más la macro VBA y el botón "Actualizar y exportar" |
| `Macro_Actualizar_y_Exportar_Resumen.bas.txt` | Código de la macro, para leerlo sin abrir Excel |
| `Resumen_turismo.pdf` | El Resumen exportado por la macro |
| `series_excel_2022_2026.csv` | 660 filas: 12 series por 55 meses (enero 2022 a julio 2026) |
| `capturas/` | Capturas de TDSeries, Power Query, la hoja Resumen y el resultado de la macro |

Las tres versiones del libro tienen el mismo análisis. Empieza por la de solo fórmulas; las otras dos agregan herramientas sobre los mismos datos.

## Resultado central (enero-julio 2026 frente a 2025)

Las llegadas bajan 19,1 %; Argentina explica el 109,9 % de esa caída y, sin Argentina, las llegadas suben 4,0 %. Los escenarios de cierre de 2026 van de 4,88 a 5,12 millones de llegadas: son un ejercicio ilustrativo, no un pronóstico.

## Controles

Cinco controles comparan las sumas del libro con totales oficiales (2022, 2023, 2024, 2025 y acumulado enero-mayo 2026) y muestran `REVISAR` si dejan de calzar.

## Cómo actualizar los datos

Power Query lee `series_excel_2022_2026.csv` desde el parámetro `RutaCSV`. Para actualizar en otro computador, cambia ese parámetro por la ruta completa del CSV (Datos > Obtener datos > Opciones de consulta). La macro espera el CSV en la misma carpeta que el libro. Las hojas de fórmulas no dependen de esto. La macro vive en un `.xlsm` aparte: Excel pedirá habilitar macros.

## Límites

Muestra cuánto y cuándo cambió cada mercado, no por qué. No incluye reservas, gasto, ocupación ni costos de guías: el cálculo de guías usa un supuesto editable (60 turistas por guía) solo para ver la forma de la curva.

Volver al [README principal](../README.md). 
