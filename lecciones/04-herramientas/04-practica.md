# Variante

Cada línea usa una `Tienda()` nueva. Predecí qué devuelve la última llamada y si cambia algún pedido:

1. `cancelar("A-1002")`
2. `cancelar("A-1001")`
3. `cancelar("A-9999")`
4. `consultar("A-1002")`; después alguien pone A-1002 en `"cancelado"`; después `cancelar("A-1002")`
5. `consultar("A-1001")` diez veces seguidas. ¿Cambió algo en `pedidos`? ¿Y en `registro`?

# Transferencia

Un cine quiere un agente con estas herramientas. Para cada una, decidí si lee o cambia, si va en `interrupt_on` y qué tendría que volver a leer al ejecutar:

| Herramienta | Qué hace |
|---|---|
| a | `ver_funciones(pelicula)` |
| b | `reservar_butaca(funcion_id, butaca)` |
| c | `marcar_aviso_leido(aviso_id)` |
| d | `modificar_reserva(reserva_id, campos)`, que acepta cualquier campo |
