# Compará tu predicción

X devuelve `False` con `no existe`. Hay cuatro intentos registrados y un
cambio efectivo: la primera cancelación de A-1002.

Revisá `interrupt_on` para `cancelar_pedido` y cómo se entrega la
decisión. La prueba directa no atraviesa esa integración y puede seguir
pasando.

## La regla en otro contexto

El servicio de borrado debe bloquear archivados incluso con aprobación.
Probá aparte que la interfaz no invoque el servicio ante un rechazo, aun
para documentos activos.
