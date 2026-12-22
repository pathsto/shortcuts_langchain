El modelo no recuerda nada entre una llamada y la siguiente. El bucle le vuelve a mandar toda la conversación cada vez.

# Caso: contar lo que recibe el modelo

`traza_local.py` registra cuántos mensajes recibe el modelo en cada llamada del caso 1. La salida está en `proyecto/evidencia/salida-traza_local.txt`:

| Llamada | Mensajes que recibe | Qué se sumó desde la anterior |
|---|---|---|
| 1 | 2 | Sistema y pedido de Lucía |
| 2 | 4 | El pedido de consultar y su resultado |
| 3 | 6 | El pedido de cancelar y su resultado |

En total, el modelo leyó 2 + 4 + 6 = 12 mensajes para producir 3 respuestas. El mensaje de sistema y el pedido de Lucía viajaron tres veces.

## La regla, sin instalar nada

Si cada vuelta pide una sola herramienta, la llamada número n recibe 2n mensajes. Con k vueltas de herramienta y una respuesta final hay k + 1 llamadas:

```python
def mensajes_por_llamada(vueltas):
    return [2 + 2 * i for i in range(vueltas + 1)]

print(mensajes_por_llamada(2), sum(mensajes_por_llamada(2)))  # [2, 4, 6] 12
print(mensajes_por_llamada(5), sum(mensajes_por_llamada(5)))  # [2, 4, 6, 8, 10, 12] 42
```

El total crece mucho más rápido que la conversación: con 5 vueltas, el último pedido tiene 12 mensajes, pero el modelo leyó 42.

## Por qué importa

Más mensajes son más tokens de entrada, y eso cuesta más y tarda más. Según la documentación de memoria, los modelos también responden peor con contextos largos, porque se distraen con lo viejo o con lo que no viene al caso. Por eso existen el recorte del historial y `SummarizationMiddleware`, que vas a ver en las unidades 5 y 8.

## Para llevarte

Cada vuelta del bucle reenvía toda la conversación. Un agente que da muchas vueltas paga varias veces por el mismo principio.
