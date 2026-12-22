"""La respuesta a la persona se arma con hechos, nunca con el texto del modelo.

Solo biblioteca estándar: la usan la versión sin framework y la de LangChain.

El modelo puede contar mal lo que pasó: decir «quedó cancelado» o «di de baja el
pedido» cuando no hubo ninguna acción, o «sigue en preparación» cuando sí se canceló.
Buscar palabras en su texto no alcanza, porque siempre hay otra forma de decirlo.
Por eso la respuesta no lee ese texto: sale del historial completo de acciones
(cada consulta y cada cancelación, emparejada con su resultado por id de llamada)
y del estado actual de la tienda.
"""

class LlamadasAmbiguas(ValueError):
    """No se puede saber a qué llamada corresponde un resultado."""


def ids_unicos(ids):
    """Dentro de un mismo turno, cada llamada necesita un id propio."""
    repetidos = sorted({i for i in ids if ids.count(i) > 1})
    if repetidos:
        raise LlamadasAmbiguas(f"ids de llamada repetidos en un mismo turno: {repetidos}")


def emparejar(eventos):
    """Empareja cada resultado con su llamada pendiente, en orden, y la consume.

    `eventos` es la conversación como una lista de:
      ("llamadas", [(id, herramienta, pedido_id), ...])  un turno del modelo
      ("resultado", id, resultado)                        un mensaje de herramienta
    Reglas:
      - Dentro de un turno, los ids son únicos.
      - Un resultado consume la llamada pendiente con su id; no se reutiliza.
      - Un id se puede repetir en otro turno solo si su llamada anterior ya tuvo resultado.
      - Un resultado sin llamada pendiente, o un id repetido mientras sigue pendiente,
        es ambiguo y corta con LlamadasAmbiguas en vez de adivinar.
    Las llamadas que quedan sin resultado (una pausa abierta) no son acciones.
    """
    pendientes, hechas = {}, []
    for evento in eventos:
        if evento[0] == "llamadas":
            ids = [i for i, _, _ in evento[1]]
            ids_unicos(ids)
            reusados = [i for i in ids if i in pendientes]
            if reusados:
                raise LlamadasAmbiguas(f"ids todavía pendientes, pedidos otra vez: {reusados}")
            for i, herramienta, pedido_id in evento[1]:
                pendientes[i] = (herramienta, pedido_id)
        else:
            _, i, resultado = evento
            if i not in pendientes:
                raise LlamadasAmbiguas(f"resultado sin llamada pendiente: {i}")
            herramienta, pedido_id = pendientes.pop(i)
            hechas.append((herramienta, pedido_id, resultado))
    return hechas


ESTADOS = {"preparando": "en preparación", "enviado": "enviado", "cancelado": "cancelado"}


def resumen_cancelaciones(pedido_id, resultados, estado):
    """Una frase con todas las cancelaciones pedidas para un pedido, en orden."""
    efectivas = [r for r in resultados if r.get("ok") and r.get("motivo") == "cancelado ahora"]
    if efectivas and estado == "cancelado":
        otras = len(resultados) - 1
        frase = f"Cancelé el pedido {pedido_id}."
        if otras == 1:
            frase += " Otro pedido de cancelarlo no cambió nada."
        elif otras > 1:
            frase += f" Otros {otras} pedidos de cancelarlo no cambiaron nada."
        return frase
    ejecutadas = [r for r in resultados if not r.get("rechazado")]
    if not ejecutadas:
        return f"No cancelé el pedido {pedido_id} porque no lo confirmaste: está {ESTADOS.get(estado, estado)}."
    if any(r.get("ok") for r in ejecutadas) and estado == "cancelado":
        return f"El pedido {pedido_id} ya estaba cancelado; no cambié nada."
    motivo = ejecutadas[-1].get("motivo", "sin motivo")
    return f"No pude cancelar el pedido {pedido_id} ({motivo}): está {ESTADOS.get(estado, estado)}."


def respuesta_segun_hechos(acciones, tienda):
    """Devuelve el texto para la persona.

    `acciones` es la lista, en orden, de (herramienta, pedido_id, resultado). El
    resultado es el dict que devolvió la herramienta, o {"rechazado": True} si la
    persona no confirmó y la herramienta no se ejecutó.
    """
    por_pedido = {}
    for herramienta, pedido_id, resultado in acciones:
        por_pedido.setdefault(pedido_id, []).append((herramienta, resultado))
    if not por_pedido:
        return "No consulté ni cambié ningún pedido."
    frases = []
    for pedido_id, historial in por_pedido.items():
        pedido = tienda.pedidos.get(pedido_id)
        if pedido is None:
            frases.append(f"El pedido {pedido_id} no existe.")
            continue
        cancelaciones = [r for h, r in historial if h == "cancelar_pedido"]
        if cancelaciones:
            frases.append(resumen_cancelaciones(pedido_id, cancelaciones, pedido["estado"]))
        else:
            frases.append(f"El pedido {pedido_id} está {ESTADOS.get(pedido['estado'], pedido['estado'])}.")
    return " ".join(frases)
