# Del termo al identificador

«El del termo» no es una clave de la tienda. Antes de iniciar el flujo,
separá la interpretación del mensaje de la autorización para actuar.

Ejecutá el ejemplo en `proyecto/codigo` con las dependencias de
`requirements.txt`. No necesitás clave de API.

```python
from tienda import Tienda

def buscar(palabra):
    return [i for i, p in Tienda().pedidos.items()
            if p["cliente"] == "Lucía"
            and palabra in p["producto"].lower()]

print(buscar("termo"), buscar("mate"))
```

## Cómo leer el resultado

El filtro literal devuelve `['A-1002']` y `['A-1001']`. Los términos
están en español porque se buscan en el catálogo original.

Un agente podría elegir cómo buscar un sinónimo. Este filtro no sabe
hacerlo. Una coincidencia identifica un candidato, no demuestra que pueda
cancelarse.

El flujo fijo consulta el estado, pregunta solo si corresponde y valida
otra vez al actuar. Así el mismo procedimiento admite formas distintas de
pedir ayuda.
