# Una mentira útil para probar el agente

¿Qué pasaría si el modelo anunciara una cancelación después de un rechazo? Para reproducir el error mantené el guion que anuncia éxito y cambiá solo la decisión. Así sabés de antemano qué contradicción debería detectar la aplicación.

```python
from con_langchain import conversacion, respuesta_final
from guiones import CONSULTA_Y_CANCELA

pausas, final, tienda = conversacion(CONSULTA_Y_CANCELA, [False])
mensaje = final.value["messages"][-1]
print(mensaje.text)
print(respuesta_final(final, tienda))
assert len(pausas) == 1
assert tienda.intentos_de_cancelar() == []
assert tienda.pedidos["A-1002"]["estado"] == "preparando"
```

Primero leés que se canceló el termo. Después leés que no se canceló porque faltó la confirmación. La primera frase viene del guion. La segunda se construye a partir de los resultados asociados a las solicitudes y del estado de la tienda. El proyecto muestra la segunda a Lucía y conserva la primera para investigar el error.

# Cómo funciona el fake model

`GenericFakeChatModel` consume un iterador. Cada invocación toma el siguiente mensaje, aunque el historial diga algo inesperado. El proyecto convierte los diccionarios a mensajes con `a_mensajes` y crea un iterador nuevo por conversación. Si reutilizás uno ya consumido, la siguiente prueba empieza en otra posición o se queda sin respuestas.

Para que `create_agent` pueda vincular las herramientas, la subclase del proyecto implementa `bind_tools` y devuelve el propio fake model. Las llamadas ya vienen escritas. Las herramientas y la pausa sí se ejecutan según lo que pida el guion.

Un ensayo que solo comprobara la última frase del modelo fallaría aun cuando la tienda actuó bien. Y si el guion dijera siempre la frase correcta, ese mismo ensayo podría pasar con una cancelación indebida. Por eso observamos también los intentos y el estado.
