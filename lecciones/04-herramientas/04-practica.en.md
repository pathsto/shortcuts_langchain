---
original: c209d83b44d9
---
# Variant

Each line uses a new `Tienda()`. Predict what the last call returns and whether any order changes:

1. `cancelar("A-1002")`
2. `cancelar("A-1001")`
3. `cancelar("A-9999")`
4. `consultar("A-1002")`; then someone sets A-1002 to `"cancelado"`; then `cancelar("A-1002")`
5. `consultar("A-1001")` ten times in a row. Did anything change in `pedidos`? And in `registro`?

# Transfer

A cinema wants an agent with these tools. For each one, decide whether it reads or changes, whether it goes in `interrupt_on` and what it would have to reread when it runs:

| Tool | What it does |
|---|---|
| a | `list_showtimes(movie)` |
| b | `book_seat(showtime_id, seat)` |
| c | `mark_notice_read(notice_id)` |
| d | `modify_booking(booking_id, fields)`, which accepts any field |
