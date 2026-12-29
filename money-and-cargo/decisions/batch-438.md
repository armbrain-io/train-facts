# Batch 438: one spelling for each unit

- A desk pass with no pages reopened and no new records. The same unit had been written several ways (for example "kg", "other: kg" and "kilogram"). 4,544 unit fields in rates, fares, costs and shipments now use one spelling, and their fact rows match.
- Only spellings of the same unit were merged. No quantity or amount changed and nothing was converted. "ton" and "tonne" stay apart, and "ton-kilometer" (kind of ton not stated) is kept as `other: ton-kilometer`, apart from `tonne-kilometer`.
- For fares, "trip", "single journey" and similar became `ticket`; rows whose class or summary mention a return or round trip were left as they were.
- Every change is listed in `batch-438-check.csv`.
