"""
TAREA 28, PASO 6 -- PLANTILLA DEL CICLO MENSUAL: genera las queries de un mes corriendo las fechas.

    python preparar_mes.py 202701       escribe sql_meta/202701_*.sql
    python preparar_mes.py --control    diciembre y noviembre generados = las queries ya usadas

Reemplaza el «correr un mes las fechas a mano» de PENDIENTES tarea 25. Las plantillas son las queries de
DICIEMBRE 2026 (validadas en tarea 28): NO editarles las fechas. Cada fecha se reconoce por su papel (primer
dia del mes, ultimo de M-1, penultimo de M-1...); una fecha reciente sin papel conocido corta el script.
Correrlas: scripts/correr_mes.sh.
"""
import calendar
import datetime as dt
import os
import re
import subprocess
import sys

BASE = "202612"
PLANTILLAS = {
    "insumos": "tarea25_insumos_diciembre.sql",
    "matriz_nuevos": "tarea25_matriz_nuevos.sql",
    "calendario_tasa": "tarea25_calendario_tasa.sql",
    "real": "tarea25_real_v2.sql",
    "real_tramo": "tarea28_real_tramo.sql",
    "cuadre": "tarea28_cuadre_cohorte_diciembre.sql",
}
LITERAL = re.compile(r"'(\d{4}-\d\d-\d\d|\d{8}|\d{6})'")
FRESCURA = """select 'mambu' as fuente, fechaproceso as dia, count(*) as filas, cast(max(lastmodifieddate) as varchar) as ultimo_cambio
from dts_mambu_loans_hist where fechaproceso between '{a}' and '{b}' group by 1, 2
union all
select 'calendario', date_format(fecha_calendario, '%Y%m%d'), count(*), ''
from dts_cobranza_creditos_calendario_diario where fecha_calendario between date '{c}' and date '{d}' group by 1, 2
order by 1, 2
;
"""


def fechas(periodo):
    """Las fechas del mes por su papel."""
    ini = dt.date(int(periodo[:4]), int(periodo[4:]), 1)
    fin = ini.replace(day=calendar.monthrange(ini.year, ini.month)[1])
    ant_fin = ini - dt.timedelta(days=1)
    ant_ini = ant_fin.replace(day=1)
    return [ini, fin, ant_fin, ant_fin - dt.timedelta(days=1), ant_ini, ant_ini - dt.timedelta(days=1)]


def mapa(periodo):
    m = {}
    for a, b in zip(fechas(BASE), fechas(periodo)):
        m[f"{a:%Y%m%d}"], m[f"{a:%Y-%m-%d}"] = f"{b:%Y%m%d}", f"{b:%Y-%m-%d}"
    m[BASE] = periodo
    m[f"{fechas(BASE)[2]:%Y%m}"] = f"{fechas(periodo)[2]:%Y%m}"
    return m


def cuerpo(texto):
    texto = texto.replace("\r\n", "\n")
    return texto[texto.index("with loan_chain"):].rstrip()


def generar(nombre, periodo):
    m = mapa(periodo)

    def cambio(x):
        v = x.group(1)
        if v in m:
            return f"'{m[v]}'"
        if v.replace("-", "")[:6] >= "202607":
            raise SystemExit(f"{PLANTILLAS[nombre]}: la fecha '{v}' no tiene un papel conocido. ¿Se edito la plantilla?")
        return x.group(0)      # inicio de la historia: fijo
    with open(PLANTILLAS[nombre], encoding="utf-8", newline="") as f:
        return LITERAL.sub(cambio, cuerpo(f.read()))


def control():
    ok = True
    head = lambda p: subprocess.run(["git", "show", f"5efed90:{p}"], capture_output=True, check=True).stdout.decode("utf-8")
    disco = lambda p: open(p, encoding="utf-8", newline="").read()
    nov = {"insumos": disco("tarea25_insumos_noviembre.sql"), "cuadre": disco("tarea28_cuadre_cohorte.sql"),
           "matriz_nuevos": head("tarea25_matriz_nuevos.sql"), "calendario_tasa": head("tarea25_calendario_tasa.sql"),
           "real": head("tarea25_real_v2.sql")}
    limpio = lambda s: [" ".join(x.split("--")[0].split()) for x in cuerpo(s).split("\n") if x.split("--")[0].strip()]
    for periodo, ref in (("202612", {k: disco(p) for k, p in PLANTILLAS.items()}), ("202611", nov)):
        for k, t in ref.items():
            a, b = limpio(generar(k, periodo)), limpio(t)
            print(f"{periodo} {k:<16} {'IGUAL' if a == b else 'DISTINTA'}")
            for x, y in zip(a, b):
                if x != y:
                    print(f"    generada: {x[:150]}\n    usada:    {y[:150]}")
            ok &= a == b
    return ok


def main(periodo):
    os.makedirs("sql_meta", exist_ok=True)
    for k in PLANTILLAS:
        with open(f"sql_meta/{periodo}_{k}.sql", "w", encoding="utf-8", newline="\n") as f:
            f.write(f"-- Generada por preparar_mes.py {periodo} desde {PLANTILLAS[k]} (el detalle esta alli). No editar.\n"
                    + generar(k, periodo) + "\n")
    ini, fin, ant, *_ = fechas(periodo)
    desde = ant - dt.timedelta(days=2)
    with open(f"sql_meta/{periodo}_frescura.sql", "w", encoding="utf-8", newline="\n") as f:
        f.write("-- Que fotos hay y si estan completas: la del dia en curso tiene menos filas.\n"
                + FRESCURA.format(a=f"{desde:%Y%m%d}", b=f"{fin:%Y%m%d}", c=desde, d=min(fin, dt.date.today())))
    print(f"sql_meta/{periodo}_*.sql: {len(PLANTILLAS) + 1} queries")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    if sys.argv[1] == "--control":
        raise SystemExit(0 if control() else 1)
    main(sys.argv[1])
