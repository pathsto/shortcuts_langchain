# LangChain con un agente de tienda

[English](README.en.md) · Atajo de [Paths To](https://pathsto.org) · Borrador 0.1.0

¿Qué te ahorra LangChain al armar un agente que consulta un pedido y solo cancela con confirmación, y qué sigue siendo tuyo? Son unas 2 h 30 en total: 112 minutos de lectura y preguntas en ocho bloques de unos 14 minutos (48 cápsulas), más unos 40 de práctica mínima con un proyecto que corre gratis, sin cuentas ni APIs pagas. Las ampliaciones van aparte. Empezá por [INICIO.md](INICIO.md).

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
git -C ../app checkout b8ac990f4106f25ac7a8d11e0c0bddaed6975a3e
(cd ../app && npm ci --workspaces=false --omit=dev --ignore-scripts --no-audit --no-fund)
node herramientas/validar.mjs ../app
```

Después de revisar las dos versiones de un archivo, `node herramientas/huellas.mjs ../app` anota la huella nueva en la traducción.

Pruebas del proyecto, desde `proyecto/codigo/`: `python3 -m unittest discover -s pruebas` (sin instalar nada, se saltean las de LangChain) y, con `pip install -r requirements.txt`, todas. El CI usa `pruebas/correr.py`, que falla si corren o se saltean otras cantidades que las esperadas: `EXIGIR_LANGCHAIN=1 python pruebas/correr.py --esperadas 29 --omitidas 0`.

El material propio se distribuye bajo [CC BY-SA 4.0](LICENSE). Las obras enlazadas conservan sus licencias.
