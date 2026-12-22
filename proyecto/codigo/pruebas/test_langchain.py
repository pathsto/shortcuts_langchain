"""Pruebas de las versiones con LangChain y LangGraph. Se saltean si no están instaladas.

pip install -r requirements.txt && python -m unittest discover -s pruebas -v
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# En CI, con EXIGIR_LANGCHAIN=1, que falte LangChain es un error y no un salto.
EXIGIR = os.environ.get("EXIGIR_LANGCHAIN") == "1"
try:
    import langchain  # noqa: F401
    import langgraph  # noqa: F401
    INSTALADO = True
except ImportError:
    if EXIGIR:
        raise
    INSTALADO = False


@unittest.skipUnless(INSTALADO, "LangChain no está instalado: pip install -r requirements.txt")
class LangChainTest(unittest.TestCase):
    def test_versiones_fijadas(self):
        from importlib.metadata import version
        esperadas = {"langchain": "1.7.1", "langchain-core": "1.9.6", "langgraph": "1.3.5"}
        for paquete, v in esperadas.items():
            self.assertEqual(version(paquete), v, paquete)

    def test_pausa_sin_ejecutar_y_luego_aprueba(self):
        from langchain.messages import HumanMessage
        from langgraph.types import Command
        from con_langchain import armar_agente
        from guiones import CONSULTA_Y_CANCELA, PEDIDO_CLIENTE
        from tienda import Tienda

        tienda = Tienda()
        agente = armar_agente(CONSULTA_Y_CANCELA, tienda)
        config = {"configurable": {"thread_id": "t1"}}
        pausa = agente.invoke({"messages": [HumanMessage(PEDIDO_CLIENTE)]}, config=config, version="v2")
        self.assertEqual(len(pausa.interrupts), 1)
        self.assertEqual(pausa.interrupts[0].value["name"], "cancelar_pedido")
        self.assertEqual(tienda.intentos_de_cancelar(), [])        # nada se ejecutó todavía
        agente.invoke(Command(resume={pausa.interrupts[0].id: {"type": "approve"}}),
                      config=config, version="v2")
        self.assertEqual(tienda.pedidos["A-1002"]["estado"], "cancelado")

    def test_rechazo_no_cancela(self):
        from con_langchain import conversacion
        from guiones import CONSULTA_Y_NO_CONFIRMA
        pausas, final, tienda = conversacion(CONSULTA_Y_NO_CONFIRMA, [False])
        self.assertEqual(len(pausas), 1)
        self.assertEqual(tienda.intentos_de_cancelar(), [])
        herramienta = [m for m in final.value["messages"] if m.type == "tool"][-1]
        self.assertEqual(herramienta.status, "error")

    def test_decision_tiene_que_ser_booleana(self):
        # "no" es verdadero en Python: con `if aprobar:` un «no» aprobaba la cancelación.
        from con_langchain import conversacion
        from guiones import CONSULTA_Y_CANCELA
        for invalida in ("no", "si", "false", None, 1, 0):
            with self.subTest(decision=invalida):
                with self.assertRaises(ValueError):
                    conversacion(CONSULTA_Y_CANCELA, [invalida])

    def test_texto_no_cancela_nunca(self):
        # Aunque se atrape el error, la tienda nunca recibió un intento de cancelar.
        import con_langchain
        from guiones import CONSULTA_Y_CANCELA
        tiendas = []
        original = con_langchain.Tienda

        class TiendaEspiada(original):
            def __init__(self):
                super().__init__()
                tiendas.append(self)

        con_langchain.Tienda = TiendaEspiada
        try:
            with self.assertRaises(ValueError):
                con_langchain.conversacion(CONSULTA_Y_CANCELA, ["no"])
        finally:
            con_langchain.Tienda = original
        # Se valida antes de armar la tienda; si se hubiera armado, no tendría intentos.
        for t in tiendas:
            self.assertEqual(t.intentos_de_cancelar(), [])
            self.assertEqual(t.pedidos["A-1002"]["estado"], "preparando")

    def test_una_decision_por_pausa(self):
        from con_langchain import FaltaConfirmacion, conversacion
        from guiones import CONSULTA_Y_CANCELA, INSISTE
        with self.assertRaises(FaltaConfirmacion):
            conversacion(INSISTE, [True])                           # la segunda pausa no hereda el True
        with self.assertRaises(FaltaConfirmacion):
            conversacion(CONSULTA_Y_CANCELA, [])
        pausas, _, tienda = conversacion(INSISTE, [False, False])
        self.assertEqual(len(pausas), 2)
        self.assertEqual(tienda.intentos_de_cancelar(), [])
        pausas, _, tienda = conversacion(INSISTE, [False, True])
        self.assertEqual(tienda.intentos_de_cancelar(), ["A-1002"])
        with self.assertRaises(ValueError):
            conversacion(CONSULTA_Y_CANCELA, [True, True])          # sobra una decisión
        with self.assertRaises(ValueError):
            conversacion(CONSULTA_Y_CANCELA, True)                  # un booleano suelto no alcanza

    def test_respuesta_sale_de_los_hechos(self):
        from con_langchain import conversacion, respuesta_final
        from test_sin_framework import CASOS_VERACIDAD
        for nombre, guion, decisiones, esperada, intentos in CASOS_VERACIDAD:
            with self.subTest(nombre):
                _, final, tienda = conversacion(guion, decisiones)
                self.assertEqual(respuesta_final(final, tienda), esperada)
                self.assertEqual(tienda.intentos_de_cancelar(), intentos)

    def test_id_repetido_en_un_turno_no_ejecuta_nada(self):
        import con_langchain
        from test_sin_framework import ID_REPETIDO, TiendaEspiada
        from veracidad import LlamadasAmbiguas
        TiendaEspiada.creadas = []
        original, con_langchain.Tienda = con_langchain.Tienda, TiendaEspiada
        try:
            with self.assertRaises(LlamadasAmbiguas):
                con_langchain.conversacion(ID_REPETIDO, [True])
        finally:
            con_langchain.Tienda = original
        self.assertEqual(TiendaEspiada.creadas[0].registro, [])

    def test_langgraph_exige_booleano(self):
        from con_langgraph import correr
        for invalida in ("no", "si", None, 1):
            with self.subTest(respuesta=invalida):
                with self.assertRaises(ValueError):
                    correr("A-1002", invalida)
        _, resultado, tienda = correr("A-1002", False)
        self.assertEqual(tienda.intentos_de_cancelar(), [])
        self.assertFalse(resultado["ok"])

    def test_trazado_apagado_con_cualquier_variable(self):
        # LangSmith busca TRACING_V2 y TRACING con prefijo LANGSMITH_ y LANGCHAIN_.
        # Se prueba cada variable sola, y también importando LangSmith primero.
        import subprocess
        codigo = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        variables = ["LANGSMITH_TRACING_V2", "LANGSMITH_TRACING", "LANGCHAIN_TRACING_V2", "LANGCHAIN_TRACING"]
        modulos = ["con_langchain", "con_langgraph", "errores_herramienta", "limites", "traza_local"]
        programa = ("from langsmith.utils import tracing_is_enabled as antes; antes()\n"
                    "import {m}\n"
                    "from langsmith.utils import tracing_is_enabled\n"
                    "from langchain_core.tracers.context import _tracing_v2_is_enabled\n"
                    "print(tracing_is_enabled(), _tracing_v2_is_enabled())")
        limpio = {k: v for k, v in os.environ.items() if "TRACING" not in k}
        casos = [(v, "con_langchain") for v in variables] + [("LANGSMITH_TRACING_V2", m) for m in modulos[1:]]
        for variable, modulo in casos:
            with self.subTest(variable=variable, modulo=modulo):
                r = subprocess.run([sys.executable, "-c", programa.format(m=modulo)], cwd=codigo,
                                   capture_output=True, text=True, env={**limpio, variable: "true"})
                self.assertEqual(r.returncode, 0, r.stderr)
                self.assertEqual(r.stdout.strip(), "False False")

    def test_hilos_separados(self):
        from langchain.messages import HumanMessage
        from con_langchain import armar_agente
        from guiones import CONSULTA_Y_CANCELA, PEDIDO_CLIENTE
        from tienda import Tienda

        agente = armar_agente(CONSULTA_Y_CANCELA + CONSULTA_Y_CANCELA, Tienda())
        agente.invoke({"messages": [HumanMessage(PEDIDO_CLIENTE)]},
                      config={"configurable": {"thread_id": "a"}}, version="v2")
        otro = agente.get_state({"configurable": {"thread_id": "b"}})
        self.assertEqual(otro.values, {})                           # el hilo b no vio nada

    def test_langgraph_relee_el_estado(self):
        from con_langgraph import correr
        preguntas, resultado, _ = correr("A-1002", True, cambio_durante_pausa="enviado")
        self.assertEqual(len(preguntas), 1)
        self.assertFalse(resultado["ok"])
        preguntas, resultado, _ = correr("A-1001", True)
        self.assertEqual(preguntas, [])                             # enviado: ni pregunta

    def test_limites(self):
        from limites import bucle_con_dos_limites, bucle_con_limite, tokens_simulados
        self.assertEqual(bucle_con_limite(3)[:2], (3, 3))
        self.assertEqual(bucle_con_dos_limites(2, 5)[:2], (5, 2))
        total, costo = tokens_simulados()
        self.assertEqual(total["input_tokens"], 1650)
        self.assertAlmostEqual(costo, 0.0063)


if __name__ == "__main__":
    unittest.main()
