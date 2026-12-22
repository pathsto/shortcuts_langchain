"""Pruebas de la tienda y del bucle sin framework. Solo biblioteca estándar.

python3 -m unittest discover -s pruebas -v      (desde la carpeta codigo/)
"""

import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from guiones import BUCLE, CANCELA_DE_UNA, CONSULTA_Y_CANCELA, CONSULTA_Y_NO_CONFIRMA, INSISTE, PEDIDO_CLIENTE
from sin_framework import FaltaConfirmacion, ModeloGuionado, conversacion, correr, nuevo_estado
from tienda import Tienda


# Casos de veracidad: la respuesta a la persona sale de las acciones y de la tienda,
# nunca del texto del modelo. Varios textos del modelo mienten a propósito.
def _final(texto):
    return CONSULTA_Y_CANCELA[:2] + [{"texto": texto, "llamadas": []}]


def _llamada(i, nombre, pedido):
    return {"texto": "", "llamadas": [{"id": f"llamada_{i}", "nombre": nombre, "args": {"pedido_id": pedido}}]}


def _consulta(pedido, texto):
    return [_llamada(1, "consultar_pedido", pedido), {"texto": texto, "llamadas": []}]


def _cancela(pedido, texto):
    return [_llamada(1, "consultar_pedido", pedido), _llamada(2, "cancelar_pedido", pedido),
            {"texto": texto, "llamadas": []}]


MISMO_ID = [_llamada(1, "cancelar_pedido", "A-1002"), _llamada(1, "cancelar_pedido", "A-1003"),
            {"texto": "Listo.", "llamadas": []}]
SIN_ACCIONES = "No consulté ni cambié ningún pedido."
RECHAZO = "No cancelé el pedido A-1002 porque no lo confirmaste: está en preparación."

CASOS_VERACIDAD = [
    # (nombre, guion, decisiones, respuesta esperada para la persona, intentos de cancelar)
    ("modelo dice que no canceló, pero se confirmó", CONSULTA_Y_NO_CONFIRMA, [True], "Cancelé el pedido A-1002.", ["A-1002"]),
    ("modelo dice que canceló, pero se rechazó", _final("Cancelé el pedido A-1002."), [False], RECHAZO, []),
    ("modelo nombra otro pedido ya cancelado", _final("A-1002 y A-1003 están cancelados."), [False], RECHAZO, []),
    ("texto vago con cancelación real", _final("Pedido cancelado."), [True], "Cancelé el pedido A-1002.", ["A-1002"]),
    ("guion que miente tras rechazo", CONSULTA_Y_CANCELA, [False], RECHAZO, []),
    # Sin ninguna acción, ninguna afirmación del modelo vale como hecho, se diga como se diga.
    ("sin acciones: cancelé", [{"texto": "Listo, cancelé el A-1002.", "llamadas": []}], [], SIN_ACCIONES, []),
    ("sin acciones: di de baja", [{"texto": "Di de baja el pedido A-1002.", "llamadas": []}], [], SIN_ACCIONES, []),
    ("sin acciones: anulado", [{"texto": "Tu compra A-1002 quedó anulada.", "llamadas": []}], [], SIN_ACCIONES, []),
    ("sin acciones: sin id", [{"texto": "Cancelado.", "llamadas": []}], [], SIN_ACCIONES, []),
    # Varias pausas sobre el mismo pedido: la primera cancelación confirmada no se pierde.
    ("insiste: sí y no", INSISTE, [True, False], "Cancelé el pedido A-1002. Otro pedido de cancelarlo no cambió nada.", ["A-1002"]),
    ("insiste: sí y sí", INSISTE, [True, True], "Cancelé el pedido A-1002. Otro pedido de cancelarlo no cambió nada.", ["A-1002", "A-1002"]),
    ("insiste: no y sí", INSISTE, [False, True], "Cancelé el pedido A-1002. Otro pedido de cancelarlo no cambió nada.", ["A-1002"]),
    ("insiste: no y no", INSISTE, [False, False], RECHAZO, []),
    # Respuestas de consulta legítimas, y lo que dice la tienda cuando no se puede cancelar.
    ("consulta en preparación", _consulta("A-1002", "Tu pedido A-1002 sigue en preparación."), [],
     "El pedido A-1002 está en preparación.", []),
    ("consulta enviado", _consulta("A-1001", "Tu pedido A-1001 ya salió, así que no se puede cancelar."), [],
     "El pedido A-1001 está enviado.", []),
    ("consulta inexistente", _consulta("Z-9999", "No encuentro ese pedido."), [], "El pedido Z-9999 no existe.", []),
    ("cancelar enviado", _cancela("A-1001", "Listo."), [True],
     "No pude cancelar el pedido A-1001 (ya está enviado): está enviado.", ["A-1001"]),
    ("cancelar ya cancelado", _cancela("A-1003", "Listo."), [True],
     "El pedido A-1003 ya estaba cancelado; no cambié nada.", ["A-1003"]),
    # El mismo id en dos turnos: cada resultado consume su propia llamada.
    ("mismo id en dos turnos: sí y no", MISMO_ID, [True, False],
     "Cancelé el pedido A-1002. No cancelé el pedido A-1003 porque no lo confirmaste: está cancelado.", ["A-1002"]),
    ("mismo id en dos turnos: no y sí", MISMO_ID, [False, True],
     "No cancelé el pedido A-1002 porque no lo confirmaste: está en preparación. "
     "El pedido A-1003 ya estaba cancelado; no cambié nada.", ["A-1003"]),
]

# Un id repetido dentro de un turno es ambiguo: no se ejecuta nada.
ID_REPETIDO = [{"texto": "", "llamadas": [
    {"id": "x", "nombre": "cancelar_pedido", "args": {"pedido_id": "A-1002"}},
    {"id": "x", "nombre": "consultar_pedido", "args": {"pedido_id": "A-1001"}}]},
    {"texto": "Listo.", "llamadas": []}]


class TiendaEspiada(Tienda):
    creadas = []

    def __init__(self):
        super().__init__()
        TiendaEspiada.creadas.append(self)


class EmparejarTest(unittest.TestCase):
    def test_reglas(self):
        from veracidad import LlamadasAmbiguas, emparejar
        ok = {"ok": True}
        self.assertEqual(emparejar([("llamadas", [("a", "cancelar_pedido", "A-1002")]), ("resultado", "a", ok),
                                    ("llamadas", [("a", "cancelar_pedido", "A-1003")]), ("resultado", "a", ok)]),
                         [("cancelar_pedido", "A-1002", ok), ("cancelar_pedido", "A-1003", ok)])
        ambiguos = {
            "id repetido en un turno": [("llamadas", [("a", "x", "A-1"), ("a", "x", "A-2")])],
            "resultado sin llamada": [("resultado", "a", ok)],
            "resultado reutilizado": [("llamadas", [("a", "x", "A-1")]), ("resultado", "a", ok), ("resultado", "a", ok)],
            "id pedido de nuevo mientras sigue pendiente": [("llamadas", [("a", "x", "A-1")]), ("llamadas", [("a", "x", "A-2")])],
        }
        for nombre, eventos in ambiguos.items():
            with self.subTest(nombre):
                with self.assertRaises(LlamadasAmbiguas):
                    emparejar(eventos)
        # Una pausa abierta (llamada sin resultado) no cuenta como acción.
        self.assertEqual(emparejar([("llamadas", [("a", "cancelar_pedido", "A-1002")])]), [])

    def test_id_repetido_en_un_turno_no_ejecuta_nada(self):
        import sin_framework
        from veracidad import LlamadasAmbiguas
        TiendaEspiada.creadas = []
        original, sin_framework.Tienda = sin_framework.Tienda, TiendaEspiada
        try:
            with self.assertRaises(LlamadasAmbiguas):
                conversacion(ID_REPETIDO, [True])
        finally:
            sin_framework.Tienda = original
        self.assertEqual(TiendaEspiada.creadas[0].registro, [])


class CITest(unittest.TestCase):
    def test_exigir_langchain_no_saltea_si_falta(self):
        # Un langchain.py que falla al importarse simula la dependencia ausente.
        import subprocess
        import tempfile
        codigo = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        with tempfile.TemporaryDirectory() as falso:
            with open(os.path.join(falso, "langchain.py"), "w") as f:
                f.write('raise ImportError("simulado")\n')
            ruta = os.pathsep.join([falso, codigo, os.path.join(codigo, "pruebas")])
            correr = lambda exigir: subprocess.run(
                [sys.executable, "-c", "import test_langchain"], cwd=codigo, capture_output=True,
                env={**os.environ, "PYTHONPATH": ruta, "EXIGIR_LANGCHAIN": exigir})
            self.assertNotEqual(correr("1").returncode, 0)   # con EXIGIR: error
            self.assertEqual(correr("0").returncode, 0)      # sin EXIGIR: se saltea


class TiendaTest(unittest.TestCase):
    def test_cancela_solo_en_preparacion(self):
        t = Tienda()
        self.assertTrue(t.cancelar("A-1002")["ok"])
        self.assertFalse(t.cancelar("A-1001")["ok"])          # ya enviado
        self.assertFalse(t.cancelar("Z-9999")["ok"])          # no existe

    def test_cancelar_dos_veces_no_duplica(self):
        t = Tienda()
        t.cancelar("A-1002")
        segunda = t.cancelar("A-1002")
        self.assertTrue(segunda["ok"])
        self.assertEqual(segunda["motivo"], "ya estaba cancelado")
        self.assertEqual(t.pedidos["A-1002"]["estado"], "cancelado")


class BucleTest(unittest.TestCase):
    def test_pausa_antes_de_cancelar(self):
        tienda = Tienda()
        estado = correr(nuevo_estado(PEDIDO_CLIENTE), ModeloGuionado(CONSULTA_Y_CANCELA), tienda)
        self.assertEqual(estado["pendiente"]["nombre"], "cancelar_pedido")
        self.assertEqual(tienda.intentos_de_cancelar(), [])
        self.assertEqual(tienda.pedidos["A-1002"]["estado"], "preparando")
        json.dumps(estado)  # el estado se puede guardar tal cual

    def test_confirma_y_cancela(self):
        estado, tienda, modelo = conversacion(CONSULTA_Y_CANCELA, [True])
        self.assertEqual(estado["fin"], "respuesta")
        self.assertEqual(tienda.pedidos["A-1002"]["estado"], "cancelado")
        self.assertEqual(modelo.llamadas, 3)

    def test_no_confirma_y_no_cancela(self):
        estado, tienda, _ = conversacion(CONSULTA_Y_NO_CONFIRMA, [False])
        self.assertEqual(tienda.intentos_de_cancelar(), [])
        self.assertEqual(tienda.pedidos["A-1002"]["estado"], "preparando")
        self.assertIn("rechazado", estado["mensajes"][-2]["content"])

    def test_texto_o_valor_invalido_no_decide(self):
        # "no" es verdadero en Python: si se aceptara texto, «no» podría cancelar.
        for invalida in ("no", "si", "false", None, 1, 0):
            with self.subTest(decision=invalida):
                with self.assertRaises(ValueError):
                    conversacion(CONSULTA_Y_CANCELA, [invalida])

    def test_texto_suelto_en_correr_no_decide(self):
        tienda, modelo = Tienda(), ModeloGuionado(CONSULTA_Y_CANCELA)
        estado = correr(nuevo_estado(PEDIDO_CLIENTE), modelo, tienda)
        for invalida in ("no", "si", 1):
            with self.assertRaises(ValueError):
                correr(estado, modelo, tienda, aprobar=invalida)
        self.assertEqual(tienda.intentos_de_cancelar(), [])
        self.assertEqual(estado["pendiente"]["nombre"], "cancelar_pedido")  # sigue en pausa

    def test_sin_decision_sigue_en_pausa(self):
        tienda, modelo = Tienda(), ModeloGuionado(CONSULTA_Y_CANCELA)
        estado = correr(nuevo_estado(PEDIDO_CLIENTE), modelo, tienda)
        estado = correr(estado, modelo, tienda)                     # retomar sin decidir
        self.assertEqual(estado["pendiente"]["nombre"], "cancelar_pedido")
        self.assertEqual(tienda.intentos_de_cancelar(), [])
        self.assertEqual(modelo.llamadas, 2)

    def test_una_decision_por_pausa(self):
        # Primera pausa aprobada; la segunda no tiene decisión: se corta sin reutilizar la primera.
        with self.assertRaises(FaltaConfirmacion):
            conversacion(INSISTE, [True])
        with self.assertRaises(FaltaConfirmacion):
            conversacion(CONSULTA_Y_CANCELA, [])
        estado, tienda, _ = conversacion(INSISTE, [False, False])
        self.assertEqual(tienda.intentos_de_cancelar(), [])
        self.assertEqual([p[1] for p in estado["traza"] if p[0] == "decision"], [False, False])
        estado, tienda, _ = conversacion(INSISTE, [False, True])
        self.assertEqual(tienda.intentos_de_cancelar(), ["A-1002"])  # solo la segunda

    def test_sobran_decisiones(self):
        with self.assertRaises(ValueError):
            conversacion(CONSULTA_Y_CANCELA, [True, True])
        with self.assertRaises(ValueError):
            conversacion(CONSULTA_Y_CANCELA, True)                  # un booleano suelto no alcanza

    def test_respuesta_sale_de_los_hechos(self):
        for nombre, guion, decisiones, esperada, intentos in CASOS_VERACIDAD:
            with self.subTest(nombre):
                estado, tienda, _ = conversacion(guion, decisiones)
                self.assertEqual(estado["respuesta"], esperada)
                self.assertEqual(tienda.intentos_de_cancelar(), intentos)
                self.assertEqual(estado["mensajes"][-1]["content"], guion[-1]["texto"])  # el del modelo, intacto

    def test_modelo_apurado_tambien_se_frena(self):
        estado = correr(nuevo_estado(PEDIDO_CLIENTE), ModeloGuionado(CANCELA_DE_UNA), Tienda())
        self.assertEqual(estado["pendiente"]["nombre"], "cancelar_pedido")

    def test_tope_de_llamadas(self):
        tienda = Tienda()
        estado = correr(nuevo_estado(PEDIDO_CLIENTE), ModeloGuionado(BUCLE), tienda, max_llamadas_modelo=4)
        self.assertEqual(estado["fin"], "limite")
        self.assertEqual(len(tienda.registro), 4)


if __name__ == "__main__":
    unittest.main()
