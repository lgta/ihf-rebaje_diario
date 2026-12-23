"""
TAREA 28, PASO 5 -- BACKTEST DE LA DEFINICION DE ANTIGUO con el motor ACTUAL: v1, v2 y firmada.

    python backtest_tarea28_definiciones.py

Cada mes se arma como la meta: tasa y calendario ANCLADOS, reenganches incluidos, arrastre por DNI
fuera, curva y tasa de nuevos en motor_v2.ventana_meta ([M-13, M-2], lo observado el dia 1), curva de
stock con ventana fija. El real de cada definicion se lee con esa misma definicion.
  v1       antiguo = 1-30 al cierre (incluye a quien pago el ultimo dia); el dia 1 va por calendario
  v2       antiguo = 1-30 el dia 1 (oficial en oct y nov 2026)
  firmada  v2 con la cohorte del dia 1 del lado de nuevos (Data Owner, 2026-12-21)
8 meses del protocolo (202601-202608) y, aparte, 202609-202611. OJO: la ventana fija de stock
(202504-202606) contiene 202601-202606: para stock esos meses no son fuera de muestra.
El control 'v2 [M-12,M-1]' tiene que reproducir la variante fix de backtest_tarea25_ancla.py.

COMO LEERLO: v1, v2 y firmada no se eligen por el error (CLAUDE.md): cambian QUIEN es antiguo. v2 y
firmada comparten universo y real total; v1 tiene otro.
"""
import csv
from concurrent.futures import ProcessPoolExecutor

import curvas_crudas as CC
import curvas_crudas_stock as CS
import curvas_v2 as V
import motor_v2 as MV
from backtest_tarea24_v1_v2 import metricas
from motor_unificado import acumular_real

MESES = [f"2026{m:02d}" for m in range(1, 12)]
PROTOCOLO, NUEVOS_MESES = MESES[:8], MESES[8:]
MS_EXT = "datos_tarea28/matriz_stock_202611.csv"
SALIDA = "datos_tarea28/backtest_definiciones.csv"


def matriz(periodo, *a, **k):
    """stock_matriz desde la matriz vigente hasta 202608 y la extendida despues."""
    vigente = V.MS
    V.MS = vigente if periodo <= "202608" else MS_EXT
    try:
        return V.stock_matriz(*a, **k)
    finally:
        V.MS = vigente


def correr(args):
    definicion, medida, ventana = args
    arr, reeng = MV.ARRASTRE, MV.REENG
    base_c, acts_c = V.stock_matriz(definicion, medida, arr, reeng, solo_d1=False)
    curva_s, f_s = CS.calibrar(base_c, acts_c, *MV.FIJA_STOCK, con_f=True, modo_cierre="real")
    base_n, acts_n = V.nuevos_matriz(definicion, medida, arr, reeng)
    tm = V.tasa_mensual(definicion, arr, reeng, ancla=True)
    # firmada: el real de la cohorte del dia 1 sale de su seguimiento como poblacion conocida (v2, d1)
    real_n = V.nuevos_real("v2" if definicion == "firmada" else definicion, medida, arr, reeng)
    out = []
    for p in MESES:
        n, v = MV.dias_del_mes(p), (MV.ventana_meta(p) if ventana == "meta" else V.ventana(p))
        curva_n, f_n = CC.calibrar(base_n, acts_n, *v, con_dow=True, con_f=True, granularidad="estructural")
        t = V.tasa(tm, *v)
        base, acts = matriz(p, definicion, medida, arr, reeng, solo_d1=False)
        d1 = {}, {}
        if definicion != "v1":
            d1 = matriz(p, "v2", medida, arr, reeng, solo_d1=True)
        lado = "nuevos" if definicion == "firmada" else "stock"
        filas = MV.proyectar_mes((curva_s, f_s, curva_n, f_n, t), p, V.poblacion(base, p),
                                 V.calendario(definicion, p, reeng, ancla=True), V.cohorte_d1(d1[0], p), lado)
        r = {"stock": acumular_real(V.real_por_dia(acts, p), n), "nuevos": acumular_real(real_n.get(p, {}), n)}
        r[lado] = [a + b for a, b in zip(r[lado], acumular_real(V.real_por_dia(d1[1], p), n))]
        for i, x in enumerate(filas):
            x["real_stock"], x["real_nuevos"] = r["stock"][i], r["nuevos"][i]
            x["real_total"] = r["stock"][i] + r["nuevos"][i]
        out.append({"medida": medida, "definicion": definicion, "ventana": ventana, "periodo": p,
                    "tasa": t, "saldo_d1": sum(V.cohorte_d1(d1[0], p).values()), **metricas(filas, n)})
    return out


def media(rs, k, f=abs):
    return sum(f(r[k]) for r in rs) / len(rs)


def main():
    tareas = [(d, m, "meta") for m in ("act", "reb") for d in ("v1", "v2", "firmada")]
    tareas += [("v2", m, "backtest") for m in ("act", "reb")]
    with ProcessPoolExecutor(8) as ex:
        res = [r for lote in ex.map(correr, tareas) for r in lote]
    sel = lambda m, d, meses, v="meta": [r for r in res if r["medida"] == m and r["definicion"] == d
                                         and r["ventana"] == v and r["periodo"] in meses]
    igual = lambda x: x
    for m, t in (("act", "CAPITAL ASEGURADO"), ("reb", "RECUPERO (rebaje)")):
        print(f"\n{t} -- error de cierre = meta / real - 1")
        print(f"{'mes':<7} {'saldo d1':>10} |" + "".join(f"{d+' total':>14}{'stock':>8}{'nuevos':>8} |" for d in ("v1", "v2", "firmada")))
        for p in MESES:
            c = {d: sel(m, d, [p])[0] for d in ("v1", "v2", "firmada")}
            print(f"{p:<7} {c['v2']['saldo_d1']:>10,.0f} |" + "".join(
                f"{x['err_total']:>+13.1f}%{x['err_stock']:>+7.1f}%{x['err_nuevos']:>+7.1f}% |" for x in c.values()))
        for nom, meses in (("8 meses, ene-ago", PROTOCOLO), ("sep-nov", NUEVOS_MESES)):
            print(f"\n  {nom:<17} {'|err| tot':>9} {'stock':>7} {'nuevos':>7} {'sesgo':>7} | {'corr tot':>8} {'stock':>6} {'nuevos':>6} | {'MAE/real dia':>12}")
            for d in ("v1", "v2", "firmada"):
                rs = sel(m, d, meses)
                mae = sum(r["mae_total"] / (r["real_total"] / MV.dias_del_mes(r["periodo"])) for r in rs) / len(rs)
                print(f"  {d:<17} {media(rs,'err_total'):>8.2f}% {media(rs,'err_stock'):>6.2f}% {media(rs,'err_nuevos'):>6.2f}% "
                      f"{media(rs,'err_total',igual):>+6.2f}% | {media(rs,'corr_total',igual):>8.3f} "
                      f"{media(rs,'corr_stock',igual):>6.3f} {media(rs,'corr_nuevos',igual):>6.3f} | {100*mae:>11.1f}%")
        rs = sel(m, "v2", PROTOCOLO, "backtest")
        print(f"\n  control v2 [M-12,M-1]: |err| {media(rs,'err_total'):.2f}%, corr {media(rs,'corr_total',igual):.3f}")
    with open(SALIDA, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(res[0]))
        w.writeheader()
        w.writerows({k: round(v, 6) if isinstance(v, float) else v for k, v in r.items()} for r in res)


if __name__ == "__main__":
    main()
