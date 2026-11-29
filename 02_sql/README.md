# 02_sql · ¿Por dónde entran los turistas y de dónde viene la caída de 2026?

**Caso simulado:** analista junior de una corporación regional de turismo. Datos reales y oficiales: SIET (Sernatur, agosto 2026), Barómetro de Turismo e INE (EMAT, enero 2026).

## Qué hay en la carpeta

| Archivo | Qué contiene |
|---|---|
| `01_esquema.sql` | Tablas, claves foráneas e índices de la base |
| `02_consultas.sql` | Consultas numeradas (Q01 en adelante, hasta Q27), cada una con un comentario de la pregunta que responde |
| `cargar_base.py` | Lee los CSV de `../datos_oficiales/` y crea la base |
| `ejecutar_consultas.py` | Ejecuta las consultas y regenera `resultados/` y `resultados_consultas.md` |
| `resultados/` | Un CSV por consulta (Q01.csv, Q02.csv...) |
| `resultados_consultas.md` | Resumen en texto de todos los resultados |
| `turismo_chile_siet.db` | Base SQLite ya cargada: 9 tablas y una vista (`v_llegadas`) |

## Resultado central

En enero-julio de 2026 hubo 698.090 llegadas menos que en 2025 (-19,1 %). Los pasos terrestres con Argentina explican 694.892 de esa caída (99,5 %). Los argentinos bajan 766.959 (-39,7 %), el 109,9 % de la caída, porque otros mercados compensan parte.

## Cómo reproducirlo

Requiere Python con pandas. Desde esta carpeta:

```
python cargar_base.py
python ejecutar_consultas.py
```

La base ya está incluida, así que puedes abrir `turismo_chile_siet.db` directamente en cualquier cliente SQLite sin ejecutar nada. `cargar_base.py` lee `../datos_oficiales/`: respeta el árbol de carpetas del repositorio.

## Verificación

La base reproduce 7 totales oficiales sin diferencia (2017, 2022 a 2025, acumulado enero-mayo 2026 y enero-noviembre 2024 del Barómetro). El detalle trae 8.300 filas idénticas, todas en 2016-2020; se suman porque así cuadra el total de 2017. Hay una diferencia entre fuentes en Maule (SIET 22.020; Barómetro 20.020), reportada y no corregida.

## Límites

Muestra cuánto y cuándo, no por qué. La entrada por región no es el destino visitado. Las cifras de 2025 y 2026 son preliminares y 2026 llega solo hasta julio. La ocupación de alojamiento (EMAT) incluye huéspedes chilenos y extranjeros y es de un solo mes.

Volver al [README principal](../README.md). 
