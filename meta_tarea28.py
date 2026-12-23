"""
TAREA 28 -- LA META CON LA DEFINICION FIRMADA de antiguo / nuevo, contra la v2 y el real.

    python meta_tarea28.py <periodo> <insumos.csv> <real.csv> <ultimo dia completo>
    python meta_tarea28.py 202611 datos_tarea25/insumos_noviembre.csv datos_tarea25/real_v2_noviembre_cierre.csv 30

firmada = el universo de v2 (TEMPRANA, arrastre por DNI fuera) con la cohorte que entra en mora el
dia 1 del lado de NUEVOS, sobre su saldo real y sin tasa. La regla sale de cuadrar contra
cobranzas_fct_cohorte_asignacion (tarea28_cuadre_cohorte.sql). El real de cada fila se lee con la
MISMA definicion que su meta. Resultados de CALIBRACION: no reemplazan una meta oficial.
"""
import csv
import statistics
import sys

import motor_v2 as MV
import seguimiento_v2 as SG
from motor_unificado import acumular_real


def main(periodo, insumos, real_path, n):
    st = MV.leer_insumos(insumos)[0]
    d1 = sum(MV.leer_insumos(insumos, solo_d1=True)[0].values())
    total = sum(st.values())
    print(f"{periodo}: en mora el dia 1 S/ {total:,.0f}; de eso, cohorte del dia 1 S/ {d1:,.0f}. "
          f"Stock firmado S/ {total - d1:,.0f}")
    salida = []
    for medida, titulo in SG.TITULOS:
        print(f"\n{titulo}, al dia {n}\n{'definicion':<9} {'parte':<7} {'meta mes':>12} {'meta al dia':>12} "
              f"{'real':>12} {'real/meta':>9} {'error':>7} {'corr':>6} {'MAE dia':>9}")
        for d in ("v2", "firmada"):
            filas, tasa = MV.meta(periodo, medida, insumos, d)
            real, _ = SG.leer_real(real_path, d)
            r = {c: acumular_real(real[medida][c], n) for c in ("stock", "nuevos")}
            r["total"] = [a + b for a, b in zip(r["stock"], r["nuevos"])]
            for c in ("stock", "nuevos", "total"):
                p = [x[f"proy_{c}"] for x in filas]
                ip, ir = SG.inc(p[:n]), SG.inc(r[c])
                mae = sum(abs(a - b) for a, b in zip(ip, ir)) / n
                print(f"{d:<9} {c:<7} {p[-1]:>12,.0f} {p[n-1]:>12,.0f} {r[c][-1]:>12,.0f} "
                      f"{r[c][-1]/p[n-1]:>9.3f} {100*(p[n-1]/r[c][-1]-1):>+6.1f}% "
                      f"{statistics.correlation(ip, ir):>6.3f} {mae:>9,.0f}"
                      + (f"   tasa {100*tasa:.2f}%" if c == "total" else ""))
                for i, x in enumerate(p):
                    salida.append({"medida": medida, "definicion": d, "parte": c, "dia": i + 1,
                                   "proy": round(x, 2), "real": round(r[c][i], 2) if i < n else ""})
    with open(f"datos_tarea28/meta_tarea28_{periodo}.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(salida[0]))
        w.writeheader()
        w.writerows(salida)


if __name__ == "__main__":
    if len(sys.argv) != 5:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]))
