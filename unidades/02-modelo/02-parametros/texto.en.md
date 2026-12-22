---
original: 3eab5f757706
---
When you create a model you can set how it replies and how long you are willing to wait.

## Four parameters

`temperature` controls how much the reply varies: the lower it is, the more predictable. `max_tokens` caps the length of the reply. `timeout` stops waiting after the number of seconds you set. `max_retries` retries after network failures or rate limits. According to the current documentation, it defaults to 6 and waits longer between each attempt.

==Retries repeat the model call, not your tools.==

## In the shop {ejemplo}

For an assistant that looks up orders, a low temperature makes sense, because you want the same decision for the same request. A short `timeout` keeps Lucía from staring at the screen for a minute. And since every retry may be billed, it pays to know how many there are.

## Takeaway {llevarte}

Set temperature, caps and waiting time on purpose: leaving the defaults is a decision too.
