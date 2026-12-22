Hay dos problemas distintos que suelen llamarse «memoria».

## Recordar entre conversaciones

La memoria de un hilo termina con el hilo. Para recordar algo entre conversaciones, como que Lucía prefiere retirar en sucursal, LangChain usa un **store**, que se pasa a `create_agent` con `store=` y se organiza por espacios de nombres y claves. Lo que guardes ahí son datos personales: decidí qué entra y por cuánto tiempo.

## Conversaciones demasiado largas {ejemplo}

Si un hilo crece mucho, cada vuelta cuesta más y el modelo se distrae. La documentación ofrece recortar o borrar mensajes viejos y `SummarizationMiddleware`, que reemplaza los mensajes antiguos por un resumen. Un resumen pierde detalles: no le confíes datos que después tengas que comprobar.

==La memoria de un hilo se recorta; la que dura entre conversaciones se decide campo por campo.==

## Para llevarte {llevarte}

Los datos del negocio viven en el negocio. La memoria del agente guarda solo lo que nadie más guarda.
