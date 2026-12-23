# Seguimiento mensual (proyectado vs. real)

Una fila por mes cerrado. El objetivo es detectar si el modelo se degrada con el tiempo —
un solo mes (junio) no alcanza para saber si ±5% es el error típico o una casualidad. Ver
`IDEAS.md` punto 1.

**Cómo agregar un mes:** una vez cerrado, replicar el patrón de `fase3_backtest.sql`
(stock al cierre del mes anterior, calendario real del mes sin filtro `installmentstate`,
recupero real vía `dts_mambu_loans_hist`) ajustando las fechas, y anotar el resultado acá.

## Recupero oficial (soles cobrados) — se sigue trackeando en paralelo

> Desde 2026-07-13 esta ya no es la meta principal reportada en `ESTADO.md` (ver sección
> de capital asegurado abajo) — sigue siendo un modelo validado y se sigue calculando.

> **2026-08-26 (continuación 2) — MOTOR MIGRADO A `dias_atraso_cuota` (tarea 18e, decisión
> del usuario).** Reemplaza `dayslate`/`P_NO_PAGA_DIA0=13.38%` (filas de junio/julio con esa
> metodología quedan como referencia histórica más abajo, no en la tabla vigente). Mismo
> refinamiento de forma que ya está en producción en Capital Asegurado: ventana rodante de 12
> meses sin leak (tasa por SOLES y curva de nuevos), día de semana del vencimiento, factor de
> quincena, factor de cierre real en stock (ventana de stock FIJA — rodarla empeora, ya medido
> en Enfoque alfa vía 18c/18g). Motivo: `dayslate` tiene el mismo punto ciego (bug 9) que ya se
> corrigió en Capital Asegurado, y acá **nunca tuvo compensación** (no hay capa fantasma en
> Recupero Oficial) — el real capturado con `dias_atraso_cuota` es **148%-157% del real
> capturado con `dayslate`** en junio/julio (validado a nivel de caso: créditos donde
> `dayslate` marca 0 el mismo día que pagan, a veces cancelando el saldo completo). Detalle
> completo (Fases A-D + refinamiento v2) en `PENDIENTES.md` tarea 18e. **La meta de AGOSTO
> (fila de abajo) sigue con el motor viejo, sin tocar** — mismo criterio que Capital Asegurado:
> no se cambia el motor de un mes EN CURSO a mitad de mes. La meta de **septiembre** será la
> primera calibrada con este motor, en cuanto agosto cierre (31-ago, ventana `[202508,202607]`).

| Mes | Meta proyectada | Real | Error total | Error stock | Error nuevos | Tasa de entrada | Notas |
|---|---:|---:|---:|---:|---:|---:|---|
| Enero 2026 | S/2,394,155 | S/2,290,411 | **+4.5%** | +3.1% | +4.9% | 25.26% | `dias_atraso_cuota`, rodante. |
| Febrero 2026 | S/2,133,336 | S/2,227,338 | **-4.2%** | -5.6% | -3.8% | 25.00% | `dias_atraso_cuota`, rodante. |
| Marzo 2026 | S/2,998,996 | S/3,061,707 | **-2.0%** | -4.2% | -1.8% | 25.08% | `dias_atraso_cuota`, rodante. |
| Abril 2026 | S/2,715,849 | S/2,614,085 | **+3.9%** | +14.4% | +1.2% | 25.28% | `dias_atraso_cuota`, rodante. |
| Mayo 2026 | S/3,067,507 | S/2,893,212 | **+6.0%** | -0.3% | +7.2% | 25.31% | `dias_atraso_cuota`, rodante. |
| Junio 2026 | S/2,939,249 | S/2,538,947 | **+15.8%** | +12.6% | +16.6% | 25.26% | `dias_atraso_cuota`, rodante. Motor viejo (`dayslate`): +5.4% (ver histórico abajo). |
| Julio 2026 | S/3,882,039 | S/3,280,551 | **+18.3%** | -0.9% | +21.5% | 25.07% | `dias_atraso_cuota`, rodante. Motor viejo (`dayslate`): +17.6% (ver histórico abajo). |
| Agosto 2026 | S/2,108,435 | S/2,178,078 | **-3.2%** | +7.7% | -7.9% | 13.38% (fijo) | **CERRADA 2026-09-01.** Motor viejo (`dayslate`) a propósito — era un mes en curso cuando se migró el motor (18e). **Real medido también con `dayslate`, la misma definición que la meta** (`tarea19_real_agosto_recupero_cierre.sql`): compararla contra el real de `dias_atraso_cuota` inflaría el error por cambio de universo, no por ejecución. Ese real, como referencia, es S/3,174,012 = **146%** del de `dayslate` — en línea con el 148-157% que 18e midió en junio/julio. Stock S/711,160 + nuevos S/1,397,275. Ver `meta_agosto.py` v3. |
| Septiembre 2026 | S/3,338,715 | S/2,945,946 | **+13.3%** | +25.9% | +9.7% | 20.61% (anclada) | **CERRADA 2026-10-01. Meta re-fijada con el motor v2** (decisión del usuario del 14-sep; reenganches incluidos, tasa anclada, arrastre fuera): stock S/821,765 + nuevos S/2,516,950. Real de `tarea25_real_v2_septiembre.sql` + `seguimiento_v2.py 202609 ... 30`; corr. diaria 0.920 (stock 0.987, nuevos 0.931). **El stock es la brecha:** activa casi lo esperado (alfa +4.9%) pero rebaja 20.6% menos — los antiguos que pagan pagan menos saldo. **Contra la publicada v1** (S/3,928,776, registro): real v1 S/2,969,034, **+32.3%** (stock +15.7%, nuevos +35.4%). |
| Octubre 2026 | S/3,765,371 | S/3,447,496 | **+9.2%** | +22.4% | +4.7% | 20.52% (anclada) | **CERRADA 2026-11-09.** Meta v2 fijada el 1-oct: stock S/1,077,159 + nuevos S/2,688,213. Real de `tarea25_real_v2.sql` (fechas de octubre) + `seguimiento_v2.py 202610 ... 31` (log `datos_tarea25/seguimiento_v2_202610_d31.log`); corr. diaria 0.931 (stock 0.984, nuevos 0.927). **El stock repite septiembre:** activa casi lo esperado (alfa +4.7%) pero rebaja 18.3% menos (real/proy 0.817); segundo mes seguido. Nuevos 0.955. |
| Noviembre 2026 | S/3,210,129 | S/3,005,028 | **+6.8%** | +17.4% | +3.8% | 20.33% (anclada) | **CERRADA 2026-12-22.** Meta v2 (insumos del 1-nov): stock S/781,444 + nuevos S/2,428,685. Real S/665,419 + S/2,339,609, de `tarea25_real_v2.sql` (salida `datos_tarea25/real_v2_noviembre_cierre.csv`) + `seguimiento_v2.py 202611 ... 30` (log `datos_tarea25/seguimiento_v2_202611_d30.log`); corr. diaria 0.839 (stock 0.811, nuevos 0.944). **Tercer mes seguido** en que el stock activa lo esperado y rebaja menos: real/proy 0.852 (septiembre 0.794, octubre 0.817). |

Magnitud media de error de cierre (7 meses, motor nuevo): 7.83%. Correlación media de
incrementos diarios: **0.837** (vs. 0.560 antes del refinamiento v2). Calibración: nuevos
rodante `[M-12,M-1]` sin leak (tasa y curva); stock ventana fija 202504-202606. Código:
`backtest_tarea18e_recupero_oficial_v2.py`, series diarias en
`datos_tarea18e/serie_diaria_recupero_v2_*.csv`.

> **Septiembre 2026 — seguimiento contra la publicada v1, al 14-sep** (último día completo al 15-sep).
> Meta S/3,928,776, la primera con el motor 18e; **reemplazada el 14-sep por la v2 (S/3,338,715), que va
> en 0.821 al 14-sep** (stock 0.761, nuevos 0.857; ver el bloque de septiembre del Enfoque alfa, abajo). Real
> **S/1,203,390 contra S/1,671,776 proyectado al mismo día: −28.0%** (stock −20.0%, nuevos −29.7%),
> correlación diaria 0.951; al 13-sep era −28.7%. Va más lejos que el alfa: el stock activa +0.2% en alfa pero
> rebaja −20.0% acá, lo que apunta a pagos más chicos que los de la curva (lectura, no verificada crédito a
> crédito). Parte es del modelo: la curva de stock de recupero ya sobreestimaba +10.9% a +18.1% en jun-ago
> (`datos_tarea25/backtest_ancla.log`, variante fix). Real medido con `dias_atraso_cuota`, la misma población
> de la meta (`tarea19_real_septiembre.sql`, columna `rebaje_dia`; `seguimiento_septiembre.py 14`).

**Histórico — motor anterior (`dayslate`, `P_NO_PAGA_DIA0=13.38%`), reemplazado 2026-08-26:**

| Mes | Meta proyectada | Real | Error total | Error stock | Error nuevos | Motivo principal | Notas |
|---|---:|---:|---:|---:|---:|---|---|
| Junio 2026 | S/1,806,299 | S/1,713,815 | **+5.4%** | +16.2% | +0.7% | Stock sobreestimado — la curva de maduración de stock corre por encima de lo real ese mes; nuevos casi exacto. | Primer backtest. Curvas calibradas sobre 14 meses (incluyen junio, peso ~1/14 — no es estrictamente fuera de muestra, solo la tasa de entrada lo es). Ver `fase3_backtest.sql`, `backtest_junio.py`. |
| Julio 2026 | S/1,776,174 | S/2,088,911 | **+17.6%** | +2.0% | +22.5% | Nuevos sobreestimado — la tasa/curva de nuevos corre muy por encima de lo real ese mes (fuente principal del error, no el stock). No es el mismo mecanismo que bug 14 (esa reconciliación es solo del enfoque alfa, no de este). | Cerrado 2026-08-18 (mes completo). Ver `cierre_julio.sql` (bloques J3/J4). |

## Capital asegurado (enfoque alfa) — meta principal desde 2026-07-13

> **Desde 2026-07-13 esta es la meta principal del proyecto** (a pedido explícito del
> usuario), no una métrica complementaria. Sigue sin ser comparable en soles contra la
> tabla de recupero de arriba (mide capital que "activó" pago, no soles recuperados — ver
> `enfoque_capital_asegurado.md`). El recupero se sigue trackeando en paralelo en la tabla
> de arriba.

> **2026-08-20 — capa "fantasma" adoptada (bug 14, ver `BUGS.md` y `reconciliacion_
> vw_seguimiento_temprana.md`):** créditos que pagan una cuota exactamente 1 día tarde y
> que `dayslate` nunca ve (punto ciego de bug 9). Tasa nueva e independiente `P_FANTASMA`
> (no reemplaza ni se mezcla con `13.38%`), activada 100% el día siguiente al vencimiento.
> Las filas de junio/julio de abajo ya están recalculadas con esta capa — **al recalcular
> julio también se corrigió un error de signo** que tenía esta tabla (decía
> "+4.7%/+1.0%/+6.3%", sobreestimando; el número correcto —incluso antes de agregar la
> capa fantasma— es que julio SUBESTIMA, igual que junio, no al revés).

> **2026-08-20 (mismo día) — dedup de bug 11 aplicado (ver `BUGS.md`):** regla validada
> contra los 687 casos conflictivos completos de la historia (antes solo una muestra de
> 16) y aplicada a `enfoque_capital_asegurado.sql`/`_backtest.sql`/`cierre_julio.sql`. Junio
> subió de +0.7% a +2.2% (el componente "nuevos" pasó de -8.6% a -5.8% — el fix elimina
> "pagos" espurios detectados contra una fila duplicada en S/0 de un reenganche). Julio no
> se movió (0 filas duplicadas relevantes en su ventana, verificado con los mismos números
> exactos antes/después del fix).

> **2026-08-20 (continuación) — fix de frontera de mes en la capa fantasma + tasa
> `P_FANTASMA` recalibrada (bug 14, ver `BUGS.md`):** la verificación a nivel crédito
> encontró que la capa fantasma no cubría una cuota vencida el ÚLTIMO DÍA de un mes,
> pagada 1 día tarde el mes siguiente (cobertura 90.7%→99.7% al incluirla). Como tasa y
> calendario deben compartir la misma definición de "periodo" (principio no negociable de
> `CLAUDE.md`), `P_FANTASMA` se recalibró junto con el fix: **8.4534% → 8.5524%**. Junio
> sube de +2.2% a **+2.65%** (el 31-may no tiene cuotas, así que el movimiento es 100% de
> la tasa); julio sube de +0.12% a **+2.17%** (el 30-jun sí tiene 9,115 cuotas — el motivo
> del alza en julio está en la sección de bug 14). Ambos siguen siendo buenos números,
> lejos de bug 10. Meta de agosto sube de S/16,351,397 a S/16,410,194 (+0.4%, chico —
> incluye el mismo hueco para el 31-jul, solo 77 créditos/S/140,194).

> **2026-08-24 — fix del índice de la curva de nuevos (bug 18, ver `BUGS.md`):** la curva de
> "nuevos" se calibra indexada desde la ENTRADA en mora (= vencimiento + 1, verificado en el
> 99.99% de los casos), pero los proyectores la indexaban desde el VENCIMIENTO — aplicaban
> `curva[k]` donde correspondía `curva[k−1]`. Corregido a `dias_desde_entrada = d - dd - 1`
> en los 4 backtests y en `meta_agosto_capital_asegurado.py`. **La capa fantasma NO cambió**
> (no usa curva; su índice `d - dd >= 1` ya era correcto) — en junio y agosto hubo que
> desacoplar su guard del de la curva para dejarla intacta, verificado: stock y fantasma dan
> idéntico antes/después en los 4 meses. **El error EMPEORA en los 4 y se corrige igual**
> (principio de `CLAUDE.md`, "el error se explica, no se optimiza"): abril -17.6%→**-19.2%**,
> mayo -4.4%→**-6.8%**, junio +2.65%→**+1.6%**, julio -0.2%→**-3.3%**. El bug estaba
> compensando parcialmente el sesgo ya conocido de que "nuevos" subestima en todos los meses;
> al corregirlo ese sesgo queda expuesto en su tamaño real (-27.3% abr, -20.1% may, -8.0%
> jun, -19.2% jul) y es lo que hay que explicar (volumen/mix/gestión), no tapar. Meta de
> agosto: S/16,410,194 → **S/16,211,015** (-1.2%).

> **2026-08-25 — `P_FANTASMA` recalibrado con `dias_atraso_cuota` (tarea 17 fase 3, ver
> `BUGS.md` bug 16): 8.5524% → 8.6163%.** Redefinición del universo "fantasma" (antes solo
> pagos exactamente 1 día tarde vía `dias_vencimiento_a_pago=1`; ahora cualquier entrada que
> `dias_atraso_cuota` detecta y `dayslate` no ve, mecanismo más amplio — incluye el hueco de
> fin de semana de asignaciones). Fase 3 confirmó primero que la activación instantánea
> (100% el día siguiente, sin curva) sigue siendo correcta incluso con esta definición más
> amplia (99.6% de activación ponderada en el día 0, verificado en 2 ventanas de calibración,
> 12 y 6 meses) — **no cambia la arquitectura, solo la constante**. Se adoptó la tasa de la
> ventana de 12 meses (abr25-mar26, fuera de muestra de los 4 meses de backtest), consistente
> con la ventana usada para las demás curvas del proyecto. Movimiento chico en los 4
> backtests (afecta solo el componente fantasma, stock y nuevos quedan exactamente iguales):
> abril -19.2%→**-19.0%**, mayo -6.8%→**-6.5%**, junio +1.6%→**+1.9%**, julio
> -3.3%→**-3.0%**. Meta de agosto: S/16,211,015 → **S/16,257,325** (+0.3%); avance al 21-ago
> +5.1%→**+4.8%**. Pendiente: día de la semana del vencimiento tiene una tasa fantasma
> distinta (semana 9.08%-9.36% vs. fin de semana 5.67%-6.31%, estable entre ventanas) — no
> se segmentó todavía, queda como refinamiento futuro si se justifica el impacto.

> **2026-08-25 (continuación) — MOTOR UNIFICADO ADOPTADO EN PRODUCCIÓN (tarea 17 Fase 4).
> La capa fantasma se eliminó.** El enfoque alfa pasa de 3 componentes (stock + nuevos +
> fantasma, `dayslate`) a 2 (stock + nuevos, `dias_atraso_cuota`). Una sola tasa
> `P_ENTRADA = 21.9918%` reemplaza a `13.38% + 8.6163%` (suma 21.9963%, 0.005pp de
> diferencia — la masa siempre estuvo bien). La ex-población fantasma pasa a ser el **día 0
> de la curva de nuevos** (30.6%-37.0% según `avance_band`, contra una tasa plana ciega al
> segmento). Un solo calendario indexado por **día de entrada** reemplaza a los dos
> anteriores. Los 4 backtests y la meta de agosto están recalculados; los 2 artifacts,
> republicados. **El error medio sube de 6.20% a 7.22% y se adoptó igual** — Principio de
> interpretación del error de `CLAUDE.md`. Ver `BUGS.md` bug 16 (Fase 4) y bug 20.

> **2026-08-26 (continuación) — MOTOR UNIFICADO v3 (tarea 18g): factor de CIERRE REAL para
> STOCK.** Mismo mecanismo que 18f ya había corregido para nuevos, aplicado a stock por
> primera vez: el "cierre" de cada mes es su ÚLTIMO DÍA REAL (28/29/30/31 según corresponda),
> no un número de día fijo — ver `analisis_sesgo_nuevos_18b.md` sección 2 y
> `analisis_tarea18g_cierre_real.md`. Corrige exactamente el mes que lo necesitaba: **febrero
> (el único mes de 28 días del test) es el único mes donde stock también fallaba fuerte**
> porque su cierre real nunca caía en el grupo "30/31". Error de stock de febrero
> **-11.0% → -8.3%**, correlación diaria de stock 0.818 → 0.856 (mejora real, no resuelve el
> mes del todo). Ventana de stock sigue **FIJA** (202504-202606) — se probó rodarla (cerraría
> tarea 18c) y **empeora las métricas diarias** (correlación 0.848 → 0.820), así que se
> descarta esa parte. El reindex análogo para nuevos se probó pero **no se adoptó** — impacto
> marginal (0.886 → 0.888) frente al riesgo de tocar el esquema que ya usa la meta de agosto
> publicada. **La meta de agosto (S/17,117,628) no se tocó** — sigue leyendo exactamente los
> mismos archivos que ya tenía; el factor de cierre vive en
> `curva_unificada_stock_seg_v3.csv` + `factor_dia_mes_stock.csv`, aparte.

| Mes | Proyectado | Real | Error total | Error stock | Error nuevos | Corr. diaria | Motivo de diferencia | Notas |
|---|---:|---:|---:|---:|---:|---:|---|---|
| Enero 2026 | S/10,162,760 | S/11,429,495 | **-11.1%** | -0.6% | -13.4% | 0.950 | Mes nuevo, agregado al extender el backtest de 4 a 7 meses. El mejor seguimiento diario de los 7. | Calibración rodante [202501-202512]. |
| Febrero 2026 | S/9,404,912 | S/11,620,886 | **-19.1%** | -8.3% | -21.6% | 0.837 | **El peor de los 7.** Con el factor de cierre real (v3) el stock mejora de -11.0% a -8.3% — es el único mes de 28 días, así que es el que más se beneficia. Sigue siendo el dato que más pesa para tarea 18b: con 4 meses el sesgo de nuevos parecía tocar techo en -16%, y acá llega a -21.6%. | Idem. Mes corto (28 días). |
| Marzo 2026 | S/12,440,972 | S/14,466,133 | **-14.0%** | +5.7% | -16.1% | 0.874 | Mes nuevo. Mismo patrón que abril: stock sobreestima, nuevos subestima más fuerte. | Idem. |
| Abril 2026 | S/11,867,742 | S/13,389,034 | **-11.4%** | +8.1% | -15.5% | 0.907 | Con la arquitectura de 3 componentes figuraba en -19.0%, pero ese número tenía un denominador inconsistente (**bug 20**): corregido daba -13.4%. | Recalculado 2026-08-26 con el motor v3 (W3 nuevos + cierre real stock) y calibración rodante. |
| Mayo 2026 | S/13,179,165 | S/14,763,546 | **-10.7%** | -0.4% | -12.3% | 0.857 | **El mes donde más se nota el día de la semana:** era el peor de los 7 en seguimiento diario (0.32) y pasó a 0.86. El error de cierre en cambio empeoró (-8.7% → -10.9%) porque su calendario de fin de mes es 45.8% de vencimientos de fin de semana. Las dos cosas son ciertas a la vez. | Idem. |
| Junio 2026 | S/13,177,167 | S/13,539,856 | **-2.7%** | +5.8% | -4.7% | 0.900 | Junto con julio, el mes más cerca de su meta. | Idem. |
| Julio 2026 | S/16,816,807 | S/17,323,922 | **-2.9%** | -3.5% | -2.8% | 0.880 | El mes más parejo entre componentes. Su calendario de fin de mes no tiene ningún vencimiento de fin de semana, y por eso es el que más mejora con la curva por día de semana (-5.0% → -2.9%). | Idem. |
| Agosto 2026 | S/17,117,628 | S/17,322,872 | **-1.2%** | -1.3% | -1.1% | — | El mes más ajustado de todo el proyecto, y el más parejo entre componentes (stock -1.3%, nuevos -1.1%). Rompe la racha: "nuevos" venía subestimando en los 7 meses anteriores entre -2.8% y -21.6%. | **CERRADA 2026-09-01.** Meta con motor v2 (W3), sin el factor de cierre de stock (v3) — deliberado, ver bloque 2026-08-26: stock S/3,795,022 + nuevos S/13,322,607. Curvas [202507-202606]. `meta_agosto_capital_asegurado.py` v8; real de `tarea19_real_agosto_cierre.sql`. **Caveat de honestidad:** las curvas nunca vieron agosto, pero la ADOPCIÓN de W3 se decidió el 26-ago con 25 días del mes ya visibles — no es un test prospectivo limpio como lo será septiembre. Los cortes publicados se movieron al re-medir (21-ago S/11,595,123→S/11,547,707, -0.4%; 25-ago S/13,484,959→S/13,398,433, -0.6%): `dts_mambu_loans_hist` se re-expresa para días pasados. |
| Septiembre 2026 | S/17,504,932 | S/16,962,973 | **+3.2%** | +4.9% | +2.8% | 0.952 | **Primera meta prospectiva con el motor v2.** La brecha de nuevos era de ARRANQUE, no de conversión: el cociente real/proy de nuevos fue 0.84 el día 4, 0.908 el 14 y **0.973 al cierre**; el activado por sol que entró cerró −1.2% contra la curva (−10.0% al 14). Entró en mora 1.5% menos de lo esperado (tasa realizada 20.29% contra 20.82% histórica de los mismos días). Stock 0.953, corr. 0.993. | **CERRADA 2026-10-01.** Meta re-fijada el 14-sep con v2 (`datos_tarea24/meta_v2_202609.csv`), como habría salido el 1-sep: stock S/3,529,832 + nuevos S/13,975,100. **Contra la publicada v1** (S/20,477,271, registro): real v1 S/17,043,399, **+20.1%** (stock +1.2%, nuevos +23.0%) — casi todo el sesgo era el denominador de la tasa (bug 28). Ojo: la descomposición de `seguimiento_septiembre.py` (v1) lee entradas solo hasta el 12-sep y su línea «saldo que entró» no sirve al cierre. |
| Octubre 2026 | S/19,309,495 | S/18,981,532 | **+1.7%** | +4.7% | +0.9% | 0.962 | **Segunda meta prospectiva con v2 y segunda vez que la brecha de nuevos es de ARRANQUE:** el cociente de nuevos fue 0.953 al día 14 y **0.991 al cierre**. Entró 1.3% menos saldo del esperado (tasa realizada 20.26% contra 20.52%) y el activado por sol que entró cerró +0.4% contra la curva (−7.9% al 14). El 8-oct (S/344k contra S/572k) no se recuperó pero quedó diluido. Stock 0.955, corr. 0.997. | **CERRADA 2026-11-09** (el cierre se midió el 9-nov, con las fotos de octubre completas). Meta v2 fijada el 1-oct (`datos_tarea25/meta_v2_202610.csv`): stock S/4,345,408 + nuevos S/14,964,087. Real `tarea25_real_v2.sql` (fechas de octubre) + `seguimiento_v2.py 202610 ... 31`; log `datos_tarea25/seguimiento_v2_202610_d31.log`. Artifact [📍 Meta de octubre](https://claude.ai/artifact/XmZjaoCMUhjBN84W31ZJuV) cerrado al 31. |
| Noviembre 2026 | S/17,084,804 | S/17,444,392 | **-2.1%** | -0.5% | -2.4% | 0.868 | **El real supera a la meta** (real/proy 1.021), después de dos meses por debajo. Nuevos pasó de 0.876 al día 8 a **1.025 al cierre**: tercera vez que la brecha es de arranque. Entró 1.9% más saldo del esperado (tasa realizada 20.72% contra 20.33%) y el activado por sol que entró cerró +0.6% contra la curva (−14.3% al 8). Stock 1.005. La correlación baja por el domingo 1-nov (día 1 en 0.521): stock 0.854, nuevos 0.944. | **CERRADA 2026-12-22.** Meta v2 con los insumos del 1-nov (`datos_tarea25/meta_v2_202611.csv`): stock S/3,391,839 + nuevos S/13,692,965. Real S/3,408,581 + S/14,035,811, mismo archivo y log que en recupero. Al re-leer, lo asegurado al 8-nov bajó 0.3% (S/4,820,404→S/4,805,331) y lo que entró, 1.0%: re-expresión. |

> **Noviembre 2026 — CERRADO el 22-dic (fila de arriba); lo que sigue es el registro de cómo se fijó y del seguimiento al 8-nov. Meta fijada el 9-nov con los insumos del 1-nov** (patrón «como el día 1»;
> `tarea25_insumos_noviembre.sql` + `meta_v2.py 202611`): capital asegurado **S/17,084,804** (stock S/3,391,839 +
> nuevos S/13,692,965; tasa anclada 20.33%, ventana [202510, 202609]) y recupero **S/3,210,129** (stock S/781,444 +
> nuevos S/2,428,685). Stock del 1-nov S/5,152,077, del que solo S/28,016 entró en mora ese mismo día (octubre tiene 31
> días); calendario desde el día 2 S/80,815,678. Control: octubre re-armado con las matrices nuevas da S/19,281,054
> (−0.15% contra la fijada: re-expresión de Mambu y fecha valor); la serie oficial de octubre no se tocó. **El 1-nov fue
> domingo y no hubo asignación:** el stock se cuadró contra la del 2-nov (`tarea25_stock_noviembre_vs_asignacion.sql`):
> 2,499 créditos compartidos con el mismo saldo; de los que el modelo tiene y la asignación no, 248 pagaron el domingo
> (S/362k) y 32 pasaron a 31+ días (S/62k); quedan 14 solo en el modelo (S/31k) y 17 solo en la asignación (S/30k). De
> los 86 con arrastre por DNI, 83 están en ESPECIALIZADA o RECOVERY el 2-nov.
>
> **Seguimiento al 8-nov** (último día completo al 9-nov; `tarea25_real_v2.sql` con las fechas de noviembre +
> `seguimiento_v2.py 202611 ... 8`, log `datos_tarea25/seguimiento_v2_202611_d08.log`): real **S/4,820,404 contra
> S/5,089,163 de la trayectoria: 0.947 (−5.3%)**; stock **1.036**, nuevos **0.876**; corr. diaria 0.766 (stock 0.712,
> nuevos 0.974). **El domingo 1-nov hundió el día 1 de antiguos** (0.521: la curva de stock espera un día 1 hábil) y el
> lunes lo recuperó (0.986 al día 3): eso es lo que baja la correlación, no la forma del resto. La brecha de nuevos es de
> velocidad, no de volumen: entró S/4,780,281 contra S/4,677,035 esperados (+2.2%; −0.8% contra la tasa anclada
> histórica de los días 2-8, 20.95%), y el activado por sol que entró va 0.516 contra 0.602 (−14.3%), el mismo arranque
> lento de septiembre (−10.0% al 14) y octubre (−7.9% al 14), más marcado y con pocos días. Recupero **0.846** (stock
> 0.916, nuevos 0.788). Publicado en [📍 Meta de noviembre](https://claude.ai/artifact/A2enbKUA7j3AyPmEqsqP1P) (`armar_meta_noviembre.py <día>`).
>
> **Septiembre 2026 — META RE-FIJADA el 14-sep con el motor v2 (decisión del usuario): S/17,504,932 en
> capital asegurado y S/3,338,715 en recupero.** Seguimiento al 14-sep (último día completo al 15-sep;
> `tarea25_real_v2_septiembre.sql` + `seguimiento_v2.py 14`, log en `datos_tarea25/seguimiento_v2_202609_d14.log`):
> real **S/7,727,040 contra S/8,314,749 de la trayectoria: 0.929 (−7.1%)**; stock 0.966, nuevos 0.908;
> correlación de incrementos diarios 0.979. Recupero: S/1,197,188 contra S/1,458,074, **0.821 (−17.9%)**
> (stock 0.761, nuevos 0.857). Al 13-sep era 0.922; re-medido el 15, el día 13 se movió −0.02%. La brecha de
> nuevos sigue siendo de velocidad, no de volumen: entró lo esperado (+0.8%; −3.2% contra la tasa histórica de
> los mismos días 2-14) y el activado por sol que entró va en 0.692 contra 0.768 (−10.0%; al 13, −11.7%). El
> cociente de nuevos viene subiendo de a poco (0.84 el día 4, 0.89 el 12, 0.91 el 14); la prueba de la
> quincena es el 16-17 sep. Publicado en [📍 Meta de septiembre](https://claude.ai/artifact/NsXqSFvWyeugGi9q95kvGU)
> (`armar_meta_septiembre.py <día>`). Lo que sigue es el seguimiento contra la publicada v1, que queda como
> referencia.
>
> **Septiembre 2026 — seguimiento contra la publicada v1, al 14-sep** (último día completo al 15-sep;
> re-medido el 15-sep: el día 13 se movió −0.05%). Meta S/20,477,271 (v1, fijada el 1-sep). Real acumulado
> **S/7,767,604 contra S/9,436,908 proyectado al mismo día: −17.7%** (stock +0.2%, nuevos −21.0%; al 13-sep
> era −18.0%). La forma se sigue muy bien: correlación de incrementos diarios **0.981** (nuevos 0.972).
> Recupero: S/1,203,390 contra S/1,671,776, **−28.0%** (corr. 0.951). Brecha de nuevos, días 1-14: entró
> 16.9% menos saldo que calendario × 24.91% y el activado por sol que entró va −5.0%. **El caveat de ~10% se materializó y lo supera:** en los 8 meses
> del backtest el cociente real/proyectado del día 12 quedó siempre entre 0.93 y 1.08, y el cierre
> terminó a ±4pp de él (agosto, con la meta prospectiva: 0.973 el día 12, 1.012 al cierre). Septiembre
> está en 0.825 al día 12 (0.823 al 14), fuera de ese rango. Código: `tarea19_real_septiembre.sql` +
> `seguimiento_septiembre.py 14`.
>
> **Con el motor de octubre** (v2, reenganches incluidos, tasa anclada; adoptado el 13-sep a la noche),
> **la meta que habría salido el 1-sep es S/17,504,932, y el real va en 0.927 de su trayectoria**
> (recupero: S/3,338,715 y 0.810; `meta_septiembre_v2_dia1.py`). Descomposición al 12-sep
> (`backtest_septiembre_v2.py`, con reenganches):
>
> | Capital asegurado, real/proyectado al 12-sep | Nuevos | Total |
> |---|---:|---:|
> | a. la meta al 1-sep: calendario anclado × tasa anclada | 0.893 | **0.927** |
> | a0. calendario anclado × tasa medida (la meta con el bug 28) | 0.783 | 0.853 |
> | b. calendario medido × tasa medida | 0.856 | 0.903 |
> | c. entradas reales, curva sin tasa | 0.892 | 0.927 |
> | Stock (igual en todas) | | 0.982 |
>
> Lo que la meta publicada tenía de más era sobre todo el **bug 28**: la tasa se calibraba sobre el
> saldo al vencimiento y se aplicaba sobre el del 31-ago, 9.8% mayor en los días 2-12 (el 10.5% que se
> había anotado mezclaba reenganches). Con la tasa anclada, **el volumen que entró en mora es el esperado**
> (+0.6%; −3.0% contra la tasa anclada histórica de esos mismos días, porque la tasa plana subestima el
> primer tercio del mes) y **la brecha que queda es conversión**: quien entra activa 11% menos de lo que
> espera la curva, la caída de activación de la tarea 19. Sin reenganches, la misma descomposición
> reproduce la validación de la tarde (0.847 / 0.901 / 0.944; con la tasa anclada, 0.918).

**Magnitud media de error de fin de mes, 7 meses: 10.26%** (10.55% antes del factor de cierre
de stock). **Correlación media de incrementos diarios de nuevos: 0.886** (sin cambios — el
reindex de nuevos no se adoptó); **de stock: 0.848** (0.841 antes). Los números de error y de
correlación miden cosas distintas y hay que leerlos juntos — ver abajo.
**Cómo leer las dos métricas — no son intercambiables.** El error de fin de mes ES la meta
contra la ejecución: es el número de negocio y el insumo de tarea 18b. Pero **no puede
arbitrar** si una curva está mejor segmentada que otra: la diferencia pareada entre variantes
tiene media -0.13pp y desvío **1.49pp**, o sea el ruido es 10x el efecto, porque el signo lo
fija la composición de fin de mes de cada mes. Resolver 0.13pp sobre el cierre necesitaría
~1,050 meses. La correlación de incrementos diarios aporta ~30 observaciones por mes en vez
de 1, y ahí los refinamientos de forma sí se distinguen — el día de semana del vencimiento
mejora los 7 meses sin excepción.

**Dos advertencias sobre el nivel de esta tabla.** (1) La curva de **stock** todavía no rueda
(sigue calibrada en 202504-202606), así que 6 de los 7 meses están dentro de su ventana y su
error de ene-jun está subestimado — es lo que queda abierto de tarea 18c. La curva de nuevos
sí rueda en los 7. (2) El motor unificado es ~1pp peor en error de cierre que la arquitectura
de 3 componentes y se adoptó igual — ver `BUGS.md` bug 16 (Fase 4): el parche plano
enmascaraba el sesgo de "nuevos" por ser sistemáticamente generoso, y el criterio de adopción
es la fidelidad del universo y de la medición, no el error.

## Qué mirar si el error crece

1. ¿El error es de stock o de nuevos? (la tabla ya los separa — en los 7 meses de 2026 el
   sesgo vive en nuevos, que subestima entre -2.8% y -21.6%, mientras el stock oscila entre
   -11.0% y +5.3% sin signo fijo. Febrero es el único donde los dos fallan en la misma
   dirección y fuerte).
1b. ¿El seguimiento **diario** también se degradó, o solo el cierre? Son cosas distintas: un
   mes puede terminar lejos de la meta y aun así haber sido seguido bien día a día (mayo:
   -10.9% de cierre con 0.857 de correlación diaria). Si lo que cae es la correlación, el
   problema es de forma de la curva; si lo que cae es solo el cierre, es volumen o gestión.
2. ¿Está dentro del rango de volatilidad mensual ya observado en la calibración? (ej. el
   tramo 9-15 del stock osciló 9.8%-18.8% entre meses en los 14 de historia — un +16% de
   error en un mes puntual puede ser varianza normal, no necesariamente un problema).
3. ¿Cambió la mezcla de la cartera? La cartera crece rápido (53k créditos mar-25 → 200k
   jul-26) — si la composición por tramo/avance se movió mucho respecto al histórico
   calibrado, eso solo se ve comparando el enfoque agregado vs. segmentado (ver
   `DECISIONES.md`, "mantener dos enfoques en paralelo").
