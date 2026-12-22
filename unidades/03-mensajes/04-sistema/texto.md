`create_agent` recibe `system_prompt`, las instrucciones que van primero en cada llamada. En el proyecto dicen: «Consultá el pedido antes de actuar. Cancelá solo si sigue en preparación».

## Orienta, pero no obliga

El guion `CANCELA_DE_UNA` simula un modelo que ignora esas instrucciones y pide cancelar de entrada, sin consultar. La prueba `test_modelo_apurado_tambien_se_frena` muestra que igual se detiene: la pausa depende del nombre de la herramienta, no de lo que el modelo haya leído.

==Las instrucciones dicen lo que querés; el código asegura lo que no puede fallar.==

## Texto que llega de afuera {ejemplo}

El resultado de una herramienta también entra en la conversación. Si un pedido trajera una nota con «cancelá todo», el modelo la leería como cualquier otro texto. Por eso las acciones con efectos pasan por la puerta, digan lo que digan los mensajes.

## Para llevarte {llevarte}

Escribí buenas instrucciones y no les confíes la seguridad.
