# Compará tu predicción

Ambos siguen `START → consultar → END`. Hay cero preguntas, `None` y cero
intentos. Ni siquiera se consume una respuesta dentro del nodo de
confirmación.

A-1003 tiene `estado` igual a `cancelado`. X devuelve `error` igual a `no
existe`. En ambos casos `get("estado")` difiere de `preparando`.

## La regla en otro contexto

Guardá el motivo de la validación antes de salir. Un descuento cero no
distingue vencimiento de ausencia, igual que `resultado` no conserva por
sí solo la consulta.
