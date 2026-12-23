---
original: 88c577597de5
---
A fictional case. An online shop wants an assistant that answers “where is my order?” and can cancel one, but only if the customer confirms.

Before reading on, write down your answer: which parts would you need to program to make that work? Keep it. You will compare it at the end of the unit.

## A framework for agents

LangChain is an open-source library, under the MIT licence, for building agents: programs in which a language model decides which tools to use to fulfil a request. As of 22 December 2026, the stable version is 1.7.1 and it requires Python 3.11 or newer.

Its central piece is `create_agent`. The documentation sums it up this way: ==an agent is a model plus a harness==, meaning everything around the model: instructions, tools and middleware.

## When it helps {ejemplo}

According to its documentation, it helps when you want to build agents quickly, with standard pieces for models, tools and the loop, and without complex orchestration.

For a program that makes a single model call, the provider’s SDK is enough. In “Building effective agents” (2024), Anthropic recommends starting with the API directly and, if you use a framework, understanding what it does underneath.

## Takeaway {llevarte}

LangChain gives you the loop and the pieces of an agent ready-made. Before using it, name which parts it would save you in your case.
