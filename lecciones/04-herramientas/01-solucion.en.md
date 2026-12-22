---
original: 58d73199d7a3
---
# Variant

| Function | What the model sees | Problem |
|---|---|---|
| `view_status` | Name `view_status`, description “Returns the status of an order.”, argument `order_ref` | It works, but gives no example of the format, like A-1002 |
| `void` | Nothing: `@tool` raises `ValueError` when it is defined | With no docstring or `description`, there is no description to show |
| `review_order` | The name and description of a harmless lookup | The body cancels: the model will use it to look up orders and will cancel them |

`review_order` is the worst of the three, because it doesn’t fail: it does damage silently. The model believes the description because it is all it sees.

# Transfer

1. `member_id`, `book_id` and `force`, the last one as an optional boolean.
2. The model can set it to `True` when someone insists, or because a note nudges it, and renew over someone else’s hold. With `member_id`, it can put in another person’s number and act on their behalf.
3. First, remove `force`:

```python
@tool
def renew_loan(member_id: str, book_id: str) -> dict:
    """Renews a loan with no holds for 14 days.
    member_id: the member number, for example S-204. book_id: the book's code.
    Returns ok and, if it couldn't, the reason."""
    return renew(member_id, book_id, force=False)
```

`member_id` still has to go. When an argument defines identity or permissions, it can’t be left for the model to choose: it has to come from a trusted context, which your application builds after authenticating the person. This snippet follows the LangChain documentation and we haven’t run it:

```python
from dataclasses import dataclass
from langchain.agents import create_agent
from langchain.tools import tool, ToolRuntime

@dataclass
class Session:
    member_id: str

@tool
def renew_loan(book_id: str, runtime: ToolRuntime[Session]) -> dict:
    """Renews a loan with no holds for 14 days for the signed-in member.
    book_id: the book's code. Returns ok and, if it couldn't, the reason."""
    return renew(runtime.context.member_id, book_id, force=False)

agent = create_agent(model, tools=[renew_loan], context_schema=Session)
agent.invoke({"messages": messages}, context=Session(member_id=authenticated_member))
```

The model only sees `book_id`. `ToolRuntime` carries the identity but doesn’t verify it: `authenticated_member` comes from the sign-in, never from the chat. And `renew` has to check that the loan belongs to that member.

If forcing is ever needed, a person should do it some other way. It is the same idea as `cancelar_pedido`: the tool only cancels, and the “only while being prepared” rule isn’t an argument.
