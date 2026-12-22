---
original: 989605df39d2
---
LangChain and LangGraph are libraries that run on your machine. LangSmith is something else: an online service.

## A platform with an account

LangSmith is for tracing, debugging, evaluating and deploying agents built with LangChain, LangGraph or other frameworks. Using it requires an account and an API key. As of 22 December 2026, its Developer plan costs 0 dollars, allows one person and includes 5,000 base traces a month. After that you pay for what you use.

==LangSmith doesn’t change what your agent does: it records what it did.==

## In this course {ejemplo}

The project doesn’t use LangSmith, because it needs an account. Instead, in capsule 4 you will capture a trace on your machine with LangChain callbacks, without sending anything to any server. What you see will help you read a LangSmith trace the day you use it.

## Takeaway {llevarte}

LangSmith lets you see what your agent did in production. It doesn’t fix anything by itself.
