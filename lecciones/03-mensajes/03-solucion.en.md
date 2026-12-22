---
original: 9375f8a50a76
---
# Variant

| Input | Result | Why |
|---|---|---|
| a | `"Hello"` | It is a string and is returned as is |
| b | `""` | There are no blocks, so there is no text |
| c | `"Your order shipped."` | The text blocks are joined, in order |
| d | `""` | There are no text blocks; the request has to be read another way |
| e | `KeyError: 'text'` | The block claims to be text, but has no such key |

For e, use `b.get("text", "")`: a malformed block shouldn’t bring the whole read down. Case d shows why the project reads requests in `tool_calls` and not in the text. In `content_blocks`, tool requests show up as `tool_call` blocks.

# Transfer

1. The body of the `text/plain` part: the image is ignored.
2. Only the `text/plain` body, once: the `text/html` part doesn’t meet the rule, even if it says the same.
3. `None`: there is no `text/plain` part.
4. `"Hi, how are you?"`: they are joined in order.
5. `None`: there is no text to return.

The difference from `text_only` is a design decision: there, “no text” is written `""`, and here `None` tells another step it has to decide. In both cases each part is chosen by its type and not by its position, just as `content_blocks` does.
