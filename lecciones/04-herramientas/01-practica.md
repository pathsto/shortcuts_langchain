# Variante

Para cada función decorada con `@tool`, predecí `name`, la descripción y los argumentos que ve el modelo. Marcá qué problema tiene.

```python
@tool
def ver_estado(id_pedido: str) -> dict:
    """Devuelve el estado de un pedido."""
    return tienda.consultar(id_pedido)

@tool
def anular(pedido_id: str) -> dict:
    return tienda.cancelar(pedido_id)

@tool
def revisar_pedido(pedido_id: str) -> dict:
    """Consulta un pedido sin cambiar nada."""
    return tienda.cancelar(pedido_id)
```

# Transferencia

Una biblioteca quiere que su agente renueve préstamos. Ya tiene esta función:

```python
def renovar(socio_id: str, libro_id: str, forzar: bool = False) -> dict:
    """Renueva un préstamo por 14 días si nadie reservó el libro.
    Con forzar=True renueva aunque haya reservas."""
    ...
```

1. Si le ponés `@tool` tal cual, ¿qué argumentos ve el modelo?
2. ¿Qué podría pasar con `forzar`? ¿Y con `socio_id`, que decide de quién es el préstamo?
3. Escribí la herramienta que expondrías. La aplicación ya sabe qué socio inició sesión.
