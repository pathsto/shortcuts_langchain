---
original: 35f8a61037f7
---
# Check your prediction

Both follow `START → consultar → END`. There are zero questions, `None`
and zero attempts. The confirmation node never consumes an answer.

A-1003 has `estado` set to `cancelado`. X returns `error` set to `no
existe`. Neither yields `preparando` from `get("estado")`.

## Applying the rule

Keep the validation reason before exiting. Zero discount cannot
distinguish expiry from absence, just as `resultado` alone does not
retain the lookup.
