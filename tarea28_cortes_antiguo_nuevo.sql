-- TAREA 28 -- Cuanto cambia antiguo / nuevo segun la columna con que se corte, en TEMPRANA de la
-- cohorte formal: antiguo_nuevo (firmada) contra tipo_mora (Lambda; la usa la vista del reporte).
-- Salida: datos_tarea28/cortes_antiguo_nuevo.csv
select date_format(periodo, '%Y%m') as periodo, antiguo_nuevo, tipo_mora, count(*) as creditos
, round(sum(capital_asignado_credito)) as capital, round(sum(capital_recupero_total_mes_credito)) as recupero
, max(fecha_ancla) as ultima_ancla
from cobranzas_fct_cohorte_asignacion
where flg_vintage_credito = 1 and fase_estrategia = 'TEMPRANA'
group by 1, 2, 3 order by 1, 2, 3
;
