# LangChain con un agente de tienda

[English](README.en.md) · Atajo de [Paths To](https://pathsto.org) · Versión 0.1.0

Publicado. Ninguna persona lo revisó completo todavía; si encontrás un error, avisanos.

¿Qué resuelve LangChain cuando un agente consulta un pedido y necesita confirmación para cancelarlo? Explorá ocho unidades con un proyecto local gratuito. Empezá por [la introducción](INICIO.md). La unidad 1 se muestra en tarjetas. Para las unidades 2 a 8 el sitio usa `lecciones.json` y muestra las lecturas de corrido, con sus prácticas y soluciones. Las de la unidad 2 están en `modelo/` y las de las unidades 3 a 8, en `lecciones/`.

## Qué hay

- `capsulas.json`, `INICIO.md`, `recursos.json` y `unidades/`: el atajo, con el formato de cápsulas de la app y traducción al lado (`*.en.*`).
- `proyecto/codigo/`: el agente de la tienda sin framework (solo Python), con LangChain 1.7.1 y con LangGraph 1.3.5, más 29 pruebas.
- `proyecto/practicas.md` y `proyecto/soluciones.md` (y sus versiones en inglés), con el código de las soluciones en `proyecto/soluciones/codigo/`.
- `proyecto/evidencia/`: la salida de cada programa y de las pruebas del 22 de diciembre de 2026.
- `herramientas/`: validación, huellas de traducción y armado de una guía en un solo archivo.

## Validar

Con Node.js 24 y una copia de la app en una carpeta hermana:

```sh
git clone https://github.com/pathsto/app.git ../app
git -C ../app checkout a19d44c22afc0ba5a5301e432aeedab7cfd725ee
(cd ../app && npm ci --workspaces=false --omit=dev --ignore-scripts --no-audit --no-fund)
node herramientas/validar.mjs ../app
```

El validador también comprueba las lecciones declaradas en `lecciones.json`. Si el manifiesto es inválido, falta un archivo del par `.md` y `.en.md` o la huella de la traducción está desactualizada, la validación falla.

Revisá todos los pares pendientes antes de ejecutar `node herramientas/huellas.mjs ../app`. El comando actualiza todas las huellas pendientes. Después, volvé a ejecutar el validador.

Pruebas del proyecto, desde `proyecto/codigo/`: `python3 -m unittest discover -s pruebas` (sin instalar nada, se saltean las de LangChain) y, con `pip install -r requirements.txt`, todas. El CI usa `pruebas/correr.py`, que falla si corren o se saltean otras cantidades que las esperadas: `EXIGIR_LANGCHAIN=1 python pruebas/correr.py --esperadas 29 --omitidas 0`.

El material propio se distribuye bajo [CC BY-SA 4.0](LICENSE). Las obras enlazadas conservan sus licencias.
