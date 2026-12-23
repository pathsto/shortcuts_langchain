# Un contador real con datos inventados

`tokens_simulados` no deduce tokens contando palabras. El fake model entrega
tres mensajes con cifras escritas a mano y un callback las acumula.

Ejecutá el ejemplo en `proyecto/codigo` con las dependencias de
`requirements.txt`. No necesitás clave de API.

```python
from limites import tokens_simulados

uso, costo = tokens_simulados()
print(uso["input_tokens"], uso["output_tokens"])
print(uso["total_tokens"])
print(f"{costo:.5f}")
```

## Cómo leer el resultado

Leé las líneas como `1650 90`, `1740` y `0.00630`. El total ya incluye
ambas direcciones. No lo sumes otra vez.

Cada `AIMessage` trae `usage_metadata`. El guion fija `model_name` en
`response_metadata` para que `UsageMetadataCallbackHandler` agrupe por
`modelo-guionado`.

En el ejemplo se invoca al fake model con el mismo saludo cada vez. La subida
de 400 a 700 es simulada. Con un proveedor habría que verificar qué uso
informa.
