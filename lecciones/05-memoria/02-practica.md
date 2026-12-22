# Variante

Con la función `invocar` de la lectura y `guardado` vacío al empezar, predecí lo que devuelve la última llamada de cada secuencia:

1. `invocar("lucia", "a")`, `invocar("tomas", "b")`, `invocar("lucia", "c")`
2. `invocar("Lucia", "a")`, `invocar("lucia", "b")`
3. `invocar("lucia", "a")`; después se ejecuta `guardado = {}`; después `invocar("lucia", "b")`

# Transferencia

Un comercio arma el `thread_id` de su agente de cuatro maneras. Para cada una, decidí qué problema trae:

| Opción | `thread_id` |
|---|---|
| a | El nombre de pila del cliente |
| b | Un valor al azar nuevo en cada mensaje |
| c | El número de pedido |
| d | Un identificador de sesión que se crea al abrir el chat y se guarda con la cuenta |
