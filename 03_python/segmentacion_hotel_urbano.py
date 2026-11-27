"""
Segmentación de demanda para el caso del hotel urbano (proyecto Python).
Aísla la entrada aérea a Santiago (Aeropuerto Arturo Merino Benítez) y mide, por mercado:
llegadas de enero-julio 2025 y 2026, variación y estacionalidad (índice 2023-2025).
Es una aproximación: la llegada por el aeropuerto no es la estadía en el hotel.
Uso: python segmentacion_hotel_urbano.py  (desde 03_python/)
"""
import pandas as pd
D = "../datos_oficiales/siet/llegadas_detalle_paso_nacion_mes.csv"
d = pd.read_csv(D, low_memory=False)
a = d[d.paso.str.contains("Merino", case=False, na=False)].copy()
# Mercados: Argentina, Brasil, resto de Sudamérica, Norteamérica, Europa, otros, chilenos residentes
def mercado(r):
    if r.nacion == "ARGENTINA": return "Argentina"
    if r.nacion == "BRASIL": return "Brasil"
    if r.nacion == "CHILE": return "Chilenos residentes en el exterior"
    if r.continente == "AMERICA DEL SUR": return "Resto de Sudamérica"
    if r.continente == "AMERICA DEL NORTE": return "América del Norte"
    if r.continente == "EUROPA": return "Europa"
    return "Otros mercados"
a["mercado"] = a.apply(mercado, axis=1)
ytd = a[a.mes <= 7].pivot_table(index="mercado", columns="anio", values="llegadas", aggfunc="sum")[[2025, 2026]]
ytd["cambio"] = ytd[2026] - ytd[2025]
ytd["var_pct"] = (100 * ytd.cambio / ytd[2025]).round(1)
ytd.loc["Total aeropuerto"] = [ytd[2025].sum(), ytd[2026].sum(), ytd.cambio.sum(), round(100 * ytd.cambio.sum() / ytd[2025].sum(), 1)]
print("Enero-julio, entradas por el aeropuerto de Santiago"); print(ytd.sort_values("cambio").to_string())
ytd.to_csv("segmentacion_hotel_urbano_ene_jul.csv", encoding="utf-8")
m = a[a.anio.between(2023, 2025)].groupby(["mercado", "anio", "mes"]).llegadas.sum().reset_index()
m["indice"] = m.llegadas / m.groupby(["mercado", "anio"]).llegadas.transform("mean")
idx = m.groupby(["mercado", "mes"]).indice.mean().unstack(0).round(2)
print("\nÍndice estacional 2023-2025 (1,00 = mes promedio)"); print(idx.to_string())
idx.to_csv("segmentacion_hotel_urbano_estacionalidad.csv", encoding="utf-8")
