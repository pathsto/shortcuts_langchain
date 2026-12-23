Para saber cuánto gasta tu agente, no estimes: medí lo que informa el proveedor.

## Dónde están los números

Según la documentación de modelos, cuando el proveedor informa el uso, cada `AIMessage` lo trae en `usage_metadata`: tokens de entrada, de salida y total. `UsageMetadataCallbackHandler` suma esos valores por modelo a lo largo de varias llamadas. Algunos proveedores, como OpenAI en streaming, piden activar ese informe.

==Medí con lo que informa el proveedor, no con estimaciones.==

## En el proyecto {ejemplo}

`limites.py` usa el mismo callback que usarías con un modelo real. La diferencia es de dónde salen los números: acá los escribe el guion en cada `AIMessage`. El código de medición es real; los tokens, simulados.

## Para llevarte {llevarte}

Dejá armada la medición desde el primer día, aunque todavía uses un fake model.
