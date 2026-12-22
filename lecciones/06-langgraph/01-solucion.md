# Compará tu predicción

Al compilar, `registro` vale `[]`. Al invocar queda `[("consultar",
"A-1001")]`.

El identificador es estado. La consulta es trabajo de un nodo. La arista
elige `END` porque el pedido ya salió. No se ejecuta una cancelación para
averiguarlo.

## La regla en otro contexto

El código del ejemplar y su disponibilidad son datos. El nodo lee el
catálogo y la arista desvía los faltantes al final. Construir el flujo no
lee el catálogo.
