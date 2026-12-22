"""Corre todas las pruebas y falla si se ejecutaron o se saltearon menos de las esperadas.

unittest termina bien aunque saltee pruebas. En CI eso escondería que falta una
dependencia, así que este programa compara los números con lo esperado:

  python3 pruebas/correr.py --esperadas 29 --omitidas 13   # sin LangChain
  EXIGIR_LANGCHAIN=1 python pruebas/correr.py --esperadas 29 --omitidas 0

Con EXIGIR_LANGCHAIN=1, además, un ImportError de LangChain es un error y no un salto.
"""

import argparse
import os
import sys
import unittest

AQUI = os.path.dirname(os.path.abspath(__file__))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--esperadas", type=int, required=True, help="pruebas que tienen que correr")
    p.add_argument("--omitidas", type=int, required=True, help="pruebas que pueden saltearse, ni una más")
    a = p.parse_args()

    suite = unittest.defaultTestLoader.discover(AQUI, top_level_dir=AQUI)
    r = unittest.TextTestRunner(verbosity=2).run(suite)
    problemas = []
    if not r.wasSuccessful():
        problemas.append("hay fallas o errores")
    if r.testsRun != a.esperadas:
        problemas.append(f"corrieron {r.testsRun} pruebas y se esperaban {a.esperadas}")
    if len(r.skipped) != a.omitidas:
        problemas.append(f"se saltearon {len(r.skipped)} y se esperaban {a.omitidas}")
    if problemas:
        print("ERROR: " + "; ".join(problemas), file=sys.stderr)
        return 1
    print(f"OK: {r.testsRun} pruebas, {len(r.skipped)} salteadas, como se esperaba")
    return 0


if __name__ == "__main__":
    sys.exit(main())
