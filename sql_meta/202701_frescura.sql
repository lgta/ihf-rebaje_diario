-- Que fotos hay y si estan completas: la del dia en curso tiene menos filas.
select 'mambu' as fuente, fechaproceso as dia, count(*) as filas, cast(max(lastmodifieddate) as varchar) as ultimo_cambio
from dts_mambu_loans_hist where fechaproceso between '20261229' and '20270131' group by 1, 2
union all
select 'calendario', date_format(fecha_calendario, '%Y%m%d'), count(*), ''
from dts_cobranza_creditos_calendario_diario where fecha_calendario between date '2026-12-29' and date '2026-12-23' group by 1, 2
order by 1, 2
;
