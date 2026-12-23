-- =====================================================================
-- TAREA 28, PASO 5 -- La matriz de stock de tarea24_v2_matriz_stock.sql extendida a 202611, solo
-- para tener poblacion y real de sep-nov 2026 en el backtest. La curva de stock NO cambia: usa la
-- ventana fija 202504-202606 de la matriz vigente (curvas_v2.MS).
-- Salida: datos_tarea28/matriz_stock_202611.csv
-- =====================================================================
with loan_chain as (
  select id_ihfintech_loan, max(flg_last_loan_in_chain) as last_in_chain
  from dts_cobranza_creditos_cuotas group by 1
)
, prestamos as (
  select b.id_ihfintech_loan as id_loan, b.amountfinanced
  , case when coalesce(lc.last_in_chain, 1) = 1 then 0 else 1 end as reeng
  from dts_okaapi_loans b
  left join loan_chain lc on lc.id_ihfintech_loan = b.id_ihfintech_loan
  where b.status in ('ACTIVE','COMPLETED') and b.amountfinanced > 0
)
, cierre_refin as (
  select _datos_adicionales_loan_accounts_id_ihfintech as id_loan, min(fechaproceso) as f_cierre
  from dts_mambu_loans_hist
  where accountsubstate in ('REFINANCED', 'RESCHEDULED')
    and fechaproceso >= '20241125'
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
  where a.fechaproceso between '20241125' and '20261201'
)
, fotos as (
  select
    substr(d.fechaproceso,1,6)                  as periodo
  , d.fechaproceso
  , cast(substr(d.fechaproceso,7,2) as int)     as dia
  , d.id_loan, d.saldo, p.amountfinanced, p.reeng
  , lag(d.saldo) over (partition by d.id_loan order by d.fechaproceso) as saldo_ant
  , case when cr.f_cierre is not null and d.fechaproceso >= cr.f_cierre then 1 else 0 end as post_refin
  from mambu_dedup d
  join prestamos p on p.id_loan = d.id_loan
  left join cierre_refin cr on cr.id_loan = d.id_loan
  where d.rn_dedup = 1
)
, dac as (
  select c.id_ihfintech_loan as id_loan, c.fecha_calendario as fecha
  , coalesce(c.dias_atraso_cuota, 0) as mora, c.dni
  from dts_cobranza_creditos_calendario_diario c
  join prestamos p on p.id_loan = c.id_ihfintech_loan
  where c.fecha_calendario between date '2024-12-01' and date '2026-11-01'
)
, dac_cierre as (
  select id_loan, fecha, mora, dni
  , row_number() over (partition by id_loan, date_trunc('month', fecha) order by fecha desc) as rn
  from dac
  where fecha <= date '2026-10-31'
)
, dni_mora30 as (
  select distinct c.fecha_calendario as fecha, c.dni
  from dts_cobranza_creditos_calendario_diario c
  where c.fecha_calendario between date '2025-01-01' and date '2026-11-01'
    and day(c.fecha_calendario) = 1
    and c.dias_atraso_cuota > 30
    and c.dni is not null
)
, stock as (
  select 'v1' as definicion
  , date_add('month', 1, date_trunc('month', c.fecha)) as dia1
  , c.id_loan, c.mora, 0 as d1, c.dni
  , f.saldo as saldo_inicial, f.amountfinanced, f.reeng
  from dac_cierre c
  join fotos f on f.id_loan = c.id_loan and f.fechaproceso = date_format(c.fecha, '%Y%m%d')
  where c.rn = 1 and c.mora between 1 and 30 and f.saldo > 0

  union all

  select 'v2'
  , c.fecha
  , c.id_loan, c.mora, case when c.mora = 1 then 1 else 0 end, c.dni
  , f.saldo, f.amountfinanced, f.reeng
  from dac c
  join fotos f on f.id_loan = c.id_loan
    and f.fechaproceso = date_format(date_add('day', -1, c.fecha), '%Y%m%d')
  where day(c.fecha) = 1 and c.fecha >= date '2025-01-01'
    and c.mora between 1 and 30 and f.saldo > 0
)
, stock_seg as (
  select s.definicion, date_format(s.dia1, '%Y%m') as periodo_meta, s.id_loan, s.saldo_inicial
  , s.d1, s.reeng
  , case when s.mora between 1 and 8  then 'a. 1-8'
         when s.mora between 9 and 15 then 'b. 9-15'
         else                              'c. 16-30' end as tramo
  , case when s.saldo_inicial >= 0.9*s.amountfinanced then 'a. avance <10%'
         when s.saldo_inicial >= 0.6*s.amountfinanced then 'b. avance 10-40%'
         when s.saldo_inicial >= 0.3*s.amountfinanced then 'c. avance 40-70%'
         else 'd. avance 70%+' end as avance_band
  , case when m.dni is not null then 1 else 0 end as arrastre
  from stock s
  left join dni_mora30 m on m.fecha = s.dia1 and m.dni = s.dni
  where s.dia1 between date '2025-01-01' and date '2026-11-01'
)
, obs as (
  select s.definicion, s.periodo_meta, s.tramo, s.avance_band, s.d1, s.arrastre, s.reeng
  , s.id_loan, s.saldo_inicial, f.dia
  , case when f.post_refin = 0 and f.saldo_ant > f.saldo then f.saldo_ant - f.saldo else 0 end as rebaje
  from stock_seg s
  join fotos f on f.id_loan = s.id_loan and f.periodo = s.periodo_meta
)
, primer_pago as (
  select definicion, periodo_meta, tramo, avance_band, d1, arrastre, reeng, id_loan, saldo_inicial
  , min(dia) as dia
  from obs where rebaje > 0
  group by 1, 2, 3, 4, 5, 6, 7, 8, 9
)
select 'base' as tipo, definicion, periodo_meta, tramo, avance_band, d1, arrastre, reeng, -1 as dia
, round(sum(saldo_inicial), 2) as saldo, count(*) as creditos
from stock_seg
group by 1, 2, 3, 4, 5, 6, 7, 8, 9

union all

select 'act', definicion, periodo_meta, tramo, avance_band, d1, arrastre, reeng, dia
, round(sum(saldo_inicial), 2), count(*)
from primer_pago
group by 1, 2, 3, 4, 5, 6, 7, 8, 9

union all

select 'reb', definicion, periodo_meta, tramo, avance_band, d1, arrastre, reeng, dia
, round(sum(rebaje), 2), count(*)
from obs where rebaje > 0
group by 1, 2, 3, 4, 5, 6, 7, 8, 9

order by 2, 3, 4, 5, 6, 7, 8, 1, 9
;
