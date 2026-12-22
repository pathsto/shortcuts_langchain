---
original: 2927ee4a369d
---
# Check your prediction

After compilation, `registro` is `[]`. After invocation it is
`[("consultar", "A-1001")]`.

The ID is state. A node performs the lookup. The edge selects `END`
because the order shipped. No cancellation is needed to find that out.

## Applying the rule

The copy ID and availability are data. A node reads the catalog and an
edge sends missing copies to the end. Building the workflow does not read
the catalog.
