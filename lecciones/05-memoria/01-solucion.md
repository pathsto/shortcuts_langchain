# Variante

1. Devuelve el mismo estado, sin cambios: sin decisión, la pausa sigue y no se ejecuta nada.
2. `ValueError`: «la decisión tiene que ser True o False, no 'si'». Un texto no decide, porque en Python `"no"` también es verdadero.
3. `TypeError`: un objeto `Tienda` no se puede convertir a JSON.
4. Vuelve como lista, `["A-1002", 2]`. JSON no tiene tuplas, y el código que espere una tupla puede fallar o comparar mal.

Los casos 3 y 4 explican dos decisiones del archivo: la tienda queda afuera del estado y la traza usa listas desde el principio, así lo guardado y lo recuperado son iguales.

# Transferencia

1. La pantalla actual, lo que ya se completó en cada una y un identificador del alquiler.
2. `datetime` y el conjunto fallan con `TypeError`; guardalos como texto ISO, por ejemplo `"2026-12-22T10:30"`, y como lista. La tupla se guarda, pero vuelve como lista.
3. Datos que viven en otro sistema y pueden cambiar, como el precio o si la bici sigue libre. Se vuelven a leer al confirmar, igual que `Tienda.cancelar` vuelve a leer el pedido.

La regla de la tienda se repite: el estado guarda dónde quedó la conversación, no una copia del mundo.
