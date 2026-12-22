---
original: 3005f501a38a
---
LangChain saves you the loop, the pauses and persistence. In return, it brings costs worth naming.

## A dependency that moves {ejemplo}

According to the official changelog, version 1.5.0 came out on 11 November 2026, 1.6.0 on 10 December and 1.7.0 on 15 December. Version 1.5 dropped Python 3.10, and 1.7 deprecated the `transformers` parameter of `create_agent`, to be removed in 2.0. Earlier, 1.0 had replaced `create_react_agent` with `create_agent`. The versioning policy promises nothing breaks within the 1.x series.

## What isn’t included

LangChain doesn’t choose the model, doesn’t know your business rules, doesn’t decide what is risky and doesn’t evaluate whether the agent answers well. Also, every extra layer can hide the actual messages sent to the model, as Anthropic warns.

==A framework saves you code, but it adds a dependency you have to keep up with.==

## Takeaway {llevarte}

Pin versions, read the changelog and make your tests fail on anything deprecated.
