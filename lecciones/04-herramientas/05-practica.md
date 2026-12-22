# Variante

Con la clase `Puntos` de la lectura, empezando de cero cada vez, predecí el saldo final de Lucía:

1. `sumar("compra-77", "Lucía", 10)` y después `sumar("compra-78", "Lucía", 10)`.
2. `sumar("compra-77", "Lucía", 10)` tres veces.
3. `sumar("compra-77", "Lucía", 10)` y después `sumar("compra-77", "Lucía", 50)`.

En el caso 3, ¿el resultado es correcto? ¿Qué debería pasar?

# Transferencia

Un asistente del hogar tiene estas acciones. Decidí cuáles son idempotentes tal como están y, para las que no, cómo las harías seguras ante una repetición:

| Acción | Qué hace |
|---|---|
| a | `fijar_alarma("07:00")` |
| b | `posponer_alarma(10)`: diez minutos más tarde que la hora actual de la alarma |
| c | `apagar_luces("cocina")` |
| d | `pedir_garrafa()`: hace un pedido nuevo al proveedor |
