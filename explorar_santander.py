import duckdb

con = duckdb.connect("data/santander.duckdb")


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

consultaE = """
    COPY (
    
    WITH CTE AS(select ncodpers, fecha_dato, segmento, ind_cco_fin_ult1, ind_ctma_fin_ult1, ind_tjcr_fin_ult1, ind_recibo_ult1, TRY_CAST(ind_nomina_ult1 AS BIGINT) as ind_nomina_ult1
        from santander
        where ind_cco_fin_ult1=1 or ind_ctma_fin_ult1=1 or ind_tjcr_fin_ult1=1 or ind_recibo_ult1=1 or TRY_CAST(ind_nomina_ult1 AS BIGINT)=1)
    
    select * from CTE USING SAMPLE reservoir(300 ROWS) REPEATABLE (42)
    
    ) TO 'data/muestra_reclamos.csv' (HEADER) 

"""

consultaF = """
    select count(*), SUM(CASE WHEN ind_cco_fin_ult1 = 0 AND ind_ctma_fin_ult1 =0 AND ind_tjcr_fin_ult1=0 AND ind_recibo_ult1 =0 AND ind_nomina_ult1=0 THEN 1 else 0 END) AS sin_producto,  SUM(CASE WHEN segmento is null then 1 end) as segmento_nulo      
    from 'data/muestra_reclamos.csv'
"""


consultaG = """
    select count(*), SUM(CASE WHEN categoria_principal is null then 1 else 0 END) AS sin_clasificar,  SUM(CASE WHEN categoria NOT LIKE '%' || categoria_principal || '%'  then 1 ELSE 0 end) as incoherentes      
    from 'data/clasificacion_reclamos.csv'
"""

consultaF = """
    CREATE TABLE dim_producto  (
    cod_producto varchar(25),
    columna_origen varchar(35),
    nombre varchar(45),
    familia varchar(15),
    vence BOOLEAN
    );

    INSERT INTO dim_producto VALUES 
    
    ('cta_corriente','ind_cco_fin_ult1','Cuenta corriente','cuentas',false),
('cta_particular','ind_ctop_fin_ult1','Cuenta particular','cuentas',false),
('cta_particular_plus','ind_ctpp_fin_ult1','Cuenta particular plus','cuentas',false),
('cta_mas_particular','ind_ctma_fin_ult1','Cuenta más particular','cuentas',false),
('cta_digital','ind_ecue_fin_ult1','Cuenta digital','cuentas',false),
('cta_ahorro','ind_ahor_fin_ult1','Cuenta de ahorros','cuentas',false),
('cta_nomina','ind_cno_fin_ult1','Cuenta nómina','cuentas',false),
('cta_junior','ind_ctju_fin_ult1','Cuenta junior','cuentas',false),
('cta_vivienda','ind_viv_fin_ult1','Cuenta vivienda','cuentas',false),
('dep_corto','ind_deco_fin_ult1','Depósito a plazo corto','depositos_plazo',true),
('dep_mediano','ind_deme_fin_ult1','Depósito a plazo mediano','depositos_plazo',true),
('dep_largo','ind_dela_fin_ult1','Depósito a plazo largo','depositos_plazo',true),
('tarjeta_credito','ind_tjcr_fin_ult1','Tarjeta de crédito','financiamiento',false),
('prestamo','ind_pres_fin_ult1','Préstamo','financiamiento',true),
('hipoteca','ind_hip_fin_ult1','Hipoteca','financiamiento',true),
('garantia','ind_aval_fin_ult1','Garantía','financiamiento',true),
('fondos','ind_fond_fin_ult1','Fondos de inversión','inversion',false),
('valores','ind_valo_fin_ult1','Valores','inversion',false),
('plan_pensiones','ind_plan_fin_ult1','Plan de pensiones','inversion',false),
('derivados','ind_cder_fin_ult1','Derivados','inversion',false),
('debito_automatico','ind_recibo_ult1','Débito automático','servicios',false),
('pago_impuestos','ind_reca_fin_ult1','Pago de impuestos','servicios',false),
('abono_nomina','ind_nomina_ult1','Abono de nómina','servicios',false),
('abono_pension','ind_nom_pens_ult1','Abono de pensión','servicios',false)
    
"""

consultaH = """
    select count(*), count(distinct cod_producto), count(distinct columna_origen)      
    from dim_producto
"""

consultaI = """
    select familia, count(*)      
    from dim_producto
    group by familia
"""

consultaJ = """
    select count(*)      
    from dim_producto
    where vence= true
"""

consultaA1 = """
    with cte as(select distinct ncodpers, fecha_alta, sexo, canal_entrada      
    from santander)

    , cte_2 as(select ncodpers, count(distinct fecha_alta) d_fecha, count(distinct sexo) d_sex, 
    count (distinct canal_entrada) d_canal
    from cte
    group by ncodpers)

    select  sum(CASE WHEN d_fecha>1 THEN 1 ELSE 0 END) AS fecha, sum(CASE WHEN d_sex>1 then 1 else 0 end) as sex,
      sum(CASE WHEN d_canal>1 THEN 1 ELSE 0 END) as canal from cte_2
   

"""

consultaA2 = """
    select count(canal_entrada) meses_no_nulos, SUM(CASE WHEN canal_entrada is null then 1 else 0 end) as meses_nulos      
    from santander

"""

consultaA3 = """
    
    CREATE OR REPLACE TABLE dim_cliente as
    with cte as(select ncodpers, fecha_alta, sexo, canal_entrada, ROW_NUMBER() OVER (PARTITION BY ncodpers order by fecha_dato desc) as fecha_dato_final
    from santander)

    select ncodpers, fecha_alta, sexo, canal_entrada
    from cte
    where fecha_dato_final = 1

"""

consultaA4 = """
    select count(*) filas, count(distinct ncodpers) clientes, sum(case when canal_entrada is null then 1 else 0 end) as canal_entrada_nulo      
    from dim_cliente

"""


consultaA5 = """
    
    CREATE OR REPLACE TABLE fct_cliente_mes as
    select ncodpers, fecha_dato, segmento, age, ind_actividad_cliente
    from santander

"""
consultaA6 = """
    select count(*) filas, count(distinct (ncodpers,fecha_dato)) combinacion     
    from fct_cliente_mes

"""

consultaA7 = """

    CREATE OR REPLACE TABLE fct_tenencia AS
    with cte as(select ncodpers, fecha_dato, ind_ahor_fin_ult1, ind_aval_fin_ult1, ind_cco_fin_ult1, ind_cder_fin_ult1,
    ind_cno_fin_ult1, ind_ctju_fin_ult1, ind_ctma_fin_ult1, ind_ctop_fin_ult1,
    ind_ctpp_fin_ult1, ind_deco_fin_ult1, ind_deme_fin_ult1, ind_dela_fin_ult1,
    ind_ecue_fin_ult1, ind_fond_fin_ult1, ind_hip_fin_ult1, ind_plan_fin_ult1,
    ind_pres_fin_ult1, ind_reca_fin_ult1, ind_tjcr_fin_ult1, ind_valo_fin_ult1,
    ind_viv_fin_ult1, ind_recibo_ult1, TRY_CAST(ind_nomina_ult1 AS BIGINT) as ind_nomina_ult1, TRY_CAST(ind_nom_pens_ult1 AS BIGINT) as ind_nom_pens_ult1
    from santander)

    ,cte_2 as (unpivot cte on columns(* EXCLUDE (ncodpers, fecha_dato)) into name columna_origen value tiene)

    select ncodpers, fecha_dato, c.columna_origen, d.cod_producto
    from cte_2 c join dim_producto d
    on c.columna_origen = d.columna_origen
    where tiene =1

"""

consultaA8 = """
    select count(distinct cod_producto)      
    from fct_tenencia

"""

consultaA9 = """

    with cte as(select ncodpers, fecha_dato, ind_ahor_fin_ult1, ind_aval_fin_ult1, ind_cco_fin_ult1, ind_cder_fin_ult1,
    ind_cno_fin_ult1, ind_ctju_fin_ult1, ind_ctma_fin_ult1, ind_ctop_fin_ult1,
    ind_ctpp_fin_ult1, ind_deco_fin_ult1, ind_deme_fin_ult1, ind_dela_fin_ult1,
    ind_ecue_fin_ult1, ind_fond_fin_ult1, ind_hip_fin_ult1, ind_plan_fin_ult1,
    ind_pres_fin_ult1, ind_reca_fin_ult1, ind_tjcr_fin_ult1, ind_valo_fin_ult1,
    ind_viv_fin_ult1, ind_recibo_ult1, TRY_CAST(ind_nomina_ult1 AS BIGINT) as ind_nomina_ult1, TRY_CAST(ind_nom_pens_ult1 AS BIGINT) as ind_nom_pens_ult1
    from santander)

    ,cte_2 as (unpivot cte on columns(* EXCLUDE (ncodpers, fecha_dato)) into name columna_origen value tiene)

    select count(*) from cte_2
    where tiene =1

"""


consultaA10 = """

    select count(*) from fct_tenencia

"""

consultaA11 = """

    select * from fct_cliente_mes

"""


consultaA12 = """

    CREATE OR REPLACE TABLE fct_reclamo AS

    select r.id_reclamo,r.ncodpers,r.fecha_hora,r.canal,d.cod_producto,r.texto,r.estado, c.categoria_principal
    , make_date(year(fecha_hora), month(fecha_hora), 28) as fecha_dato
    from 'data/reclamos_sinteticos.csv' r 
    left join dim_producto d
    on r.producto = d.columna_origen
    left join 'data/clasificacion_reclamos.csv' c
    on r.id_reclamo = c.id_reclamo

"""

consultaA13 = """

    select count(distinct id_reclamo) from fct_reclamo

"""

consultaA14 = """

    select sum(case when cod_producto is null then 1 else 0 end) as prod_nulos, sum(case when categoria_principal is null then 1 else 0 end) as cat_princ_nulos 
    from fct_reclamo

"""


consultaA15 = r"""

    CREATE OR REPLACE TABLE puente_reclamo_categoria AS
SELECT
    id_reclamo,
    unnest(string_split(
        regexp_replace(categoria, '[\[\]''" ]', '', 'g'),
        ','
    )) AS categoria
FROM 'data/clasificacion_reclamos.csv';

"""


consultaA16 = """

    select COUNT(DISTINCT id_reclamo) from puente_reclamo_categoria



"""


consultaA16 = """

    select p.familia, c.segmento, f.categoria_principal, count(distinct f.ncodpers) as cantidad_clientes
    , count(id_reclamo) cantidad_reclamos,  ROUND(count(id_reclamo)*100.0/SUM(count(id_reclamo)) OVER (),1) AS porcentaje
    from fct_reclamo f
    left join dim_producto p
    on f.cod_producto = p.cod_producto
    left join fct_cliente_mes c
    on f.fecha_dato = c.fecha_dato
    and f.ncodpers = c.ncodpers
    group by 1,2,3
    order by cantidad_reclamos desc



"""


consultaA17 = """

    select 
    e.categoria_principal categoria_princ_equipo,f.categoria_principal IA_categ_principal, count(*) cantidad
    from fct_reclamo f
    left join 'data/etiquetas_equipo.csv' e
    on f.id_reclamo = e.id_reclamo
    where e.categoria_principal <> f.categoria_principal
    group by e.categoria_principal, f.categoria_principal
    order by cantidad desc

"""
con.sql(consultaA17).show(max_rows=50)
#con.sql("DESCRIBE santander").show(max_rows=50)
con.close()