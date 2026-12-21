"""
ARTIFACT «Meta de noviembre» (meta_noviembre.html): la meta de noviembre 2026, fijada con los datos del
día 1 con el motor v2, de dónde sale y el control a la fecha. Este script solo inyecta los datos en el HTML
(entre /*DATOS*/ y /*/DATOS*/); el texto (la nota de lectura del día) se edita a mano.

    python armar_meta_noviembre.py <ultimo dia completo>

Antes, el real del día (la foto del día en curso está incompleta: último día completo = el penúltimo):
    bash scripts/run_athena.sh tarea25_real_v2.sql > datos_tarea25/real_v2_noviembre.csv
    python seguimiento_v2.py 202611 datos_tarea25/insumos_noviembre.csv datos_tarea25/real_v2_noviembre.csv <dia>
Después, republicar el HTML con url= del artifact.

Mismo esquema que armar_meta_octubre.py; cambian el periodo, las rutas, el cierre del mes anterior (octubre)
y el cuadre del stock, que en noviembre va contra la asignación del 2-nov (el 1-nov fue domingo y no hubo
asignación; tarea25_stock_noviembre_vs_asignacion.sql explica la diferencia con la mora del 2-nov).
"""
import csv
import datetime as dt
import json
import sys

import motor_v2 as MV
import seguimiento_v2 as SG
from motor_unificado import acumular_real

PERIODO = "202611"
INSUMOS = "datos_tarea25/insumos_noviembre.csv"
REAL = "datos_tarea25/real_v2_noviembre.csv"
BACKTEST = "datos_tarea25/backtest_ancla.csv"
HTML = "meta_noviembre.html"
INI, FIN = "/*DATOS*/", "/*/DATOS*/"

# Stock v2 del día 1 (arrastre fuera) contra la asignación TEMPRANA antiguo del 2-nov
# (tarea25_stock_noviembre_vs_asignacion.sql, datos_tarea25/stock_noviembre_vs_asignacion.csv, corrido el
# 2026-11-09). Se fijó una vez: no cambia. pagaron_d1 = estaban en el modelo y el 2-nov ya estaban al día;
# envejecieron = el 2-nov tenían más de 30 días; arrastre = [marcados con arrastre, de esos cuántos están en
# ESPECIALIZADA o RECOVERY el 2-nov].
CUADRE = {"fecha_asig": "2-nov", "compartidos": 2499, "dif_saldo_compartidos": 0,
          "pagaron_d1": [248, 361960], "envejecieron": [32, 61667],
          "solo_v2": [14, 30636], "solo_asig": [17, 29646], "asig": [2516, 4727666], "arrastre": [86, 83]}
# Cierre de octubre contra la meta v2 fijada el 1-oct (SEGUIMIENTO.md, 2026-11-09). Error = meta / real - 1.
OCTUBRE = {"act": {"meta": 19309495, "real": 18981532, "stock": 4.7, "nuevos": 0.9, "corr": 0.962},
           "reb": {"meta": 3765371, "real": 3447496, "stock": 22.4, "nuevos": 4.7, "corr": 0.931}}


def backtest():
    """Cociente real/trayectoria al día 12 en los 8 meses del backtest, armando la meta como ahora."""
    out = {}
    with open(BACKTEST) as f:
        for r in csv.DictReader(f):
            if r["variante"] == "fix":
                out.setdefault(r["medida"], []).append(
                    {"periodo": r["periodo"], "r12": round(float(r["ratio_d12"]), 3)})
    return out


def main(n):
    meta, _ = SG.leer_meta(PERIODO, INSUMOS)
    real, entradas = SG.leer_real(REAL)
    stock, cal = MV.leer_insumos(INSUMOS)
    d1 = sum(MV.leer_insumos(INSUMOS, solo_d1=True)[0].values())

    series = {}
    for m in ("act", "reb"):
        rs, rn = acumular_real(real[m]["stock"], n), acumular_real(real[m]["nuevos"], n)
        series[m] = [[round(rs[i]), round(rn[i])] for i in range(n)]
    s_alfa = [{"real_nuevos": series["act"][-1][1], "proy_nuevos": meta["act"][n - 1]["proy_nuevos"]}]
    desc = SG.descomposicion(PERIODO, INSUMOS, s_alfa, entradas, n)

    datos = {
        "corte": n, "generado": dt.date.today().isoformat(),
        "tasa": round(desc["tasa"], 6), "tasa_dias": round(desc["tasa_dias"], 6),
        "insumos": {"stock": round(sum(stock.values())), "stock_d1": round(d1),
                    "calendario": round(sum(sum(v.values()) for v in cal.values()))},
        "meta": {m: [[round(x["proy_stock"]), round(x["proy_nuevos"])] for x in meta[m]] for m in ("act", "reb")},
        "real": series,
        "nuevos": {k: (round(v, 6) if isinstance(v, float) and v < 1 else round(v) if isinstance(v, float) else v)
                   for k, v in desc.items()},
        "backtest": backtest(), "cuadre": CUADRE, "octubre": OCTUBRE,
    }

    with open(HTML, encoding="utf-8") as f:
        s = f.read()
    i, j = s.index(INI), s.index(FIN)
    s = s[:i + len(INI)] + json.dumps(datos, ensure_ascii=False, separators=(",", ":")) + s[j:]
    with open(HTML, "w", encoding="utf-8") as f:
        f.write(s)
    print(f"{HTML}: {len(s):,} bytes (datos al dia {n} inyectados)")

    for m, nom in (("act", "capital asegurado"), ("reb", "recupero")):
        p = meta[m][n - 1]
        r = series[m][-1]
        print(f"  {nom:<17} real S/ {sum(r):>11,.0f}  proy S/ {p['proy_total']:>11,.0f}  "
              f"real/proy {sum(r)/p['proy_total']:.3f}  (stock {r[0]/p['proy_stock']:.3f}, "
              f"nuevos {r[1]/p['proy_nuevos']:.3f})")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(int(sys.argv[1]))
