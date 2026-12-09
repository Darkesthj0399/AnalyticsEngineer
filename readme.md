# Analytics Engineer: análisis de productos Santander

## Abandono de productos

**Tabla de origen:** `santander` (1 fila = cliente-mes; cada producto es una columna 0/1). Ene 2015 – may 2016.

**Definición:** un cliente abandona un producto en el mes t si:
- tenía el producto en t-1 (`fecha_dato - 1 mes`),
- no lo tiene en t ni en t+1 (`fecha_dato + 1 mes`),
- y el cliente está presente en la base en t y en t+1.

**Qué NO es abandono:**
- **Fuga del cliente:** el cliente deja de aparecer en la base. Se mide aparte (pérdida del cliente, no del producto). Ojo: 0,06 % de las filas son meses faltantes, no necesariamente fuga.
- **Vencimiento de depósitos a plazo** (deco, deme, dela): vencen por naturaleza. Es renovación, con otro dueño.

**Abandono definitivo:** además, el cliente no recupera el producto en ningún mes posterior hasta may 2016. Se trunca en los extremos del dataset.

**⚠ Alerta (pendiente de confirmar con el dueño del dato):** los indicadores parecen medir **uso y no tenencia**. La tarjeta de crédito muestra un abandono bruto de 6,6–8,9 % mensual, pero ~75 % la recupera después. El abandono definitivo de tarjeta es 2,6 % mensual (feb–oct 2015). Hasta confirmarlo, usar el abandono definitivo para decisiones.