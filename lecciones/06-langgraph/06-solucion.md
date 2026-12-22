# Compará tu predicción

Si otro ya canceló, hay un intento con `ok=True` y `ya estaba cancelado`.
No atribuyas el cambio a esta ejecución. Para A-1001 no hay intento ni
resultado.

Agregá `aviso: str`. Redirigí las salidas de consulta no elegible,
rechazo y cancelación a `avisar` y de ahí a `END`. Actualizá también los
destinos tipados. Con `None` leé el pedido, con rechazo explicá que no se
confirmó y con operación informá el motivo.

## La regla en otro contexto

Comprobá el identificador de reserva al asignar. Si coincide, informá que
ya estaba reservada. Si es otro, no sobrescribas la asignación ni
anuncies éxito.
