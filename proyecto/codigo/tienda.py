"""Tienda ficticia compartida por todas las versiones del agente.

Todo es inventado: pedidos, clientes y estados. No hay red, base de datos ni pagos.
Solo usa la biblioteca estándar de Python.
"""

from copy import deepcopy

PEDIDOS_INICIALES = {
    "A-1001": {"cliente": "Lucía", "estado": "enviado", "producto": "Mate de calabaza"},
    "A-1002": {"cliente": "Lucía", "estado": "preparando", "producto": "Termo 1 L"},
    "A-1003": {"cliente": "Tomás", "estado": "cancelado", "producto": "Bombilla"},
}


class Tienda:
    """Un almacén en memoria con un registro de cada operación."""

    def __init__(self):
        self.pedidos = deepcopy(PEDIDOS_INICIALES)
        self.registro = []  # cada operación que tocó la tienda, en orden

    def consultar(self, pedido_id: str) -> dict:
        self.registro.append(("consultar", pedido_id))
        pedido = self.pedidos.get(pedido_id)
        if pedido is None:
            return {"pedido_id": pedido_id, "error": "no existe"}
        return {"pedido_id": pedido_id, **pedido}

    def cancelar(self, pedido_id: str) -> dict:
        """Cancela solo si el pedido existe y sigue en preparación.

        Vuelve a leer el estado en el momento de cancelar: entre la consulta y la
        confirmación el pedido pudo haber salido. Cancelar dos veces no cambia nada
        (idempotente): devuelve el mismo resultado sin duplicar el efecto.
        """
        self.registro.append(("cancelar", pedido_id))
        pedido = self.pedidos.get(pedido_id)
        if pedido is None:
            return {"pedido_id": pedido_id, "ok": False, "motivo": "no existe"}
        if pedido["estado"] == "cancelado":
            return {"pedido_id": pedido_id, "ok": True, "motivo": "ya estaba cancelado"}
        if pedido["estado"] != "preparando":
            return {"pedido_id": pedido_id, "ok": False, "motivo": f"ya está {pedido['estado']}"}
        pedido["estado"] = "cancelado"
        return {"pedido_id": pedido_id, "ok": True, "motivo": "cancelado ahora"}

    def intentos_de_cancelar(self) -> list:
        return [p for op, p in self.registro if op == "cancelar"]
