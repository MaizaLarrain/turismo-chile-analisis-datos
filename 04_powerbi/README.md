# 04_powerbi · ¿Se pueden integrar las conclusiones en un tablero interactivo?

**Caso simulado:** analista de una asociación gremial de turismo que presenta la situación del sector al directorio cada mes. Datos reales y oficiales (SIET, Sernatur, agosto 2026).

## Versión de Power BI

Creado con **Power BI Desktop 2026.11** (noviembre de 2026) y guardado en formato de proyecto PBIR. En versiones anteriores de Desktop puede no abrir: actualiza antes de abrirlo.

## Qué hay en la carpeta

| Archivo | Qué contiene |
|---|---|
| `Turismo_Chile_dashboard.pbix` | Tablero con los datos cargados |
| `Turismo_Chile_dashboard.pdf` | Las 5 páginas del tablero |

## Páginas

1. **Coyuntura:** tarjetas, línea mensual 2022-2026, variación interanual y acumulado del año.
2. **Quién explica el cambio:** aporte de cada país al cambio y Argentina contra el resto por año.
3. **Por donde entran:** tipo de paso, regiones de entrada y pasos fronterizos.
4. **Estacionalidad:** matriz mes por país con el índice estacional, base fija 2023-2025 (1,00 = mes promedio).
5. **Validación:** tabla de 10 cifras de referencia con el valor esperado, el obtenido y su estado.

## Modelo

Un solo hecho (`Fact_Llegadas`), un calendario (`Dim_Fecha`), una tabla de medidas DAX (`Medidas`) y una tabla de cifras de referencia (`Referencia`) para la página de Validación. Los títulos de las páginas 1 y 2 son medidas DAX y cambian con los datos.

## Resultado central (enero-julio 2026 frente a 2025)

Las llegadas bajan 19,1 %; Argentina explica el 109,9 % de esa caída y, sin Argentina, las llegadas suben 4,0 %.

## Cómo refrescar los datos

El `.pbix` ya trae los datos cargados. Para refrescarlos, apunta la consulta de Power Query al archivo `datos_oficiales/siet/llegadas_detalle_paso_nacion_mes.csv` (Transformar datos > Configuración de origen de datos).

## Límites

Mide llegadas internacionales: no incluye gasto, pernoctaciones ni capacidad de alojamiento, por lo que no permite hablar de sobreturismo. Muestra cuánto y cuándo, no por qué. Incluye chilenos residentes en el exterior y cifras preliminares desde julio de 2020. El índice estacional de 2026 no es comparable con el de un año completo porque tiene 7 meses.

Volver al [README principal](../README.md).
