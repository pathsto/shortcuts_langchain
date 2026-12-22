"""Apaga el trazado a LangSmith que pueda venir heredado del entorno.

Importalo antes que cualquier módulo de LangChain, LangGraph o LangSmith:
    import sin_trazas  # noqa: F401

LangSmith lee TRACING_V2 y TRACING con los prefijos LANGSMITH_ y LANGCHAIN_, en
ese orden, y recuerda lo que leyó. Por eso se pisan las cuatro variables y,
además, se apaga el trazado de forma global con langsmith.configure(enabled=False),
que tiene prioridad sobre el entorno aunque LangSmith ya se haya importado.
Sin LangChain instalado, solo cambia las variables.
"""

import os

VARIABLES = ("LANGSMITH_TRACING_V2", "LANGSMITH_TRACING", "LANGCHAIN_TRACING_V2", "LANGCHAIN_TRACING")

for nombre in VARIABLES:
    os.environ[nombre] = "false"

try:
    import langsmith
    from langsmith import utils as _utils
except ImportError:  # versión sin framework: no hay nada que apagar
    pass
else:
    _utils.get_env_var.cache_clear()
    langsmith.configure(enabled=False)
