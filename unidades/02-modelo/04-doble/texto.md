Todo el proyecto corre sin cuenta y sin gasto porque el modelo es de mentira. Mirá qué prueba eso y qué no.

## GenericFakeChatModel

La guía oficial de pruebas propone `GenericFakeChatModel`, que recibe una lista de respuestas y devuelve una por llamada. Como `create_agent` le pide `bind_tools` y esta clase no lo implementa, la guía muestra una subclase que se devuelve a sí misma:

```python
class ModeloGuionado(GenericFakeChatModel):
    def bind_tools(self, tools, **kwargs):
        return self
```

En este proyecto, el fake model es la clase `ModeloGuionado`.

==Con un fake model, cada prueba es rápida, gratis y da siempre el mismo resultado.==

## Qué prueba y qué no {ejemplo}

Con el fake model comprobamos que la confirmación frena `cancelar_pedido`, que un «no» deja el pedido intacto y que el tope corta un bucle. No comprobamos si un modelo real consultaría antes de cancelar ni si entendería «cancelalo si no salió». Eso pide pruebas con el modelo real, que cuestan dinero y varían de una corrida a otra.

## Para llevarte {llevarte}

Probá tu código con fake models y el criterio del modelo con casos reales: son dos preguntas distintas.
