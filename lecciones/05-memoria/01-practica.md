# Variante

Partí del `estado` en pausa de la lectura, antes de guardarlo. Predecí qué pasa en cada caso:

1. `correr(estado, modelo, tienda)`, sin decisión.
2. `correr(estado, modelo, tienda, aprobar="si")`.
3. Antes de guardar, alguien agrega `estado["tienda"] = tienda` y después llama a `json.dumps(estado)`.
4. Alguien agrega `estado["ultimo"] = ("A-1002", 2)`, guarda con `json.dumps` y recupera con `json.loads`. ¿Qué tipo tiene `ultimo` al volver?

# Transferencia

Una app para alquilar bicicletas pide los datos en tres pantallas, y la persona puede cerrar el celular entre una y otra. Querés guardar el avance como JSON.

1. ¿Qué campos necesitás para retomar en la pantalla correcta?
2. ¿Qué pasa con cada uno de estos valores al guardarlos: la hora de inicio como `datetime`, los accesorios como conjunto `{"casco", "candado"}` y la estación como tupla `(12, 4)`?
3. ¿Qué no guardarías en ese estado?
