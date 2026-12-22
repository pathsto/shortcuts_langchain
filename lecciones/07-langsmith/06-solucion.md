# Compará tu predicción

Antes de retomar no hay intentos. Tras aprobar aparecen
`consultar_pedido` y `cancelar_pedido`, dos mensajes `success` y un
intento para A-1002.

El rechazo conserva la consulta y deja cero intentos. El mensaje `error`
se explica por la decisión, no por una excepción de la tienda.

## La regla en otro contexto

Buscá la decisión y el inicio del publicador. Una negativa bloquea ese
inicio. Una aprobación seguida de un intento fallido deja evidencia de
ejecución. Con una captura incompleta no concluyas solo por ausencia.
