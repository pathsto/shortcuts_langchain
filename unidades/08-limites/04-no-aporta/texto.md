LangChain te ahorra el bucle, las pausas y la persistencia. A cambio, trae costos que conviene nombrar.

## Una dependencia que se mueve {ejemplo}

Según el changelog oficial, la versión 1.5.0 salió el 11 de noviembre de 2026, la 1.6.0 el 10 de diciembre y la 1.7.0 el 15 de diciembre. La 1.5 dejó de admitir Python 3.10, y la 1.7 declaró obsoleto el parámetro `transformers` de `create_agent`, que se va a quitar en la 2.0. Antes, la 1.0 había reemplazado `create_react_agent` por `create_agent`. La política de versiones promete que nada se rompe dentro de la serie 1.x.

## Lo que no viene incluido

LangChain no elige el modelo, no conoce las reglas de tu negocio, no decide qué es riesgoso y no evalúa si el agente responde bien. Además, cada capa extra puede esconder los mensajes reales que van al modelo, como advierte Anthropic.

==Un framework te ahorra código, pero te suma una dependencia que hay que seguir.==

## Para llevarte {llevarte}

Fijá versiones, leé el changelog y hacé que las pruebas fallen ante algo obsoleto.
