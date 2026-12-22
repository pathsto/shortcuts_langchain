---
original: b94a8f46763a
---
# Check your prediction

If someone already cancelled, one attempt returns `ok=True` and `ya
estaba cancelado`. Do not credit this run. A-1001 has neither attempt nor
result.

Add `notice: str`. Route ineligible lookups, rejection and cancellation
to `avisar` and then `END`. Update typed destinations too. For `None`
read the order, for rejection explain the missing approval, and for an
operation report its reason.

## Applying the rule

Check the booking ID at assignment. If it matches, report an existing
booking. If different, do not overwrite it or announce success.
