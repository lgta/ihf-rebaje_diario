"""
TAREA 28, PASO 3 -- motivo de cada diferencia entre el universo de la meta (definicion firmada) y la
cohorte formal, credito por credito.   python cuadre_tarea28.py datos_tarea28/cuadre_202611.csv

Las diferencias se EXPLICAN, no se fuerzan a cero. Lo que no tiene motivo comprobable en los datos
queda como 'sin explicar'. Saldo nuestro: cierre del mes anterior (antiguos y cohorte del dia 1) o
vispera de la entrada (nuevos). Capital de la cohorte: el del primer dia asignado.
"""
import collections
import csv
import sys


def num(x):
    return float(x) if x not in ("", None) else None


def motivo(r):
    """(bloque, motivo). bloque: iguales | lado | fuera | solo meta | solo cohorte"""
    g, fase, arr = r["grupo"], r["fase"], r["arrastre"] == "1"
    lado = "antiguo" if g == "antiguo" else "nuevo"
    if g and fase == "TEMPRANA":
        if arr:
            return "lado", "la meta lo marca con arrastre por DNI y la cohorte lo deja en Temprana"
        if lado != r["antiguo_nuevo"]:
            return "lado", f"meta {lado}, cohorte {r['antiguo_nuevo']}: volvio a entrar en mora en el mes"
        return "iguales", lado
    if g and fase:
        if arr:
            return "fuera", "arrastre por DNI: los dos lo sacan de Temprana"
        if g == "nuevo" and num(r["dma"]) > 30:
            return "solo meta", "empezo el mes con mas de 30 dias, pago y volvio a entrar: la cohorte lo congela en Especializada"
        if num(r["dias_mora_ancla"]) > 30:
            return "solo meta", "pasa de 30 dias antes de la primera asignacion: la cohorte lo pone en Especializada"
        return "solo meta", "otro credito del DNI con mas de 30 dias al asignar: la cohorte lo pone en Especializada"
    if g:
        if arr:
            return "fuera", "arrastre por DNI: los dos lo sacan de Temprana"
        if num(r["mora_f_asig"]) == 0:
            return "solo meta", "pago antes de la primera asignacion posible: nadie lo gestiono"
        if num(r["mora_f_asig_1"]) == 0:
            return "solo meta", "pago el mismo dia de la asignacion: no llego a asignarse"
        return "solo meta", "sin explicar"
    if (num(r["mora_cierre"]) or 0) > 30:
        return "solo cohorte", "mas de 30 dias al cierre, bajo a 1-30 despues del dia 1"
    if (num(r["dl_vispera"]) or 0) > 0 or (num(r["dias_mora_ancla"]) or 0) > 0:
        return "solo cohorte", "estaba en mora al asignarse; hoy dias_atraso_cuota lo lee al dia (pago con fecha anterior)"
    return "solo cohorte", "sin explicar"


def main(path):
    rows = list(csv.DictReader(open(path)))
    out = collections.defaultdict(lambda: [0, 0.0, 0.0])
    dif, tarde = collections.Counter(), 0
    tot = collections.defaultdict(lambda: [0, 0.0])
    for r in rows:
        if r["grupo"] and not r["fase"] and not r["f_asig"]:
            tarde += 1      # entro despues del ultimo dia con cohorte: todavia no se puede cuadrar
            continue
        b, m = motivo(r)
        lado = ("antiguo" if r["grupo"] == "antiguo" else "nuevo") if r["grupo"] else r["antiguo_nuevo"]
        s, c = num(r["saldo"]) or 0, num(r["capital"]) or 0
        if b == "iguales":
            dif["iguales" if abs(s - c) < 1 else "distintos"] += 1
        o = out[(b, m if b == "iguales" else f"{lado}: {m}")]
        o[0] += 1; o[1] += s; o[2] += c
        if r["grupo"] and r["arrastre"] == "0":
            tot[("meta", lado)][0] += 1; tot[("meta", lado)][1] += s
        if r["fase"] == "TEMPRANA":
            tot[("cohorte", r["antiguo_nuevo"])][0] += 1; tot[("cohorte", r["antiguo_nuevo"])][1] += c
    for l in ("antiguo", "nuevo"):
        a, b = tot[("meta", l)], tot[("cohorte", l)]
        print(f"{l:<8} meta {a[0]:>6,} creditos S/ {a[1]:>12,.0f} | cohorte {b[0]:>6,} S/ {b[1]:>12,.0f} | "
              f"creditos {100*(a[0]/b[0]-1):+.1f}% saldo {100*(a[1]/b[1]-1):+.1f}%")
    print("saldo de los emparejados del mismo lado:", dict(dif))
    print("fuera del cuadre por entrar despues del corte de la cohorte:", tarde, "\n")
    for (b, m), v in sorted(out.items(), key=lambda x: (x[0][0], -x[1][0])):
        print(f"{b:<13} {v[0]:>6,}  meta S/ {v[1]:>12,.0f}  cohorte S/ {v[2]:>12,.0f}  {m}")


if __name__ == "__main__":
    main(sys.argv[1])
