---
original: 66573c048e4d
---
To know how much your agent spends, don’t estimate: measure what the provider reports.

## Where the numbers are

According to the models documentation, when the provider reports usage, each `AIMessage` carries it in `usage_metadata`: input, output and total tokens. `UsageMetadataCallbackHandler` adds those values up per model across several calls. Some providers, such as OpenAI when streaming, require you to turn that reporting on.

==Measure with what the provider reports, not with estimates.==

## In the project {ejemplo}

`limites.py` uses the same callback you would use with a real model. The difference is where the numbers come from: here the script writes them into each `AIMessage`. The measuring code is real; the tokens are simulated.

## Takeaway {llevarte}

Set up measurement from day one, even while you are still using a double.
