Un agente no hace una llamada al modelo: hace varias, y cada una cuesta.

## La cuenta

Cada llamada cobra los tokens de entrada y los de salida, cada uno a su precio. Como cada vuelta reenvía el historial, la entrada crece aunque la respuesta sea corta. A eso se suman los reintentos y las herramientas que llaman a servicios pagos.

==El costo de un agente crece con las vueltas, no solo con el largo de la respuesta.==

## Un ejemplo con números inventados {ejemplo}

`limites.py` simula tres vueltas con 400, 550 y 700 tokens de entrada y 30 de salida cada una: 1650 de entrada y 90 de salida. Con un precio ficticio de 3 dólares por millón de tokens de entrada y 15 por millón de salida, da US$ 0,0063. Los tokens y el precio son inventados: sirven para practicar la cuenta, no para presupuestar.

## Para llevarte {llevarte}

Para estimar el costo, contá las vueltas además de las palabras.
