---
original: adcf369e5ca3
---
# A convincing sentence can be false

Force a contradiction: the script ends by claiming success but Lucía
declines. This tests the response she receives without waiting for a
model to make a mistake.

Run this in `proyecto/codigo` with the dependencies in
`requirements.txt`. No API key is needed.

```python
from con_langchain import conversacion, respuesta_final
from guiones import CONSULTA_Y_CANCELA

p, f, t = conversacion(CONSULTA_Y_CANCELA, [False])
print(f.value["messages"][-1].text)
print(respuesta_final(f, t))
print(t.intentos_de_cancelar())
```

## Read the result

The script says the order was cancelled. The fact-based response reports
missing approval and an order still being prepared. The attempt list is
empty.

`veracidad.emparejar` matches results to pending calls by ID.
`respuesta_segun_hechos` also checks current status. It does not scan the
sentence for keywords.

The fake model tests how your code handles a bad decision. Measuring how
often a model understands “the thermos one” would require evaluations
with that model.
