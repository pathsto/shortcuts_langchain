# Compará tu predicción

Las cuatro variables quedan en `false`. El módulo sobrescribe tanto el
nombre heredado como los demás, incluso si no estaban definidos.

`TrazaLocal` sigue recibiendo eventos por `callbacks`. No depende de
enviar nada al servicio. El orden de importación evita leer primero los
valores heredados.

## La regla en otro contexto

Desactivá ambos nombres antes de iniciar y verificá la configuración
efectiva si ya se guardó. Una etiqueta clasifica una exportación, no la
bloquea.
