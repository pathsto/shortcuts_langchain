# Variante

Usá el guion `INSISTE` de `guiones.py` con `decisiones=[True, True]`: el modelo consulta, pide cancelar, Lucía aprueba, vuelve a pedir la misma cancelación, Lucía aprueba otra vez y el modelo responde.

1. ¿Cuántas llamadas al modelo hay?
2. ¿Cuántos mensajes recibe en cada una, contando el de sistema?
3. ¿Cuántos mensajes leyó en total?

# Transferencia

Ahora el modelo pide dos herramientas en la misma vuelta: consultar A-1001 y consultar A-1002. Después responde.

1. ¿Cuántos mensajes recibe en la segunda llamada?
2. ¿Sirve la regla de 2n de la lectura? ¿Por qué?
3. Caso borde: si en lugar de dos consultas el modelo pide una cancelación y Lucía la rechaza, ¿la llamada siguiente recibe menos mensajes porque la herramienta no corrió?
