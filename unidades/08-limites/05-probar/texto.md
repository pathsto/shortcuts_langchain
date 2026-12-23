El proyecto tiene 29 pruebas que corren gratis en unos segundos. No cubren todo, y está bien saber qué falta.

## Dos niveles

Las **pruebas unitarias** con fake models cuidan tu código: la confirmación, la validación de la tienda, los topes. Son gratis y dan siempre lo mismo. Las **pruebas de integración** y las **evaluaciones** usan el modelo real: miden si consulta antes de cancelar o si entiende «el del termo». La documentación advierte que cuestan dinero y que sus resultados varían entre corridas.

==Las pruebas con fake models cuidan tu código; las evaluaciones con el modelo real cuidan sus decisiones.==

## Un primer juego de casos {ejemplo}

Para el día que conectes un modelo real, empezá con pocos casos escritos a mano: cancelar un pedido enviado, no confirmar, pedir el pedido de otra persona y un mensaje ambiguo. Correlos con cada cambio de modelo o de instrucciones.

## Para llevarte {llevarte}

Gastá en pruebas con el modelo real solo para lo que un fake model no puede responder.
