# LangChain with a shop agent

[Español](README.md) · A [Paths To](https://pathsto.org) shortcut · Version 0.1.0

Published. No one has reviewed it in full yet; if you find a mistake, let us know.

What does LangChain handle when a shop agent looks up an order and needs confirmation to cancel it? Explore eight units with a free local project. Start with [the introduction](INICIO.en.md). Unit 1 is shown as cards. For units 2 through 8 the site uses `lecciones.json` and shows the readings continuously, with their exercises and solutions. Those for unit 2 are in `modelo/` and those for units 3 through 8 are in `lecciones/`.

## Contents

- `capsulas.json`, `INICIO.md`, `recursos.json` and `unidades/`: the shortcut, in the app’s capsule format, with translations alongside (`*.en.*`).
- `proyecto/codigo/`: the shop agent without a framework (plain Python), with LangChain 1.7.1 and with LangGraph 1.3.5, plus 29 tests.
- `proyecto/practicas.en.md` and `proyecto/soluciones.en.md` (and the Spanish versions), with solution code in `proyecto/soluciones/codigo/`.
- `proyecto/evidencia/`: the output of each program and of the tests from 22 December 2026.
- `herramientas/`: validation, translation fingerprints and building a single-file guide.

## Validate

With Node.js 24 and a copy of the app in a sibling folder:

```sh
git clone https://github.com/pathsto/app.git ../app
git -C ../app checkout a19d44c22afc0ba5a5301e432aeedab7cfd725ee
(cd ../app && npm ci --workspaces=false --omit=dev --ignore-scripts --no-audit --no-fund)
node herramientas/validar.mjs ../app
```

The validator also checks the lessons listed in `lecciones.json`. Validation fails if the manifest is invalid, either file in a `.md` and `.en.md` pair is missing, or a translation fingerprint is out of date.

Review all affected translations against their originals before running `node herramientas/huellas.mjs ../app`. This command updates all outstanding fingerprints. Then run the validator again.

Project tests, from `proyecto/codigo/`: `python3 -m unittest discover -s pruebas` (with nothing installed, the LangChain tests are skipped) and, after `pip install -r requirements.txt`, all of them. CI uses `pruebas/correr.py`, which fails if the number of tests run or skipped differs from what is expected: `EXIGIR_LANGCHAIN=1 python pruebas/correr.py --esperadas 29 --omitidas 0`.

Original material is distributed under [CC BY-SA 4.0](LICENSE). Linked works keep their own licences.
