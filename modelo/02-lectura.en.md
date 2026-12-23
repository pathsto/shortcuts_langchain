---
original: b0124dd5d3c0
---
# How many times did you call the model?

The shop records one lookup and Lucía sees one reply. The provider logs three requests. Before looking for a duplicate cancellation, separate two counters. The loop counts each time it asks for a decision. The provider client may make several network attempts to get one.

Imagine an integration that supports `max_retries=2`. On the first turn the connection drops, then the second attempt returns a lookup request. The tool runs once. On the second turn the model replies on the first attempt and the loop ends. Add up each column.

| Turn | Network attempts | Lookups performed |
|---|---|---|
| Request order status | 2 | 1 |
| Reply | 1 | 0 |

That’s two decisions, three attempts and one read. A setting of 2 allows up to two retries after the initial attempt per request for recoverable failures. The client can stop earlier. The models guide shows a default of 6. Check what your integration supports and set the value you need.

# Which limit should you change?

If the answer cuts off mid-sentence, check the output limit (`max_tokens` where supported). If it takes too long to arrive, check the wait time (`timeout`) and delays between attempts. A per-attempt limit leaves the total conversation time open. Tools and later turns take time too.

Lowering `temperature`, where supported, tends to reduce variation in how the model continues. It can’t guarantee identical paths or enforce confirmation. Trying again after a valid but unhelpful choice would be a separate operation too. The client already received a valid response.

The local fake model uses no network. Its counter lets you observe turns but can’t measure provider latency or billing.
