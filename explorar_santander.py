import duckdb

con = duckdb.connect("data/santander.duckdb", read_only=True)


#con.execute("""
#    CREATE OR REPLACE TABLE santander AS
#    SELECT * FROM read_csv('data/raw/santander/train_ver2.csv', header=true, sample_size=-1)
#""")

#print(con.execute("SELECT COUNT(*) FROM santander").fetchone()[0])
#con.close()

consulta = """
    SELECT COUNT(*) as cantidad_filas, count(distinct ncodpers) as cod_cliente, count(distinct fecha_dato) as meses FROM santander

"""

consulta2 = """
    with cte as(SELECT *,   (ind_ahor_fin_ult1 + ind_aval_fin_ult1 + ind_cco_fin_ult1 + ind_cder_fin_ult1
    + ind_cno_fin_ult1 + ind_ctju_fin_ult1 + ind_ctma_fin_ult1 + ind_ctop_fin_ult1
    + ind_ctpp_fin_ult1 + ind_deco_fin_ult1 + ind_deme_fin_ult1 + ind_dela_fin_ult1
    + ind_ecue_fin_ult1 + ind_fond_fin_ult1 + ind_hip_fin_ult1 + ind_plan_fin_ult1
    + ind_pres_fin_ult1 + ind_reca_fin_ult1 + ind_tjcr_fin_ult1 + ind_valo_fin_ult1
    + ind_viv_fin_ult1
    + TRY_CAST(ind_nomina_ult1 AS INTEGER)
    + TRY_CAST(ind_nom_pens_ult1 AS INTEGER)
    + ind_recibo_ult1) as productos  FROM santander
        where fecha_dato = '2016-05-28' and ind_actividad_cliente = 1)
    
        select count(ncodpers) as clientes_activ, sum(case when productos = 1 then 1 else 0 end) as monoproducto, 
        ROUND(sum(case when productos = 1 then 1 else 0 end)/ count( ncodpers)*100,1) as porcentaje_monop,
        sum(case when productos is null then 1 else 0 end) as productos_nulos
        from cte

    

"""

consulta4 = """
    with cte as (
  SELECT *, (ind_ahor_fin_ult1 + ind_aval_fin_ult1 + ind_cco_fin_ult1 + ind_cder_fin_ult1
    + ind_cno_fin_ult1 + ind_ctju_fin_ult1 + ind_ctma_fin_ult1 + ind_ctop_fin_ult1
    + ind_ctpp_fin_ult1 + ind_deco_fin_ult1 + ind_deme_fin_ult1 + ind_dela_fin_ult1
    + ind_ecue_fin_ult1 + ind_fond_fin_ult1 + ind_hip_fin_ult1 + ind_plan_fin_ult1
    + ind_pres_fin_ult1 + ind_reca_fin_ult1 + ind_tjcr_fin_ult1 + ind_valo_fin_ult1
    + ind_viv_fin_ult1
    + TRY_CAST(ind_nomina_ult1 AS INTEGER)
    + TRY_CAST(ind_nom_pens_ult1 AS INTEGER)
    + ind_recibo_ult1) as productos
  FROM santander
  where fecha_dato = '2016-05-28' and ind_actividad_cliente = 1
),
resumen as (
  select
    sum(ind_ahor_fin_ult1) as cta_ahorro,
    sum(ind_aval_fin_ult1) as avales,
    sum(ind_cco_fin_ult1)  as cta_corriente,
    sum(ind_cder_fin_ult1) as derivados,
    sum(ind_cno_fin_ult1)  as cta_nomina,
    sum(ind_ctju_fin_ult1) as cta_junior,
    sum(ind_ctma_fin_ult1) as cta_mas_particular,
    sum(ind_ctop_fin_ult1) as cta_particular,
    sum(ind_ctpp_fin_ult1) as cta_particular_plus,
    sum(ind_deco_fin_ult1) as deposito_corto,
    sum(ind_deme_fin_ult1) as deposito_mediano,
    sum(ind_dela_fin_ult1) as deposito_largo,
    sum(ind_ecue_fin_ult1) as cta_digital,
    sum(ind_fond_fin_ult1) as fondos,
    sum(ind_hip_fin_ult1)  as hipoteca,
    sum(ind_plan_fin_ult1) as plan_pensiones,
    sum(ind_pres_fin_ult1) as prestamo,
    sum(ind_reca_fin_ult1) as impuestos,
    sum(ind_tjcr_fin_ult1) as tarjeta_credito,
    sum(ind_valo_fin_ult1) as valores,
    sum(ind_viv_fin_ult1)  as cta_vivienda,
    sum(TRY_CAST(ind_nomina_ult1 AS INTEGER))   as nomina,
    sum(TRY_CAST(ind_nom_pens_ult1 AS INTEGER)) as pensiones,
    sum(ind_recibo_ult1) as debito_automatico
  from cte
  where productos = 1
)
select producto, clientes,
       round(clientes * 100.0 / sum(clientes) over (), 1) as pct
from (unpivot resumen on columns(*) into name producto value clientes)
order by clientes desc

"""

consulta5 = """
    with cte as (
  SELECT *, (ind_ahor_fin_ult1 + ind_aval_fin_ult1 + ind_cco_fin_ult1 + ind_cder_fin_ult1
    + ind_cno_fin_ult1 + ind_ctju_fin_ult1 + ind_ctma_fin_ult1 + ind_ctop_fin_ult1
    + ind_ctpp_fin_ult1 + ind_deco_fin_ult1 + ind_deme_fin_ult1 + ind_dela_fin_ult1
    + ind_ecue_fin_ult1 + ind_fond_fin_ult1 + ind_hip_fin_ult1 + ind_plan_fin_ult1
    + ind_pres_fin_ult1 + ind_reca_fin_ult1 + ind_tjcr_fin_ult1 + ind_valo_fin_ult1
    + ind_viv_fin_ult1
    + TRY_CAST(ind_nomina_ult1 AS INTEGER)
    + TRY_CAST(ind_nom_pens_ult1 AS INTEGER)
    + ind_recibo_ult1) as productos
  FROM santander
  where fecha_dato = '2016-05-28' and ind_actividad_cliente = 1
),
resumen as (
  select
    sum(ind_ahor_fin_ult1) as cta_ahorro,
    sum(ind_aval_fin_ult1) as avales,
    sum(ind_cco_fin_ult1)  as cta_corriente,
    sum(ind_cder_fin_ult1) as derivados,
    sum(ind_cno_fin_ult1)  as cta_nomina,
    sum(ind_ctju_fin_ult1) as cta_junior,
    sum(ind_ctma_fin_ult1) as cta_mas_particular,
    sum(ind_ctop_fin_ult1) as cta_particular,
    sum(ind_ctpp_fin_ult1) as cta_particular_plus,
    sum(ind_deco_fin_ult1) as deposito_corto,
    sum(ind_deme_fin_ult1) as deposito_mediano,
    sum(ind_dela_fin_ult1) as deposito_largo,
    sum(ind_ecue_fin_ult1) as cta_digital,
    sum(ind_fond_fin_ult1) as fondos,
    sum(ind_hip_fin_ult1)  as hipoteca,
    sum(ind_plan_fin_ult1) as plan_pensiones,
    sum(ind_pres_fin_ult1) as prestamo,
    sum(ind_reca_fin_ult1) as impuestos,
    sum(ind_tjcr_fin_ult1) as tarjeta_credito,
    sum(ind_valo_fin_ult1) as valores,
    sum(ind_viv_fin_ult1)  as cta_vivienda,
    sum(TRY_CAST(ind_nomina_ult1 AS INTEGER))   as nomina,
    sum(TRY_CAST(ind_nom_pens_ult1 AS INTEGER)) as pensiones,
    sum(ind_recibo_ult1) as debito_automatico
  from cte
  where productos = 2 and ind_cco_fin_ult1 =1
)
select producto, clientes,
       round(clientes * 100.0 / sum(clientes) over (), 1) as pct
from (unpivot resumen on columns(*) into name producto value clientes)
where producto <> 'cta_corriente'
order by clientes desc

"""


consulta6 = """
    with cte as (
  SELECT *, (ind_ahor_fin_ult1 + ind_aval_fin_ult1 + ind_cco_fin_ult1 + ind_cder_fin_ult1
    + ind_cno_fin_ult1 + ind_ctju_fin_ult1 + ind_ctma_fin_ult1 + ind_ctop_fin_ult1
    + ind_ctpp_fin_ult1 + ind_deco_fin_ult1 + ind_deme_fin_ult1 + ind_dela_fin_ult1
    + ind_ecue_fin_ult1 + ind_fond_fin_ult1 + ind_hip_fin_ult1 + ind_plan_fin_ult1
    + ind_pres_fin_ult1 + ind_reca_fin_ult1 + ind_tjcr_fin_ult1 + ind_valo_fin_ult1
    + ind_viv_fin_ult1
    + TRY_CAST(ind_nomina_ult1 AS INTEGER)
    + TRY_CAST(ind_nom_pens_ult1 AS INTEGER)
    + ind_recibo_ult1) as productos
  FROM santander
  where fecha_dato = '2016-05-28' and ind_actividad_cliente = 1
),
resumen as (
  select segmento, count(ncodpers) cantidad, ROUND(count(ncodpers)/ (select count(*) from cte where productos = 1 and ind_cco_fin_ult1 =1)*100,1)  as pct
  from cte
  where productos = 1 and ind_cco_fin_ult1 =1
  group by segmento
)
select * from resumen order by cantidad desc

"""

consulta3 = """
   select count(*), count(distinct ncodpers) from santander
    where fecha_dato = '2016-05-28'

"""


consultaA = """
   select ncodpers, fecha_dato, ind_tjcr_fin_ult1 as tarj_cred, 
   LAG (ind_tjcr_fin_ult1) OVER (PARTITION BY ncodpers ORDER BY fecha_dato) as tarj_cred_ant,
   LEAD (ind_tjcr_fin_ult1) OVER (PARTITION BY ncodpers ORDER BY fecha_dato) as tarj_cred_sig,
   LAG (fecha_dato) OVER (PARTITION BY ncodpers ORDER BY fecha_dato) as fecha_ant,
   LEAD (fecha_dato) OVER (PARTITION BY ncodpers ORDER BY fecha_dato) as fecha_sig
   from santander
   where ncodpers = 17222

"""


consultaB = """
   with base as (select ncodpers, fecha_dato, ind_tjcr_fin_ult1 as tarj_cred, 
   LAG (ind_tjcr_fin_ult1) OVER (PARTITION BY ncodpers ORDER BY fecha_dato) as tarj_cred_ant,
   LEAD (ind_tjcr_fin_ult1) OVER (PARTITION BY ncodpers ORDER BY fecha_dato) as tarj_cred_sig,
   LAG (fecha_dato) OVER (PARTITION BY ncodpers ORDER BY fecha_dato) as fecha_ant,
   LEAD (fecha_dato) OVER (PARTITION BY ncodpers ORDER BY fecha_dato) as fecha_sig
   from santander)
   
  select count(*) as filas_total,
  sum(CASE WHEN fecha_ant <> fecha_dato - INTERVAL 1 MONTH THEN 1 ELSE 0 END) as saltos_ant,
  sum(CASE WHEN fecha_sig <> fecha_dato + INTERVAL 1 MONTH THEN 1 ELSE 0 END) as saltos_sig
  from base 

"""


consultaC = """
   with base as (select ncodpers, fecha_dato, ind_tjcr_fin_ult1 as tarj_cred, 
   LAG (ind_tjcr_fin_ult1) OVER (PARTITION BY ncodpers ORDER BY fecha_dato) as tarj_cred_ant,
   LEAD (ind_tjcr_fin_ult1) OVER (PARTITION BY ncodpers ORDER BY fecha_dato) as tarj_cred_sig,
   LAG (fecha_dato) OVER (PARTITION BY ncodpers ORDER BY fecha_dato) as fecha_ant,
   LEAD (fecha_dato) OVER (PARTITION BY ncodpers ORDER BY fecha_dato) as fecha_sig,
   MAX(ind_tjcr_fin_ult1) OVER (
    PARTITION BY ncodpers
    ORDER BY fecha_dato
    ROWS BETWEEN 2 FOLLOWING AND UNBOUNDED FOLLOWING
    ) AS recuperan_despues
   from santander)
   
   
  select fecha_dato,
  sum(CASE WHEN recuperan_despues = 1 and  tarj_cred_ant= 1 and tarj_cred = 0 and tarj_cred_sig= 0 THEN 1 ELSE 0 END) as recuperan_dsp,
  sum(CASE WHEN tarj_cred_ant = 1  and tarj_cred = 0 and tarj_cred_sig= 0 THEN 1 ELSE 0 END) as abandonos,
  sum(CASE WHEN recuperan_despues = 1 and  tarj_cred_ant= 1 and tarj_cred = 0 and tarj_cred_sig= 0 THEN 1 ELSE 0 END)/ sum(CASE WHEN tarj_cred_ant = 1  and tarj_cred = 0 and tarj_cred_sig= 0 THEN 1 ELSE 0 END) as pct
  from base 
  where fecha_ant = fecha_dato - INTERVAL 1 MONTH and fecha_sig= fecha_dato + INTERVAL 1 MONTH
  group by fecha_dato

"""

consultaD = """
   WITH largo AS (
  UNPIVOT (
    SELECT ncodpers, fecha_dato, segmento,
      ind_recibo_ult1
    FROM santander
  )
  ON COLUMNS(* EXCLUDE (ncodpers, fecha_dato, segmento))
  INTO NAME producto VALUE tiene
)
   
   ,base as (select ncodpers, fecha_dato, tiene as tarj_cred, producto,
     LAG(tiene) OVER (PARTITION BY ncodpers, producto ORDER BY fecha_dato) as tarj_cred_ant,
     LEAD(tiene) OVER (PARTITION BY ncodpers, producto ORDER BY fecha_dato) as tarj_cred_sig,
     LAG(fecha_dato) OVER (PARTITION BY ncodpers, producto ORDER BY fecha_dato) as fecha_ant,
     LEAD(fecha_dato) OVER (PARTITION BY ncodpers, producto ORDER BY fecha_dato) as fecha_sig,
     MAX(tiene) OVER (
      PARTITION BY ncodpers, producto
      ORDER BY fecha_dato
      ROWS BETWEEN 2 FOLLOWING AND UNBOUNDED FOLLOWING
      ) AS recuperan_despues,
      segmento
     from largo) 


  select segmento, 
  sum(CASE WHEN tarj_cred_ant = 1 THEN 1 ELSE 0 END) as tenian_mes_ant,
  sum(CASE WHEN recuperan_despues = 1 and  tarj_cred_ant= 1 and tarj_cred = 0 and tarj_cred_sig= 0 THEN 1 ELSE 0 END) as recuperan_dsp,
  sum(CASE WHEN tarj_cred_ant = 1  and tarj_cred = 0 and tarj_cred_sig= 0 THEN 1 ELSE 0 END) as abandonos,
  sum(CASE WHEN recuperan_despues = 0 and tarj_cred_ant = 1 and tarj_cred = 0 and tarj_cred_sig = 0 THEN 1 ELSE 0 END) as abandonos_def, 
  100.0 * sum(CASE WHEN recuperan_despues = 0 and tarj_cred_ant = 1 and tarj_cred = 0 and tarj_cred_sig = 0 THEN 1 ELSE 0 END)
  / sum(CASE WHEN tarj_cred_ant = 1 THEN 1 ELSE 0 END) as pct_def
  from base 
  where fecha_ant = fecha_dato - INTERVAL 1 MONTH and fecha_sig= fecha_dato + INTERVAL 1 MONTH and fecha_dato between DATE '2015-02-28' and '2015-10-28'
  and producto = 'ind_recibo_ult1'
  group by segmento 

"""



con.sql(consultaD).show(max_rows=50)
#con.sql("DESCRIBE santander").show(max_rows=50)
con.close()