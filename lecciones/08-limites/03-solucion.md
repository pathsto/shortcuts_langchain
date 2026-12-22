# Compará tu predicción

Con una consulta y cuatro vueltas, `(4, 1)` deja tres bloqueos. El guion
sigue aunque reciba errores.

Con cuatro consultas permitidas y dos vueltas, `(2, 2)` deja cero
bloqueos de herramienta. Se agota primero el presupuesto de modelo.

## La regla en otro contexto

El buscador produce un mensaje, dos propuestas y una ejecución. Para
medir propuestas sumá las longitudes de `tool_calls`. Contar mensajes con
llamadas ocultaría la segunda.
