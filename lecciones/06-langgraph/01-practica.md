# Probá una variante

Partí del grafo compilado y agregá:

```python
grafo.invoke({"pedido_id": "A-1001", "pedido": None, "resultado": None},
             config={"configurable": {"thread_id": "L1"}})
```
Volvé a imprimir `tienda.registro`.

Antes de ejecutar, predecí qué operación se va a registrar. Clasificá el
identificador, la consulta y la elección de terminar.

## Prueba de transferencia

Una biblioteca consulta un ejemplar antes de reservarlo. Si no existe,
termina. Identificá estado, nodo y arista. ¿Crear el flujo cuenta como
consulta?
