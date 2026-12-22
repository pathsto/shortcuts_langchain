# El costo de volver a preguntar

Tres respuestas de treinta tokens no cuestan lo mismo si cada una
arrastra más historial. Rehacé la cuenta de `limites.py` con precios
ficticios en dólares por millón.

Ejecutá el ejemplo en `proyecto/codigo` con las dependencias de
`requirements.txt`. No necesitás clave de API.

```python
entradas = [400, 550, 700]
costos = []
for n in entradas:
    costos.append((n * 3 + 30 * 15) / 1_000_000)
print(costos)
print(round(sum(costos), 6))
```

## Cómo leer el resultado

Las vueltas cuestan 0,00165, 0,00210 y 0,00255. Cada una agrega 150
tokens de entrada respecto de la anterior, equivalentes a 0,00045
adicionales.

Otra comprobación: 1650 de entrada por 3 y 90 de salida por 15 suman 6300
antes de dividir por un millón. Total: US$ 0,0063.

Esto cubre solo esas llamadas simuladas. Un reintento que procesa de
nuevo el historial o un servicio pago de consulta requeriría otra
partida.
