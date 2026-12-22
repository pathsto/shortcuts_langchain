Una herramienta puede ejecutarse dos veces sin que nadie lo quiera: por un reintento, un doble clic o una forma de retomar que repite el paso.

# Caso: cancelar dos veces

La guía de human-in-the-loop advierte que, si mandás varias respuestas juntas y una es inválida, volver a contestar puede ejecutar dos veces las otras herramientas. La de LangGraph explica que, al retomar, el nodo corre de nuevo desde el principio. `Tienda.cancelar` está preparada para eso. Sin instalar nada, desde `proyecto/codigo/`:

```python
from tienda import Tienda

t = Tienda()
print(t.cancelar("A-1002")["motivo"])  # cancelado ahora
print(t.cancelar("A-1002")["motivo"])  # ya estaba cancelado
print(t.pedidos["A-1002"]["estado"])   # cancelado
print(t.intentos_de_cancelar())        # ['A-1002', 'A-1002']
```

Hubo dos intentos y un solo efecto. La segunda vez devuelve `ok: True`, porque lo que se pidió, que el pedido quede cancelado, es cierto.

Una herramienta idempotente se puede repetir sin multiplicar su efecto.

## Cuando la operación no es idempotente por naturaleza

Cancelar lleva a un estado final. Sumar puntos, cobrar o enviar un correo, no: cada repetición suma. La salida es identificar la operación con una clave y recordar las que ya se hicieron, como las claves de idempotencia de Stripe que viste en Fallar bien:

```python
class Puntos:
    def __init__(self):
        self.saldo = {"Lucía": 0}
        self.hechas = {}  # clave de la operación -> resultado

    def sumar(self, clave, cliente, puntos):
        if clave in self.hechas:
            return self.hechas[clave]
        self.saldo[cliente] += puntos
        self.hechas[clave] = {"ok": True, "saldo": self.saldo[cliente]}
        return self.hechas[clave]

p = Puntos()
p.sumar("compra-77", "Lucía", 10)
p.sumar("compra-77", "Lucía", 10)  # reintento: devuelve lo mismo
print(p.saldo)  # {'Lucía': 10}
```

## Para llevarte

Diseñá cada herramienta con efectos suponiendo que alguna vez se va a ejecutar dos veces.
