import pandas as pd
from typing import Literal
from anthropic import Anthropic
from pydantic import BaseModel, ValidationError

# 1. EL CLIENTE
client = Anthropic()

categorias= Literal["cobros", "fraude", "debitos", "condiciones", "canales", "cancelacion", "otros"]

# 2. EL MOLDE: los campos y valores permitidos
class Clasificacion(BaseModel):
    categoria_principal: categorias
    categoria: list[categorias] 

# 3. LAS REGLAS
reglas = """Eres un clasificador del origen que motivó un reclamo, si identificas más de una categoría debemos definir una categoria principal,
ambas usan las mismas 7 posibilidades cobros, fraude, debitos, condiciones, canales, cancelacion, otros, solo puede ser una de estas. 
Si el reclamo tiene más de una categoria, elige como principal la de mayor prioridad según este orden: fraude > debitos > cobros > cancelacion > condiciones > canales > otros
Devuelve siempre la categoría principal y la lista de categorías. Si el reclamo tiene una sola categoría, la lista tiene un solo elemento y la principal es esa misma. La categoría principal siempre debe estar incluida en la lista.

Definiciones:
- fraude: operaciones, compras, retiros o transferencias que el cliente no reconoce ni autorizó.
- debitos: cargos de recibos domiciliados o compras autorizadas por el cliente pero procesados mal (duplicados, cuenta equivocada, no pagados, monto incorrecto, baja no aplicada).
- cobros: comisiones, cuotas o intereses que el banco cobró y el cliente considera indebidos o no informados.
- cancelacion: el cliente pidió cerrar o dar de baja un producto y no se ejecutó o le siguen cobrando.
- condiciones: el producto no cumple lo prometido al venderlo (tasas, bonificaciones, regalos, límites, requisitos).
- canales: problemas con la web, el teléfono, la oficina, el cajero o la atención del gestor.
- otros: solo si ninguna de las anteriores aplica.

Responde solo con un JSON, sin texto adicional, con este formato:
{"categoria_principal": "...", "categoria": ["...", "..."]}

"""

# 4. PEDIDO + VALIDACIÓN + REINTENTO
def clasificar(comentario, max_intentos=2):
    for intento in range(max_intentos):
        respuesta = client.messages.create(
            model="claude-haiku-5-5",
            max_tokens=100,
            thinking={"type": "disabled"},
            system=reglas,
            messages=[{"role": "user", "content": comentario}],
        )
        texto = respuesta.content[0].text
        print(f"Intento {intento + 1} | stop_reason: {respuesta.stop_reason} | "
              f"tokens entrada: {respuesta.usage.input_tokens}, salida: {respuesta.usage.output_tokens}")
        try:
            return Clasificacion.model_validate_json(texto)
        except ValidationError as e:
            print(f"Falló la validación: {e}")
    return None

# 5. PRUEBA
comentarios = pd.read_csv(r"data\reclamos_sinteticos.csv", sep=",")


resultados = []                                   # 1. lista vacía antes del bucle

for c, d in zip(comentarios["id_reclamo"], comentarios["texto"]):
    resultado = clasificar(d)                     # se manda el TEXTO, no el ID
    if resultado is not None:
        resultados.append({"id_reclamo": c, **resultado.model_dump()})
    else:
        resultados.append({"id_reclamo": c, "categoria_principal": None, "categoria": None})

tabla = pd.DataFrame(resultados)                  # 3. fuera del bucle
print(tabla)
tabla.to_csv("data/clasificacion_reclamos.csv", index=False)