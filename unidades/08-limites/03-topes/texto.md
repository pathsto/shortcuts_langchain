Un modelo puede quedarse pidiendo lo mismo una y otra vez. `limites.py` lo simula con el guion `BUCLE`, que consulta A-1002 sin parar.

## Dos topes

`ModelCallLimitMiddleware(run_limit=3, exit_behavior="end")` corta después de tres llamadas al modelo por invocación. `ToolCallLimitMiddleware(tool_name="consultar_pedido", run_limit=2)` limita una herramienta. Por defecto usa `exit_behavior="continue"`: bloquea la llamada, le avisa al modelo con un error y deja seguir.

## Lo que pasó {ejemplo}

Salida del 22 de diciembre de 2026:

```text
Tope de 3 llamadas al modelo: 3 pedidos de herramienta, 3 consultas llegaron a la tienda
Tope de 2 consultas y 5 llamadas al modelo: 5 pedidos de herramienta, 2 llegaron a la tienda
```

En el segundo caso, el modelo guionado ignoró los errores y siguió pidiendo. Lo frenó el tope del modelo. ==Un tope de herramienta protege la herramienta; el de llamadas al modelo protege tu presupuesto.==

## Para llevarte {llevarte}

Poné siempre un tope de llamadas al modelo, aunque confíes en el modelo.
