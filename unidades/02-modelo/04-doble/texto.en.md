---
original: 6409c1ebd64c
---
The whole project runs without an account or any spending because the model is fake. Look at what that tests and what it doesn’t.

## GenericFakeChatModel

The official testing guide suggests `GenericFakeChatModel`, which takes a list of responses and returns one per call. Since `create_agent` calls `bind_tools` on it and this class doesn’t implement it, the guide shows a subclass that returns itself:

```python
class ModeloGuionado(GenericFakeChatModel):
    def bind_tools(self, tools, **kwargs):
        return self
```

In this project, the fake model is the `ModeloGuionado` class.

==With a fake model, every test is fast, free and always gives the same result.==

## What it tests and what it doesn’t {ejemplo}

With the fake model we check that the confirmation stops `cancelar_pedido`, that a “no” leaves the order untouched and that the cap ends a loop. We don’t check whether a real model would look up the order before cancelling, or whether it would understand “cancel it if it hasn’t shipped”. That takes tests with the real model, which cost money and vary from run to run.

## Takeaway {llevarte}

Test your code with fake models and the model’s judgement with real cases: they are two different questions.
