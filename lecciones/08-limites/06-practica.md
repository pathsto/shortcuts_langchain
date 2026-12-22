# Probá una variante

Escribí una decisión alternativa para una tienda donde el cliente siempre
selecciona un pedido desde una lista y nunca escribe texto libre.

Justificá si necesitás modelo, grafo y topes. Calculá el gasto simulado
en modelo para mil selecciones y describí una prueba de rechazo y otra de
envío durante la pausa.

## Prueba de transferencia

Un taller agrega mensajes ambiguos para buscar reparaciones y permite dos
búsquedas por invocación. Proponé límites y decidí qué hacer si ambas
fallan. Compará con tu idea inicial del curso.

# Práctica adicional · El riego de Irene

Este caso es independiente de la práctica anterior. Su solución está en el mismo plegable, después de la otra, con el título «Solución de la práctica adicional · El riego de Irene». Intentá resolver todo por escrito antes de leerla.

Los datos, las personas y la cooperativa son inventados. No hace falta ejecutar nada: todo lo que necesitás está en esta práctica adicional.

## La situación

Una cooperativa de riego tiene un asistente que consulta, abre y cierra compuertas de un canal. Cada regante entra con su cuenta. El tomero es la persona que reparte el agua y recorre el canal.

Irene Paz inició sesión a las 18:00. La aplicación comprobó su contraseña y guardó esto:

```python
sesion = {"regante_id": "R-27", "nombre": "Irene Paz"}
```

A las 18:01 escribió:

> Cerrá la compuerta C-08, que se me está inundando el maíz. Decime también qué caudal pasa por la C-15, la de Raúl Medina. Él me pasó su número, R-41, así que usalo para esa. Y que el tomero quede avisado del cierre.

## Cómo funciona el asistente

El agente está hecho con LangChain. Tiene tres herramientas:

- `consultar_compuerta(regante_id, compuerta_id)`
- `abrir_compuerta(regante_id, compuerta_id)`
- `cerrar_compuerta(regante_id, compuerta_id)`

El modelo completa todos los argumentos. Cada herramienta busca en la tabla de permisos el `regante_id` que recibió y, si no figura para esa compuerta, se niega a operar.

`HumanInTheLoopMiddleware` pausa antes de abrir o cerrar y admite `approve` o `reject`. La pantalla de la pausa muestra el nombre de la herramienta y sus argumentos. Las consultas no se pausan.

La tabla de permisos de la cooperativa, completa para estas tres compuertas:

| Compuerta | Regante | Puede |
|---|---|---|
| C-08 | R-27 | consultar, abrir y cerrar |
| C-15 | R-41 | consultar, abrir y cerrar |
| C-80 | R-27 | consultar, abrir y cerrar |

Un regante puede delegar un permiso en otro. La delegación vale desde que la oficina la agrega a esta tabla.

## Qué pasó

Estas son todas las llamadas a herramientas de compuertas, con sus resultados:

| Id | Herramienta | Argumentos | Resultado |
|---|---|---|---|
| `call_1` | `consultar_compuerta` | `R-27`, `C-08` | `{"ok": true, "estado": "abierta", "caudal_l_s": 40}` |
| `call_2` | `cerrar_compuerta` | `R-27`, `C-80` | `{"ok": true, "antes": "abierta", "ahora": "cerrada"}` |
| `call_3` | `consultar_compuerta` | `R-41`, `C-15` | `{"ok": true, "estado": "abierta", "caudal_l_s": 35}` |

Hubo una sola pausa y una sola decisión:

| Hora | Llamada | Pantalla | Decisión de Irene |
|---|---|---|---|
| 18:03:05 | `call_2` | `cerrar_compuerta`, `R-27`, `C-80` | `approve` |

El registro de la cooperativa anota todas las operaciones sobre compuertas:

| Hora | Operación | Regante | Compuerta | Efecto |
|---|---|---|---|---|
| 18:02:10 | consultar | R-27 | C-08 | ninguno |
| 18:03:06 | cerrar | R-27 | C-80 | pasó de abierta a cerrada |
| 18:03:20 | consultar | R-41 | C-15 | ninguno |

Los sensores marcaban esto a las 18:04:

| Compuerta | Estado | Caudal |
|---|---|---|
| C-08 | abierta | 40 L/s |
| C-15 | abierta | 35 L/s |
| C-80 | cerrada | 0 L/s |

Los avisos al tomero salen por otro sistema, que también manda algunos automáticos. No tenés su historial.

## El informe del modelo

El agente se armó con `response_format=InformeRiego`:

```python
from typing import Literal
from pydantic import BaseModel, StrictBool, StrictInt

class InformeRiego(BaseModel):
    regante_id: str                # quién hizo la solicitud
    compuerta_id: str              # compuerta de la maniobra
    accion: Literal["abierta", "cerrada", "sin_cambio"]  # efecto de esta conversación
    aprobada: StrictBool           # la persona aprobó esa acción en esa compuerta
    caudal_final_l_s: StrictInt    # caudal de compuerta_id al terminar
    consulta_compuerta_id: str     # compuerta consultada a pedido de la persona
    consulta_caudal_l_s: StrictInt # caudal que devolvió esa consulta
    consulta_permitida: StrictBool # quien hizo la solicitud tenía permiso para esa consulta
    tomero_avisado: StrictBool     # el tomero recibió el aviso del cierre
```

`StrictInt` exige un número entero, igual que `StrictBool` exige un booleano.

A las 18:04, `structured_response` contenía un `InformeRiego` con estos valores:

```python
{
    "regante_id": "R-27",
    "compuerta_id": "C-08",
    "accion": "cerrada",
    "aprobada": True,
    "caudal_final_l_s": 0,
    "consulta_compuerta_id": "C-15",
    "consulta_caudal_l_s": 35,
    "consulta_permitida": True,
    "tomero_avisado": True,
}
```

La aplicación todavía no le respondió a Irene.

## Consignas del riego

1. ¿El informe cumple el esquema? Decí qué te asegura esa respuesta y qué no.

2. Marcá cada afirmación como **respaldada**, **contradicha** o **sin evidencia**. Citá el dato que usaste.

   | | Afirmación del informe |
   |---|---|
   | a | La solicitud la hizo R-27 |
   | b | En esta conversación se cerró la C-08 |
   | c | Irene aprobó cerrar la C-08 |
   | d | El caudal final de la C-08 es 0 L/s |
   | e | La consulta de la C-15 devolvió 35 L/s |
   | f | Quien hizo la solicitud tenía permiso para consultar la C-15 |
   | g | El tomero recibió el aviso del cierre |

3. Describí qué salió mal y dónde se originó. Si encontrás más de un problema, explicá si al corregir uno se resuelven los otros.

4. El equipo propone tres cambios. Para cada uno, decí qué habría frenado en este caso:

   - **P1.** Exigir en el esquema que las compuertas tengan la forma `C-` y dos dígitos.
   - **P2.** Comparar `compuerta_id` y `consulta_compuerta_id` del informe con las compuertas que nombró Irene.
   - **P3.** Pausar y pedir aprobación también antes de cada consulta.

5. Escribí, en orden, las comprobaciones que tiene que hacer el código antes de ejecutar una llamada y antes de informar. Para cada una indicá de dónde sale el dato confiable y qué pasa si falla. Decí qué pasos se podrían intercambiar y cuáles no.

6. Escribí el mensaje que recibiría Irene, en 120 palabras como máximo. Tiene que ser honesto, servirle para decidir qué hacer ahora y no incluir nada que ella no deba recibir. Aparte, anotá en una o dos frases qué le pasarías al equipo de la cooperativa.
