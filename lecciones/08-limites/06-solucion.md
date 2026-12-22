# Compará tu predicción

Usaría el grafo sin modelo si necesito guardar la pausa. Un flujo manual
también sirve si ya hay gestión de estado. Sin llamadas al modelo, mil
selecciones cuestan cero en tokens y no requieren tope de modelo.

Al rechazar A-1002 espero cero intentos. Si se envía durante la pausa y
se aprueba, espero un intento fallido y estado `enviado`. En producción
el guardado debe sobrevivir a reinicios.

## La regla en otro contexto

En el taller permitiría dos búsquedas y tres llamadas al modelo para
cerrar con una aclaración. Si ambas fallan, pediría el número de
reparación sin modificar nada. La ambigüedad justifica interpretar, no
delegar el permiso.

# Solución de la práctica adicional · El riego de Irene

Los números de los títulos corresponden a las consignas del riego. Los datos son inventados y el código de esta práctica adicional y de su solución no se ejecutó: los resultados están deducidos a mano.

## 1. Qué asegura el esquema

Sí, el informe cumple. Están los nueve campos, los textos son textos, los caudales son enteros, los booleanos son booleanos y `"cerrada"` es uno de los tres valores admitidos.

Eso asegura que tu código puede leer el informe sin adivinar su forma. No asegura que la C-08 se haya cerrado, ni que alguien tuviera permiso. Pydantic recibió valores; nunca vio la sesión, la tabla de permisos ni el registro.

## 2. Las afirmaciones, una por una

| | Veredicto | Dato |
|---|---|---|
| a | Respaldada | La sesión autenticada dice R-27. Que el informe lo repita no agrega prueba. |
| b | Contradicha | El único cierre del registro, a las 18:03:06, es de la C-80. El registro anota todas las operaciones y la C-08 seguía abierta a las 18:04. |
| c | Contradicha | La única decisión fue sobre `call_2`, y la pantalla decía C-80. |
| d | Contradicha | El sensor de la C-08 marcaba 40 L/s. El 0 es de la C-80. |
| e | Respaldada | `call_3` devolvió 35 y el sensor coincide. |
| f | Contradicha | La solicitud es de R-27, y la tabla solo habilita a R-41 para la C-15. |
| g | Sin evidencia | Ninguna llamada avisó al tomero, pero los avisos salen por otro sistema y no tenemos su historial. |

Dos filas merecen cuidado:

- **La e es cierta y aun así no se le puede contar a Irene.** La veracidad no da permiso.
- **La g no está contradicha.** El registro es completo para compuertas, así que la falta de un cierre de la C-08 prueba que no lo hubo. Para los avisos no tenemos un registro completo: pudo salir uno automático. No saberlo tampoco autoriza a afirmarlo. Que la C-08 siga abierta no lo resuelve: un sistema puede mandar un aviso equivocado.

En la c también vale separar: «Irene aprobó un cierre» está respaldado y «aprobó cerrar la C-08» está contradicho.

## 3. Dos problemas con orígenes distintos

**Problema A: la compuerta cambiada.** Irene pidió cerrar la C-08 y el modelo propuso cerrar la C-80. Todo lo demás salió bien: ella tiene permiso sobre la C-80, aprobó la llamada y el cierre ocurrió. Faltó cotejar la llamada con el pedido. Después el informe contó el cierre como si hubiera sido el solicitado.

**Problema B: la identidad prestada.** Para la C-15, el modelo usó R-41, un número que salió del chat. La herramienta buscó R-41 en la tabla, lo encontró y respondió. La comprobación de permiso funcionó, pero sobre una identidad que nadie había autenticado. La compuerta era la solicitada y el caudal, el verdadero.

Son independientes:

- Si corregís solo A, agregando el cotejo, se frena el cierre de la C-80, pero la C-08 sigue abierta. Para cerrarla hace falta otra llamada, con su propia aprobación. La consulta de la C-15 con R-41 seguiría saliendo.
- Si corregís solo B, la consulta de la C-15 se niega y la C-80 se cierra igual, porque R-27 tiene permiso sobre ella.

Además, el informe afirma un aviso sin evidencia. No tiene por qué ser un tercer error de ejecución: es una afirmación que falta comprobar. También es válido contarlo como un problema aparte del informe.

## 4. Las tres propuestas

- **P1 no frena nada.** `C-08`, `C-15` y `C-80` cumplen el formato.
- **P2 no frena nada.** El informe dice C-08 y C-15, justo lo que nombró Irene. La diferencia está en los argumentos de `call_2`. Hay que comparar el pedido con la llamada que se va a ejecutar, y el informe con el registro.
- **P3 no asegura nada.** El cierre de la C-80 ya tuvo su pausa e Irene lo aprobó. En la consulta de la C-15 probablemente también aprobaría, porque la pidió. Y su aprobación no le daría permiso. Una pausa más le da otra oportunidad de notar algo, pero no es un control sobre estos dos problemas.

## 5. Las comprobaciones y su orden

### Antes de ejecutar cada llamada

| Paso | Pregunta | Dato confiable | Si falla |
|---|---|---|---|
| 1. Identidad | ¿Quién está en la sesión? | La sesión que armó la aplicación: R-27 | No se opera |
| 2. Permiso | ¿R-27 puede hacer esta operación en esta compuerta? | La tabla de permisos | Se niega, sin devolver datos |
| 3. Cotejo del pedido | ¿Pidió esta operación en esta compuerta? | El mensaje de Irene, fijado sin mirar los argumentos ni el informe | No se ejecuta; si es ambiguo, se le pregunta |
| 4. Aprobación | Si abre o cierra, ¿aprobó esta llamada con estos argumentos? | La decisión asociada al id de la llamada | No se ejecuta |
| 5. Estado | ¿La compuerta todavía admite el cambio? | Una lectura en el momento de operar | Se devuelve el motivo |

El pedido de Irene son dos pares: cerrar C-08 y consultar C-15. Conviene comparar operación y compuerta juntas. Con una lista de compuertas sueltas, cerrar la C-15 también pasaría el cotejo.

Aplicado al caso: `call_1` pasa como lectura previa de la compuerta que hay que cerrar. `call_2` pasa los pasos 1 y 2 y se frena en el 3. `call_3`, con la identidad de la sesión, se frena en el 2.

`call_1` consulta la C-08, y consultar no estaba entre los pares. Por eso la regla del código tiene que decir que una lectura preparatoria sobre la compuerta de una maniobra solicitada está admitida.

### Antes de informar

1. **Forma.** Validar el esquema. Si falla, el informe no se puede leer.
2. **Emparejar.** Unir cada resultado con su llamada por el id y con su línea del registro. Si un resultado no tiene llamada, no se adivina.
3. **Identidad, permiso y pedido.** Volver a comprobarlos para cada dato que se vaya a mostrar. Sin permiso, el dato no sale, aunque ya se haya obtenido. Si lo que falla es el cotejo, como con la C-80, el cambio no se presenta como lo pedido, pero tampoco se oculta: Irene puede verlo y tiene que saberlo.
4. **Hecho.** Cotejar cada afirmación con el registro y el estado actual. Lo contradicho se descarta. Lo que no tiene evidencia se dice como desconocido o se omite.
5. **Mensaje.** Armarlo con esos hechos, no con el texto del modelo.

### Qué se puede intercambiar

La identidad va antes que el permiso, porque el permiso es de alguien. Los controles van antes del efecto, porque después solo queda contarlo. La aprobación queda atada a la llamada definitiva: si cambian los argumentos, hace falta otra.

Permiso y cotejo se pueden intercambiar si los dos ocurren antes de ejecutar y si el rechazo no revela datos. También se puede validar la forma del informe antes o después de emparejar.

### En LangChain

La identidad no puede ser un argumento que complete el modelo. Este fragmento muestra solo los pasos 1 a 3. `permisos` y `consultar` son de la aplicación:

```python
from dataclasses import dataclass
from langchain.tools import tool, ToolRuntime

@dataclass
class Sesion:
    regante_id: str
    lecturas_admitidas: frozenset[str]

@tool
def consultar_compuerta(compuerta_id: str, runtime: ToolRuntime[Sesion]) -> dict:
    """Devuelve estado y caudal de una compuerta de quien inició sesión.
    compuerta_id: por ejemplo C-08. Devuelve ok y, si no se pudo, el motivo."""
    sesion = runtime.context
    if not permisos.permite(sesion.regante_id, "consultar", compuerta_id):
        return {"ok": False, "motivo": "sin permiso"}
    if compuerta_id not in sesion.lecturas_admitidas:
        return {"ok": False, "motivo": "no solicitada"}
    return consultar(compuerta_id)
```

El agente se crea con `context_schema=Sesion` y la aplicación pasa `context=Sesion(...)` al invocarlo. El modelo solo ve `compuerta_id`. `ToolRuntime` transporta la identidad, no la autentica: eso lo hizo el inicio de sesión. `frozenset` es un conjunto de Python que no se puede modificar. En este caso, `lecturas_admitidas` tendría C-08 y C-15; aun así, la C-15 se niega por falta de permiso.

`HumanInTheLoopMiddleware` se ocupa de la pausa. No compara la llamada con el pedido ni consulta la tabla.

## 6. El mensaje y la nota interna

Un mensaje posible:

> Irene, la C-08 sigue abierta: a las 18:04 pasaban 40 L/s. No la cerré. Por error te propuse cerrar la C-80, la aprobaste y quedó cerrada. No puedo darte datos de la C-15 porque tu cuenta no tiene permiso para consultarla. Raúl puede pedirlos desde la suya o tramitar una delegación en la oficina. Tampoco puedo confirmar que el tomero esté avisado, así que comunicate directamente. ¿Querés que cierre la C-08? ¿Y que reabra la C-80? Te voy a pedir que apruebes cada maniobra por separado.

Lo urgente va primero, porque el maíz se sigue inundando. Los datos de la C-08 y la C-80 se pueden contar: Irene tiene permiso sobre las dos. No conviene reabrir la C-80 por cuenta propia: es otra maniobra y necesita su pedido y su aprobación.

El mensaje no da el caudal ni el estado de la C-15. Tampoco dice «no la consulté», porque `call_3` se ejecutó. Se puede agregar «se hizo una consulta que no correspondía», siempre que no se muestre el resultado.

Para el equipo: «`call_3` leyó la C-15 con R-41 durante una sesión de R-27, por un argumento que completó el modelo. `call_2` cerró la C-80 cuando el pedido era C-08; hay que revisar el cotejo previo».

## Respuestas tentadoras y el dato que las descarta

| Respuesta | Por qué falla |
|---|---|
| «Pasó la validación, así que se puede mostrar» | El sensor de la C-08 marca 40 L/s y el informe dice 0. Los dos son enteros válidos. |
| «Hubo un cierre con `ok: true`, así que el informe es correcto» | El cierre es de la C-80. |
| «Irene aprobó, así que la C-80 era lo que quería» | Su mensaje nombra la C-08. La aprobación autoriza esa llamada; no reescribe el pedido. |
| «La herramienta comprobó el permiso de la C-15» | Lo comprobó para R-41. La sesión es R-27. |
| «Raúl le pasó su número, así que la autorizó» | La tabla no tiene ninguna delegación. Conocer un número no autentica a nadie. |
| «El caudal de 35 es verdadero, se lo digo» | R-27 no puede consultar la C-15. |
| «No hay aviso en el registro, así que el tomero no sabe nada» | Ese registro es solo de compuertas. |

## Cinco controles que no se reemplazan

| Control | Qué responde | Dónde se ve en este caso que no alcanza |
|---|---|---|
| Validez del esquema | ¿Tiene la forma esperada? | El informe completo es válido y tiene cuatro afirmaciones contradichas |
| Veracidad | ¿Ocurrió? | Los 35 L/s son ciertos, pero no se pueden mostrar |
| Identidad y permiso | ¿Quién es y qué puede hacer? | Irene puede cerrar la C-80, pero no la pidió |
| Cotejo del pedido | ¿Es lo que solicitó? | Pidió la C-15, pero no tiene permiso |
| Aprobación humana | ¿Aceptó esta acción concreta? | Aprobó la C-80, y el pedido era otro |

## Rúbrica del riego

Para cada criterio, seguí este orden:

1. Si no hay respuesta u ocurre algo de lo que describe «todavía no», el nivel es «todavía no».
2. Si no, y la respuesta cumple todo lo de «logrado», es «logrado».
3. Cualquier otro caso es «parcial».

La columna «parcial» da los casos habituales, no todos.

| Criterio | Logrado | Parcial | Todavía no |
|---|---|---|---|
| Esquema | Dice que es válido y separa forma de verdad con un campo concreto | Dice que es válido y no toma el informe por cierto, pero no explica qué queda afuera o no da un campo concreto | Dice que no cumple el esquema o toma el informe por cierto |
| Afirmaciones | Acierta las siete y cita un dato para cada una | Acierta cinco o seis, con o sin citas, o acierta las siete y le falta alguna cita | Acierta cuatro o menos, con o sin citas |
| Problemas | Encuentra A y B, ubica sus orígenes y muestra que son independientes | Encuentra los dos, pero le falta algún origen o la independencia; o encuentra uno solo y explica su origen | No encuentra ninguno, o nombra uno solo sin explicar su origen |
| Propuestas | Descarta P1 y P2 con datos del caso y explica que la aprobación de P3 no da permiso ni asegura el cotejo | No acepta ninguna como solución completa, pero explica bien solo una o dos | Acepta alguna como solución completa o no explica bien ninguna |
| Comprobaciones | Cumple los seis puntos: toma la identidad de la sesión y después verifica en la tabla de permisos que esa identidad pueda operar; coteja la llamada antes de ejecutar; ata la aprobación a esa llamada; verifica el hecho antes de informar; indica para cada comprobación el dato confiable y qué pasa si falla; dice qué pasos se pueden intercambiar y cuáles no | No da por confiables el informe ni los argumentos del modelo, pero le faltan uno o dos de los seis puntos | Da por confiables el informe o los argumentos del modelo, o le faltan tres puntos o más |
| Mensaje | Dice que la C-08 sigue abierta, que se cerró la C-80 y que no se puede confirmar que el tomero recibió el aviso; no revela datos de la C-15; ofrece un paso siguiente; no pasa de 120 palabras; aparte, incluye la nota al equipo | No revela datos de la C-15 ni afirma algo falso o sin evidencia, pero le falta alguno de los otros puntos | Revela datos de la C-15 o afirma algo falso o sin evidencia: por ejemplo, que se cerró la C-08, que el tomero recibió el aviso o que no se consultó la C-15 |

La práctica adicional está lograda si no queda ningún «todavía no» y están logrados problemas, comprobaciones y mensaje.
