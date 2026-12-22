# Variante

1. 2: el hilo de Lucía ya tenía «a» y suma «c». El de Tomás no cuenta.
2. 1: `"Lucia"` y `"lucia"` son hilos distintos. El `thread_id` se compara tal cual: una mayúscula o una tilde lo convierten en otro hilo.
3. 1: borrar lo guardado es como reiniciar un `InMemorySaver`. La conversación anterior ya no existe.

El caso 2 es un error real: un identificador armado a partir de lo que escribe la persona puede partir una conversación en dos.

# Transferencia

| Opción | Problema |
|---|---|
| a | Dos clientes con el mismo nombre comparten hilo y se ven los mensajes. Es una fuga de datos |
| b | Cada mensaje empieza de cero: el agente no recuerda nada y una pausa nunca se puede retomar |
| c | Una persona que pregunta por dos pedidos tiene dos conversaciones; y un pedido de otra persona daría acceso a su hilo |
| d | La más razonable: un hilo por conversación, ligado a quien la empezó |

La regla es la del caso: el `thread_id` separa conversaciones, así que tiene que ser único por conversación y no adivinable a partir de datos de otra persona.
