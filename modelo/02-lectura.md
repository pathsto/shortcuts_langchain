# ¿Cuántas veces llamaste al modelo?

La tienda registra una consulta y Lucía ve una sola respuesta. El proveedor registra tres solicitudes. Antes de buscar una cancelación duplicada, separá dos contadores. El bucle cuenta cada vez que pide una decisión. El cliente del proveedor puede hacer varios intentos de red para obtenerla.

Imaginá una integración que admite `max_retries=2`. En el primer turno se corta la conexión y el segundo intento devuelve una consulta. La herramienta corre una vez. En el segundo turno el modelo responde al primer intento y termina. Sumá por columna.

| Turno | Intentos de red | Consultas ejecutadas |
|---|---|---|
| Pedir el estado | 2 | 1 |
| Contestar | 1 | 0 |

Son dos decisiones, tres intentos y una lectura. El valor 2 permite hasta dos reintentos además del inicial por solicitud ante fallos recuperables. No obliga a agotarlos. La guía de modelos muestra 6 como valor predeterminado. Verificá qué admite tu integración y fijá el valor que necesitás.

# Qué límite elegir

Si la respuesta se corta a mitad de una frase, revisá el límite de salida (`max_tokens` donde se admita). Si tarda demasiado en llegar, revisá el tiempo de espera (`timeout`) y las pausas entre intentos. Un límite por intento no fija cuánto tarda la conversación entera. También consumen tiempo las herramientas y las siguientes vueltas.

Bajar `temperature`, cuando se admite, suele reducir la variación al elegir la continuación. No garantiza dos recorridos idénticos ni impone la regla de confirmación. Reintentar una decisión válida pero inconveniente también sería otra operación. El cliente ya recibió una respuesta válida.

El fake model local no usa la red. Su contador te sirve para observar turnos, pero no para medir la latencia ni la facturación de un proveedor.
