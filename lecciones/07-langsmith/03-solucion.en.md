---
original: 998d08c199c9
---
# Check your prediction

All four variables become `false`. The module overwrites both the
inherited name and the others, even if previously unset.

`TrazaLocal` still receives events through `callbacks`. It does not rely
on sending anything to the service. Import order prevents reading
inherited values first.

## Applying the rule

Disable both names before starting and verify effective settings if
already cached. A tag classifies an export rather than blocking it.
