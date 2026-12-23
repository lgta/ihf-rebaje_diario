-- =====================================================================
-- TAREA 28, PASO 3 -- UNIVERSO DE LA META CONTRA LA COHORTE FORMAL
-- cobranzas_fct_cohorte_asignacion, credito por credito. NOVIEMBRE 2026.
-- Nuestro lado: CTE de tarea25_real_v2.sql sin cambios. antiguo = en mora 2-30 el dia 1;
-- 'nuevo d1' = entro en mora el dia 1; 'nuevo' = entro despues. Cohorte: la fila vintage del
-- credito (flg_vintage_credito = 1) en TODAS las fases. No usa tipo_mora para cuadrar.
-- Los motivos los asigna cuadre_tarea28.py. Sin DNI. Salida: datos_tarea28/cuadre_202611.csv
-- =====================================================================
with loan_chain as (
  select id_ihfintech_loan, max(flg_last_loan_in_chain) as last_in_chain
  from dts_cobranza_creditos_cuotas group by 1
)
, prestamos as (
  select b.id_ihfintech_loan as id_loan, b.amountfinanced, b.status
  , case when coalesce(lc.last_in_chain, 1) = 1 then 0 else 1 end as reeng
  from dts_okaapi_loans b
  left join loan_chain lc on lc.id_ihfintech_loan = b.id_ihfintech_loan
  where b.amountfinanced > 0
)
, cierre_refin as (
  select _datos_adicionales_loan_accounts_id_ihfintech as id_loan, min(fechaproceso) as f_cierre
  from dts_mambu_loans_hist
  where accountsubstate in ('REFINANCED', 'RESCHEDULED')
    and fechaproceso >= '20261001'
  group by 1
)
, mambu_dedup as (
  select
    a._datos_adicionales_loan_accounts_id_ihfintech as id_loan
  , a.fechaproceso, a.balances_principalbalance as saldo
  , row_number() over (
      partition by a._datos_adicionales_loan_accounts_id_ihfintech, a.fechaproceso
      order by (case when a.balances_principalbalance <> 0 then 0 else 1 end),
               a.lastmodifieddate desc, a.id desc) as rn_dedup
  from dts_mambu_loans_hist a
  where a.fechaproceso between '20261001' and '20261130'
)
, fotos as (
  select d.id_loan, d.fechaproceso, substr(d.fechaproceso,1,6) as periodo
  , cast(substr(d.fechaproceso,7,2) as int) as dia
  , d.saldo, p.amountfinanced, p.status, p.reeng
  , lag(d.saldo) over (partition by d.id_loan order by d.fechaproceso) as saldo_ant
  , case when cr.f_cierre is not null and d.fechaproceso >= cr.f_cierre then 1 else 0 end as post_refin
  from mambu_dedup d
  join prestamos p on p.id_loan = d.id_loan
  left join cierre_refin cr on cr.id_loan = d.id_loan
  where d.rn_dedup = 1
)
, ancla_final as (
  select id_loan, saldo, amountfinanced, status, reeng from (
    select id_loan, saldo, amountfinanced, status, reeng
    , row_number() over (partition by id_loan order by fechaproceso desc) as rn
    from fotos where periodo = '202610'
  ) where rn = 1 and saldo > 0
)
, dac as (
  select c.id_ihfintech_loan as id_loan, c.fecha_calendario as fecha
  , coalesce(c.dias_atraso_cuota, 0) as mora, c.dni
  from dts_cobranza_creditos_calendario_diario c
  join prestamos p on p.id_loan = c.id_ihfintech_loan
  where p.status in ('ACTIVE','COMPLETED')
    and c.fecha_calendario between date '2026-10-01' and date '2026-11-30'
)
, dac_d1 as (
  select id_loan, mora, dni from dac where fecha = date '2026-11-01'
)
, dni_mora30 as (
  select distinct c.fecha_calendario as fecha, c.dni
  from dts_cobranza_creditos_calendario_diario c
  where c.fecha_calendario between date '2026-11-01' and date '2026-11-30'
    and c.dias_atraso_cuota > 30
    and c.dni is not null
)
, stock_seg as (
  select a.id_loan, a.saldo, a.reeng
  , case when c.mora = 1 then 1 else 0 end as d1
  , case when m.dni is not null then 1 else 0 end as arrastre
  from ancla_final a
  join dac_d1 c on c.id_loan = a.id_loan
  left join dni_mora30 m on m.fecha = date '2026-11-01' and m.dni = c.dni
  where c.mora between 1 and 30 and a.status in ('ACTIVE','COMPLETED')
)
, dac_lag as (
  select id_loan, fecha, mora, dni
  , lag(mora) over (partition by id_loan order by fecha) as mora_ant
  , row_number() over (partition by id_loan order by fecha) as nro_foto
  from dac
)
, entradas as (
  select l.id_loan, l.fecha as fecha_entrada, l.dni
  from dac_lag l
  where l.nro_foto > 1 and l.mora_ant = 0 and l.mora = 1
    and l.fecha between date '2026-11-01' and date '2026-11-30'
    and day(l.fecha) >= 2
    and not exists (select 1 from stock_seg s where s.id_loan = l.id_loan)
)
, entradas_saldo as (
  select e.id_loan, e.fecha_entrada, day(e.fecha_entrada) as dia_entrada
  , f.reeng, coalesce(f.saldo_ant, f.saldo) as saldo
  , case when m.dni is not null then 1 else 0 end as arrastre
  from entradas e
  join fotos f on f.id_loan = e.id_loan and f.fechaproceso = date_format(e.fecha_entrada, '%Y%m%d')
  left join dni_mora30 m on m.fecha = e.fecha_entrada and m.dni = e.dni
  where coalesce(f.saldo_ant, f.saldo) > 0 and f.status in ('ACTIVE','COMPLETED')
)
, nuestro as (
  select id_loan, max_by(grupo, orden) as grupo, max_by(f_ent, orden) as f_ent
  , max_by(saldo, orden) as saldo, max_by(arrastre, orden) as arrastre
  from (
    select id_loan, case when d1 = 1 then 'nuevo d1' else 'antiguo' end as grupo
    , date '2026-11-01' as f_ent, saldo, arrastre, 100 as orden
    from stock_seg
    union all
    select id_loan, 'nuevo', fecha_entrada, saldo, arrastre, 50 - dia_entrada
    from entradas_saldo
  ) group by 1
)
, coh as (
  select id_ihfintech_loan as id_loan, fase_estrategia, antiguo_nuevo, tipo_mora, fecha_ancla
  , dias_mora_ancla, max_dias_mora_dni, dias_mora_mes_anterior, capital_asignado_credito
  from cobranzas_fct_cohorte_asignacion
  where periodo = date '2026-11-01' and flg_vintage_credito = 1
)
, dias_asig as (select distinct fecha_ancla as f from coh where fase_estrategia = 'TEMPRANA')
, asig_pre as (
  select distinct aux02 as id_loan from dts_asignaciones_gestiones_cobranza
  where fecha_base between date '2026-11-01' and date '2026-11-30'
)
, base as (
  select coalesce(n.id_loan, c.id_loan) as id_loan, n.grupo, n.f_ent, n.saldo, n.arrastre
  , c.fase_estrategia, c.antiguo_nuevo, c.tipo_mora, c.fecha_ancla, c.dias_mora_ancla
  , c.max_dias_mora_dni, c.dias_mora_mes_anterior, c.capital_asignado_credito
  , (select min(f) from dias_asig where f >= n.f_ent) as f_asig
  from nuestro n full outer join coh c on c.id_loan = n.id_loan
  where n.id_loan is not null or c.fase_estrategia = 'TEMPRANA'
)
, dl as (
  select _datos_adicionales_loan_accounts_id_ihfintech as id_loan, fechaproceso, max(coalesce(dayslate, 0)) as dl
  from dts_mambu_loans_hist where fechaproceso between '20261031' and '20261130' group by 1, 2
)
, mb as (
  select _datos_adicionales_loan_accounts_id_ihfintech as id_loan, max(coalesce(dayslate, 0)) as dl_cierre
  from dts_mambu_loans_hist where fechaproceso = '20261031' group by 1
)
select b.id_loan, b.grupo, b.f_ent, b.saldo, b.arrastre
, b.fase_estrategia as fase, b.antiguo_nuevo, b.tipo_mora, b.fecha_ancla, b.dias_mora_ancla
, b.max_dias_mora_dni, b.dias_mora_mes_anterior as dma, b.capital_asignado_credito as capital
, b.f_asig, x.mora as mora_f_asig, z.mora as mora_cierre, d.mora as mora_d1, k.mora as mora_ancla
, k.mora_ant as mora_ant_ancla, mb.dl_cierre, a.saldo as saldo_cierre, p.status, p.reeng, fa.saldo as saldo_ancla
, case when s.id_loan is not null then 1 else 0 end as asignado_mes, y.mora as mora_f_asig_1
, w.dl as dl_vispera
from base b
left join dac x on x.id_loan = b.id_loan and x.fecha = b.f_asig
left join dac z on z.id_loan = b.id_loan and z.fecha = date '2026-10-31'
left join dac_d1 d on d.id_loan = b.id_loan
left join dac_lag k on k.id_loan = b.id_loan and k.fecha = b.fecha_ancla
left join dac y on y.id_loan = b.id_loan and y.fecha = date_add('day', 1, coalesce(b.f_asig, b.fecha_ancla))
left join asig_pre s on s.id_loan = b.id_loan
left join dl w on w.id_loan = b.id_loan
  and w.fechaproceso = date_format(date_add('day', -1, coalesce(b.fecha_ancla, b.f_asig)), '%Y%m%d')
left join mb on mb.id_loan = b.id_loan
left join ancla_final a on a.id_loan = b.id_loan
left join prestamos p on p.id_loan = b.id_loan
left join fotos fa on fa.id_loan = b.id_loan and fa.fechaproceso = date_format(date_add('day', -1, b.fecha_ancla), '%Y%m%d')
;
