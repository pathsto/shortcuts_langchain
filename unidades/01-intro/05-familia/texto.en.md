---
original: b027a4143cd9
---
The three names look alike and often appear together, but they do different jobs.

## Three products

**LangChain** is the framework: abstractions for models, tools and the agent loop. It is open source.

**LangGraph** is the orchestration runtime that LangChain runs on: state, pauses and durable execution. You use it directly when you want to lay out the flow step by step. It is open source too.

**LangSmith** is a platform, with an account, for viewing traces, evaluating and deploying agents built with either of them or with neither. ==LangChain builds, LangGraph orchestrates and LangSmith observes.==

## In the shop {ejemplo}

The agent in `con_langchain.py` already runs on LangGraph without you seeing it: its pauses are LangGraph interrupts.

If you wanted a fixed flow (look up, ask, cancel) without the model choosing the order, you would write it as a graph with LangGraph. To see every step of thousands of real conversations you would use LangSmith, which needs an account. As of 22 December 2026, its Developer plan is free for up to 5,000 base traces a month.

## Takeaway {llevarte}

Choose by what you need: agent building blocks, control over the flow, or observation.
