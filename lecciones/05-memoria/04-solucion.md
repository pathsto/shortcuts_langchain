# Variante

1. La pausa se perdió. El «sí» no tiene a qué responder y Lucía tiene que empezar de nuevo. La tienda conserva los pedidos, pero nada se cancela.
2. El estado se recupera del archivo y la pausa se retoma, pero la tienda nueva vuelve a tener A-1002 en preparación y la cancelación anterior se perdió. Se cancela «ahora» por segunda vez: el agente sobrevivió al reinicio y la tienda no.
3. Se retoma la pausa y `Tienda.cancelar` vuelve a leer el estado: `ok: False` con «ya está enviado».

El caso 2 muestra que guardar el estado del agente no alcanza: los datos del negocio tienen que vivir en su propio lugar persistente.

# Transferencia

1. Ese servidor no tiene su avance: el formulario vuelve a empezar o falla. Es el mismo problema que `InMemorySaver` con un reinicio.
2. Cualquier servidor puede retomar, porque el estado ya no depende del proceso. Es la idea del checkpointer persistente.
3. Depende de la regla del trámite, pero conviene fijar un vencimiento. Y si retoma, hay que volver a validar lo que pudo cambiar, como requisitos o precios, antes de actuar.

La pregunta de la lectura sirve para cualquier sistema: cuánto puede durar una pausa y dónde vive mientras tanto.
