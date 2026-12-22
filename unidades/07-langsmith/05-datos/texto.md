Una traza guarda las entradas y salidas completas de cada paso. En la tienda eso incluye nombres, productos y, en un caso real, direcciones.

## El riesgo {ejemplo}

La salida de `traza_local.py` muestra `"cliente": "Lucía"` dentro del resultado de `consultar_pedido`. Si esa traza fuera a LangSmith, ese dato quedaría guardado en un servicio de terceros.

==Una traza guarda lo que vio el agente; si vio datos personales, la traza también.==

## Qué ofrece la documentación

LangSmith permite ocultar entradas y salidas con `LANGSMITH_HIDE_INPUTS` y `LANGSMITH_HIDE_OUTPUTS`, o enmascararlas con reglas y expresiones regulares mediante `create_anonymizer`. Del lado de LangChain, `PIIMiddleware` detecta datos personales y puede enmascararlos antes de que lleguen al modelo. Ninguna de estas opciones decide por vos qué es sensible en tu negocio.

## Para llevarte {llevarte}

Listá los datos personales que pasan por el agente antes de elegir dónde guardar sus trazas.
