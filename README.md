[README.md](https://github.com/MaizaLarrain/turismo-chile-analisis-datos)
# Turismo receptivo en Chile: SQL, Python, Excel y Power BI con datos oficiales

Cuatro análisis sobre las llegadas de turistas internacionales a Chile, incluidos los chilenos residentes en el exterior (SIET, Sernatur, publicación de agosto 2026). Uso el mismo conjunto de datos a propósito, para comparar qué responde cada herramienta. Los datos son reales y oficiales; los roles y encargos son simulados.

Portafolio completo en Notion: (pegar aquí el enlace público)

| Carpeta | Pregunta | Herramienta |
|---|---|---|
| 01_excel | ¿Cómo cambia la demanda durante el año y qué pasaría con distintos escenarios para 2026? | Excel (fórmulas, tablas dinámicas, Power Query, macro VBA) |
| 02_sql | ¿Por dónde entran los turistas y de dónde viene la caída de 2026? | SQL (SQLite) |
| 03_python | ¿Cuánto depende Chile de Argentina como mercado emisor? | Python (pandas, matplotlib) |
| 04_powerbi | ¿Se pueden integrar las conclusiones en un tablero interactivo? | Power BI (Power Query, modelo, DAX) |

## Resultado central (enero-julio 2026 frente a 2025)
Las llegadas bajan 19,1 %; Argentina explica el 109,9 % de esa caída; sin Argentina, las llegadas suben 4,0 %.

## Estructura
```
datos_oficiales/        CSV oficiales y scripts de lectura (una sola copia; siet/ trae el detalle por paso, nacionalidad y mes)
01_excel/               tres libros, macro (.bas.txt), PDF del Resumen, capturas y series_excel_2022_2026.csv
02_sql/                 esquema, consultas Q01-Q27, scripts de carga y ejecución, resultados/ y la base .db
03_python/              notebook, scripts, graficos/, requirements.txt y segmentación para el caso del hotel urbano
04_powerbi/             .pbix y PDF del tablero (5 páginas: 4 de análisis y 1 de validación)
```

## Fuentes
- Llegadas por nacionalidad, paso y mes: SIET, Sernatur (agosto 2026). Cifras preliminares desde julio de 2020.
- Alojamiento (EAT/EMAT) y empleo (ENE) regionales 2024: INE, publicados en el Barómetro de Turismo (Subsecretaría de Turismo y Sernatur).
- Alojamiento regional de enero 2026 (pernoctaciones, ocupación de habitaciones, tarifa promedio y RevPAR): Encuesta Mensual de Alojamiento Turístico (EMAT), INE, boletín nº 328 del 2 de marzo de 2026, cifras provisionales. Archivo: `datos_oficiales/emat_region_ene_2026.csv`.
- Los scripts leer_siet.py y leer_detalle.py esperan el Excel original de Sernatur (202607-LLEGADAS-DE-TURISTAS-EXTRANJEROS-V20260828-PUBLICACION.xlsx) en la misma carpeta; descárgalo desde el SIET (https://datosturismo.sernatur.cl/siet/inicio). Los CSV ya generados están incluidos, así que no es necesario para reproducir los análisis.

## Verificación
- SQL concilia 7 totales oficiales (2017, 2022 a 2025, acumulado enero-mayo 2026 y enero-noviembre 2024 del Barómetro) sin diferencia. Excel y Python usan 5 (2017 o 2022 a 2025 y enero-mayo 2026, según el caso).
- El detalle trae 8.300 filas idénticas, todas en 2016-2020 (2019: 7.525; 2017: 440). Se suman porque así cuadra el total de 2017 (6.449.883; eliminándolas daría 6.448.430). 2022-2025 no se ven afectados.
- Diferencia entre fuentes en Maule (SIET 22.020; Barómetro 20.020), reportada y no corregida.
- `datos_oficiales/controles_cuadratura.csv` trae 13 controles de transcripción (distintos de los 7 totales de SQL): 10 calzan exacto y 3 no. «Viajes emitidos» (50.592.328 contra 50.592.329, 1 de diferencia), «Empleo ACT regiones (miles)» (635,64 contra 635,66, redondeo) y la suma de llegadas por región de entrada contra el total de enero-noviembre de 2024 (4.589.490 contra 4.591.490: es la diferencia de Maule). Ninguno cambia las conclusiones.
- Nacionalidades: SQL usa 149 categorías (archivo de detalle por paso); Python usa 152 (archivo por nacionalidad, sin las 9 agrupaciones por continente ni el total general).

## Cómo reproducir
- **SQL:** desde `02_sql/`, `python cargar_base.py` crea la base y `python ejecutar_consultas.py` regenera `resultados/`. La base ya está incluida.
- **Python:** desde `03_python/`, `pip install -r requirements.txt` y abrir el notebook. Lee `../datos_oficiales/siet/`, así que hay que respetar este árbol. En Colab, subir los CSV y cambiar la ruta `D`.
- **Power BI:** el .pbix trae los datos cargados. Para refrescarlos hay que apuntar la consulta al archivo `datos_oficiales/siet/llegadas_detalle_paso_nacion_mes.csv`.

## Libros de Excel
- `Turismo_Chile_coyuntura_y_mercados_para_publicar.xlsx`: solo fórmulas.
- `Turismo_Chile_coyuntura_y_mercados_(TD_QUERY)_para_publicar.xlsx`: agrega tablas dinámicas con segmentaciones y Power Query.
- `Turismo_Chile_coyuntura_y_mercados (Macros)_para_publicar.xlsm`: agrega la macro que actualiza, revisa los controles y exporta el Resumen a PDF.
- `series_excel_2022_2026.csv` se reconstruye exacto desde `llegadas_nacionalidad_mes_largo.csv`: Argentina y 10 series nombradas, y «Resto del mundo» = total general menos las 11 series nombradas.
- Los PDF (`Resumen_turismo.pdf` y las páginas 1 a 4 de `Turismo_Chile_dashboard.pdf`) muestran cifras con punto decimal por la configuración regional del equipo al exportar; en Notion y en este README se usa formato chileno.
- Power Query lee `series_excel_2022_2026.csv` desde el parámetro RutaCSV: para actualizar en otro computador hay que cambiar ese parámetro por la ruta completa del archivo.

## Límites
Muestra cuánto y cuándo cambió cada mercado, no por qué. No incluye reservas ni gasto por visitante, ni habitaciones o camas disponibles. El alojamiento se acota a ocupación, tarifa y pernoctaciones de enero 2026 por región (EMAT), que incluyen a huéspedes chilenos y extranjeros: no se pueden atribuir solo al turismo internacional. Los escenarios para 2026 son ejercicios ilustrativos, no pronósticos. La entrada por región no es el destino visitado.

## Licencia y datos
El código y los documentos de este repositorio se publican con licencia MIT (ver `LICENSE`). Los datos pertenecen a Sernatur (SIET) y al INE: se usan aquí con fines de análisis y no se redistribuyen con fines comerciales. Si reutilizas los datos, cita la fuente original.

## Contacto
Paula Maiza Rivera Larrain · [LinkedIn](https://www.linkedin.com/in/paula-ma%C3%ADza-rivera-larrain-9719a428b/) · maizalarrain823@outlook.com
