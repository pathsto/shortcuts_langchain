---
original: 1da47123e6bf
---
A model message may carry more than text: reasoning, citations, images or tool requests. Each provider returns them in its own way.

## A common shape

`content` holds what the provider returned: sometimes a string and sometimes a list of blocks in its own format. Since version 1.0, LangChain adds `content_blocks`, a list of blocks with standard types such as `text`, `reasoning` or `tool_call`, which is the same for every provider. To keep only the text, there is the `text` property.

==Read content_blocks or text if you want your code not to depend on the provider.==

## In the project {ejemplo}

`con_langchain.py` prints each message with `m.text`. That’s why tool calls show up with empty text, and their requests are read separately, in `tool_calls`.

## Takeaway {llevarte}

Read raw `content` only when you need something specific to one provider.
