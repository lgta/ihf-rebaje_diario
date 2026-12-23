#!/bin/bash
# Corre en paralelo las queries de un mes (generadas por preparar_mes.py). Solo lectura.
#   scripts/correr_mes.sh 202701 frescura   que fotos hay (mirar antes de fijar)
#   scripts/correr_mes.sh 202701 fijar      insumos y matrices: desde el dia 2 del mes, no antes
#   scripts/correr_mes.sh 202701 seguir     real, real por tramo y cuadre con la cohorte
# Salidas: datos_meta/<query>_<periodo>.csv
set -e
P=$1; cd "$(dirname "$0")/.."; mkdir -p datos_meta
case "$2" in
  frescura) Q="frescura" ;;
  fijar) Q="insumos matriz_nuevos calendario_tasa"
         if [ "$(date +%Y%m%d)" -lt "${P}02" ]; then
           echo "Hoy es $(date +%F): $P se fija desde el dia 2, cuando la foto del dia 1 esta completa." >&2; exit 1; fi ;;
  seguir) Q="real real_tramo cuadre" ;;
  *) sed -n 2,6p "$0"; exit 1 ;;
esac
PIDS=""
for q in $Q; do
  # a un temporal: si la query falla, no pisa la salida anterior
  ( bash scripts/run_athena.sh "sql_meta/${P}_$q.sql" > "datos_meta/${q}_$P.tmp" 2> "datos_meta/${q}_$P.log" \
    && mv "datos_meta/${q}_$P.tmp" "datos_meta/${q}_$P.csv" && echo "$q: $(wc -l < "datos_meta/${q}_$P.csv") lineas" \
    || { echo "$q: FALLO"; cat "datos_meta/${q}_$P.log"; exit 1; } ) &
  PIDS="$PIDS $!"
done
E1=0; for p in $PIDS; do wait $p || E1=1; done
[ "$2" = frescura ] && cat "datos_meta/frescura_$P.csv"
exit $E1
