-- =====================================================================
-- TAREA 28 -- REAL DE LOS ANTIGUOS POR TRAMO OFICIAL (1-8 / 9-30, firmado 2026-12-21), DICIEMBRE 2026.
-- Mismo universo que tarea25_real_v2.sql. El tramo es la mora del dia 1 y no cambia en el mes; la
-- cohorte del dia 1 va aparte porque en la definicion firmada es nueva. Salida: datos_tarea28/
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
    and fechaproceso >= '20261101'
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
  where a.fechaproceso between '20261101' and '20261231'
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
    from fotos where periodo = '202611'
  ) where rn = 1 and saldo > 0
)
, dac as (
  select c.id_ihfintech_loan as id_loan, c.fecha_calendario as fecha
  , coalesce(c.dias_atraso_cuota, 0) as mora, c.dni
  from dts_cobranza_creditos_calendario_diario c
  join prestamos p on p.id_loan = c.id_ihfintech_loan
  where p.status in ('ACTIVE','COMPLETED')
    and c.fecha_calendario between date '2026-11-01' and date '2026-12-31'
)
, dac_d1 as (
  select id_loan, mora, dni from dac where fecha = date '2026-12-01'
)
, dni_mora30 as (
  select distinct c.fecha_calendario as fecha, c.dni
  from dts_cobranza_creditos_calendario_diario c
  where c.fecha_calendario between date '2026-12-01' and date '2026-12-31'
    and c.dias_atraso_cuota > 30
    and c.dni is not null
)
, stock_seg as (
  select a.id_loan, a.saldo, a.reeng
  , case when c.mora = 1 then 'cohorte del dia 1' when c.mora <= 8 then '1-8' else '9-30' end as tramo
  , case when c.mora = 1 then 1 else 0 end as d1
  , case when m.dni is not null then 1 else 0 end as arrastre
  from ancla_final a
  join dac_d1 c on c.id_loan = a.id_loan
  left join dni_mora30 m on m.fecha = date '2026-12-01' and m.dni = c.dni
  where c.mora between 1 and 30 and a.status in ('ACTIVE','COMPLETED')
)
, obs as (
  select s.id_loan, s.tramo, s.saldo, f.dia
  , case when f.post_refin = 0 and f.saldo_ant > f.saldo then f.saldo_ant - f.saldo else 0 end as rebaje
  from stock_seg s
  join fotos f on f.id_loan = s.id_loan and f.periodo = '202612'
  where s.arrastre = 0
)
select 'pob' as tipo, tramo, 0 as dia, count(*) as creditos, round(sum(saldo), 2) as saldo
from stock_seg where arrastre = 0 group by 1, 2
union all
select 'act', tramo, dia, count(*), round(sum(saldo), 2) from (
  select id_loan, tramo, saldo, min(dia) as dia from obs where rebaje > 0 group by 1, 2, 3
) group by 1, 2, 3
union all
select 'reb', tramo, dia, count(*), round(sum(rebaje), 2) from obs where rebaje > 0 group by 1, 2, 3
order by 1, 2, 3
;
