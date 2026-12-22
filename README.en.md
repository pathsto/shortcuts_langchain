# LangChain with a shop agent

[Español](README.md) · A [Paths To](https://pathsto.org) shortcut · Draft 0.1.0

What does LangChain save you when you build an agent that looks up an order and only cancels after confirmation, and what is still up to you? About 2 h 30 in total: 112 minutes of reading and questions in eight blocks of about 14 minutes (48 capsules), plus about 40 of core exercises with a project that runs for free, with no accounts or paid APIs. The extensions are extra. Start with [INICIO.en.md](INICIO.en.md).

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
git -C ../app checkout b8ac990f4106f25ac7a8d11e0c0bddaed6975a3e
(cd ../app && npm ci --workspaces=false --omit=dev --ignore-scripts --no-audit --no-fund)
node herramientas/validar.mjs ../app
```

After reviewing both versions of a file, `node herramientas/huellas.mjs ../app` writes the new fingerprint into the translation.

Project tests, from `proyecto/codigo/`: `python3 -m unittest discover -s pruebas` (with nothing installed, the LangChain tests are skipped) and, after `pip install -r requirements.txt`, all of them. CI uses `pruebas/correr.py`, which fails if the number of tests run or skipped differs from what is expected: `EXIGIR_LANGCHAIN=1 python pruebas/correr.py --esperadas 29 --omitidas 0`.

Original material is distributed under [CC BY-SA 4.0](LICENSE). Linked works keep their own licences.
