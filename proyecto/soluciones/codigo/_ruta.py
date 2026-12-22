# Permite importar los módulos de proyecto/codigo desde las soluciones
# y apaga cualquier trazado a LangSmith heredado del entorno: nada sale de la máquina.
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "codigo"))

import sin_trazas  # noqa: E402,F401
