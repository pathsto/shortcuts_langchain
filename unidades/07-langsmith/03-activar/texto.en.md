---
original: d376ffab88f0
---
According to the current documentation, a LangChain agent sends traces to LangSmith with no code changes. This capsule describes how; the course doesn’t run it because it requires an account.

## Environment variables {ejemplo}

```sh
export LANGSMITH_TRACING=true
export LANGSMITH_API_KEY=<your key>
export LANGSMITH_AGENT_ID=<agent id>
export LANGSMITH_AGENT_ENVIRONMENT=local
```

==With the environment variables set, every agent call is recorded without changing the code.== The last two choose which LangSmith agent and environment the traces go to.

## Choosing what gets traced

To trace only some calls, there is `langsmith.tracing_context(enabled=True)`. And in `config` you can add `tags` and `metadata`, such as the conversation id or the environment, to filter later.

## Takeaway {llevarte}

Turning on LangSmith is an operations decision, not a programming one. Decide what gets sent before you switch it on.
