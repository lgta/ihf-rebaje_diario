# Estado actual

> Este archivo se **reescribe**, no crece. Si algo de acá cambia (una meta se recalcula,
> un artifact se actualiza, un pendiente se resuelve), se edita esta misma sección — no
> se agrega una entrada nueva al final. Para saber **por qué** se decidió algo, ver
> `DECISIONES.md`. **`plan_analisis.md` cubre solo hasta julio 2026** — desde agosto el
> historial cronológico vive en los bloques fechados de este archivo, no allá.

Última actualización: 2026-12-23 (tarea 28: la meta pasa a la definición firmada desde enero 2027; diciembre armado como calibración; plantilla de enero lista). Antes, 2026-12-22 (NOVIEMBRE CERRADO contra la meta v2: alfa −2.1%, recupero +6.8%). Antes, 2026-11-09 (octubre CERRADO: alfa +1.7%, recupero +9.2%; META DE NOVIEMBRE fijada con los insumos del 1-nov: S/17,084,804 / S/3,210,129, seguimiento al 8-nov 0.947; artifact nuevo «Meta de noviembre», el de octubre cerrado al 31). Antes, 2026-10-16 (sesión del 15-oct: primer seguimiento de octubre al 14-oct, 0.957; artifact «Meta de octubre»). Antes, 2026-10-03 (contexto de la sesión del 1-oct: cierre de septiembre, meta de octubre fijada el día 1, tarea 27 definida). Antes, 2026-09-15 (tarea 26: el riesgo de cobranza corta el rebaje, evaluado sin tocar el modelo; artifact nuevo «Meta de septiembre»). Antes, 2026-09-14: meta de septiembre re-fijada con v2 por decisión del usuario.

> **PARA ARRANCAR UNA SESIÓN NUEVA:** el prompt de handoff vigente es
> [`prompt_handoff_2026-12-23.txt`](prompt_handoff_2026-12-23.txt) — reemplaza al del 2026-12-21. Lo que sigue: fijar la
> meta de enero desde el 2-ene-2027 (`PENDIENTES.md` **tarea 28**). Después:
> el bloque "2026-11-09" (con la lista de lo pendiente de revisar y de definir) + "La meta vigente", y
> `PENDIENTES.md` **tarea 25** (ciclo de noviembre: seguimiento diario y artifact; la plantilla del ciclo mensual),
> **tarea 27** (seguimiento de la base real, sin construir), **tarea 26** (decisión pendiente) y **tareas 19, 20, 21 y 23**.
>
> **Desde el 2026-11-06 este proyecto tiene un frente que lo unifica:** `C:\repos\modelo_cobranzas` (datamart de
> cobranzas gobernado, junto con gestiones_cobranzas). El ciclo mensual de la meta sigue corriendo acá hasta que el
> motor pase al datamart (fase 2 de su roadmap); leer su `CLAUDE.md` y `docs/RETOMAR.md` antes de cambios de fondo.

> **2026-12-23 — TAREA 28 (meta con la definición firmada): HECHA. ENERO SE FIJA DESDE EL 2-ENE.**
>
> Plan: `prompt_handoff_2026-12-21.txt` + las correcciones del usuario del 22-dic (no cuadrar con `tipo_mora`; cuadrar
> contra `cobranzas_fct_cohorte_asignacion`, columna `antiguo_nuevo`, medidas `*_credito`). Cada paso espera su OK.
>
> **Regla de `firmada`, corregida al cuadrar (reemplaza la que se aprobó antes del paso 3):** el universo es el de v2 (en
> mora 1-30 el día 1, arrastre por DNI fuera) y **solo la cohorte del día 1 pasa de stock a nuevos**, con su saldo real y
> sin tasa. La versión anterior metía a quien pasa de 30 a 31 (la cohorte lo manda a Especializada) y sacaba a quien tenía
> más de 30 al cierre y el día 1 está en 1-30 (la cohorte lo deja en Temprana). Tampoco es `v1` literal, que cuenta a 617
> créditos (S/992 mil) que pagaron el 31-oct. No hacen falta queries propias: salen de las filas v2.
> Código: `definicion="firmada"` en `curvas_v2`, `motor_v2` y `seguimiento_v2`; `motor_v2.definicion_oficial` la usa desde 202701.
>
> **Paso 2, noviembre (CALIBRACIÓN, no reemplaza la oficial)**, con los insumos y matrices oficiales del 1-nov
> (`meta_tarea28.py`, log en `datos_tarea28/`):
>
> | | Meta v2 | Meta firmada | Real | Real / meta firmada | Corr. |
> |---|---:|---:|---:|---:|---:|
> | Capital asegurado | S/17,084,804 | S/17,051,062 | S/17,444,392 | 1.023 | 0.868 |
> | — stock | S/3,391,839 | S/3,366,383 | S/3,383,995 | 1.005 | 0.848 |
> | — nuevos | S/13,692,965 | S/13,684,680 | S/14,060,398 | 1.027 | 0.945 |
> | Recupero | S/3,210,129 | S/3,187,319 | S/3,005,028 | 0.943 | 0.837 |
> | — stock | S/781,444 | S/775,744 | S/662,708 | 0.854 | 0.807 |
> | — nuevos | S/2,428,685 | S/2,411,575 | S/2,342,320 | 0.971 | 0.944 |
>
> El real por parte es el de la definición firmada; el total es el mismo en v2. Los totales de las metas difieren 0.2% y
> 0.7% porque la curva de nuevos incluye ahora las entradas del día 1.
>
> **Paso 3, cuadre de noviembre** (`tarea28_cuadre_cohorte.sql` + `cuadre_tarea28.py`): antiguo, meta 2,763 créditos /
> S/5,061,536 contra 2,552 / S/4,786,051; nuevo, 10,716 / S/16,779,965 contra 9,754 / S/15,519,478. En las dos y del
> mismo lado, 12,218 (12,170 con el saldo idéntico). Lo que la meta tiene de más: 1,112 pagaron antes de la asignación del
> lunes (S/1.54M), 66 el mismo día, 69 están en Especializada. Lo que la cohorte tiene de más: 63 con pago de fecha
> anterior (S/217 mil) y 7 con más de 30 días al cierre. Sin explicar: 8 créditos (S/6 mil).
>
> **Para la reunión con Jossy** (motivos y vistas): artifact [🏷️ Antiguo y nuevo por vista](https://claude.ai/artifact/CB3bMv4ChKXkRxcg3gKBrf) (privado), fuente
> `antiguo_nuevo_vistas.html`; `tarea28_cortes_antiguo_nuevo.sql`. En diciembre `tipo_mora` llama antiguos a 1,533
> créditos (S/3.1M) que la firmada llama nuevos: antiguo recupera 52.5% contra 67.6% (al 22-dic).
>
> **Paso 4, diciembre (CALIBRACIÓN: diciembre NO tiene meta oficial en este repo).** Armado el 23-dic con insumos del 1-dic
> (`tarea25_insumos_diciembre.sql`) y matrices `_202612` (fotos al 1-dic; ya vigentes en `curvas_v2`). Tasa anclada 20.32%.
> Control: noviembre re-armado con esas matrices da S/17,087,245 / S/3,211,196 (+0.01% / +0.03%). Al 22-dic:
>
> | | Meta firmada | Esperado al 22 | Real al 22 | Real / esperado |
> |---|---:|---:|---:|---:|
> | Capital asegurado | S/21,064,973 | S/14,650,590 | S/15,443,710 | 1.054 |
> | — antiguos | S/2,192,846 | S/2,004,152 | S/1,894,447 | 0.945 |
> | — nuevos | S/18,872,126 | S/12,646,438 | S/13,549,263 | 1.071 |
> | Recupero | S/3,971,785 | S/2,557,062 | S/2,468,323 | 0.965 |
> | — antiguos | S/541,961 | S/405,356 | S/323,131 | 0.797 |
> | — nuevos | S/3,429,823 | S/2,151,705 | S/2,145,193 | 0.997 |
>
> v2 al mismo corte: S/21,108,953 (1.051) y S/4,011,180 (0.956). Corr. diaria firmada / v2: 0.880 / 0.878 y 0.818 / 0.817.
> La cohorte del 1-dic (S/3.13M) va en 0.958 de su curva; desde el 2-dic entró +8.6% de saldo. Antiguos por tramo oficial
> (1-8 / 9-30): 0.972 / 0.902 en capital asegurado, 0.813 / 0.774 en recupero (`tarea28_real_tramo.sql`).
> **Cuadre con la cohorte:** antiguo 2,045 créditos / S/3,536,095 contra 2,058 / S/3,565,821 (−0.8%); 3 sin explicar.
> Artifact [📍 Meta de diciembre](https://claude.ai/artifact/5wp4c1pbUCLyY3qjADDFgK) (privado), `meta_diciembre.html` + `armar_meta_diciembre.py <día>`.
>
> **Paso 5, backtest con el motor actual** (`backtest_tarea28_definiciones.py`, log en `datos_tarea28/`; tasa y calendario
> anclados, ventana [M-13, M-2]; los meses sep-nov salen de `tarea28_matriz_stock_202611.sql`):
>
> | | v1 | v2 | firmada |
> |---|---:|---:|---:|
> | Capital asegurado, 8 meses (ene-ago): error medio / corr. | 4.77% / 0.775 | 4.05% / 0.828 | 3.98% / 0.827 |
> | Capital asegurado, sep-nov | 2.91% / 0.894 | 2.11% / 0.928 | 2.04% / 0.929 |
> | Recupero, 8 meses (ene-ago) | 5.18% / 0.795 | 4.60% / 0.811 | 4.46% / 0.810 |
> | Recupero, sep-nov | 7.28% / 0.894 | 9.22% / 0.897 | 8.52% / 0.897 |
>
> Firmada y v2 son equivalentes en el total; v1 literal es peor en forma diaria. En el cierre no hay patrón: con cohortes
> del día 1 parecidas (S/2.6M), v1 da −12.0% en marzo (v2 −0.9%) y −0.5% en julio (v2 +6.9%). El recupero de antiguos queda
> sobreestimado de sep a nov con las tres; con la firmada ya pasaba en abr (+9.3%), jun (+18.1%) y ago (+10.6%). Control: v2 con
> [M-12, M-1] da 3.89% / 4.59% contra 3.83% / 4.58% de `backtest_tarea25_ancla.py`. La ventana fija de stock contiene
> ene-jun 2026: esos meses no son fuera de muestra para antiguos.
>
> **Paso 6, plantilla de enero:** `preparar_mes.py` genera las queries del mes corriendo las fechas (`sql_meta/202701_*.sql`,
> ya escritas), `scripts/correr_mes.sh` las corre en paralelo y se niega a fijar antes del día 2, y en `curvas_v2.py` solo se
> cambia `MES_MATRICES`. Controles: las queries generadas para noviembre y diciembre son iguales a las usadas; la meta oficial
> y el seguimiento de noviembre salen idénticos; diciembre da lo mismo que en el paso 4. **No se fijó ninguna meta de enero.**
> **Paso 7, registro:** `DECISIONES.md` (última entrada), `GLOSARIO.md`, `LINAJE.md`, `FUENTES_DATOS.md` (`tipo_mora`), `PENDIENTES.md`
> tarea 28 y el handoff nuevo. `CLAUDE.md` ya trae la definición firmada (OK del usuario, 23-dic). Commit y push el 23-dic, a pedido del usuario.

> **2026-12-22 — NOVIEMBRE CERRADO CONTRA LA META OFICIAL (v2).**
>
> Capital asegurado: meta S/17,084,804, real **S/17,444,392 (−2.1%**; stock −0.5%, nuevos −2.4%; corr. 0.868). Recupero:
> meta S/3,210,129, real **S/3,005,028 (+6.8%**; stock **+17.4%**, nuevos +3.8%; corr. 0.839). Error = meta / real − 1:
> en capital asegurado el real superó a la meta. Nuevos volvió a arrancar lento y cerrar arriba (0.876 al 8 → 1.025).
> **El recupero de antiguos quedó 14.8% abajo por tercer mes seguido** (septiembre −20.6%, octubre −18.3%): sigue sin
> explicarse. Detalle en `SEGUIMIENTO.md`. El artifact de noviembre todavía muestra el corte al 8-nov.

> **2026-11-09 — OCTUBRE CERRADO Y META DE NOVIEMBRE FIJADA (con los insumos del 1-nov).**
>
> **Octubre cerró** contra la meta v2 del 1-oct: capital asegurado **+1.7%** (meta S/19,309,495, real S/18,981,532;
> stock +4.7%, nuevos +0.9%; corr. 0.962) y recupero **+9.2%** (S/3,765,371 contra S/3,447,496; stock **+22.4%**,
> nuevos +4.7%). La brecha de nuevos volvió a ser de arranque (0.953 al 14 → 0.991 al cierre; volumen −1.3%,
> conversión +0.4%). **El recupero de antiguos quedó 18.3% abajo por segundo mes seguido** (septiembre −25.9%): es la
> pregunta abierta, a explicar con la gestión, no a ajustar. Detalle en `SEGUIMIENTO.md`; artifact
> [📍 Meta de octubre](https://claude.ai/artifact/XmZjaoCMUhjBN84W31ZJuV) cerrado al 31.
>
> **Noviembre, meta v2: S/17,084,804 de capital asegurado** (stock S/3,391,839 + nuevos S/13,692,965; tasa anclada
> 20.33%) **y S/3,210,129 de recupero** (stock S/781,444 + nuevos S/2,428,685). Se calculó el 9-nov (no hubo sesión el
> 1-nov) con los insumos tal como se leían el 1-nov (`tarea25_insumos_noviembre.sql`, patrón «como el día 1») y las
> matrices extendidas: `tarea25_matriz_nuevos.sql` (fotos al 1-nov → `datos_tarea25/v2_matriz_nuevos_202611.csv`) y
> `tarea25_calendario_tasa.sql` (completa hasta 202610 → `v2_calendario_tasa_202611.csv`); en `curvas_v2.py`, `MN`/`CT`
> a las `_202611`, `FOTOS_NUEVOS_HASTA = "20261101"`, `CALENDARIO_HASTA = "202610"`; las de octubre se conservan.
> Control: octubre re-armado con las matrices nuevas da S/19,281,054 (−0.15%; re-expresión de Mambu y fecha valor), la
> serie oficial de octubre no se tocó. El 1-nov fue domingo (sin asignación): el stock se cuadró contra la asignación
> del 2-nov y cierra (2,499 compartidos; 248 pagaron el domingo, 32 pasaron a 31+; 14 contra 17 sin explicar; 83 de los
> 86 con arrastre están en ESPECIALIZADA o RECOVERY). **Seguimiento al 8-nov: 0.947** (stock 1.036, nuevos 0.876; el
> domingo 1-nov hundió el día 1 de antiguos y el lunes lo recuperó; la brecha de nuevos es de velocidad, −14.3%, con
> volumen +2.2%); recupero 0.846. Artifact nuevo [📍 Meta de noviembre](https://claude.ai/artifact/A2enbKUA7j3AyPmEqsqP1P) (privado), fuente
> `meta_noviembre.html` + `armar_meta_noviembre.py <día>`.
>
> **PENDIENTE DE REVISAR (trabajo técnico, sin decisión del usuario):**
> 1. Refrescar el seguimiento y el artifact de noviembre al último día completo (comandos en `PENDIENTES.md` tarea 25).
> 2. **Recupero de antiguos ~20% abajo dos meses seguidos** (septiembre −25.9%, octubre −18.3%): explicarlo con datos
>    (¿menos soles por pago, más pagos parciales, mix de tramo?). No ajustar el modelo (principio de interpretación).
> 3. **La curva de stock no conoce un día 1 domingo** (1-nov: 0.521 el día 1, recuperado el lunes). Si se repite en un
>    mes con día 1 no hábil, evaluar un factor de día de semana para el día 1 del stock; hoy es solo una lectura.
> 4. El 8-oct (S/344k contra S/572k) no se explicó y quedó diluido al cierre. Baja prioridad.
> 5. **Diciembre, el 2-dic o después:** la plantilla del ciclo está en `PENDIENTES.md` tarea 25 (bloque 2026-11-09).
>
> **PENDIENTE DE DEFINIR (decisiones del usuario):**
> 1. **Tarea 27** (seguimiento de la base real): ¿se construye? Propuesta el 1-oct, re-ofrecida el 15-oct y el 9-nov.
> 2. **Tarea 26**, riesgo de gestión: ¿evaluar directo con jul-ago 2026 o reconstruir si el negocio da la regla?
> 3. **949ab3c2** (De asignado a asegurado): feedback de la versión 7 y si se rehace sobre v2; destino de d4140b13 y
>    f80d3761 (tarea 5).
> 4. **Compartir** los artifacts Meta de octubre (cerrado) y Meta de noviembre con el equipo (son privados).
> 5. Siguen abiertas de antes: tareas 15-16, 20, 21, 23.

> **2026-10-15 — PRIMER SEGUIMIENTO DE OCTUBRE Y ARTIFACT [📍 Meta de octubre](https://claude.ai/artifact/XmZjaoCMUhjBN84W31ZJuV).**
>
> **Al 14-oct** (último día completo al 15): capital asegurado **S/8,844,909 contra S/9,242,644 de la trayectoria,
> 0.957 (−4.3%)**; stock 0.963, nuevos 0.953, corr. diaria 0.972. Septiembre a la misma fecha iba en 0.929.
> Recupero **0.850** (stock **0.788**, nuevos 0.894). Entró en mora **más** de lo esperado (+3.5%; +4.1% al 15):
> la brecha de nuevos es de velocidad (activado por sol que entró −7.9%), el mismo arranque de septiembre. El
> recupero de antiguos vuelve a quedar ~21% abajo: **dos meses seguidos**. Detalle en `SEGUIMIENTO.md`.
>
> El artifact es privado (compartirlo lo decide el usuario); fuente `meta_octubre.html` + `armar_meta_octubre.py
> <día>`, ciclo diario en `PENDIENTES.md` tarea 25. Commiteado y pusheado el 16-oct.
>
> **PENDIENTE DE REVISAR (trabajo técnico, sin decisión del usuario):**
> 1. Refrescar el seguimiento y el artifact al último día completo; septiembre cerró nuevos de 0.908 al 14 a 0.973.
> 2. El **8-oct**: S/344k asegurado contra S/572k esperados. ¿Gestión, pagos que Mambu todavía no reflejó, o datos?
>    Re-medir y, si se sostiene, abrirlo por banda/tramo.
> 3. El **control del stock del día 1** del seguimiento contra los insumos (pedido en el handoff; no se miró).
> 4. **Recupero de antiguos ~21% abajo dos meses seguidos:** explicarlo con datos, no ajustarlo (¿pagan menos soles
>    por pago, más pagos parciales, cambió el mix de tramo?). Es la pregunta abierta de la tarea 19 que sigue.
> 5. **Noviembre, antes del 1-nov:** extender `tarea25_calendario_tasa.sql` (`CALENDARIO_HASTA = "202609"`) y la
>    matriz de nuevos (fotos hasta el 1-nov); fijar la meta el 1-nov y cerrar octubre en `SEGUIMIENTO.md`.
>
> **PENDIENTE DE DEFINIR (decisiones del usuario):**
> 1. **Tarea 27** (seguimiento de la base real): ¿se construye? Quedó propuesta el 1-oct sin confirmar. Con octubre
>    entrando +3.5% de volumen, separaría volumen de efectividad mejor que el agregado actual.
> 2. **Tarea 26**, riesgo de gestión: ¿se evalúa directo con jul-ago 2026, o se reconstruye si el negocio da la regla
>    para elegir entre el modelo de mora y el preventivo?
> 3. **949ab3c2** (De asignado a asegurado): el feedback de la versión 7, y si se rehace sobre v2. Y el destino de
>    d4140b13 y f80d3761, que todavía muestran la meta de septiembre v1 (tarea 5).
> 4. **Compartir** el artifact Meta de octubre con el equipo (es privado).
> 5. Siguen abiertas de antes: población gestionada vs. total (tareas 15-16), tasa por banda (20), "primera
>    entrada" (21), "lo que realmente entra a gestión" (23).

> **2026-10-01 — SEPTIEMBRE CERRADO Y META DE OCTUBRE FIJADA EL DÍA 1.**
>
> **Cierre de septiembre contra la meta v2:** capital asegurado real **S/16,962,973 contra S/17,504,932 (+3.2%**;
> stock +4.9%, nuevos +2.8%, corr. diaria 0.952). Recupero real **S/2,945,946 contra S/3,338,715 (+13.3%**; stock
> +25.9%, nuevos +9.7%). La brecha de nuevos era de ARRANQUE: el cociente pasó de 0.908 al 14 a 0.973 al cierre, y el
> activado por sol que entró cerró −1.2% (−10% al 14). Lo que queda es el recupero del STOCK: los antiguos activan
> casi lo esperado pero rebajan 20.6% menos. Contra la v1 publicada: +20.1% / +32.3% (registro). `SEGUIMIENTO.md`.
>
> **Meta de octubre (motor v2): S/19,309,495 en capital asegurado** (stock S/4,345,408 + nuevos S/14,964,087) **y
> S/3,765,371 en recupero** (S/1,077,159 + S/2,688,213); tasa anclada 20.52%; stock el día 1 S/5,933,437 (S/2,433,252
> entró el mismo 1-oct: septiembre tiene 30 días), calendario desde el día 2 S/90,384,400. Serie diaria en
> `datos_tarea25/meta_v2_202610.csv`. **Se fijó el día 1, no el 2:** el usuario observó que la asignación del 1-oct
> ya está cargada al inicio del día, y el stock cuadra con ella (3,321 créditos compartidos, 18 / 15 de diferencia;
> `tarea25_stock_octubre_vs_asignacion.sql`, `FUENTES_DATOS.md`). Falta: seguimiento diario DESDE EL 2-OCT (día 1
> completo + volumen que entró el día 2; `seguimiento_v2.py` muestra el volumen hasta el día en curso) y el
> artifact de octubre (tarea 25). **El primer seguimiento se corrió el 15-oct** (bloque 2026-10-15).
>
> **TAREA 27 (idea del usuario): un SEGUNDO TIPO DE SEGUIMIENTO, el de la base real.** Stock igual que contra la
> meta; nuevos = las entradas reales de cada día por las curvas históricas. Parte la brecha de nuevos en volumen
> y efectividad (`PENDIENTES.md` tarea 27). Lo del 1-oct **no está commiteado**.

> **2026-09-15 (tarde) — TAREA 26: EL RIESGO DE COBRANZA CORTA EL REBAJE. Evaluación pedida por el usuario
> ("no modifiques técnicas, esto es solo una evaluación"): no se tocó el motor, las curvas ni las metas.** Variable:
> `prediccion_riesgo_modelo_cobranza` de la cuota en mora (`dts_cobranza_creditos_cuotas`; por cuota, existe desde
> las cuotas que vencen en jun-2025 y no se rellenó hacia atrás). No es el `riesgo_mora_gestion` de las asignaciones
> (no coincide con el modelo y existe solo desde jul-2026). Mismo universo de las curvas v2 (control: saldo base al
> céntimo). Ventana [202508, 202607]: rebaje de nuevos a 30 días **28.9% bajo / 20.8% medio / 16.8% alto**; antiguos
> al cierre **22.8 / 12.7 / 9.6%**. Separa dentro de cada banda de avance (−6 a −10pp) y tramo (−9 a −13pp), todos los
> meses con el mismo signo. En nuevos corta más el rebaje que la activación (96.6 / 90.9 / 88.7%): cambia cuánto se
> paga, no si se paga. **Para la meta pesa poco hasta ahora** (la mezcla movió la expectativa ±2-3% en recupero y
> décimas en capital asegurado), pero el saldo de nuevos con riesgo alto pasó de 22% a 31% en un año: dato nuevo
> para la tarea 19. Adoptarlo exigiría el walk-forward con métricas diarias y otra ventana para stock. Artifact
> [🌡️ Riesgo de cobranza en las curvas](https://claude.ai/artifact/B2jGBzDFD5nb5vxTaFBKKt); detalle en `analisis_tarea26_riesgo_cobranza.md`; `PENDIENTES.md`
> tarea 26.
>
> **LOS DOS RIESGOS, ACLARADOS A PREGUNTA DEL USUARIO ("hay dos, ¿recuerdas?").** Lo evaluado es el **puntaje
> crudo** de un modelo. La gestión usa **dos**: el de mora (segmentos `MAX_DIASMORA`, ~85% de TEMPRANA) y el
> **preventivo** (`Cliente Nuevo/Antiguo`, ~15%), los dos en las columnas `*_modelo_mora` de la asignación; y
> `riesgo_mora_gestion` sale de ese par con una **tabla fija** por antiguo/nuevo, sin una excepción en 168,091
> filas (tabla en el análisis y en `FUENTES_DATOS.md`). En la tabla de cuotas, cobranza y mora son el mismo
> modelo (96% idénticos). **El riesgo de gestión no se puede reconstruir hacia atrás todavía:** el par de la
> asignación coincide con el de la cuota vigente solo en 41-77%, y no se sabe con qué regla elige entre mora y
> preventivo. **Decisión pendiente del usuario:** evaluar el de gestión directo (solo jul-ago 2026 completos) o
> reconstruirlo si el negocio da la regla.

> **2026-09-15 — ARTIFACT NUEVO [📍 Meta de septiembre](https://claude.ai/artifact/NsXqSFvWyeugGi9q95kvGU)
> (pedido del usuario): la recalibración, la explicación de la meta de septiembre y el control a la fecha, en
> un solo lugar.** Separado de 949ab3c2 a propósito: aquel explica el enfoque y tiene la versión compartida
> anclada; este se actualiza cada día con `armar_meta_septiembre.py <día>` (inyecta los datos entre marcadores;
> la nota de lectura del día se edita a mano) y se republica. Fuente `meta_septiembre.html`.
> `seguimiento_v2.descomposicion` ahora además devuelve sus números (el armador los reusa; lo impreso no cambia).
>
> **Control al 14-sep** (último día completo al 15): capital asegurado **0.929 de la trayectoria v2 (−7.1%)**,
> S/7,727,040 contra S/8,314,749; stock 0.966, nuevos 0.908; corr. diaria 0.979. Recupero **0.821**. Entró en
> mora lo esperado (+0.8%); el activado por sol que entró va −10.0% (al 13, −11.7%). Contra la publicada v1,
> 0.823 (−17.7%). La prueba de la quincena sigue para el 16-17 sep. Detalle en `SEGUIMIENTO.md`.

> **2026-09-14 — SEPTIEMBRE SE RE-FIJA CON v2 (decisión del usuario), Y LA "CAÍDA DE ACTIVACIÓN" ES SOBRE
> TODO MENOS ENTRADAS, NO MENOS CONVERSIÓN.**
>
> **Meta de septiembre re-fijada con el motor v2** (decisión del usuario del 14-sep): **S/17,504,932** en
> capital asegurado y **S/3,338,715** en recupero, las que habrían salido el 1-sep con el motor de octubre;
> las publicadas el 1-sep (S/20,477,271 y S/3,928,776, v1) quedan como registro. Se sigue con
> `tarea25_real_v2_septiembre.sql` + `seguimiento_v2.py` (`DECISIONES.md`, última entrada). **Al 13-sep el
> real va en 0.922 de la trayectoria v2** (S/7,285,458 contra S/7,902,126; stock 0.972, nuevos 0.891) y el
> recupero en **0.811**.
>
> Todo lo del 13 y 14-sep quedó commiteado y pusheado a `origin` al cierre del 14-sep (a pedido del
> usuario). Se corrigieron las marcas viejas de `PENDIENTES.md` (tareas 6, 12, 19, 24) e `IDEAS.md`.
>
> **Tarea 19, pregunta 2 (composición), medida con v2** (`tarea19_composicion_activacion.py`; addendum en
> `analisis_tarea19_activacion_decreciente.md`): la mezcla por banda, día de semana y tercio del mes explica
> ≈0 de la caída. Activado/calendario cae 6.2% entre ene-mar y jun-ago: **−5.0% es tasa de entrada y −1.3%
> conversión**. La conversión a 30 días no tiene tendencia en 19 meses; ene-mar 2026 fue un pico de velocidad
> que después volvió al nivel de 2025. **Septiembre:** la brecha de nuevos al día 12 es de arranque (0.649
> contra 0.731 por sol que entró), dentro del rango histórico; si el patrón se sostiene, se achica después de
> la quincena — verificar el 16-17 de septiembre. **949ab3c2 corregido y republicado (versión 7)**
> con la meta re-fijada y esta lectura; el link compartido sigue en una versión anclada hasta que el usuario
> la mueva. La versión v2 completa sale el 2-oct (tarea 25, paso 7).
>
> **Próxima sesión:** el usuario da su feedback sobre la versión 7 de 949ab3c2. El 16-17 sep, la prueba de la
> quincena en el seguimiento de septiembre (¿se achica la brecha de nuevos, 0.891 al 13?). Todo en el handoff.

> **2026-09-13 (noche) — LAS DOS DECISIONES, TOMADAS: REENGANCHES INCLUIDOS Y BUG 28 CORREGIDO.
> OCTUBRE QUEDA LISTO PARA EL 2-OCT.**
>
> **BUG 28 CORREGIDO: la tasa se calibra sobre el saldo ANCLADO al cierre del mes anterior**, el mismo
> que la meta multiplica (`tarea25_calendario_tasa.sql`, `motor_v2.TASA_ANCLADA`). Backtest de 8 meses
> proyectando como lo haría la meta (`backtest_tarea25_ancla.py`): con la tasa vieja el sesgo es
> **+10.9% todos los meses** (error medio 11.00%); corregida, **3.83% con la misma correlación diaria
> (0.827)**, el nivel del backtest de siempre (3.74%). Recupero, 12.58% → 4.58%. Controles: la matriz
> nueva reproduce la tasa de tarea 24 a 0.002pp, y su calendario anclado de septiembre coincide al sol
> con el de los insumos de la meta. De paso: el calendario anclado reparte el saldo por banda como entra
> la gente (a 3.3pp, contra 8.3pp del medido), lo que conecta con la tarea 20; y el ancla pesa menos al
> principio del mes, lo que inclina un poco la trayectoria (probado por tercios: no mejora las métricas
> diarias, no se adopta, queda como salvedad de lectura). **Tasa anclada de octubre: 20.52%** (la medida
> sería 23.38%).
>
> **REENGANCHES INCLUIDOS** en la calibración (`motor_v2.REENG = True`): el flag que los excluía miraba
> hacia adelante (bug 25). Alfa 4.09% → 3.74% con la misma correlación.
>
> **SEPTIEMBRE CON EL MOTOR DE OCTUBRE, COMO HABRÍA SALIDO EL 1-SEP: S/17,504,932 en alfa y S/3,338,715
> en recupero** (antes de las dos decisiones, S/19,814,433; la publicada, S/20,477,271, no se toca). Al
> 12-sep el real va en **0.927** de esa trayectoria (recupero, 0.810). **Con la tasa anclada, el volumen
> que entró en mora es el esperado (+0.6%) y la brecha que queda es conversión:** quien entra activa 11%
> menos de lo que espera la curva, la caída de activación de la tarea 19. El 10.5% del ancla anotado a la
> tarde era 9.8% con la misma población (mezclaba reenganches). El seguimiento contra la meta publicada
> sigue al 12-sep (−17.4%): a la noche del 13 el día 13 todavía está incompleto.
>
> **OCTUBRE, LISTO PARA EL 2-OCT** (`PENDIENTES.md` tarea 25): calendario y tasa ya calibrados;
> `tarea25_matriz_nuevos.sql` y `tarea25_insumos_octubre.sql` escritas y corridas de prueba con los datos
> de hoy (se corren de verdad el 2-oct); el seguimiento v2 (`tarea25_real_v2.sql` + `seguimiento_v2.py`),
> escrito y validado con septiembre.

> **2026-09-13 (tarde) — SEPTIEMBRE SEGUIDO CONTRA LA META, Y MOTOR v2 RECALIBRADO Y ADOPTADO
> (decisión del usuario): octubre es la primera meta v2. Quedan dos decisiones: los reenganches y el
> bug 28 (antes del 1-oct).**
>
> **SEPTIEMBRE VA −17.4% CONTRA LA TRAYECTORIA DE LA META (alfa, al 12-sep).** Real S/7,155,605
> contra S/8,666,800 proyectado al mismo día; stock +4.0%, nuevos −21.6%; correlación diaria 0.982.
> Recupero, −28.6%. El caveat de ~10% se materializa y lo supera: en los 8 meses del backtest el
> cociente del día 12 nunca bajó de 0.93, y el cierre terminó a ±4pp de él. La brecha es sobre todo
> de **volumen** (entró en mora 17.1% menos saldo que el esperado, hasta ~8pp por el ancla sin
> amortizar) y en menor medida de **conversión** (−5.4% por sol que entró). Detalle en
> `SEGUIMIENTO.md`.
>
> **RECALIBRACIÓN v2 (antiguo = en mora el día 1) HECHA, con v1 y v2 de la misma foto.** Cuatro
> queries nuevas (`tarea24_v2_*.sql`) que, filtradas como v1, reproducen las de tarea 19 (≤1.2%), y un
> backtest v1 reconstruido que reproduce el publicado (4.55% contra 4.54%). En 8 meses: alfa, v1 4.55%
> / corr. 0.826 → **v2 S2 4.09% / 0.826**, con un MAE diario 4% menor; recupero, 8.26% / 0.826 →
> 8.94% / 0.811. La cohorte del día 1 pesa 0-53% del stock según el mes y se proyecta mejor con la
> curva de NUEVOS (variante S2, gana en métricas diarias en los dos enfoques). v2 **resuelve bug 23**
> por construcción.
>
> **SEPTIEMBRE CON v2, COMO HABRÍA SALIDO EL 1-SEP: S/19,814,433 en alfa** (stock S/3,497,231 +
> nuevos S/16,317,202) **y S/3,856,429 en recupero** — pedido del usuario, `meta_septiembre_v2_dia1.py`.
> Los insumos se reconstruyen como se leían el 1-sep (`tarea24_v2_septiembre_al_1.sql`): v1 armada así
> da S/20,496,232 contra los S/20,477,271 publicados (+0.09%), así que la reconstrucción es fiel. Al
> 12-sep el real v2 lleva S/7,116,182 contra S/8,378,394 de la trayectoria (0.849): faltan S/12.7M. No
> reemplaza a la meta publicada salvo que el usuario lo decida.
>
> **Decisiones del usuario (2026-09-13):** (1) **v2 adoptado**, con la cohorte del día 1 en S2, desde
> la meta de octubre (`motor_v2.py` + `meta_v2.py`; el ciclo está en `PENDIENTES.md` tarea 25); (2)
> **arrastre por DNI fuera**, como en la vista, porque se cobra en ESPECIALIZADA; (3) **reenganches,
> pendiente**: el usuario aclaró que un reenganche es un crédito adicional en la misma línea, no un
> refinanciamiento de cobranzas, y los datos lo confirman (99.8% de los cierres `REFINANCED` tienen
> `extendedbyloan_id`; 98.6% estaban al día). Incluirlos en la calibración baja el error de alfa de
> 4.09% a 3.74%. Está recomendado; falta el visto bueno. Detalle en `PENDIENTES.md` tarea 24.
>
> **EL FIX, VALIDADO CON SEPTIEMBRE** (`backtest_septiembre_v2.py`, al 12-sep). Stock: cuadra con la
> vista (+0.5%) y su curva va en **0.998** del real. Nuevos: **3,973 créditos coinciden con los nuevos de
> TEMPRANA de la vista, con el monto idéntico al céntimo**; 96.8% de cobertura, y lo que no coincide está
> explicado (107 entraron un domingo y pagaron antes de la asignación del lunes). **La brecha de la meta
> no viene del fix:** de 0.847 a 0.901 es el ancla (bug 28, nuevo: la tasa se calibra sobre el saldo al
> vencimiento y la meta la aplica sobre el saldo del 31-ago, que es 10.5% mayor), de 0.901 a 0.944 es
> la tasa (22.90% realizada contra 24.36% calibrada, igual que jun-ago), y el resto es conversión
> (nuevos 0.909). **El bug 28 hay que resolverlo antes de la meta de octubre.**

> **2026-09-13 — TAREA 24: ANTIGUO PASA A SER "EN MORA EL DÍA 1", LA DEFINICIÓN DE LA VISTA
> (decisión del usuario). Reconciliado, decidido lo que colgaba, recalibración por empezar.**
> Con la definición nueva el cuadre de antiguos de septiembre contra la vista pasa de **−23.9% a
> +0.5%** (2,837 créditos / S/4,930,217 contra 2,790 / S/4,904,773), con el monto idéntico al céntimo
> en 2,749 de 2,751 compartidos. La regla del negocio (`dias_mora >= day(fecha_base)`) equivale a
> "entró en mora el día 1 o antes", así que se reproduce en toda la historia. Los 487 que el 2-sep "no
> aparecían" **no eran rezago**: pagaron el 31-ago y nadie los asignó. Decisiones: arrastre por DNI
> como la vista pero con flag (reconstrucción validada al 99.9%); punto ciego de `dias_atraso_cuota`
> documentado (pagos regularizados con fecha valor, bug 26); **reenganches medidos, decisión
> pendiente** — el filtro mira hacia adelante y saca 8-11% del saldo de nuevos en los meses completos
> (bug 25). **La meta de septiembre (S/20,477,271) no se tocó**; octubre sería la primera meta v2.
> La recalibración y el seguimiento de septiembre se hicieron esa misma tarde (bloque de arriba).
> Detalle y plan en `PENDIENTES.md` tarea 24; decisión en `DECISIONES.md`.

> **2026-09-01/02 — AGOSTO CERRADO, METAS DE SEPTIEMBRE FIJADAS, Y UN HALLAZGO DE NEGOCIO QUE
> CAMBIA LA LECTURA DEL SESGO (tarea 19).**
>
> **AGOSTO CERRÓ.** Capital asegurado: meta S/17,117,628 vs. real **S/17,322,872 = -1.2%**
> (stock -1.3%, nuevos -1.1%) — **el mes más ajustado del proyecto**, y rompe la racha de 7
> meses en que "nuevos" subestimaba (-2.8% a -21.6%). Recupero oficial: meta S/2,108,435 vs.
> real **S/2,178,078 = -3.2%**, con el real medido con `dayslate`, la misma definición que la
> meta (medirlo con `dias_atraso_cuota` daría S/3,174,012 = **146%**, en línea con el 148-157%
> de 18e — pero eso infla el error por cambio de universo, no por ejecución). Dos honestidades
> anotadas en `SEGUIMIENTO.md`: (1) las curvas nunca vieron agosto, pero la ADOPCIÓN de W3 se
> decidió el 26-ago con 25 días visibles — septiembre es el primer test prospectivo limpio;
> (2) los cortes ya publicados se movieron al re-medir (25-ago S/13,484,959→S/13,398,433,
> -0.6%) porque `dts_mambu_loans_hist` se re-expresa para días pasados.
>
> **ADOPTADO: `P_ENTRADA` del Enfoque alfa pasa a calibrarse por SOLES** (decisión del
> usuario), cerrando lo que 18b había diagnosticado y 18e ya había adoptado en Recupero
> Oficial. Primero se verificó que **no hacía falta query nueva**: los dos motores usan la
> misma definición de entrada, y la query de 18e reproduce el `P_ENTRADA` del alfa en créditos
> (75,613/343,788 = 21.9941% contra 75,621/343,860 = 21.9918%). Misma población, dos unidades.
> Backtest de 3 variantes (`backtest_tarea19_tasa_soles.py`): rodar la tasa por conteo **no
> aporta** (10.26%→10.96%); el efecto es todo de la unidad. La correlación diaria es idéntica
> en las 3 (0.886) — es un cambio de NIVEL, no de forma, así que acá el error de cierre sí es
> la métrica pertinente.
>
> **EL HALLAZGO: la activación real viene cayendo, y la tasa mal definida la estaba tapando.**
> Las dos variantes derivan **~+10pp en paralelo** a lo largo de 8 meses — una deriva que
> sobrevive al cambio de tasa no puede ser de la tasa. Medido directo: la **activación real
> como % del calendario cae -0.46pp/mes** (20.99% en ene-mar → 18.50% en jun-ago, r=-0.77),
> mientras la tasa de entrada por soles **no tiene tendencia** (23.3%-27.2%) y el calendario
> **creció +90%** en 9 meses (S/47M→S/90M). La operación captura una porción decreciente de una
> cartera que crece rápido — señal de negocio, no defecto del modelo. Y la tasa por conteo, al
> ser 14.5% más baja de lo que su definición pide, **compensaba esa caída por accidente**:
> mismo patrón de bug 18 y de la capa fantasma. **Se adoptó igual, con el error subiendo en los
> últimos 3 meses**, por el mismo criterio con que se corrigió bug 18. Probado y descartado:
> acortar la ventana **no** sigue la caída (6m empeora las métricas diarias 0.886→0.876; 9m≈12m;
> jun/jul quedan en +8.2-9.3% con cualquiera) — **el protocolo de 12 meses queda confirmado**.
> El mismo mecanismo está en Recupero Oficial: su motor, corrido contra agosto (mes que no vio),
> da **+13.5%**. Detalle completo en `analisis_tarea19_activacion_decreciente.md`.
>
> **CÓDIGO Y DATOS NUEVOS:** 10 queries `tarea19_*.sql` (las `tarea18*` quedan congeladas como
> el registro de lo que produjo la meta de agosto), `generar_curvas_septiembre.py`,
> `meta_septiembre_capital_asegurado.py`, `meta_septiembre_recupero.py`,
> `backtest_tarea19_tasa_soles.py`, `armar_asignado_a_asegurado.py`, datos en `datos_tarea19/`.
>
> **ARTIFACT NUEVO (2026-09-02): [🎯 De asignado a asegurado](https://claude.ai/code/artifact/949ab3c2-52a3-447a-b3ce-52531e680fde)**
> — reescritura completa en la URL que ocupaba "De julio a agosto". Explica el enfoque desde
> cero (para alguien que no siguió el proyecto): la cadena **capital asignado → capital
> asegurado**, los tres ratios con nombre y denominador explícito, la diferencia entre antiguos
> (todo asignado el día 1) y nuevos (entran día a día por vencimientos), todo por tramo × banda
> × día de semana, con agosto cerrado y septiembre proyectado. Necesitó una query nueva
> (`tarea19_agosto_cadena_segmentada.sql`): las que existían daban el real activado pero no los
> **denominadores**, que es lo que faltaba para poder mostrar cada paso como una división.
> **Los otros dos artifacts se republicaron el mismo día** (Capital asegurado d4140b13,
> Proyectado vs. Real f80d3761), los dos conservando su URL.

> **2026-09-11 — CIERRE DE SESIÓN. Todo lo de las tareas 20/21/22 está commiteado; quedan 3
> frentes abiertos y ninguno bloquea al otro.** Esta sesión no tocó el motor ni las metas: la meta
> de septiembre sigue siendo **S/20,477,271** (alfa) y **S/3,928,776** (recupero), fijadas el 1-sep.
> Lo que se hizo fue **medir tres cosas que estaban asumidas** y dejar una variante construida sin
> adoptar. Los tres frentes abiertos, en orden de lo que rinde más:
>
> 1. ~~**SEGUIR SEPTIEMBRE CONTRA LA META.**~~ **Hecho el 2026-09-13** (`tarea19_real_septiembre.sql`
>    + `seguimiento_septiembre.py`): al 12-sep, −17.4% en alfa. Ver el bloque del 13-sep (tarde).
> 2. **Explicar la caída de activación** (−0.46pp/mes) — sigue medida y no explicada. Es el frente
>    de fondo, con el plan en 3 pasos en `PENDIENTES.md` tarea 19.
> 3. **Tarea 23**, pedida por el usuario y no empezada: proyectar *lo que realmente entra a gestión*,
>    excluyendo al que entra en mora sábado y se resuelve antes del lunes. Tiene una pregunta abierta
>    para el usuario antes de construirla (¿los feriados cuentan como días sin asignación?).
>
> **Lo que quedó pendiente de re-chequear y ahora YA SE PUEDE:** los **487 créditos (S/658,854)** que
> el 2-sep no aparecían en `vw_seguimiento_diario_cohorte_tramo` para 202609. Ese día la vista tenía
> solo 2 días de asignación cargados, así que no se pudo distinguir rezago de ausencia. Con 11 días
> corridos, re-correr `tarea22_solo_nuestro.sql` lo resuelve en una corrida.

> **2026-09-02 (tarde) — TAREA 22: RECONCILIADOS LOS "ANTIGUOS" DE SEPTIEMBRE CONTRA LA VISTA
> OFICIAL. La diferencia es UN DÍA de definición, no capital faltante.** El usuario comparó nuestro
> stock del 1-sep (**S/3,763,294**) contra `vw_seguimiento_diario_cohorte_tramo` 202609 TEMPRANA
> `antiguo` (**S/4,901,917**) y pidió explicar el −23.2%. Cuadre crédito a crédito, exacto por los
> dos lados: **en ambos 1,807 (S/2,952,721) · solo la vista 982 (S/1,949,196) · solo nuestro 592
> (S/810,573)**.
>
> **El 99.0% de "solo la vista" son 965 créditos (S/1,929,629) con `dias_mora_inicio = 1.0` exacto y
> `fecha_ancla = 2026-09-01` para todos**: cuotas vencidas el 31-ago que entraron en mora el 1-sep.
> La vista los llama `antiguo` porque congela el atributo en la **fecha de la primera asignación**;
> nuestro motor los manda al **calendario de nuevos con `dia_entrada = 1`**, porque al cierre de
> agosto tienen atraso 0 y no son stock (decisión explícita del motor unificado, que revirtió el
> parche `dia1_entrantes` de bug 12). **Ese capital SÍ está en la proyección, en nuevos.**
>
> **Se probó y se DESCARTÓ que fuera el punto ciego de bug 9/14:** sobreviven **2 créditos,
> S/4,872**. La migración a `dias_atraso_cuota` lo cerró. Del lado "solo nuestro": 103 créditos
> (S/150,086) escalados a ESPECIALIZADA (misma categoría que bug 14 ya conocía) y **487
> (S/658,854) que aún no aparecen en la vista — a reconfirmar con el mes más avanzado**, porque al
> 2-sep solo hay dos días de asignación cargados.
>
> **NO se tocó el motor.** Mover nuestro corte al 1-sep para cuadrar cambiaría quién entra al
> universo y obligaría a recalibrar las dos curvas y la tasa — se decide con backtest, no en
> abstracto (`CLAUDE.md`). Detalle completo en `reconciliacion_antiguos_septiembre.md`.

> **2026-09-02 (tarde) — TAREA 21: EL DOBLE CONTEO ANTIGUO/NUEVO, MEDIDO. Variante "primera
> entrada" entregada, NO adoptada.** Pregunta del usuario: como la gestión congela el atributo
> antiguo/nuevo al inicio del mes, un crédito que arranca en mora, cura y vuelve a vencer dentro del
> mes podría contarse dos veces (stock + calendario). **Resultado: son dos solapamientos y solo uno
> estaba vivo.** (A) *stock × calendario* **ya estaba excluido** (`not in stock_agosto`) y no es
> menor — S/3,311,800 en agosto y S/3,703,671 en septiembre, o sea el **92% de los créditos del
> stock** de septiembre tiene además un vencimiento en el mes. (B) *dos vencimientos del mismo
> crédito en el mes* **no** estaba excluido, pero es diminuto: **2 créditos, S/1,913 en agosto y
> S/6,546 en septiembre**.
>
> **Las reentradas SÍ son frecuentes, y es el dato que justifica (A):** en agosto **1,035 de los
> 3,608 créditos del stock (28.7%, S/1,659,914) curan y reentran dentro del mismo mes**. Ese
> comportamiento ya está absorbido por la curva de stock, que se calibra sobre esa misma población —
> contarlos además en el calendario de nuevos sería el doble conteo que la exclusión evita.
> Trayectorias día a día de 8 casos reales en `datos_tarea21/casos_reentrada_trayectorias.txt`.
>
> **La variante `meta_septiembre_primera_entrada.py`** (cada crédito cuenta una sola vez, por su
> primera entrada) da **S/20,411,584 contra S/20,412,734 del método vigente sobre la misma foto de
> datos: −0.0056%**. No cambia la meta de septiembre, que sigue siendo **S/20,477,271**. Se conserva
> igual porque el tamaño **depende del mes** (en 202603 y 202607 el calendario corre +12.7% y +12.9%
> sobre el universo deduplicado) y porque **alinea la definición del universo con la de `P_ENTRADA`**,
> que ya deduplicaba — media tarea 20 cerrada. **Pendiente real:** la curva de nuevos sigue
> calibrada sobre entradas sin deduplicar; falta una corrida de Athena para medirlo.
> Detalle en `PENDIENTES.md` tarea 21.

> **2026-08-26 (continuación 2) — TAREA 18e FASES A-D EJECUTADAS: motor completo de Recupero
> Oficial migrado a `dias_atraso_cuota`, respaldado con backtest de 7 meses. NO adoptado —
> recomendación armada, decisión pendiente del usuario.** Plan de 4 fases (tasa por soles,
> curva de stock en rebaje, curva de nuevos en rebaje, backtest) ejecutado completo en una
> sesión, reusando `motor_unificado.proyectar()` tal cual (genérico: no asume "activación" vs.
> "rebaje", solo cambian los insumos). `P_NO_PAGA_DIA0=13.38%` se calibra CONTANDO créditos
> pero `meta_agosto.py:110` la aplica multiplicando SALDO en soles — mismo error que 18b
> diagnosticó en Enfoque alfa, corregido desde el arranque acá (Fase A: tasa por soles
> **25.1924%**, +14.5% sobre la de conteo, mismo mecanismo que 18b).
>
> **Backtest de 7 meses (`backtest_tarea18e_recupero_oficial_dac.py`,
> `datos_tarea18e/backtest_recupero_oficial_dac.log`): magnitud media de error 7.99%** (sin
> refinamientos de forma — día de semana, factor de quincena, ventana rodante — todavía no se
> probaron para este motor). **Hallazgo principal, de universo, no de error:** el real
> capturado con `dias_atraso_cuota` es **148%-157% del real capturado con `dayslate`**
> (junio S/2.54M vs. S/1.71M; julio S/3.28M vs. S/2.09M) — **+48-57% de rebaje real que el
> motor vigente nunca ve**, mucho más que el +26-30% ya medido en créditos (Fase 1 de tarea
> 17). Mecanismo coherente con lo ya conocido: la razón `P_ENTRADA/P_NO_PAGA_DIA0=1.643×` ya
> anticipaba el salto en entradas, y bug 16 Fase 3 ya midió que esa población invisible a
> `dayslate` se activa 99.60% el mismo día — paga casi instantáneo, aportando rebaje ~1:1 de
> su saldo apenas se detecta. **Validado a nivel de caso** (`tarea18e_validacion_casos_
> fantasma.sql`): 10 créditos reales de julio confirman el mecanismo — `dayslate=0` el día
> exacto en que `dias_atraso_cuota` detecta la entrada, con rebaje real ese mismo día (varios
> cancelan el saldo COMPLETO, ej. S/7,749.55→S/0) — no es un artefacto de la query. **Nada
> tocó producción** — Recupero Oficial sigue con `dayslate`/13.38%. Detalle completo, con la
> tabla de 7 meses y la recomendación (no se adopta por mejora de error, se adopta si el
> universo queda más fiel — `CLAUDE.md`), en `PENDIENTES.md` tarea 18e.
>
> **Refinamiento de forma (v2) + ADOPCIÓN, mismo día (decisión del usuario).** Aplicado al
> motor de 18e el mismo tratamiento que ya está en producción en Capital Asegurado (ventana
> rodante de 12 meses sin leak para nuevos, día de semana, factor de quincena, factor de
> cierre real en stock — stock sigue con ventana FIJA, rodarla ya se probó y empeora). Reusa
> `curvas_crudas.py`/`curvas_crudas_stock.py` **sin tocar una sola línea** — el IPF que
> calibran no le importa si la masa observada es "activación" o "rebaje", así que calibra
> igual sobre una matriz cruda de rebaje nueva
> (`datos_tarea18e/curva_cruda_{nuevos,stock}_rebaje.csv`). **Correlación diaria 0.560→0.837**
> (mismo salto que el refinamiento análogo logró en Enfoque alfa, 0.611→0.886); error de
> cierre casi no se mueve (7.99%→7.83%, y es a propósito).
>
> **ADOPTADO: `SEGUIMIENTO.md` reemplazó la fila vigente de Recupero Oficial** (7 meses
> enero-julio con `dias_atraso_cuota`; los números viejos con `dayslate` quedan como
> referencia histórica en el mismo archivo). **`meta_agosto.py` NO se tocó** — mismo criterio
> que Capital Asegurado: no se cambia el motor de un mes EN CURSO a mitad de mes; agosto sigue
> con `dayslate`/13.38% hasta que cierre. **Pendiente, no bloqueante:** al cerrar agosto
> (31-ago), calibrar la meta de **septiembre** de Recupero Oficial con este motor (ventana
> `[202508,202607]`) — necesita un `meta_septiembre.py` nuevo; la maquinaria de calibración ya
> está lista en `backtest_tarea18e_recupero_oficial_v2.py`. Detalle en `PENDIENTES.md` tarea 18e.
>
> **Artifact [🎯 De julio a agosto](https://claude.ai/code/artifact/949ab3c2-52a3-447a-b3ce-52531e680fde)
> actualizado el mismo día** con el motor migrado: julio recalculado (+18.3%, antes +17.6% con
> `dayslate`), agosto sigue con el motor viejo a propósito, sección 4 y tabla de 7 meses
> ampliadas a los dos enfoques. Ver `armar_artifact_julio_agosto.py`.

> **2026-08-26 (continuación) — MOTOR UNIFICADO v3: FACTOR DE CIERRE REAL PARA STOCK ADOPTADO
> EN PRODUCCIÓN (tarea 18g, decisión del usuario).** Mismo mecanismo que 18f ya corregía para
> nuevos, ahora también en stock: el "cierre" de un mes es su **último día real** (28/29/30/31
> según corresponda), no un número de día fijo — `proyectar()` acepta un nuevo `f_dm_stock`
> opcional (`None` reproduce v2 al céntimo, verificado con regresión). Explica por qué
> **febrero (único mes de 28 días del test) era también el único mes donde stock fallaba
> fuerte**: su cierre real nunca caía en el grupo fijo "30/31". Efecto en el backtest oficial
> (7 meses): error de stock de febrero **-11.0%→-8.3%**, correlación diaria de stock
> 0.841→0.848 (0.818→0.856 en febrero), magnitud media de error **10.55%→10.26%**. **Se probó
> además rodar la ventana de calibración de stock (cerraría tarea 18c) y EMPEORA** (correlación
> 0.848→0.820) — se descarta, 18c sigue abierta. El reindex análogo para nuevos se probó pero
> **no se adoptó**: impacto marginal (0.886→0.888) frente al riesgo de tocar el esquema
> compartido que usa la meta de agosto ya publicada.
>
> **La meta de agosto (S/17,117,628) NO se tocó — verificado con regresión** (mismo avance
> +1.0% al 25-ago antes y después). `meta_agosto_capital_asegurado.py` sigue leyendo
> `curva_unificada_stock_seg.csv` sin el sufijo `_v3`; el factor de cierre vive aparte, en
> `curva_unificada_stock_seg_v3.csv` + `factor_dia_mes_stock.csv`, y lo usan el backtest
> oficial y, en su momento, la meta de septiembre — que todavía no se puede calibrar en su
> ventana propia [202508,202607] hasta que julio complete sus 31 días de seguimiento (recién
> el 31-ago). Detalle en `analisis_sesgo_nuevos_18b.md`, `analisis_tarea18g_cierre_real.md` y
> `PENDIENTES.md` tarea 18g.

> **2026-08-26 — MOTOR UNIFICADO v2 (W3) ADOPTADO EN PRODUCCIÓN, y el backtest oficial pasa
> de 4 a 7 meses con calibración rodante sin fuga (tareas 18a + 18f, decisión del usuario).**
> La curva de nuevos suma dos dimensiones que estaban medidas pero nunca probadas:
> - **Día de la semana del vencimiento**, abierto a los 6 días que existen (ninguna cuota vence
>   domingo — bug 21). El día 0 va de **18.7%** (venc. sábado, entra domingo) a **42.0%**
>   (venc. martes, entra miércoles); antes se aplicaba a todos los días el promedio ponderado,
>   34.3%, que no corresponde a ninguno.
> - **Factor por día del mes sobre el incremento diario**: quincena **1.0855**, días 30-31
>   **1.1848**, resto **0.9812**. Son **2 parámetros, no 31** — con uno por día sobreajusta
>   (correlación entre mitades disjuntas: +0.51). El 29 sale bajo en todas las ventanas, así
>   que es **fecha de pago**, no "fin de mes". Confirmación independiente: la curva de stock,
>   que sí ve el día del mes, tiene la quincena +12% sobre su propia tendencia local.
>
> **Efecto: la trayectoria diaria mejora fuerte, el cierre casi no se mueve — y es a propósito.**
> Correlación de incrementos diarios **0.611 → 0.886**, mejorando los **7 meses sin excepción**;
> error absoluto medio del incremento diario **-41%** (S/124K → S/73K). El error de fin de mes
> pasa de 10.43% a **10.55%** y no es el árbitro: la diferencia pareada entre variantes tiene un
> desvío 10x su media (harían falta ~1,050 meses para resolverla). **`avance_band` NO se colapsa
> a 3 buckets** — efecto máximo 0.008% sobre el total de un mes, y borra la resolución donde hay
> señal (la banda 70%+ corre +89.5% en agosto contra +21.9% de la 40-70%).
>
> **Protocolo nuevo: calibración de 12 meses rodantes + 7 meses de test (202601-202607).** Sale
> de medir la historia usable: antes de 202501 la cartera es <20% de la actual y la dispersión
> de la curva se duplica. Cuesta **0 queries por ventana** porque las curvas se arman desde una
> **matriz cruda** al grano `(fecha_entrada, banda, día_primer_pago)`. Con eso **18c queda
> resuelta para la curva de nuevos**: el leak medido es **0.10pp**, consistente con los
> 0.15-0.2pp de tarea 10. Falta rodar la curva de **stock** — por eso el nivel de error de
> ene-jun es optimista.
>
> **BACKTEST OFICIAL, 7 MESES:** ene **-11.2%**, feb **-19.6%**, mar **-14.1%**, abr **-11.9%**,
> may **-10.9%**, jun **-3.2%**, jul **-3.0%**. **Con 7 meses el sesgo de "nuevos" se ve más
> grande que con 4** (feb -21.6% en ese componente) — es el frente abierto principal (18b), y
> ninguno de estos refinamientos lo toca.
>
> **META VIGENTE DE AGOSTO: S/17,274,766 → S/17,117,628 (-0.9%).** Curvas calibradas
> **[202507, 202606]** — los 12 meses completamente observados al 1-ago; julio queda afuera a
> propósito porque al fijar la meta sus cohortes no tenían los 31 días de seguimiento. **Avance
> al 21-ago: -0.7%** sobre lo proyectado al mismo día; **al 25-ago: +1.0%** (real S/13,484,959,
> 78.8% de la meta).
>
> **Código nuevo:** `curvas_crudas.py` (calibración desde la matriz cruda, cualquier ventana o
> segmentación sin re-consultar), `generar_curvas_produccion.py`, `backtest_tarea18a.py` y
> `backtest_tarea18f.py` (las 7 variantes que decidieron W3), `armar_proyectado_vs_real.py` y
> `armar_capital_asegurado.py` (regeneran los datos de los artifacts), `motor_unificado.py` **v2**,
> `meta_agosto_capital_asegurado.py` **v8**, `backtest_capital_asegurado_unificado.py` reescrito a
> 7 meses rodantes. Queries: `tarea18f_curva_cruda.sql`, `tarea18_ventana_calibracion.sql`,
> `tarea18a_curva_nuevos_dow{,7}.sql`, `tarea18_{calendario,stock_pob,real_stock,real_nuevos}_7m.sql`.
> Curvas en `datos_capital_asegurado/curva_unificada_nuevos_dow_seg.csv` + `factor_dia_mes.csv`.
> **Los 2 artifacts republicados** (URLs conservadas). Detalle en `PENDIENTES.md` tareas
> 18a/18c/18f y `BUGS.md` bugs 21 y 22.

> **2026-08-25 (continuación) — MOTOR UNIFICADO ADOPTADO EN PRODUCCIÓN. LA CAPA FANTASMA
> SE ELIMINÓ (tarea 17 Fase 4, decisión del usuario).** El Enfoque alfa pasa de 3 componentes
> (stock + nuevos + fantasma, calibrados con `dayslate`) a 2 (stock + nuevos, calibrados con
> `dias_atraso_cuota`).
> - **Una sola tasa:** `P_ENTRADA = 21.9918%` (75,621/343,860, ago25-may26) reemplaza a
>   `P_NO_PAGA_DIA0 = 13.38%` + `P_FANTASMA = 8.6163%`. La suma anterior daba 21.9963% —
>   0.005pp de diferencia: **la masa siempre estuvo bien, lo que estaba mal era el reparto.**
> - **Una sola curva de nuevos, que arranca en el DÍA 0.** La ex-población fantasma es el
>   día 0 de esa curva (36.97% banda a → 30.61% banda d), en vez de una tasa plana ciega a
>   `avance_band`. Ese era el defecto real del parche: mismo 8.62% para todas las bandas.
> - **Un solo calendario, indexado por DÍA DE ENTRADA** (= vencimiento + 1), en vez de dos.
> - **4 clases de bug quedan imposibles por construcción:** bug 12 (`dia1_entrantes`), bug
>   14/17 (hueco de frontera de mes), bug 18 (índice corrido) y bug 20 (denominador de abril).
>
> **Backtest (4 meses):** abril **-12.6%**, mayo **-8.7%**, junio **-2.6%**, julio **-5.0%**
> — magnitud media **7.22%** contra 6.20% de la arquitectura anterior (con bug 20 corregido).
> **El error empeora ~1pp y se adoptó igual**, por el "Principio de interpretación del error"
> de `CLAUDE.md`: el cambio corrige quién entra al universo y cómo se mide. El parche plano
> **enmascaraba** el sesgo de "nuevos" por ser sistemáticamente generoso (sobreestimaba justo
> donde nuevos subestimaba); ahora los 4 meses subestiman con **signo constante**, que es una
> señal de negocio a explicar y no un error que cambia de signo según el mes.
>
> **META VIGENTE DE AGOSTO: S/16,257,325 → S/17,274,766 (+6.3%).** Casi todo el movimiento es
> el stock: con `dias_atraso_cuota` el stock al cierre de julio es **30.2% mayor**
> (S/5.81M vs. S/4.46M), consistente con la cobertura ya medida en Fase 1 (78.4% → 98.6%).
> El **real casi no se mueve** (S/11,600,930 vs. S/11,620,780 al 21-ago, -0.2%): es la misma
> realidad de negocio, medida sin partir la población en tres. **El avance al 21-ago pasa de
> +4.8% a -0.3%** (al 24-ago: -1.4%) — agosto viene en línea, no adelantado; el "+4.8%" era
> en buena parte un artefacto del reparto entre nuevos y fantasma.
>
> **Código nuevo:** `motor_unificado.py` (proyector compartido),
> `backtest_capital_asegurado_unificado.py` (4 meses en una corrida + series diarias en
> `datos_backtest_unificado/`), `meta_agosto_capital_asegurado.py` **v7**, curvas en
> `datos_capital_asegurado/curva_unificada_{stock,nuevos}_seg.csv`, 9 queries
> `tarea17_fase4_*.sql`, datos en `datos_tarea17_fase4/`. Los 4 scripts de backtest viejos
> quedan como referencia histórica. **Los 2 artifacts republicados** (URLs conservadas).
> Detalle completo en `BUGS.md` bug 16 (Fase 4) y bug 20.

> **PROMPT DE HANDOFF VIGENTE:** [`prompt_handoff_2026-09-02.txt`](prompt_handoff_2026-09-02.txt)
> — orden de lectura, dónde está el proyecto, qué está resuelto y no hay que re-probar, lo que
> sigue en orden, el **ciclo mensual** para fijar la meta del mes siguiente, y las trampas
> conocidas. *(`prompt_handoff_2026-08-26.txt` queda como registro: hablaba de "cerrar agosto" y
> del plan de 18e, los dos ya hechos.)*

> **LO QUE SIGUE (2026-09-01, `PENDIENTES.md` tarea 19):** (1) **republicar los 3 artifacts**
> desactualizados por el cierre de agosto y la meta de septiembre — lo único con fecha; (2)
> **explicar la caída de activación** (-0.46pp/mes) — está medida, no explicada, y es el frente
> principal: capacidad de gestión vs. composición de cartera; (3) **seguir septiembre** contra
> la meta de S/20,477,271, que es el primer test prospectivo limpio del proyecto y lleva el
> caveat de correr ~10% alta; (4) 18c (rodar la curva de stock) sigue sin resolver. El bloque
> de abajo es el estado de tarea 18 al 26-ago, que quedó cerrada salvo 18c.

> **LO QUE SIGUE (tarea 18, `PENDIENTES.md`):** (a) ✅ **CERRADA Y ADOPTADA** (W3);
> (b) ✅ **MEDIDA 2026-08-26** (diagnóstico, no ajuste — ver `analisis_sesgo_nuevos_18b.md`):
> el ~78% de la magnitud del sesgo de "nuevos" (5 de 6 meses medibles) es que `P_ENTRADA` se
> calibró por CONTEO de créditos pero se aplica sobre SOLES del calendario — la tasa real
> ponderada por soles corre 24-27% contra 21.99% fijo, r=-0.93 con el error. Además, febrero
> (único mes de 28 días) es el único mes donde stock también falla fuerte porque el modelo
> indexa "fin de mes" por día calendario (30/31) y un mes de 28 días nunca llega ahí — el 28-feb
> solo explica 79.3% del gap de stock del mes. La hipótesis de "tamaño del calendario" del
> handoff se descarta (r=+0.48, mucho más débil que la tasa real). Nada de esto se llevó a
> producción; (c) ✅ resuelta para la curva de nuevos (leak 0.10pp medido) — falta rodar la
> curva de **stock**, que sigue fija y hace optimista el nivel de error de ene-jun (y es
> además donde vive el mecanismo de febrero de arriba); (d) ✅ **REHECHO 2026-08-26** — artifact
> reescrito sobre motor v3, capa fantasma retirada de todo el texto, republicado en la misma
> URL; (e) ✅ **EJECUTADA Y ADOPTADA 2026-08-26 (continuación 2)** — las 4 fases del plan
> corridas en una sesión (tasa por soles, curvas de stock/nuevos en rebaje, backtest),
> refinadas con el mismo tratamiento de forma que (a)/(f)/(g) (ventana rodante, día de semana,
> quincena, cierre real en stock) y adoptadas en `SEGUIMIENTO.md` — `meta_agosto.py` no se
> tocó (mes en curso), la meta de septiembre migra al cerrar agosto. Ver `PENDIENTES.md` tarea
> 18e; (f) ✅ **CERRADA Y ADOPTADA** (el factor de quincena ES 18f); (g) ✅ **ADOPTADA
> PARCIALMENTE 2026-08-26** (motor v3, ver bloque de arriba y `analisis_tarea18g_cierre_real.md`):
> formalizó el reindex por cierre real de (b) contra el walk-forward de 7 meses. **Stock +
> factor de cierre: adoptado en producción** (mejora modesta y dirigida — febrero: err. stock
> -11.0%→-8.3%, corr. diaria 0.818→0.856 — no lo resuelve del todo). Nuevos reindexado casi no
> se mueve (el grupo fijo {30,31} ya capturaba la mayor
> parte de la señal). **Rodar además la ventana de stock (que resolvería (c)) EMPEORA las
> métricas diarias** — no sale gratis como en nuevos, stock es el componente de mayor varianza
> muestral; (c) queda abierta, necesita su propio enfoque, no se adoptó. El nuevos reindexado
> tampoco se adoptó (impacto marginal, no justifica el riesgo). La meta de agosto no se tocó.

> **2026-08-25 (continuación) — BUG 20, encontrado por el diagnóstico de Fase 4 y resuelto
> por construcción:** el calendario de fantasma de ABRIL excluía `entradas_reales` del
> denominador; ningún otro mes lo hacía y `P_FANTASMA` se calibraba sobre un denominador que
> NO las excluía — tasa y denominador de distinta definición, mismo patrón de bug 10.
> Calendario corregido: S/43,576,331 → **S/52,115,389** (+19.6%), validado contra la
> reconstrucción independiente de Fase 4 (S/51,809,606, 0.6% de diferencia explicada por la
> regla de exclusión de stock). **El abril de la arquitectura anterior pasa de -19.0% a
> -13.4%**, y deja de ser el outlier que parecía. Con el motor unificado el bug desaparece:
> ya no hay dos calendarios que mantener sincronizados.


> **2026-08-25 (continuación) — BUG 20 NUEVO, encontrado por el diagnóstico de Fase 4: el
> calendario de fantasma de ABRIL excluye `entradas_reales` del denominador; ningún otro mes
> lo hace y `P_FANTASMA` se calibra sobre un denominador que NO las excluye.** Tasa y
> denominador de distinta definición — mismo patrón de bug 10. Calendario corregido:
> S/43,576,331 → **S/52,115,389** (+19.6%), validado contra la reconstrucción independiente de
> Fase 4 (S/51,809,606, diferencia 0.6% explicada por la regla de exclusión de stock).
> **Impacto en el número oficial de abril: proyectado S/10,766,352 → S/11,502,103, error
> -19.0% → -13.4%.** NO corregido en `SEGUIMIENTO.md` todavía — decisión del usuario, y queda
> resuelto por construcción si se adopta Fase 4. Si NO se adopta, hay que aplicarlo igual.

> **2026-08-25 — TAREA 17 FASE 3 EJECUTADA: resultado inesperado, la activación instantánea
> de `P_FANTASMA` ya era correcta, NO hace falta una curva multi-día.** Calibrado con 2
> ventanas a pedido del usuario (12 y 6 meses, no la historia completa 2023-10-17+ del plan
> original — el portafolio de esa época es ~1000x más chico que el actual). Con la definición
> ampliada de "fantasma" (vía `dias_atraso_cuota`, no solo pagos exactamente 1 día tarde), la
> activación ponderada en el día 0 es **99.60%** (12m), 99.49%-100% por segmento (6m) — el
> día de semana del vencimiento y `avance_band` no cambian la forma. Lo que sí varía por día
> de semana es la TASA de entrada (semana 9.08%/9.36% vs. fin de semana 5.67%/6.31%,
> 12m/6m) — dirección opuesta al hallazgo de fin de semana de Fase 1, con mecanismo distinto
> (`dayslate` corre 7 días a la semana, a diferencia de la tabla de asignaciones). Tasa
> agregada nueva (8.617%/8.923%) casi idéntica a la actual (8.5524%). Se encontró y corrigió
> un bug propio en el camino (saldo de referencia mal anclado — ver bug 16, `BUGS.md`).
> **Sin cambios a producción todavía** — recomendación pendiente de decisión del usuario:
> actualizar la tasa (con o sin segmentar por día de semana), verificado con backtest antes
> de adoptar. Detalle completo en bug 16 (`BUGS.md`) y tarea 17 (`PENDIENTES.md`).

> **2026-08-24 (continuación 7) — DECISIÓN DEL USUARIO: la curva debe representar TODA la
> mora que ocurre, no solo la que el negocio gestiona. FASE 2 (montos) DE TAREA 17
> EJECUTADA Y CERRADA.** Resuelve la pregunta conceptual que dejó abierta Fase 1 — el
> universo correcto para calibrar de acá en adelante es `dias_atraso_cuota`. Verificado con
> 2 chequeos antes de aceptar: (1) un crédito que vence sábado y sigue sin pagar entra
> oficialmente como "nuevo" el lunes — confirmado 100% con 259 casos reales; (2) la forma de
> la curva sí difiere por día de semana del vencimiento — fin de semana paga ~2x más rápido
> en el día 1 desde la entrada (30.96% vs. 14.84%), porque sin gestión activa el sábado más
> créditos "se escapan" a mora pero pagan apenas los llaman el lunes (hipótesis del usuario,
> reemplaza la mía de rezago de procesamiento, descartada). **Implicación para Fase 3: día de
> semana del vencimiento pasa a ser segmentador de la curva.** También: corrección de wording
> ("días de gestión" → "días calendario", el modelo ya estaba bien, solo mal nombrado) y
> observación del usuario de que el segmentador `avance_band` (4 buckets) simplifica a 3
> (40-70% y 70%+ no se separan bien). **Fase 2 (soles):** cobertura del universo oficial sube
> de 75.9%→**97.8%** (julio) y 84.2%→**99.3%** (agosto) al usar `dias_atraso_cuota`; el hueco
> baja de S/4.22M→S/390K (julio) y S/2.37M→S/101K (agosto). En el camino se detectó y
> corrigió un bug propio (saldo de fin de mes en vez de saldo al momento de entrada),
> verificado 99.94% de coincidencia tras el fix. **Sin cambios a producción todavía** —
> siguiente paso es Fase 3 (curva real, reemplaza `P_FANTASMA` plano). Detalle completo en
> bug 16 (`BUGS.md`) y tarea 17 (`PENDIENTES.md`).

> **2026-08-24 (continuación 6) — TAREA 17 FASE 1 (cantidad) EJECUTADA Y CERRADA: el
> mecanismo horario propuesto por el usuario se confirma (~97% de reducción del punto ciego
> de `dayslate`), pero aparece un mecanismo HERMANO no anticipado, más grande — el fin de
> semana.** `dts_asignaciones_gestiones_cobranza` no tiene NINGUNA fila sábado/domingo — el
> negocio asigna de lunes a viernes solamente. `dias_atraso_cuota`, al reconstruir día por
> día, detecta episodios de mora reales pero breves que nacen y se resuelven DENTRO de un fin
> de semana, invisibles para la asignación semanal-hábil — verificado en 4 subpoblaciones
> (91-100% de coincidencia). **Cobertura del universo oficial TEMPRANA: 70.4%→96.3% (julio),
> 78.4%→98.6% (agosto)** al cambiar de `dayslate` a `dias_atraso_cuota`. El punto ciego
> específico baja de 3,130→87 (julio) y 2,093→63 (agosto). Queda un residual sin forzar
> explicación (150 créditos, <1% del universo, patrón mixto) y una pregunta conceptual
> abierta para Fase 3: si `dias_atraso_cuota` ve mora que el negocio nunca llega a gestionar
> (por su propio ciclo semanal), ¿la curva debe representar TODA la mora o solo la
> gestionable? **Sin cambios a producción todavía** (Fase 1 es solo cantidad/créditos, no
> montos) — Fase 2 (soles) es el siguiente paso, no ejecutada. Queries nuevas copiadas al
> repo (a diferencia de bug 16 original, que se perdió en scratchpad):
> `tarea17_universo_dias_atraso_cuota.sql`, `tarea17_fase1_mecanismo.sql`,
> `datos_tarea17_universo/`. Detalle completo en bug 16 (`BUGS.md`) y tarea 17
> (`PENDIENTES.md`).

> **2026-08-24 (continuación) — BUG 18 CORREGIDO Y DESPLEGADO.** Índice de la curva de
> nuevos cambiado a `dias_desde_entrada = d - dd - 1` en los 4 backtests y en la meta de
> agosto; capa fantasma intacta (verificado: stock y fantasma idénticos al céntimo en los 4
> meses — en `_junio.py` y `meta_agosto_*` hubo que desacoplar el guard que fantasma
> compartía con la curva). Resultados nuevos: abril **-19.2%**, mayo **-6.8%**, junio
> **+1.6%**, julio **-3.3%** — exactamente los pre-medidos. **Meta vigente de agosto:
> S/16,410,194 → S/16,211,015** (-1.2%); el avance al 21-ago pasa de +2.6% a **+5.1%** sobre
> lo proyectado al mismo día. `SEGUIMIENTO.md`, `ESTADO.md`, `BUGS.md` (bug 18 cerrado),
> `PENDIENTES.md` (tarea 13 cerrada) y los 2 artifacts actualizados.
> **Lo que esto deja abierto — y es el punto:** sin el bug compensando, el sesgo de "nuevos"
> queda expuesto en su tamaño real (**-27.3% abr, -20.1% may, -8.0% jun, -19.2% jul**,
> subestima en los 4 sin excepción). Eso **se explica** (volumen/mix/gestión — ver
> `analisis_volumen_efectividad_agosto.md` y tarea 9), no se ajusta con una constante.

> **2026-08-24 (continuación 2) — TAREA 14 CERRADA: los 302 créditos sin asignación (bug 19)
> se explican con datos, y son dos mecanismos distintos.** Hipótesis del usuario (pagos que
> resuelven el crédito antes de que el proceso de asignación del día los alcance),
> verificada por separado en stock y nuevos:
> - **~69 créditos (50 stock + 19 nuevos, 22.8%) confirman la hipótesis, limpio.** El stock
>   pagó el **01-ago** (día 1 del mes) sin excepción; los 19 nuevos con salida observada
>   salieron de mora en exactamente 1 día el **100%** de las veces (vs. 37.6% de baseline).
> - **232 créditos (77.2% del total) son OTRA cosa — censura por el corte de fecha del
>   propio ejercicio de validación**, no un hallazgo de negocio: entraron en mora el
>   **23-ago**, el último día de la ventana de asignaciones usada, y simplemente no tuvieron
>   tiempo de aparecer todavía.
> No cambia la lectura de bug 19 (el hueco del 21.6% y la contaminación asimétrica
> 15.6%/5.8% siguen de pie). Detalle y queries en bug 19 (`BUGS.md`) y
> `tarea14_no_aparece_asignaciones.sql`.

> **2026-08-24 (continuación 3) — TAREAS 15/16 MEDIDAS con julio 2026 (único mes cerrado con
> asignaciones completas): el gap real por componente es grande, pero el efecto agregado es
> chico.** ESPECIALIZADA/RECOVERY activa capital muchísimo menos que TEMPRANA gestionado —
> stock 9.6% vs. 64.7% (-55.1pp), nuevos 11.6% vs. 73.0% (-61.4pp), gap con sentido de
> negocio (son los casos que no respondieron a gestión temprana). **Pero en el agregado
> ("todos" vs. "solo TEMPRANA") el movimiento es chico** — stock 64.6% vs. 64.7% (-0.1pp),
> nuevos 71.5% vs. 73.0% (-1.5pp) — porque ESPECIALIZADA/RECOVERY es poco volumen (6.5%
> stock, 0.7% nuevos) y su arrastre se compensa con otros buckets. **Recomendación (no
> decisión, sigue siendo del usuario): no tocar la calibración de producción por esto ahora**
> (mismo criterio que tarea 10, impacto chico) — documentar el gap real y esperar a que
> importe en la práctica (ej. si el volumen de escalados crece). Detalle completo, el bucket
> residual sin explicar y la nota sobre grupo control (no apareció en esta partición de
> julio) en bug 19 (`BUGS.md`) y `tarea15_16_sesgo_gestionado_julio.sql`.

> **2026-08-24 (continuación 4) — VALIDACIÓN DEL UNIVERSO EN CAPITAL (soles, no solo
> créditos), julio Y agosto, a pedido del usuario.** Pregunta distinta de tareas 14/15/16:
> ¿la lógica con la que reconstruimos el universo en meses históricos (sin tabla de
> asignaciones) devuelve el mismo CAPITAL que la tabla formal, en un mes donde sí la
> tenemos? **Resultado: nuestro universo captura 87.6% (julio) / 89.1% (agosto) del capital
> oficial TEMPRANA** — mejor cobertura en soles que en créditos (80.7%/83.6%), porque lo que
> falta son créditos de saldo relativamente chico. **El hueco no es nuevo ni misterioso: es
> 95-100% el mismo bug 9 ya documentado** (punto ciego de `dayslate`) + reenganches
> (exclusión correcta). La capa fantasma ya suma esta población aparte — el hueco no es
> "capital perdido del modelo", es capital modelado con un mecanismo distinto (tasa plana,
> no curva). **Lo que sigue sin resolver** (punto original de tarea 15): la curva de
> "nuevos" se calibra solo sobre el 88% dayslate-visible — si esa población tiene una FORMA
> de activación distinta, no solo un nivel distinto, eso no se captura con una tasa plana.
> Se corrigió también un gap real en la query V1 original de bug 19 (`saldo_nuestro` para
> "solo oficial" salía en cero por construcción — nunca se supo cuántos soles representaba
> el hueco). Detalle completo, tabla por categoría y casos individuales (23,502 filas con
> `id_ihfintech_loan` completo) en bug 19 (`BUGS.md`), `validacion_universo_capital_julio_
> agosto.sql` y `datos_validacion_universo_capital/`.

> **2026-08-24 (continuación 5) — REPLANTEO: el hueco de bug 9 tiene una explicación
> MECÁNICA concreta (horario), y esto REVIVE bug 16. PLANIFICADO en 4 fases, NADA ejecutado
> todavía — es el primer paso de la sesión siguiente.** El usuario propuso el mecanismo: el
> snapshot de `dts_mambu_loans_hist` corre ~10pm; un crédito que entra en mora
> (vencimiento+1) y paga esa misma tarde (después de las 9am, cuando ya se armó la
> asignación del día, pero antes de las 10pm) queda asignado a TEMPRANA en la tabla oficial
> pero invisible para `dayslate`. Verificado a nivel de caso: crédito
> `1f49097f-3bb7-4886-8a22-7ca10a5f5704`, cuota vencida 2026-07-07, pagada
> **2026-07-08 12:39:41** — encaja exacto. **3 correcciones del usuario al plan, ya
> incorporadas en tarea 17 (`PENDIENTES.md`) y en la actualización de bug 16 (`BUGS.md`):**
> (1) mirar solo la cuota VIGENTE de cada crédito (usar `dias_atraso_cuota`, que ya resuelve
> eso, no `dts_cobranza_creditos_cuotas` directo); (2) el objetivo es identificar y explicar
> diferencias, **no reducirlas** — mismo principio de `CLAUDE.md` aplicado a la
> reconciliación de universo; (3) el propósito real es validar si `dayslate` es ciego a esta
> población en **toda la historia de calibración**, no solo julio/agosto — esos meses son
> el banco de pruebas porque son los únicos con tabla de asignaciones. **Plan en 4 fases:**
> cantidad (créditos) → montos (soles) → curva real para reemplazar `P_FANTASMA` (tasa
> plana, tarea 7/bug 14) → evaluar recalibrar toda la producción con `dias_atraso_cuota`.
> Detalle completo en tarea 17 (`PENDIENTES.md`) y bug 16 (`BUGS.md`, actualización).

> **2026-08-24 — DOS HALLAZGOS ESTRUCTURALES a partir de un punto conceptual del usuario:
> el índice de la curva de nuevos está corrido 1 día (bug 18, **ya corregido — ver bloque
> de arriba**) y el universo de calibración no coincide con las reglas de ejecución del

> **2026-08-24 — DOS HALLAZGOS ESTRUCTURALES a partir de un punto conceptual del usuario:
> el índice de la curva de nuevos está corrido 1 día (bug 18, **ya corregido — ver bloque
> de arriba**) y el universo de calibración no coincide con las reglas de ejecución del
> negocio (bug 19, sin corregir).**
>
> **El punto de partida (usuario):** *"la fecha de vencimiento es el último día que el
> cliente puede pagar sin entrar en mora — entra en mora si no paga ese día, sino
> después"*. De ahí: **entrada en mora = vencimiento + 1**, y por eso el día 1 del mes solo
> puede tener antiguos (ya era bug 12, aplicado en Enfoque alfa).
>
> 1. **Bug 18 — índice de la curva corrido 1 día, VERIFICADO con datos.** El gap
>    vencimiento→`dayslate`=1 es exactamente 1 día en el **99.99%** de los casos
>    (7,144/7,145, julio 2026). La curva se calibra desde `fecha_entrada` (día 1 de la curva
>    = vencimiento+2) pero los proyectores la indexan desde `fechavencimiento` — aplican
>    `curva[k]` donde corresponde `curva[k−1]`. Impacto medido en los 4 meses: abril
>    -17.6%→**-19.2%**, mayo -4.4%→**-6.8%**, junio +2.65%→**+1.6%**, julio -0.2%→**-3.3%**.
>    **Corregirlo EMPEORA el error agregado y aun así hay que corregirlo** — estaba
>    compensando el sesgo ya conocido de que "nuevos" subestima. La capa fantasma NO está
>    afectada (no usa curva).
>    **Hipótesis descartada con datos en el camino:** la tasa `13.38%` NO tiene el mismo
>    problema de frontera de mes — recalibrada emparejando por fecha exacta da **13.5688%**
>    vs. 13.4488% del criterio original, solo +0.9% relativo.
> 2. **Bug 19 — el universo de calibración no cuadra con la ejecución real.** Ejercicio
>    diseñado por el usuario: reconstruir agosto con el método histórico **sin mirar la tabla
>    de asignaciones** y recién después cruzarlo contra la ejecución real (corte 23-ago, vía
>    `aux02`). Resultado: nuestro universo 8,385 créditos vs. oficial TEMPRANA 10,035 —
>    **falta el 21.6%** que el negocio sí gestiona (2,093 punto ciego `dayslate` + 76
>    reenganches) y **sobra población que el negocio NO gestiona, de forma asimétrica**:
>    stock **15.6%** no gestionado vs. nuevos **5.8%**. Queries reproducibles en
>    `validacion_universo_ejecucion.sql` (V0/V1/V2).
>    **Acotado por el usuario:** el grupo control solo existió en julio y parte de agosto
>    2026 → **NO contamina las curvas históricas** (calibradas `202504`-`202606`). Quedan
>    como incoherencias estructurales reales: el punto ciego de `dayslate` (~21%, la curva
>    está calibrada sobre una población sin los mejores pagadores) y los escalados a
>    ESPECIALIZADA/RECOVERY (6.5% del stock, sí existen en todo el histórico).
> 3. **Principio nuevo en `CLAUDE.md`, aportado por el usuario:** *"la proyección ES la meta
>    del mes; el error mide si la ejecución va de acuerdo al histórico esperado — las
>    diferencias se explican, no se huye de ellas"*. Nunca ajustar constantes/índices para
>    reducir el error del backtest; sí corregir universo y reglas aunque el error suba.
>
> **Plan acordado para la sesión siguiente** (detalle en `PENDIENTES.md` tareas 13-16 y en
> "Prompt de continuación" abajo): (1) corregir bug 18 — es error puro y toca la meta
> vigente; (2) investigar los 302 créditos sin asignación; (3) recién ahí decidir sobre las
> incoherencias de universo, que requieren decisión del usuario sobre qué debe representar
> la curva.

> **2026-08-23 (continuación, sesión nueva) — commit del trabajo pendiente, caveat de
> `grupo_control` resuelto, backtest extendido a 4 meses (abril agregado).** A pedido del
> usuario: (1) se commiteó todo lo acumulado desde `43ad543` (el bloque completo descrito
> abajo, "2026-08-22/23" en adelante) — commit `60390dc`. (2) El usuario confirmó que
> `grupo_control` es **aleatorización estratificada por riesgo y monto** (no regla de
> negocio) — resuelve el caveat de causalidad abierto en `analisis_volumen_efectividad_
> agosto.md` y bug 16 de `BUGS.md`; la conclusión de esa sección ("el exceso es volumen, no
> efectividad de gestión") queda con soporte causal, no solo correlacional. (3) Abril 2026
> agregado como **cuarto mes cerrado** del backtest de capital asegurado
> (`backtest_capital_asegurado_abril.py`, `enfoque_capital_asegurado_backtest_abril.sql`):
> error **-17.6%** (stock +7.9%, nuevos -24.1%, fantasma -18.9%) — el más grande de los 4
> meses. Con los 4 (abril -17.6%, mayo -4.4%, junio +2.65%, julio -0.2%), **"nuevos"
> subestima en los 4 sin excepción** — señal cada vez más consistente con sesgo real en
> `P_NO_PAGA_DIA0=13.38%`, no solo varianza. A diferencia de mayo/julio, esta vez la query
> del calendario de fantasma frontier-adjusted (bug 17) quedó copiada al repo desde el
> inicio, no solo en el scratchpad de la sesión. Ver `SEGUIMIENTO.md` (fila de abril) y
> `PENDIENTES.md` tarea 9 para el detalle completo. **Pendiente que deja esto:** confirmar
> si marzo 2026 sostiene la magnitud de abril o si es un outlier puntual (abril tiene signo
> distinto a mayo/junio/julio en fantasma y stock, no solo en magnitud); actualizar el
> artifact [📈 Proyectado vs. Real](https://claude.ai/code/artifact/f80d3761-732c-483b-99ad-d85c95c896aa)
> con la tabla ampliada a 4 meses (todavía no se tocó). Ítem 3 original (reestructurar
> `curvas_matriz_alfa.html`) sigue pendiente de las observaciones del usuario.

> **2026-08-22/23 (continuación) — 3 artifacts nuevos/reconstruidos, backtest extendido a 3
> meses, número oficial de julio corregido, tarea 10 cerrada.** A pedido del usuario, en
> orden:
> 1. **Artifact [🧮 Cómo se calcula 13.38%](https://claude.ai/code/artifact/8f7ba3ea-de3e-4bdb-84dd-9105eda2a637):**
>    reconstruye `P_NO_PAGA_DIA0` paso a paso (embudo elegibles/entradas, 2 créditos reales,
>    desglose de 10 meses) más, agregado después, **la curva diaria de 365 días** (pedido
>    explícito del usuario) — reveló un patrón semanal limpio (lunes sin cuotas vencidas,
>    domingo se corre a lunes; martes absorbe el fin de semana, 2-6× el volumen normal).
>    Verificación de robustez: el deduplicado de bug 11 mueve la tasa +0.07pp (13.38%→13.45%,
>    nada), y ventanas de 6/10/12 meses dan 13.19%/13.45%/13.38% — la tasa no está
>    desactualizada.
> 2. **Extensión del backtest a mayo 2026** (tercer mes cerrado) — error -4.4% (stock -0.8%,
>    nuevos -14.9%, fantasma +7.4%). Al reconstruirlo se encontró y corrigió un bug propio
>    (el calendario de fantasma necesita su propio rango frontier-adjusted, no el mismo que
>    "nuevos" — ver bug 17 en `BUGS.md`) que también reveló que **el número oficial de julio
>    estaba mal** (`jul_calendario.csv`, un archivo huérfano, corría 7.9% alto) — el usuario
>    confirmó adoptar el número reconstruido: **julio pasa de +2.17% a -0.2%**
>    (stock -1.9%, nuevos -12.2%, fantasma +15.4%). Con los 3 meses, **"nuevos" subestima
>    sin excepción** (mayo/junio/julio), consistente con el hallazgo de volumen de agosto.
> 3. **Tarea 10 (`PENDIENTES.md`) cerrada:** curvas recalibradas excluyendo estrictamente
>    mayo/junio/julio de su propia calibración — movimiento de solo 0.15-0.2pp en los 3
>    meses, no se adopta (impacto no lo justifica), pero confirma que el modelo no depende
>    de la fuga.
> 4. **Artifact [📈 Proyectado vs. Real](https://claude.ai/code/artifact/f80d3761-732c-483b-99ad-d85c95c896aa):**
>    explica el mecanismo de 3 motores (stock+nuevos+fantasma) con julio y mayo día a día,
>    la tabla de los 3 meses, y la prueba de robustez de las curvas.
> 5. **Tarea 2 (`PENDIENTES.md`) cerrada — `capital_asegurado.html` reconstruido por
>    completo**, no un simple refresco (el archivo predataba bug 12 Y capa fantasma): curvas
>    actuales, backtest de 3 meses, avance en vivo de agosto (corte 21-ago, +2.7%) y
>    segmentado, 5 créditos de ejemplo nuevos (agosto real). URL vieja ya no existía (mismo
>    patrón que `curvas_matriz_alfa.html`) — republicado en
>    [🔒 Capital asegurado](https://claude.ai/code/artifact/d4140b13-4017-4313-b140-7d8f6356d5d7).
>
> **Pendientes que deja esta sesión** (detalle completo en "Prompt de continuación" abajo):
> extender el backtest más allá de 3 meses (tarea 9, `PENDIENTES.md` — el usuario pidió
> explícitamente seguir corriendo backtest); explicar la causa de fondo de por qué
> `jul_calendario.csv` corría alto (pista sin confirmar: reenganches con saldo stale); ítem 1
> original (reestructurar `curvas_matriz_alfa.html`) sigue sin tocar.

> **2026-08-22 (continuación, sesión nueva) — volumen vs. efectividad (pendiente de bug 16)
> ejecutado: el exceso Real>Proyectado de agosto es volumen, no efectividad de gestión.**
> A pedido del usuario, se comparó proyectado-a-la-fecha vs. real-a-la-fecha (mismo corte,
> 21-ago, no un mes cerrado), desagregado por segmento, y se corrió la prueba pendiente de
> bug 16: tasa de activación de `grupo_control` (no gestionado) vs. gestionado, mismo corte.
> Total: **+2.61%** (stock +1.54%, nuevos +24.21%, fantasma −19.78%, este último parcialmente
> timing — verificado, no un hueco real). Descompuesto el exceso de "nuevos" en volumen
> (+26.3% en soles / +8.5% en # créditos, el capital que entra en mora supera lo que
> `P_NO_PAGA_DIA0=13.38%` asume) vs. tasa de activación condicional (real **levemente por
> DEBAJO** del modelo, −1.1pp, no por encima). Grupo control vs. gestionado: stock (muestra
> grande) sin diferencia (64.8% vs. 65.1%); nuevos con control activando MÁS que gestionado
> (94.0% vs. 69.3%, pero n=50 en control, no concluyente). **Conclusión: no hay evidencia de
> que una mejora real de efectividad de cobranza explique el error del modelo — es volumen.**
> Caveat sin resolver: no se confirmó si `grupo_control` es asignación aleatoria o regla de
> negocio. Ver `analisis_volumen_efectividad_agosto.md`/`.sql` para el detalle completo y
> bug 16 en `BUGS.md` para el cierre del pendiente. `meta_agosto_capital_asegurado.py`
> refrescado a v5 (corte 21-ago) en el mismo paso — ver "La meta vigente" abajo. **Queda
> pendiente de esta sesión:** ítem 1 del pedido original (reestructurar
> `curvas_matriz_alfa.html`) — el usuario prefirió describir las observaciones en texto,
> todavía no las dio.

> **2026-08-22 — investigación de `dias_atraso_cuota` (`dts_cobranza_creditos_calendario_
> diario`) como reemplazo de `dayslate`, resultado MIXTO, NO adoptado en producción.** A
> pedido del usuario, se probó reconstruir el universo de mora "desde el origen" (sin el
> parche aditivo de capa fantasma) usando una tabla nueva que reconstruye día a día los
> días de atraso por crédito. Cierra ~83% del hueco de bug 9 al reconciliar contra
> `vw_seguimiento_diario_cohorte_tramo` (S/5.1M→S/854K sin capturar, de los cuales 89% es
> la exclusión deliberada de reenganches, no un hueco nuevo). Pero el backtest completo
> (curva + tasa recalibradas, primera vez excluyendo ambos meses de prueba) da error mixto:
> junio +0.93% (mejora vs. +2.65% actual), julio +9.71% (empeora vs. +2.17% actual). **Sin
> cambios a la meta vigente ni a la metodología de producción** — ver bug 16 en `BUGS.md`
> para el detalle completo y los pendientes (extender backtest, revisar volatilidad del
> componente stock, probar si el error refleja mejora real de cobranza vía `grupo_control`).
> Se agregó un principio nuevo a `CLAUDE.md` ("Principio de universo"): siempre cuadrar el
> universo histórico contra una fuente formal disponible antes de confiar en curvas propias.

> **2026-08-21 (continuación, 4ta vuelta) — `homologacion_tipo_mora_gestiones.sql` (bug
> 13) re-verificado con `aux02`, bajo impacto CONFIRMADO (no solo esperado). Los 3 archivos
> del proyecto que cruzan contra `dts_asignaciones_gestiones_cobranza` quedan corregidos —
> no queda ningún uso del crosswalk `dni`+`producto` viejo en el repo.** Re-corrido Q1/Q2/Q3
> con `aux02`: el acuerdo del día representativo (10-ago) pasa de 98.52% a **98.49%**
> (897+929=1,826/1,854 vs. 917+947=1,864/1,892 antes) — prácticamente idéntico, y **los
> mismos 28 casos exactos** de desacuerdo (0 en la dirección opuesta, igual que antes). La
> población matcheada baja levemente (-2%) — `aux02` a veces referencia un eslabón anterior
> de una cadena de reenganche en vez del vigente, diferencia menor que no cambia ninguna
> conclusión de bug 13. Ver bug 15 en `BUGS.md` para el detalle completo.

> **2026-08-21 (continuación, 3ra vuelta) — desplegado el fix de `aux02` (bug 15) a
> `avance_cobranza_fase.sql`, tarea 1 de `PENDIENTES.md` CERRADA.** A pedido del usuario,
> se re-corrió `avance_cobranza_fase.sql` con 3 fixes juntos: bug 15 (`aux02` en vez del
> crosswalk `dni`+`producto` — cohorte crece de 8,303 a 8,614 créditos, +3.7%, concentrado
> en TEMPRANA), bug 12 (día 1 de julio = antiguo/stock, no nuevo — nunca se había aplicado
> a este archivo; "nuevo" baja de 1,258 a 571 créditos, la mayoría del bucket viejo eran
> entrantes de día 1 mal clasificados) y bug 11 (dedup, exigido por `CLAUDE.md` para
> cualquier `row_number()`/`lag()` nuevo sobre `dts_mambu_loans_hist`, este archivo tampoco
> lo tenía). Verificado: la tasa `13.38%`/`P_FANTASMA` y las curvas de maduración **no se
> ven afectadas** por ninguno de estos hallazgos — se calibran exclusivamente contra
> `dts_mambu_loans_hist`/`dts_cobranza_creditos_cuotas`, sin ninguna dependencia de
> `dts_asignaciones_gestiones_cobranza` (confirmado con grep en los archivos de
> calibración/backtest/meta, 0 referencias). Con los 3 fixes, la lectura de avance de
> Temprana cambia de "atrasada" a "adelantada" en el segmento nuevo (+6.6pp vs. -4.3pp
> antes) — es un cambio de clasificación, no una señal nueva de que el ritmo de pago real
> cambió. Especializada/Recovery casi no se movieron (tienen poco saldo dentro de mora
> 1-30, donde pegan estos fixes). Sin impacto en la meta vigente de agosto. Ver
> `avance_cobranza_fase.md` para el detalle completo y la tabla de resultados actualizada.
> **Queda pendiente, menor prioridad:** revisar `homologacion_tipo_mora_gestiones.sql`
> (bug 13) con el mismo fix — impacto esperado bajo (ya daba 98.5% de acuerdo).

> **2026-08-21 (continuación, 2da vuelta) — Q7/Q8 de la reconciliación TEMPRANA
> verificadas como SQL ejecutable real, los 2 huecos de "solo nuestro" investigados, y
> hallazgo mayor de metodología: `dts_asignaciones_gestiones_cobranza` SÍ tiene
> `id_ihfintech_loan` directo (columna `aux02`) — corregido y aplicado.** A pedido
> explícito del usuario, se relanzó el cálculo desde cero contra Athena (sin confiar en el
> CSV guardado): Q7/Q8 nunca habían quedado como SQL real en el repo (solo pseudocódigo) —
> re-corridas, dan **3,265/3,265 y 1,246/1,246 filas idénticas** al CSV ya commiteado a
> nivel crédito — sin no-determinismo de bug 11, sin drift de datos. Al investigar "Sin
> asignar" (367 créditos), se encontró primero un bug de matching (crosswalk
> `dni`+`producto` con filtro `status='ACTIVE'` demasiado estricto) y luego, señalado por
> el usuario, algo más grande: la tabla **SÍ tiene el ID de crédito directo** en una
> columna sin nombre descriptivo (`aux02`) — verificado con Athena (99.97% de match real,
> mejor que el ~96.5% del crosswalk que el proyecto venía usando desde bug 13). **Corregido
> y aplicado en el mismo día:** `FUENTES_DATOS.md`, `reconciliacion_temprana.sql` (Q11/Q12
> reemplazan a Q6/Q8) y el CSV `solo_nuestro_motivo_julio.csv` regenerado — números
> finales: Grupo de control 1,017 (antes 779), Sin asignar 120 (antes 367), Doble producto
> en otra fase 65 (antes 58), Escalado fase fija 36 (igual), Revisar 8 (antes 6, ese motivo
> resultó ser además un artefacto de anclaje de fecha, no un hueco real — no relacionado al
> fix de `aux02`). Con esto, **TEMPRANA queda completamente cerrada**. **Pendiente, fuera
> de esta pasada:** aplicar el mismo fix de `aux02` en `avance_cobranza_fase.sql` (ya
> pendiente por bug 12) y revisar `homologacion_tipo_mora_gestiones.sql` (bug 13, bajo
> impacto esperado). Sin cambios a producción de la meta vigente de agosto. Ver bug 15 en
> `BUGS.md` y `reconciliacion_vw_seguimiento_temprana.md` pendiente 4 para el detalle
> completo, y `reconciliacion_temprana.sql` Q7-Q12 para las queries reales.

> **2026-08-21 (continuación) — cobertura de agosto de la capa fantasma: hipótesis de
> timing confirmada, no hay hueco nuevo.** El 81.8% de cobertura (vs. 99.7% julio,
> `reconciliacion_agosto.sql` Q3) se desagregó por `installmentstate` (Q4): **98.3% de
> los 412 no cubiertos todavía no pagan su cuota** (timing de mitad de mes, julio ya
> tiene todos los desenlaces resueltos y agosto no) — solo 1.7% (7 créditos, S/6,704) es
> un hueco real, volumen despreciable. Sin cambios a producción (no bloqueante). Ver bug
> 14 en `BUGS.md` y `reconciliacion_vw_seguimiento_temprana.md` pendiente 2.

> **2026-08-20 — "capa fantasma" diseñada, validada con backtest en 2 meses cerrados, y
> ADOPTADA en producción (a pedido explícito del usuario):** el punto ciego de `dayslate`
> (bug 9) es 99.5% el mecanismo ya conocido, no uno nuevo (paso 1). Se diseñó una
> corrección quirúrgica (opción (a) completa, solo Enfoque alfa, no toca `13.38%` ni la
> curva existente — tasa nueva e independiente `P_FANTASMA=8.4534%`) y el backtest mostró
> mejora consistente en los 2 meses cerrados disponibles: **error total -4.4%→+0.7% en
> junio, -4.31%→+0.12% en julio** (esto último con un signo que estaba mal en
> `SEGUIMIENTO.md`, ya corregido). Aplicado a `enfoque_capital_asegurado.sql`/
> `_backtest.sql`, `backtest_capital_asegurado_junio.py`, `meta_agosto_capital_asegurado.py`
> y `SEGUIMIENTO.md` — ver bug 14 en `BUGS.md` y `reconciliacion_vw_seguimiento_
> temprana.md` ("Paso 2/3 — resultado") para el detalle completo. La meta de agosto
> cambia de forma material — ver "La meta vigente" abajo.

> **2026-08-20 (mismo día) — bug 11 (filas duplicadas) validado y aplicado a Enfoque
> alfa:** la regla mejorada de dedup (saldo≠0 antes de `lastmodifieddate`) se validó
> contra los 687 casos conflictivos completos de la historia (no solo la muestra de 16) —
> 100% de las referencias no-ambiguas disponibles confirman el saldo no-cero. Aplicada a
> `enfoque_capital_asegurado.sql`/`_backtest.sql`/`cierre_julio.sql`. Backtest re-corrido:
> junio sube de +0.7% a **+2.2%** (nuevos -8.6%→-5.8%); julio no se movió (0 filas
> duplicadas relevantes en su ventana). Ver bug 11 en `BUGS.md` y `SEGUIMIENTO.md`. La meta
> de agosto (curvas Q1/Q2) se movió <1pp — no se recalculó (bajo impacto confirmado).

> **2026-08-20 (mismo día) — reconciliación TEMPRANA CERRADA, los 5 pendientes
> resueltos:** los pendientes 2-5 de `reconciliacion_vw_seguimiento_temprana.md` quedaron
> resueltos: (b) el ~27% de punto ciego no repite igual en el agregado de agosto a mitad de
> mes (19.1% al corte 20-ago) pero sí por cohorte (nuevos: 30.0%, mayor que julio) — hay
> que re-medir cuando agosto cierre. Reenganches (313 créditos) quedan documentados como
> diferencia de alcance deliberada (decidido con el usuario). El pendiente 1 (capa fantasma
> a nivel crédito) encontró que solo cubría 90.7% directo (no 100%) por un hueco de
> frontera de mes — **fix adoptado en producción**: cobertura 90.7%→99.7%, y la tasa
> `P_FANTASMA` se recalibró junto con el fix (8.4534%→8.5524%, misma definición de
> "periodo" en tasa y calendario). Backtest final: junio +2.2%→+2.65%, julio
> +0.12%→+2.17% (ambos buenos números, motivo del alza: dilución por solapamiento con
> otros eventos de mora, no un error) — ver bug 14 en `BUGS.md` para el detalle completo.

> **2026-08-19 — reconciliación contra vista oficial externa, punto ciego de `dayslate`
> cuantificado en ~27%:** ver bug 14 en `BUGS.md` y el plan de trabajo en
> `reconciliacion_vw_seguimiento_temprana.md`. Nuestra población de mora 1-30 cuadra casi
> exacto con la oficial (`vw_seguimiento_diario_cohorte_tramo`) donde ambas coinciden — el
> gap es de cobertura, no de cálculo.

> **2026-08-18 — homologación con `gestiones_cobranzas` + julio cerrado + meta de agosto:**
> ver bug 13 en `BUGS.md` (homologación de `tipo_mora`) y `SEGUIMIENTO.md` (cierre de julio,
> ambos enfoques). `dts_asignaciones_cobranza` quedó congelada desde 2026-07-10 — repuntado
> a `dts_asignaciones_gestiones_cobranza` en `avance_cobranza_fase.sql`/`FUENTES_DATOS.md`.
> El repo había estado ~1 mes sin actividad (último commit antes de hoy: `b0b5f73`,
> 2026-07-15) — ya resuelto: julio cerrado y agosto con meta + tracking en vivo (ver "La
> meta vigente" abajo). **Sigue pendiente:** re-correr `avance_cobranza_fase.md` con la
> definición corregida (bug 12, tarea 1 de `PENDIENTES.md`) — no se tocó en este cierre.

> **2026-07-15 — recorte de alcance a 2 enfoques:** a pedido explícito del usuario, el
> proyecto ahora solo mantiene el enfoque acumulado/oficial (rebaje, capital reducido) y
> el enfoque alfa (capital asegurado). "Reinicio del reloj" y "salida de mora" (beta) se
> descontinuaron y sus archivos se eliminaron del repo — ver `DECISIONES.md`. **Para
> completar lo pendiente de los 2 enfoques vigentes, ver [`PENDIENTES.md`](PENDIENTES.md)
> — es el documento de handoff, pensado para retomar sin releer todo este archivo.**

## La meta vigente

> **Desde 2026-07-13, la meta principal reportada es capital asegurado (Enfoque alfa)**,
> a pedido explícito del usuario — no el recupero en soles. El recupero oficial se sigue
> calculando y trackeando (sigue siendo válido, con su propio backtest +5.4%), pero ya no
> es el número que lidera esta sección. Ver `enfoque_capital_asegurado.md`.

> **2026-07-14 — corrección de definición antiguos/nuevos (bug 12, ver `BUGS.md`):** un
> crédito que entra en mora el DÍA 1 de un mes viene siempre de una cuota vencida el
> ÚLTIMO DÍA DEL MES ANTERIOR — es antiguo, no nuevo. Se corrigió en curvas y backtest.
> `avance_cobranza_fase.md` (el análisis por fase) **todavía no** se re-corrió con la
> definición nueva — pendiente (tarea 1, `PENDIENTES.md`).

> **2026-08-18 — julio cerrado, meta vigente pasa a agosto:** ver `SEGUIMIENTO.md` para el
> detalle de ambos cierres. Julio quedó con **+4.7% de error** en capital asegurado (stock
> +1.0%, nuevos +6.3%) y **+17.6%** en recupero oficial (stock +2.0%, nuevos +22.5% — el
> error más alto medido hasta ahora en este enfoque, ver nota de cautela abajo). Fuente:
> `cierre_julio.sql`.

**Noviembre 2026 — META VIGENTE, motor v2 (fijada el 9-nov con los insumos del 1-nov).** Capital asegurado
**S/17,084,804** (stock S/3,391,839 + nuevos S/13,692,965; tasa anclada 20.33%, ventana [202510, 202609]) y recupero
oficial **S/3,210,129** (stock S/781,444 + nuevos S/2,428,685). `python meta_v2.py 202611
datos_tarea25/insumos_noviembre.csv`; serie en `datos_tarea25/meta_v2_202611.csv`. Stock validado contra la asignación
del 2-nov (el 1-nov fue domingo; `tarea25_stock_noviembre_vs_asignacion.sql`). Seguimiento: `tarea25_real_v2.sql` +
`seguimiento_v2.py 202611`; al 8-nov, 0.947 (`SEGUIMIENTO.md`; artifact 📍 Meta de noviembre).

**Octubre 2026 — CERRADA el 9-nov: alfa +1.7% (real S/18,981,532), recupero +9.2% (real S/3,447,496). Motor v2
(fijada el 1-oct).** Capital asegurado **S/19,309,495** (stock
S/4,345,408 + nuevos S/14,964,087; tasa anclada 20.52%) y recupero oficial **S/3,765,371** (stock S/1,077,159 +
nuevos S/2,688,213). `python meta_v2.py 202610 datos_tarea25/insumos_octubre.csv`; serie en
`datos_tarea25/meta_v2_202610.csv`. Stock validado contra la asignación real del 1-oct
(`tarea25_stock_octubre_vs_asignacion.sql`). Seguimiento: `tarea25_real_v2.sql` (fechas de octubre) +
`seguimiento_v2.py 202610 ... 31`; cierre en `SEGUIMIENTO.md`.

**Septiembre 2026 — CERRADA el 1-oct: alfa +3.2% (real S/16,962,973), recupero +13.3% (real S/2,945,946).
Motor v2 (re-fijada el 14-sep, decisión del usuario).** Capital
asegurado **S/17,504,932** (stock S/3,529,832 + nuevos S/13,975,100; tasa anclada 20.61%) y recupero
oficial **S/3,338,715** (stock S/821,765 + nuevos S/2,516,950): lo que habría dado el motor de octubre el
1-sep, con insumos reconstruidos como se leían ese día (`meta_v2.py 202609
datos_tarea24/v2_septiembre_al_1.csv`; serie en `datos_tarea24/meta_v2_202609.csv`). Puente desde la
publicada: definición de antiguo −3.2%, reenganches −1.8%, tasa anclada −10.1%. Seguimiento:
`tarea25_real_v2_septiembre.sql` + `seguimiento_v2.py`; al 14-sep, 0.929 de la trayectoria (−7.1%) y
recupero 0.821 (`SEGUIMIENTO.md`; artifact 📍 Meta de septiembre). Lo que sigue es la meta publicada el 1-sep, que queda como registro.

**Septiembre 2026 — Capital asegurado, la publicada el 1-sep (v1: motor unificado v3 + tasa por SOLES;
REEMPLAZADA el 14-sep).** Meta proyectada
**S/20,477,271** (stock S/2,241,903 + nuevos S/18,235,368). **La meta se fija una sola vez al
inicio del mes; no se recalcula día a día.** Fijada el 1-sep, con agosto ya cerrado — es la
**primera meta prospectiva limpia** del proyecto (ninguna decisión de modelo se tomó viendo
datos de septiembre).

- Tasa de entrada **24.9081%**, por SOLES, rodante `[202508, 202607]` — reemplaza el
  `P_ENTRADA = 21.9918%` calibrado por conteo. Con la definición vieja la meta sería
  S/18,342,247 (**-11.6%**).
- Curvas de nuevos calibradas **[202508, 202607]** — los 12 meses completamente observados al
  1-sep; agosto queda afuera a propósito (sus cohortes no tienen 31 días de seguimiento).
  Curva de stock: ventana **fija** 202504-202606, sin cambios (18g; rodarla empeora — 18c).
- Fuente: `meta_septiembre_capital_asegurado.py` (`MODO_TASA = "soles_rodante"`).

> ⚠️ **CAVEAT QUE VIAJA CON ESTA META, y es el hallazgo del mes.** La activación real como % del
> calendario **cae -0.46pp/mes** (20.99% ene-mar → 18.50% jun-ago). Si esa tendencia sigue, esta
> meta corre **~10% por encima de lo alcanzable** — el contrafáctico de agosto con este mismo
> motor da **+9.8%**. Se adoptó igual porque tasa y curva deben compartir definición (mismo criterio
> con que se corrigió bug 18, que también empeoró el error). **La meta se reporta junto con esta
> lectura, no sola.** Ver `analisis_tarea19_activacion_decreciente.md`.

> **Seguimiento al 13-sep (medido el 14-sep): −18.0%** contra la trayectoria de la meta (S/7,324,713
> real contra S/8,935,763 proyectado a esa fecha; al 12-sep, −17.4%), con correlación diaria 0.984.
> Supera el caveat y queda fuera del rango histórico del día 12 (0.93-1.08 en los 8 meses del backtest).
> Es sobre todo volumen de entradas. Ver `SEGUIMIENTO.md`.
>
> **Con el motor de octubre (v2, reenganches incluidos, tasa anclada), la meta que habría salido el 1-sep
> es S/17,504,932** (−14.5% contra la publicada; S/19,814,433 antes de esas dos decisiones), y su real va
> en 0.927 de la trayectoria al 12-sep: con la tasa anclada el volumen es el esperado y la brecha es
> conversión. El 14-sep el usuario decidió que reemplace a la publicada (arriba; `meta_septiembre_v2_dia1.py`).

**Septiembre 2026 — Recupero oficial, la publicada el 1-sep (REEMPLAZADA el 14-sep por S/3,338,715).** Meta proyectada **S/3,928,776** (stock S/537,381 +
nuevos S/3,391,395). **Primera meta de este enfoque con el motor migrado a `dias_atraso_cuota`**
(18e, adoptado 2026-08-26) — agosto quedó con el motor viejo a propósito, por ser mes en curso.
Mismo caveat: el motor corrido contra agosto sobreestima **+13.5%**, en línea con junio (+15.8%)
y julio (+18.3%). Fuente: `meta_septiembre_recupero.py`. **Al 13-sep: −28.7%** contra la trayectoria
(S/1,125,733 real contra S/1,579,556), correlación diaria 0.958.

**Agosto 2026 — CERRADO.** Capital asegurado: meta S/17,117,628, real **S/17,322,872**,
**-1.2%** (stock -1.3%, nuevos -1.1%) — el mes más ajustado del proyecto. Recupero oficial:
meta S/2,108,435, real **S/2,178,078**, **-3.2%** (real medido con `dayslate`, igual que la
meta). Detalle y caveats en `SEGUIMIENTO.md`.

**Cómo leer el avance:** hay que mirar dos números, no uno. El **error de cierre** (meta vs.
ejecución) y la **correlación diaria** miden cosas distintas y pueden moverse en direcciones
opuestas — ver `DECISIONES.md`. Un mes puede terminar lejos de su meta y aun así haber sido
seguido bien día a día.

**Backtest oficial, 8 meses cerrados** (ene-ago 2026), ya corrido con la tasa por soles
adoptada (`backtest_capital_asegurado_unificado.py`): ene **-0.6%**, feb **-10.4%**, mar
**-3.4%**, abr **-1.0%**, may **+0.6%**, jun **+8.7%**, jul **+8.9%**, ago **+2.7%**. Magnitud
media **4.54%** (con la definición vieja de la tasa: 9.14%); correlación diaria media **0.889**,
que **no se movió** al cambiar la tasa — un cambio de tasa es de nivel, no de forma.

> **Ojo al comparar con el contrafáctico de agosto (+9.8%).** Ese número usa los insumos
> **prospectivos** (calendario anclado al cierre de julio, `status='ACTIVE'`), que es lo que una
> meta puede conocer; el backtest usa los insumos **medidos** (saldo del día del vencimiento).
> El calendario anclado corre **+8.2%** por encima del real porque no descuenta la amortización
> entre el ancla y el vencimiento — de ahí que agosto dé +9.8% como meta y +2.7% como backtest.
> Los dos son correctos; miden preguntas distintas. Detalle en el addendum de
> `analisis_tarea19_activacion_decreciente.md`. Detalle por mes en `SEGUIMIENTO.md`, mecanismo en el
artifact [📈 Proyectado vs. Real](https://claude.ai/code/artifact/f80d3761-732c-483b-99ad-d85c95c896aa)
(republicado 2026-09-02 con estos números).

**Lo que sigue sin resolver:** la curva de **stock** todavía no rueda (ventana fija
202504-202606), así que su error de ene-jun está subestimado — es lo que queda de 18c. Y la
caída de activación de tarea 19 no tiene explicación causal todavía: está medida, no explicada.

**Metodología de las metas hasta septiembre (v1):** dos motores. **Stock** = población en mora al cierre del mes anterior
(`dias_atraso_cuota` 1-30) × curva por tramo × avance, indexada por día del mes, con factor de
cierre real (18g). **Nuevos** = calendario por día de entrada (= vencimiento + 1) × tasa de
entrada **por soles** × curva por `(avance_band, día de semana del vencimiento)` **desde el día
0**, con factor multiplicativo por día del mes de pago. Sin capa fantasma. Código:
`motor_unificado.py` v2/v3 + `curvas_crudas.py`. El detalle conceptual de
`enfoque_capital_asegurado.md` describe la arquitectura **anterior** — para el motor vigente,
leer `motor_unificado.py`.

**Desde octubre, motor v2** (adoptado 2026-09-13; reglas en `DECISIONES.md`, código en `motor_v2.py` +
`meta_v2.py`). **Stock** = mora 1-30 **el día 1** del mes; la cohorte que entra en mora ese mismo día
se proyecta con la curva de nuevos sobre su saldo real (S2). **Nuevos** = calendario desde el día 2,
una cuota por crédito, con el saldo del cierre del mes anterior; tasa por soles sobre esa población y
con ese mismo saldo como denominador (**tasa anclada**, bug 28: 20.52% para octubre). **Reenganches
incluidos** en la calibración (bug 25). Arrastre por DNI fuera, como en la vista. Ventana de nuevos
[M-13, M-2]; stock fija 202504-202606.

## Artifacts publicados

| Artifact | Estado | Contenido |
|---|---|---|
| [📍 Meta de diciembre](https://claude.ai/artifact/5wp4c1pbUCLyY3qjADDFgK) | ✓ **nuevo 2026-12-23**, corte al 22-dic, CALIBRACIÓN | Diciembre con la definición firmada (no hay meta oficial): control diario, brecha por grupo y tramo, recupero, de dónde sale y cuadre con la cohorte. Fuente: `meta_diciembre.html` + `armar_meta_diciembre.py <día>`. |
| [🏷️ Antiguo y nuevo por vista](https://claude.ai/artifact/CB3bMv4ChKXkRxcg3gKBrf) | ✓ vigente, **nuevo 2026-12-23**, para la reunión con Jossy | Qué regla usa cada vista para antiguo / nuevo, cuánto capital cambia de lado cada mes, el cuadre de noviembre meta contra cohorte con motivos y lo que falta confirmar. Fuente: `antiguo_nuevo_vistas.html`. |
| [🌡️ Riesgo de cobranza en las curvas](https://claude.ai/artifact/B2jGBzDFD5nb5vxTaFBKKt) | ✓ vigente, **nuevo 2026-09-15**, evaluación (tarea 26) | Curvas de rebaje y activación de nuevos y antiguos separadas por el nivel de riesgo del modelo de cobranza, contra la curva de hoy; la separación dentro de banda y tramo, mes a mes, la mezcla por riesgo y cuánto movería la meta. No cambia el modelo. Fuente: `riesgo_cobranza.html` (datos inyectados por `tarea26_riesgo_evaluacion.py`). |
| [📍 Meta de noviembre](https://claude.ai/artifact/A2enbKUA7j3AyPmEqsqP1P) | ✓ vigente, **nuevo 2026-11-09**, se refresca cada día | La meta de noviembre fijada con los insumos del 1-nov con v2 (S/17,084,804 / S/3,210,129): KPIs y control diario contra la trayectoria, la brecha de nuevos en volumen y velocidad, recupero, la cadena de la meta, el cuadre del stock contra la asignación del 2-nov (el 1-nov fue domingo) y el cierre de octubre. Fuente: `meta_noviembre.html` + `armar_meta_noviembre.py <día>` (la nota de lectura se edita a mano). |
| [📍 Meta de octubre](https://claude.ai/artifact/XmZjaoCMUhjBN84W31ZJuV) | ✓ cerrado al 31-oct (2026-11-09) | La meta de octubre fijada el 1-oct con v2 (S/19,309,495 / S/3,765,371): KPIs y control diario contra la trayectoria, la brecha de nuevos en volumen y velocidad, recupero, la cadena de la meta, el cuadre del stock contra la asignación del 1-oct y el cierre de septiembre. Fuente: `meta_octubre.html` + `armar_meta_octubre.py <día>` (la nota de lectura se edita a mano). |
| [📍 Meta de septiembre](https://claude.ai/artifact/NsXqSFvWyeugGi9q95kvGU) | ✓ vigente, **nuevo 2026-09-15**, se refresca cada día | La meta de septiembre re-fijada con v2 (S/17,504,932 / S/3,338,715): KPIs y control diario contra la trayectoria (acumulado, y real ÷ trayectoria por componente con el rango del backtest al día 12), la brecha de nuevos partida en volumen y velocidad, la cadena de la meta (antiguos y nuevos), el puente desde la publicada v1, las tres correcciones de la recalibración con su efecto, el backtest de 8 meses (tasa corregida contra la vieja) y recupero. Fuente: `meta_septiembre.html` + `armar_meta_septiembre.py <día>`. |
| [Metodología ejecutiva](https://claude.ai/code/artifact/909de8df-443f-4440-b85a-e39af636c8e7) | ✓ vigente | Modelo conceptual, curvas, backtest de junio |
| [Guía técnica](https://claude.ai/code/artifact/9df13c20-7758-4174-8346-ed6563d25c5d) | ✓ vigente | SQL replicable para Athena |
| [Meta en vivo — julio](https://claude.ai/code/artifact/52d8badf-bb51-4b92-a3c1-f4f2017aaa27) | ⚠ desactualizado | No refleja el fix de aged-out ni la investigación de dayslate |
| [Deck (11 slides)](https://claude.ai/code/artifact/ae2f5e71-ff14-48bd-af00-909b0aa634cf) | ⚠ desactualizado | Mismo motivo |
| [**Detalle con curvas interactivas**](https://claude.ai/code/artifact/71e5d69d-7586-4ba1-aedc-de7397eea425) | ✓ vigente, el más completo | Composición stock, calendario nuevos, curvas por avance, cohortes, trayectoria — todo con gráficos hover |
| [⚠️ Por qué NO 25%](https://claude.ai/code/artifact/fa602fcb-a2f9-489f-a7bf-697a92fdbcf8) | ✓ vigente, es una advertencia | Registro de por qué la tasa oficial es 13.38% y no el complemento simple de "paga a tiempo" |
| [🔒 Capital asegurado](https://claude.ai/code/artifact/d4140b13-4017-4313-b140-7d8f6356d5d7) | ✓ vigente, **republicado 2026-09-02** — agosto cerrado y meta de septiembre; ⚠ esa meta es la v1 (re-fijada el 14-sep), se rehace el 2-oct | Enfoque alfa, **meta principal** — 5 créditos reales de agosto, curvas por segmento, backtest de **7 meses cerrados** (enero a julio, calibración rodante de 12 meses sin fuga) y avance en vivo de agosto por segmento. La actualización de 18a/18f tocó: banner nuevo, meta S/17.27M→**S/17.12M**, tabla de 7 meses con columna de correlación diaria, avance al 21-ago -0.3%→**-0.7%** y corte fresco al **25-ago (+1.0%)**, y todo el bloque de datos regenerado con `armar_capital_asegurado.py`. |
| [🔒 Curvas + matriz mensual](https://claude.ai/code/artifact/8f58cd63-14d4-4280-a198-f9bdace76e85) | ✓ vigente (republicado 2026-08-22, URL nueva — la anterior dejó de estar disponible) | Enfoque alfa — curvas de maduración interactivas (antiguo por tramo, nuevos) + matriz mes a mes (mar-2025 a jul-2026) de asignado/asegurado/% por segmento, con la definición corregida (bug 12). Agregado 2026-08-22: banner de "Principio de universo" + estado de la investigación de `dias_atraso_cuota` (bug 16, no adoptada). Fuente: `curvas_matriz_alfa.html` + `matriz_mensual_alfa.sql` |
| [🎯 De asignado a asegurado](https://claude.ai/code/artifact/949ab3c2-52a3-447a-b3ce-52531e680fde) | ✓ vigente, **publicado 2026-09-02 (tarea 19); corregido 2026-09-14 (versión 7)**: meta de septiembre re-fijada con v2 y caída de activación medida de nuevo; la versión compartida la mueve el usuario — es **el artifact para explicar el enfoque** | **Reescritura completa; reemplaza a "De julio a agosto"** en la misma URL (`resumen_julio_agosto.html` queda en el repo como la versión anterior). Escrito para alguien que no siguió el proyecto: define capital asegurado (≥1 pago, no soles cobrados), la entrada en mora como vencimiento+1, y la diferencia entre **antiguos** (se asignan **todos el día 1**, solo pueden achicarse) y **nuevos** (**no existen el día 1**, entran día a día según vencimientos). Eje estructural: la **cadena asignado → asegurado**, con los tres ratios nombrados y con denominador explícito — *ratio de activación de antiguos* 66.7%, *tasa de entrada en mora* 22.8%, *ratio de activación de nuevos* 86.2% — y la advertencia de que el calendario **no** es capital asignado. Todo abierto por tramo × banda de avance × día de semana del vencimiento; incluye las curvas de maduración (antiguos indexada por día del mes, nuevos por días desde la entrada) y los factores de quincena/cierre. Cubre **agosto cerrado** (real S/17,322,872; −1.2% vs. la meta publicada y **+9.8%** vs. el enfoque actual, con la descomposición del error) y **septiembre proyectado** (S/20,477,271), más la **caída de activación** (−0.46pp/mes) y su implicancia. **Republicado 2026-09-02 (tarde)** con: gráfico diario en dos pisos (soles + ratio de activación por cohorte, con la barra de *entra en mora* que faltaba), **tablas de cohortes por día de entrada** para los dos meses, y la sección **«Qué mueve cada corte»** (tasa de entrada real por banda ±18%, por día de semana ±6%, por cercanía al pago ±2%, contra lo que el modelo efectivamente segmenta). Fuente: `asignado_a_asegurado.html` + `armar_asignado_a_asegurado.py` + `tarea19_agosto_cadena_segmentada.sql`. |

| [🧮 Cómo se calcula 13.38%](https://claude.ai/code/artifact/8f7ba3ea-de3e-4bdb-84dd-9105eda2a637) | ✓ vigente, nuevo 2026-08-22 | Reconstruye paso a paso `P_NO_PAGA_DIA0=13.38%`: el embudo elegibles/entradas, 2 créditos reales día por día, desglose mensual (10 meses) y diario (365 días) con curva por día, y las pruebas de robustez de esta sesión (dedup bug 11, ventanas 6/10/12 meses). Fuente: `tasa_1338.html`. |
| [📈 Proyectado vs. Real](https://claude.ai/code/artifact/f80d3761-732c-483b-99ad-d85c95c896aa) | ✓ vigente, **republicado 2026-09-02** — 8 meses y tasa por soles, más la sección "Dos calendarios"; ⚠ muestra la meta de septiembre v1 (re-fijada el 14-sep), se rehace el 2-oct | Cómo se arma el backtest mensual completo (2 motores: stock + nuevos), explicado con julio y mayo 2026 día a día. Ahora con la tabla de los **7 meses cerrados** y su correlación diaria, la fuga de calibración **medida** sobre el motor unificado (0.10pp, reemplaza la prueba vieja que se había corrido sobre la arquitectura de 3 motores) y la explicación de cuánta historia conviene usar. Mayo quedó como el ejemplo de por qué el cierre y el seguimiento diario pueden moverse en direcciones opuestas. Series regeneradas con `armar_proyectado_vs_real.py`. Fuente: `proyectado_vs_real.html`. |

> **✔ 2026-09-14 — «De asignado a asegurado» (949ab3c2) CORREGIDO, versión 7** (pedido del usuario). La
> meta de septiembre pasa a la re-fijada con v2 (KPI + puente desde la del 1-sep) y la última sección («El
> caveat…») se reemplaza por «Qué está cayendo, y qué no», medida con v2 (tarea 19): cae la entrada, no la
> conversión; se sacó el gráfico de −0.46pp/mes. La nota de agosto ya no apunta a esa tendencia. Las tablas de
> septiembre siguen siendo las del 1-sep: la versión v2 completa sale el 2-oct. **El link compartido muestra
> una versión anclada anterior**: para que el equipo vea esta, el usuario tiene que mover la versión compartida.
>
> **✔ 2026-09-02 (tarde) — «De asignado a asegurado» (949ab3c2) REPUBLICADO otra vez**, a pedido
> del usuario, para cerrar dos huecos de lectura que él detectó en el artifact:
> (1) el gráfico diario mostraba *vence* y *asegurado* pero **no** *entra en mora*, así que invitaba
> a leer `asegurado ÷ vence` (19.7%), un ratio que mezcla los dos pasos; ahora va en **dos pisos** —
> las tres magnitudes en soles arriba (con el umbral de entrada marcado), y el **ratio de activación
> por cohorte** abajo en su propia escala, porque en soles ese segundo salto ocupa 2 píxeles;
> (2) el «ratio de activación» del cuadro de septiembre (81.7%) se leía como parámetro del modelo
> cuando es el **promedio ponderado de 26 cohortes truncadas** (88.4% la del día 1, 52.1% la del 30).
> Se agregaron **tablas de cohortes por día de entrada** (agosto y septiembre) con los días que le
> quedan a cada una, y la sección **«Qué mueve cada corte»**. Fuente: `armar_asignado_a_asegurado.py`
> (bloque `cortes` nuevo) + `asignado_a_asegurado.html`.
>
> **REPUBLICADO OTRA VEZ el mismo día, tercera pasada:** faltaba **mostrar las curvas de
> maduración** — se usaban en todo el motor pero el artifact casi no las enseñaba (solo 6 miniaturas
> de una sola banda), y la columna «Qué le hace a la curva» de la tabla de cortes decía *«día 0 va de
> 19.2% – 45.8% · techo 90.3%»* sin aclarar siquiera de qué población hablaba. Ahora hay una sección
> propia, **«La curva de maduración: el reloj de cada cohorte»**, que **se movió antes de «Qué mueve
> cada corte»** (primero qué es una curva, después cuánto la mueve cada corte). Arranca siguiendo la
> cohorte del **2 de agosto** día por día (entró S/882,739 → la curva proyecta 91.3% → terminó en
> 92.3%), y muestra las tres curvas completas: **nuevos por banda** (el orden **se invierte** entre el
> día 0 y el cierre: <10% arranca en 37.5% y termina en 88.2%, 70%+ arranca en 30.2% y termina en
> 94.9%), **nuevos por día de semana** (toda la diferencia vive en los 3 primeros días — sábado 19.1%
> contra martes 42.0% — y para el día 7 convergen en ~78%) y **antiguos por tramo** (74.2% / 55.9% /
> 36.2% al día 30). La columna confusa se reemplazó por una **miniatura de la curva** del segmento,
> todas en la misma escala. Se agregaron **rampas secuenciales** (`--ramp-n-*`, `--ramp-a-*`) porque
> banda y tramo son escalas ordenadas, no categorías; contraste ≥3:1 y lightness monótona verificados
> en los dos temas. Datos nuevos en `armar_asignado_a_asegurado.py`: `curvas_nuevos_banda`,
> `curvas_nuevos_dow`, `curvas_stock_tramo`, `curvas_stock_banda` — agregadas ponderando por la masa
> real de septiembre, que es la ponderación con la que esas curvas se combinan en la proyección.
>
> **HALLAZGO DE ESA SECCIÓN, sin adoptar nada (`PENDIENTES.md` tarea 20):** medida sobre
> **202601-202607** desde la matriz cruda, la **tasa de entrada real sí se mueve por banda de
> avance** — 30.8% en `<10%` contra 22.8% en `10-40%`, un índice de **1.184 a 0.874 (±18%)** — y el
> modelo la aplica **plana**. Por día de semana del vencimiento el rango es ±6% (estable: miércoles
> por encima los 7 meses, lunes por debajo los 7); por **cercanía al pago es ±2%**, o sea la
> quincena/fin de mes **no cambian quién cae en mora**, solo **cuándo paga el que ya cayó** (ahí sí
> el modelo los usa, ×1.087 y ×1.225 sobre la activación). **No se tocó el modelo** — segmentar la
> tasa por banda es un cambio que se decide con backtest, no en abstracto.
>
> **✔ 2026-09-02 — LOS 3 ARTIFACTS AFECTADOS YA ESTÁN REPUBLICADOS**, todos conservando su URL:
> **De asignado a asegurado** (949ab3c2, reescritura completa que reemplaza a "De julio a
> agosto"), **Capital asegurado** (d4140b13, agosto cerrado + meta de septiembre + backtest de
> 8 meses) y **Proyectado vs. Real** (f80d3761, 8 meses + sección nueva "Dos calendarios").

Para explicar el enfoque de cero, el recomendado es **De asignado a asegurado**. Para
compartir con el equipo, ese más "Metodología ejecutiva" y "Detalle con curvas interactivas".
Los "⚠ desactualizado" no tienen error, solo no incorporan los hallazgos más recientes —
no republicar sin actualizarlos primero.

> **✔ 2026-08-25 — `P_FANTASMA` recalibrado (tarea 17 fase 3) y artifacts republicados.**
> Los 4 errores mensuales se movieron un poco más (abril -19.2%→**-19.0%**, mayo
> -6.8%→**-6.5%**, junio +1.6%→**+1.9%**, julio -3.3%→**-3.0%**) y la meta de agosto pasó de
> S/16,211,015 a **S/16,257,325**. **📈 Proyectado vs. Real** y **🔒 Capital asegurado** ya
> fueron republicados con los números nuevos pasando `url=` (URLs conservadas) — incluye las
> series diarias de julio (ambos artifacts) y agosto (Capital asegurado) regeneradas desde
> los scripts, no solo los totales. Ver bug 16 (`BUGS.md`) y `SEGUIMIENTO.md` para el detalle
> completo.

> **✔ 2026-08-24 — bug 18 corregido y artifacts republicados.** Los 4 errores mensuales
> cambiaron (abril -17.6%→**-19.2%**, mayo -4.4%→**-6.8%**, junio +2.65%→**+1.6%**, julio
> -0.2%→**-3.3%**) y la meta de agosto pasó de S/16,410,194 a **S/16,211,015**.
> **📈 Proyectado vs. Real** y **🔒 Capital asegurado** ya fueron republicados con los
> números nuevos pasando `url=` (URLs conservadas). Los demás artifacts que citan estos
> números de pasada siguen marcados "⚠ desactualizado" abajo.

*(Los artifacts de "Salida de mora" y "Los 4 enfoques explicados" ya no están en esta
tabla — sus enfoques se descontinuaron 2026-07-15, ver `DECISIONES.md`. Los artifacts
siguen existiendo en claude.ai, solo dejaron de mantenerse.)*

## Índice de enfoques

> Todos los enfoques construidos hasta ahora, en un solo lugar — pensado para que una
> sesión futura pueda armar un markdown integral sin tener que releer todo el historial.
> Cada uno tiene su propio archivo `enfoque_*.md` con el detalle completo.

> **Solo estos 2 enfoques se mantienen desde 2026-07-15** (ver `DECISIONES.md`). "Reinicio
> del reloj" y "Beta — Salida de mora" se descontinuaron y sus archivos se eliminaron del
> repo (recuperables vía git history).

| Enfoque | Archivo | Qué mide | Estado |
|---|---|---|---|
| **Alfa — Capital asegurado** (meta principal desde 2026-07-13) | motor vigente: `motor_unificado.py` (el detalle conceptual de `enfoque_capital_asegurado.md` describe la arquitectura ANTERIOR, con capa fantasma) | % de capital con ≥1 pago en el mes (no soles recuperados) | ✅ **Backtest de 8 meses cerrados** (ene-ago 2026), calibración rodante de 12 meses sin fuga. Con la tasa por SOLES adoptada 2026-09-01: **-0.5% / -10.3% / -3.3% / -0.9% / +0.9% / +8.9% / +9.2% / +9.8%**. Correlación diaria media **0.886**. El sesgo ya no es de signo constante: los últimos 3 meses SOBREESTIMAN ~+9-10%, y eso es la caída de activación (tarea 19), no ruido. Meta de septiembre: **S/20,477,271**. |
| Acumulado (recupero oficial, en paralelo) | `enfoque_acumulado.md` (conceptual); motor vigente `backtest_tarea18e_recupero_oficial_v2.py` | Soles recuperados (rebaje), mes completo anclado al cierre anterior | ✅ **Backtest de 7 meses** con `dias_atraso_cuota` (migrado en 18e): magnitud media 7.83%, correlación diaria 0.837. Agosto cerró -3.2% con el motor viejo (era mes en curso). Corrido contra agosto, el motor nuevo da **+13.5%** — mismo sesgo de activación que el alfa. Meta de septiembre: **S/3,928,776**, la primera con el motor migrado. |
| Tasa 25% plano / motor cuota-consistente | ver `BUGS.md` bug 10 | Alternativas de `P(no paga a tiempo)` (respaldo de una decisión del enfoque acumulado, no es un enfoque propio) | ❌ Descartados por backtest (+66% a +81% / -35.7%) |

Detalle del último:
- ⚠️ **Descartado por backtest:** tasa plana 25-28% (sobreestima +66% a +81%); motor
  "cuota-consistente" con tasa 8.62% + curva propia (subestima -35.7%). Ver `BUGS.md` y
  `motor_cuota_vencimiento.sql`. No es un "enfoque" completo (solo toca la constante
  `P(no paga a tiempo)` del enfoque acumulado), por eso no tiene `enfoque_*.md` propio.

## Análisis puntuales (snapshots, no enfoques con curva propia)

- **Avance de julio por fase de cobranza** (`avance_cobranza_fase.md`, ejecutado
  2026-07-13, **re-corrido 2026-08-21**): cruza la asignación REAL del negocio (tabla
  `dts_asignaciones_gestiones_cobranza`) contra capital asegurado (Enfoque alfa) por fase
  TEMPRANA / ESPECIALIZADA / RECOVERY × nuevo/stock. Corte 2-jul a 12-jul (misma ventana en
  ambas corridas). **✅ Tarea 1 de `PENDIENTES.md` CERRADA** — re-corrido con 3 fixes: bug
  12 (día 1 = antiguo/stock, no nuevo — nunca se había aplicado a este archivo, cohorte
  "nuevo" bajó de 1,258 a 571 créditos), bug 15 (`aux02` en vez del crosswalk
  `dni`+`producto`, cohorte total creció de 8,303 a 8,614 créditos) y bug 11 (dedup, este
  archivo tampoco lo tenía). Con los fixes, Temprana pasa de verse uniformemente atrasada a
  mostrar "nuevo" +6.6pp adelantado (antes -4.3pp) — la lectura cambió porque se redefinió
  qué créditos caen en cada categoría, no porque el ritmo de pago real haya cambiado.
  Especializada/Recovery siguen sin curva calibrada (el modelo nunca cubrió mora 31+), sin
  cambio material ahí. Ver bug 15 en `BUGS.md` y `avance_cobranza_fase.md` para el detalle
  completo.
- **Homologación con `gestiones_cobranzas`** (2026-08-18, `homologacion_tipo_mora_gestiones.sql`,
  bug 13 en `BUGS.md`): el `tipo_mora` de ese proyecto hermano valida el fix de bug 12 —
  98.5% de acuerdo con nuestra clasificación antiguo/nuevo en la población mora 1-30
  (muestra 10-ago). El 1.5% de diferencia es un comportamiento esperado (créditos que curan
  y recaen dentro del mes; este proyecto fija "stock" todo el mes por diseño). No requiere
  cambios al modelo. **Re-verificado 2026-08-21 con el fix de `aux02` (bug 15):** 98.49% de
  acuerdo (prácticamente idéntico) y los mismos 28 casos exactos de desacuerdo — bajo
  impacto confirmado, no solo esperado.
- **Reconciliación contra `vw_seguimiento_diario_cohorte_tramo`** (2026-08-19/20, vista
  externa "oficial" aportada por el usuario, bug 14 en `BUGS.md`): nuestra población de
  mora 1-30 cuadra casi exacto (0.15%) con la oficial en los créditos que ambas comparten,
  pero el punto ciego de `dayslate` (bug 9) explica ~27% de TODA la población TEMPRANA
  oficial que no estábamos capturando. **✅ Resuelto 2026-08-20:** 99.5% es el mismo
  mecanismo de bug 9 (no un patrón nuevo) — corrección ("capa fantasma") diseñada,
  validada con backtest en 2 meses cerrados y adoptada en producción, incluyendo un
  segundo fix (frontera de mes + tasa `P_FANTASMA` recalibrada) encontrado al verificar a
  nivel crédito. Números finales: **+2.65%/junio, +2.17%/julio**. **TEMPRANA cerrada
  2026-08-20** (los 5 pendientes de cierre resueltos, ver `reconciliacion_vw_seguimiento_
  temprana.md`): (a) la verificación a nivel crédito encontró que la capa fantasma
  original cubría solo 90.7% directo del bucket bug9 — el 9.3% restante era el mismo
  mecanismo pero con un hueco de frontera de mes (cuota vencida el último día del mes
  anterior), análogo a bug 12 — **corregido, cobertura ahora 99.7%**; (b) el ~27% no
  repite igual en agosto a mitad de mes (19.1% agregado al 20-ago) pero sí por cohorte
  (nuevos: 30.0%, más alto que julio) — hay que re-medir cuando agosto cierre. Reenganches
  (313 créditos) quedan documentados como diferencia de alcance deliberada, decidido con
  el usuario. Aplicar la capa fantasma al Enfoque acumulado sigue fuera de alcance.

  **2026-08-21 — dataset filtrable por crédito + corrección verificada:** se generaron
  `datos_reconciliacion_temprana/solo_oficial_motivo_julio.csv` y
  `solo_nuestro_motivo_julio.csv` (1 fila por crédito, columna `motivo`, vía Q7/Q8 de
  `reconciliacion_temprana.sql`) para poder filtrar los motivos de diferencia en vez de
  solo ver el agregado. Al verificar el motivo "escalado a Especializada/Recovery" se
  encontró que la hipótesis de "arrastre de DNI" era **falsa** (94/94 son el único
  crédito de su `dni`+`producto`, sin hermano) — el motivo real es una **fase fija/
  "pegajosa"** en `gestiones_cobranza` que no baja aunque `dayslate` muestre mora fresca.
  Ver bug 13 en `BUGS.md` para el detalle.

  **2026-08-21 (continuación) — Q7/Q8 verificadas como SQL real, los 2 huecos restantes
  cerrados, y hallazgo mayor de metodología (`aux02`) corregido — TEMPRANA completamente
  cerrada:** Q7/Q8 nunca habían quedado como SQL ejecutable en el repo — re-corridas
  contra Athena, reproducen exacto los 2 CSV ya commiteados a nivel crédito. Al investigar
  "Sin asignar" (367 créditos) se encontró primero un bug de matching (crosswalk
  `dni`+`producto` con filtro `status='ACTIVE'` demasiado estricto) y luego, señalado por
  el usuario, que `dts_asignaciones_gestiones_cobranza` **sí tiene `id_ihfintech_loan`
  directo** en una columna sin nombre descriptivo (`aux02`, 99.97% de match verificado) —
  mejor que el crosswalk `dni`+`producto` que el proyecto venía usando desde bug 13.
  **Corregido y aplicado:** Q11/Q12 reemplazan a Q6/Q8, CSV regenerado — Grupo de control
  1,017 (antes 779), Sin asignar 120 (antes 367), Doble producto en otra fase 65 (antes
  58), Escalado fase fija 36 (igual), Revisar 8 (antes 6, artefacto de anclaje de fecha,
  no relacionado al fix). Ver bug 15 en `BUGS.md` para el detalle completo y
  `reconciliacion_temprana.sql` Q9-Q12 para las queries. **Pendiente:** aplicar el mismo
  fix en `avance_cobranza_fase.sql` y revisar `homologacion_tipo_mora_gestiones.sql`.

## Pendiente de copiar al repo desde scratchpad

**No recuperable, pero documentado el patrón:** las queries usadas para reconstruir
`capital_asegurado.html` (2026-08-23) — real diario de agosto por día (stock/nuevos/
fantasma), la recalibración de curvas de tarea 10, y las queries de los 5 créditos de
ejemplo — se corrieron en el scratchpad de la sesión y se borraron al limpiar (no
sobreviven entre sesiones). **Los RESULTADOS sí están guardados**: embebidos en el JSON de
`capital_asegurado.html`, y las curvas recalibradas en `datos_capital_asegurado_recal/`. Si
hace falta reconstruir las queries, el patrón exacto (stock/nuevos/fantasma real por día,
frontier-adjusted) ya está documentado y SÍ guardado en `enfoque_capital_asegurado_
backtest_mayo.sql` — solo cambian las fechas (julio→agosto en vez de abril→mayo).

**Cuando termines una sesión con hallazgos nuevos, revisa esta sección antes de cerrar** —
si algo quedó solo en el scratchpad de Claude Code, anótalo aquí para no perderlo.

## Prompt de continuación

> **HISTÓRICO (2026-08-24), no usar.** El prompt vigente es
> [`prompt_handoff_2026-09-13.txt`](prompt_handoff_2026-09-13.txt); lo de abajo queda como registro.

```
CONTEXTO MÍNIMO PARA ARRANCAR (leer en este orden):
1. ESTADO.md, bloques "2026-08-24 (continuación)" a "(continuación 5)" arriba -- bug 18 YA
   CORREGIDO (backtests, meta de agosto, docs y los 2 artifacts), tareas 13/14 YA CERRADAS,
   tareas 15/16 YA MEDIDAS (decisión del usuario sigue pendiente, no urgente), universo
   validado EN CAPITAL julio/agosto con el método `dayslate` (87.6%/89.1% en soles). La
   PRIORIDAD de esta sesión es la tarea 17 (abajo) -- NO tareas 15/16, que quedan en pausa
   hasta que tarea 17 (que puede cambiar el universo base de toda curva) esté resuelta.
2. BUGS.md bug 16 COMPLETO (la investigación original de `dias_atraso_cuota`, archivada por
   resultado mixto -- releer qué se probó exactamente antes de repetir nada) y su
   actualización 2026-08-24 (el mecanismo horario, el caso verificado, las 3 correcciones
   del usuario). Bug 19 solo si hace falta contexto de la validación de capital previa.
3. CLAUDE.md, "Principio de interpretación del error" -- aplica DIRECTO a tarea 17: el
   objetivo es identificar y explicar diferencias de universo, NO reducirlas. No tratar un
   "% sin explicar" chico como la meta.
4. PENDIENTES.md tarea 17 COMPLETA -- tiene el plan en 4 fases y las 3 correcciones del
   usuario ya incorporadas. Es la única tarea nueva de esta sesión; el resto (15/16 y las
   más antiguas) esperan.
5. En memoria: feedback-error-se-explica-no-se-optimiza,
   feedback-verificar-antes-de-afirmar y feedback-cuadrar-universo-fuente-formal.

EL PUNTO CONCEPTUAL QUE ORIGINÓ TODO (del usuario, tenerlo presente en cualquier query
nueva): la fecha de vencimiento es el último día que el cliente puede pagar SIN entrar en
mora. Entra en mora al día SIGUIENTE. Por eso: "nuevo" = vence dentro del mes y cae en mora
dentro del mes; "antiguo" = está en mora por una cuota que venció en un mes anterior; y el
día 1 del mes SOLO puede tener antiguos. Verificado: entrada = vencimiento + 1 en 99.99%.

PLAN ACORDADO -- TAREA 17 ES EL PRIMER PASO, en este orden (detalle completo en
PENDIENTES.md tarea 17 y BUGS.md bug 16, no reescribir el plan desde cero):

**Fase 1 -- Cuadrar CANTIDAD (créditos), julio primero, agosto después.**
1. Reconstruir el universo de julio con `dias_atraso_cuota`
   (`dts_cobranza_creditos_calendario_diario`) en vez de `dayslate` -- mismo patrón que bug
   16 pero COPIADO AL REPO esta vez (las queries originales, `sc_A` a `sc_AC`, se perdieron
   en un scratchpad y nunca se recuperaron). A nivel de CASO, `id_ihfintech_loan` completo
   -- no agregado.
2. Comparar contra `dts_asignaciones_gestiones_cobranza` en cantidad de créditos, mismo
   esquema de categorías que `validacion_universo_capital_julio_agosto.sql` (en ambos /
   solo nuestro -grupo control, ESP-REC, no aparece- / solo oficial -sin match, status,
   reenganche, resto-).
3. Para lo que quede "solo oficial" sin explicar, usar `installmentlastpaiddate` (tiene
   timestamp completo) para verificar sistemáticamente si cae en la ventana 9am-10pm.
4. Repetir para agosto (corte 23-ago).
5. **Entregable: tabla de categorías CON MOTIVO, no un % único a minimizar** -- ver
   corrección 2 del usuario abajo, es la regla más importante de esta tarea.

**Fase 2 (recién después de Fase 1 completa) -- montos (soles), misma metodología.**

**Fase 3 -- si el mecanismo horario se confirma sistemáticamente:** construir una curva real
(no una tasa plana) para la población "paga 1 día tarde", calibrada sobre la historia
completa de `dias_atraso_cuota`/`installmentlastpaiddate` (desde 2023-10-17) --
reemplazando `P_FANTASMA` (tasa plana actual, tarea 7/bug 14) que el usuario señaló como
inadecuada.

**Fase 4 (pendiente de Fase 3) --** evaluar si conviene recalibrar TODAS las curvas de
producción (stock, nuevos) con `dias_atraso_cuota` en vez de `dayslate` -- pregunta que bug
16 dejó abierta con resultado mixto, sin investigar a fondo.

**3 correcciones del usuario a tener SIEMPRE presentes en tarea 17 (dadas 2026-08-24,
después de un primer intento de plan que las necesitó):**
1. Al mirar casos de cuotas, SOLO la cuota vigente de cada crédito (la que coincide con
   asignaciones) -- no otras cuotas del mismo crédito. Usar `dias_atraso_cuota`, que ya
   resuelve cuál es la vigente; no reinventar esa lógica desde `dts_cobranza_creditos_
   cuotas` directo.
2. **El objetivo es identificar diferencias y sus motivos, NO reducirlas.** Si algo queda
   sin explicar, se documenta como tal -- no se optimiza para que el número sea chico.
3. El propósito real es validar si `dayslate` es ciego a esta población en TODA la historia
   de calibración (14 meses), no solo julio/agosto -- esos meses son el banco de pruebas
   porque son los únicos con tabla de asignaciones formal.

**Punto de partida ya verificado (no repetir):** crédito
`1f49097f-3bb7-4886-8a22-7ca10a5f5704`, cuota vencida 2026-07-07, pagada
2026-07-08 12:39:41 (vencimiento+1, dentro de la ventana 9am-10pm) -- confirma el mecanismo
a nivel de caso individual.

PENDIENTE, EN PAUSA hasta que tarea 17 avance -- NO es lo siguiente a hacer:
- Tareas 15/16: decisión del usuario sobre excluir ESPECIALIZADA/RECOVERY de la calibración
  (gap real -55/-61pp por componente, efecto agregado chico -0.1pp/-1.5pp). Si el usuario
  pregunta por esto antes de tarea 17, responder con lo ya medido (BUGS.md bug 19) -- no
  hace falta esperar a tarea 17 para eso específicamente, son preguntas relacionadas pero
  independientes.

PENDIENTES MÁS ANTIGUOS, sin tocar (menor prioridad que lo de arriba):
- Tarea 9: extender el backtest a marzo 2026. Usar `enfoque_capital_asegurado_backtest_
  abril.sql` como plantilla. Ya se puede hacer (bug 18 corregido) pero **esperar a que
  tarea 17 defina si el universo cambia** -- no tiene sentido correr un quinto mes con
  `dayslate` si se va a recalibrar con `dias_atraso_cuota` poco después.
- Tarea 6: aplicar bug 12 + dedup de bug 11 al motor de recupero oficial (fase1_stock.sql,
  fase2_nuevos.sql, fase3_backtest.sql). fase1_stock.sql documenta explícitamente lo
  CONTRARIO a la regla del usuario ("los que entran en mora el día 1 quedan como nuevos").
- Bug 17 pendiente: por qué `jul_calendario.csv` corría 7.9% alto (pista: saldo promedio
  ~11% más alto por crédito con MENOS créditos; NO es el dedup, ya se descartó con datos).
- Reestructurar el artifact `curvas_matriz_alfa.html`
  (https://claude.ai/code/artifact/8f58cd63-14d4-4280-a198-f9bdace76e85). El usuario iba a
  dar las observaciones en texto y todavía no las dio -- PREGUNTARLE antes de tocar el HTML.
- Tarea 5 (destino de artifacts desactualizados), tarea 11 (stock errático -- ahora con la
  pista de bug 19), tarea 12 (reorganizar en carpetas).

REGLAS DE DATOS QUE APLICAN SIEMPRE (CLAUDE.md): status IN ('ACTIVE','COMPLETED') para
histórico, excluir reenganches vía flg_last_loan_in_chain, coalesce(dayslate,0) siempre,
dedup de bug 11 (saldo<>0 antes de lastmodifieddate) en cualquier row_number()/lag() nuevo
sobre dts_mambu_loans_hist, capa fantasma con su PROPIO calendario frontier-adjusted (bug
17, no reusar el de "nuevos"), join contra asignaciones SIEMPRE vía aux02 (bug 15, nunca el
crosswalk dni+producto), y cuadrar cualquier población nueva contra una fuente formal antes
de confiar en ella -- ver BUGS.md antes de escribir queries nuevas.
```

## Estado de git

> **2026-09-13 (noche) — TODO COMMITEADO Y PUSHEADO a `origin`** (pedido del usuario), en commits por
> unidad de trabajo (ver `git log`): seguimiento de septiembre, recalibración v2, meta v2 al 1-sep,
> adopción del motor v2 (`motor_v2.py`, `meta_v2.py`, insumos de octubre), verificación de
> reenganches, validación con septiembre y la documentación con el handoff reescrito.
> **Desde acá los CSV no se versionan:** `*.csv` en `.gitignore`, y los 162 CSV que estaban
> trackeados (16.9 MB) salieron del índice con `git rm --cached` — siguen en disco y en el
> historial de git; sacarlos del historial exigiría reescribirlo con force-push, y no se hizo.
> `rebaje_diario` es un remoto viejo (35 commits atrás) y no se toca.

> **✔ 2026-09-02 — TODO COMMITEADO. Working tree limpio.** Se cerró el hueco que venía desde el
> 26-ago (99 archivos sin commitear, con código que producía la meta vigente sin respaldo).
> **No se pusheó** — el usuario controla el push (`CLAUDE.md`). Hay 2 remotos: `origin` y
> `rebaje_diario`.
>
> Cinco commits, agrupados por unidad de trabajo:
>
> | commit | qué |
> |---|---|
> | `9d7fbb2` | Motor unificado v2/v3 — día de semana, factor de quincena y cierre real (18a/18b/18f/18g) |
> | `e08a22d` | Migración del motor de Recupero Oficial a `dias_atraso_cuota` (18e) |
> | `b692de8` | Cierre de agosto, `P_ENTRADA` por soles, metas de septiembre (19) |
> | `0d21736` | Republicación de los 3 artifacts |
> | `052928f` | Documentación al día |
>
> **`.gitignore` ganó `*.log`** — son los logs de las corridas de Athena (QID + estado), no
> datos. El repo ya tenía 0 `.log` trackeados; ahora la regla es explícita.

Lo de abajo es el detalle histórico de qué quedó pendiente en cada sesión previa, desde antes
del commit `60390dc`. Se conserva como registro; **ya no hay nada pendiente de esa lista**.

## Índice de los demás documentos

- `BUGS.md` — bugs y gotchas encontrados, con causa y fix.
- `IDEAS.md` — pendientes activos + ideas ya probadas y descartadas (no las repitas).
- `DECISIONES.md` — por qué se eligió cada pieza de la metodología.
- `GLOSARIO.md` — definición corta de cada término (tramo, avance, dayslate, etc.).
- `FUENTES_DATOS.md` — las 4 tablas de Athena del proyecto (3 base + la nueva de
  asignaciones), su grano y sus quirks.
- `LINAJE.md` — de qué sistema viene cada columna (Mambu, OkaAPI, o calculada internamente).
- `SEGUIMIENTO.md` — tabla mes a mes de proyectado vs. real (empieza con junio 2026).
- `plan_analisis.md` — bitácora cronológica completa (el historial crudo, incluye el
  historial de los enfoques descontinuados).
- `guia_tecnica_recupero.md` — guía técnica externa con SQL replicable.
- `enfoque_acumulado.md`, `enfoque_capital_asegurado.md` — un archivo por enfoque (los
  únicos 2 vigentes), ver "Índice de enfoques" arriba.
- `avance_cobranza_fase.md` — análisis puntual por fase de cobranza, ver sección arriba.
- `reconciliacion_vw_seguimiento_temprana.md` — reconciliación contra vista externa
  oficial, punto ciego de `dayslate` (bug 14) — **5/5 pendientes cerrados 2026-08-20**. SQL
  en `reconciliacion_temprana.sql` (julio), `reconciliacion_agosto.sql` (agosto) e
  `investigacion_frontera_mes_fantasma.sql` (hueco de frontera de mes, fix adoptado).
- `PENDIENTES.md` — plan de continuación accionable para los 2 enfoques vigentes.
- `analisis_volumen_efectividad_agosto.md`/`.sql` — proyectado-vs-real mismo corte
  desagregado por segmento + descomposición volumen vs. efectividad de gestión (corte
  21-ago), cierra el pendiente de comparación grupo_control de bug 16.
- `validacion_universo_ejecucion.sql` — **(nuevo 2026-08-24)** valida si la REGLA de
  construcción del universo de calibración de curvas coincide con las reglas de ejecución
  real del negocio, tratando agosto como un mes histórico y cruzándolo contra
  `dts_asignaciones_gestiones_cobranza` (V0 rangos, V1 cruce con motivos, V2 desglose
  stock/nuevos por situación de ejecución). Resultado en bug 19 de `BUGS.md`.
