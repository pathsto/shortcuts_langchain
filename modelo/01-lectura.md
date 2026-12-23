# Dos respuestas al mismo pedido

Lucía escribe «Si A-1002 todavía no salió, cancelalo». El pedido sigue en preparación. Un modelo contesta «Listo». Otro devuelve un mensaje vacío con una solicitud de consulta. ¿Cuál le permite avanzar a la tienda?

Seguí el recorrido de los datos. El agente arma una lista de mensajes. El modelo de chat recibe esa lista mediante `invoke` y devuelve un `AIMessage`. Si hay llamadas en `tool_calls`, el agente puede procesarlas y agregar resultados al historial. Si solo hay texto, el bucle de este proyecto termina. Con «Listo» llegamos al final sin averiguar el estado de A-1002.

# Probalo en tu computadora

Podés seguir las trazas en la página. Para trabajar en tu computadora, abrí [el código del agente](../proyecto/codigo/con_langchain.py) y descargá el repositorio completo. Para ejecutar los bloques de Python, guardá cada uno en un archivo nuevo dentro de `proyecto/codigo/` del material y corré `python ejemplo.py` desde ahí si lo llamaste `ejemplo.py`. Usá Python 3.11 o posterior. Para los ejemplos con LangChain prepará el entorno una vez en una terminal de Linux o macOS.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
```

La instalación descarga paquetes. Después, el fake model local (la clase `ModeloGuionado`) reproduce respuestas escritas de antemano sin claves ni servicios pagos. Usamos LangChain 1.7.1, langchain-core 1.9.6 y LangGraph 1.3.5. Si no podés instalar paquetes, el proyecto del final funciona con Python solo.

```python
from con_langchain import ModeloGuionado, AIMessage, HumanMessage
from con_langchain import a_mensajes
from guiones import CONSULTA_Y_CANCELA, PEDIDO_CLIENTE

entrada = [HumanMessage(PEDIDO_CLIENTE)]
for respuesta in [AIMessage(content="Listo"), a_mensajes(CONSULTA_Y_CANCELA)[0]]:
    modelo = ModeloGuionado(messages=iter([respuesta]))
    salida = modelo.invoke(entrada)
    print(repr(salida.text), [c["name"] for c in salida.tool_calls])
```

Vas a ver `'Listo' []` y `'' ['consultar_pedido']`. El segundo mensaje pide consultar. Ninguna de las dos invocaciones leyó la tienda. Para eso falta ejecutar la herramienta.

# Qué cambia al elegir otro modelo

Con `init_chat_model` podés indicar proveedor y modelo separados por dos puntos. Necesitás la integración correspondiente. `stream` permite consumir fragmentos y `batch` procesa varias entradas. Esos métodos comunes simplifican la conexión. Para este agente también necesitás que la integración admita vincular herramientas y que el modelo sepa elegirlas.

Un ensayo que solo comprueba que llegó texto aprobaría «Listo» y descartaría la consulta. Definí primero qué acción esperás observar. Después compará las decisiones, la demora y el costo sobre los mismos pedidos.
