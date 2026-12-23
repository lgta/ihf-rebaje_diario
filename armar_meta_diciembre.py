"""
ARTIFACT «Meta de diciembre» (meta_diciembre.html): diciembre 2026 armado con la definicion firmada de
antiguo / nuevo (tarea 28). Es de CALIBRACION: diciembre no tiene meta oficial en este repo.

    bash scripts/run_athena.sh tarea25_real_v2.sql > datos_tarea28/real_diciembre.csv
    bash scripts/run_athena.sh tarea28_real_tramo.sql > datos_tarea28/real_tramo_202612.csv
    python armar_meta_diciembre.py <ultimo dia completo>

Inyecta los datos entre /*DATOS*/ y /*/DATOS*/; los textos se revisan a mano. No recalcula la meta con
datos nuevos: insumos y matrices son los del 1-dic.
"""
import csv
import json
import sys

import motor_v2 as MV
import seguimiento_v2 as SG
from motor_unificado import acumular_real

P, I, R = "202612", "datos_tarea28/insumos_diciembre.csv", "datos_tarea28/real_diciembre.csv"
TR, HTML = "datos_tarea28/real_tramo_202612.csv", "meta_diciembre.html"
INI, FIN = "/*DATOS*/", "/*/DATOS*/"


def main(n):
    st, cal = MV.leer_insumos(I, "firmada", solo_d1=False)
    d1 = MV.por_banda(MV.leer_insumos(I, "firmada", solo_d1=True)[0])
    tramos = list(csv.DictReader(open(TR)))
    out = {"corte": n, "stock": round(sum(st.values())), "d1": round(sum(d1.values())),
           "cal": round(sum(sum(v.values()) for v in cal.values()))}
    for m in ("act", "reb"):
        c = MV.curvas(P, m, "firmada")
        con = MV.proyectar_mes(c, P, st, cal, d1, "nuevos")
        sin = MV.proyectar_mes(c, P, st, cal, None, "nuevos")
        firm, ent = SG.leer_real(R, "firmada")
        v2, _ = SG.leer_real(R, "v2")
        ac = lambda s: acumular_real(s, n)
        rs, rn, re = ac(firm[m]["stock"]), ac(firm[m]["nuevos"]), ac(v2[m]["nuevos"])
        partes = [["Antiguos", con[-1]["proy_stock"], con[n-1]["proy_stock"], rs[-1]]]
        for t in ("1-8", "9-30"):
            sub = {k: s for k, s in st.items() if k[0].startswith("a.") == (t == "1-8")}
            f = MV.proyectar_mes(c, P, sub, {}, None, "nuevos")
            r = sum(float(x["saldo"]) for x in tramos if x["tipo"] == m and x["tramo"] == t and int(x["dia"]) <= n)
            partes.append([f"Antiguos, tramo {t}", f[-1]["proy_stock"], f[n-1]["proy_stock"], r])
        partes += [["Nuevos", con[-1]["proy_nuevos"], con[n-1]["proy_nuevos"], rn[-1]],
                   ["Nuevos, entraron el 1-dic", con[-1]["proy_nuevos"] - sin[-1]["proy_nuevos"],
                    con[n-1]["proy_nuevos"] - sin[n-1]["proy_nuevos"], rn[-1] - re[-1]],
                   ["Nuevos, entraron desde el 2-dic", sin[-1]["proy_nuevos"], sin[n-1]["proy_nuevos"], re[-1]],
                   ["Total", con[-1]["proy_total"], con[n-1]["proy_total"], rs[-1] + rn[-1]]]
        assert abs(partes[1][3] + partes[2][3] - rs[-1]) < 5, "los tramos no suman los antiguos"
        out[m] = {"meta": [round(x["proy_total"]) for x in con], "real": [round(a + b) for a, b in zip(rs, rn)],
                  "partes": [[a] + [round(x) for x in b] for a, *b in partes]}
        if m == "act":
            k = sum(sum(v.values()) for d, v in cal.items() if d <= n)
            e = sum(v for d, v in ent.items() if d <= n)
            out["vol"] = {"tasa": c[4], "entro": round(e), "esp": round(c[4] * k), "vel": re[-1] / e,
                          "vel_esp": sin[n-1]["proy_nuevos"] / (c[4] * k)}
    with open(HTML, encoding="utf-8") as f:
        s = f.read()
    i, j = s.index(INI), s.index(FIN)
    with open(HTML, "w", encoding="utf-8", newline="\n") as f:
        f.write(s[:i + len(INI)] + json.dumps(out, ensure_ascii=False, separators=(",", ":")) + s[j:])
    for m in ("act", "reb"):
        for p in out[m]["partes"]:
            print(m, *p, round(p[3] / p[2], 3))
    print(out["vol"])


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(int(sys.argv[1]))
