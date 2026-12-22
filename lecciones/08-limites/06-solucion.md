# Compará tu predicción

Usaría el grafo sin modelo si necesito guardar la pausa. Un flujo manual
también sirve si ya hay gestión de estado. Sin llamadas al modelo, mil
selecciones cuestan cero en tokens y no requieren tope de modelo.

Al rechazar A-1002 espero cero intentos. Si se envía durante la pausa y
se aprueba, espero un intento fallido y estado `enviado`. En producción
el guardado debe sobrevivir a reinicios.

## La regla en otro contexto

En el taller permitiría dos búsquedas y tres llamadas al modelo para
cerrar con una aclaración. Si ambas fallan, pediría el número de
reparación sin modificar nada. La ambigüedad justifica interpretar, no
delegar el permiso.
