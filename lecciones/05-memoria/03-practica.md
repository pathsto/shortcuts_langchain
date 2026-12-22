# Variante

Usá `conversacion` de `con_langchain.py` con el guion `INSISTE`: el modelo consulta, pide cancelar A-1002, después pide la misma cancelación otra vez con otro id y al final responde. Para cada lista de decisiones, predecí qué pasa, cuántos intentos de cancelar registra la tienda y en qué estado queda A-1002:

1. `[True, True]`
2. `[True, False]`
3. `[True]`
4. `[True, True, True]`
5. `[True, "si"]`

# Transferencia

Una empresa aprueba gastos con un agente. Un gasto grande necesita dos aprobaciones: primero de la jefa del área y después de finanzas. Cada aprobación es una pausa distinta.

1. Finanzas guarda su «sí» de ayer y quiere usarlo para un gasto nuevo. ¿Debería funcionar?
2. La jefa aprueba y finanzas todavía no respondió. ¿El gasto se paga?
3. Alguien manda tres aprobaciones para un gasto que solo tenía dos pausas. ¿Qué debería pasar con la tercera?
