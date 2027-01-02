# Batch 609: Nigeria and Nyasaland railway fares, freight rates and carrier rates
- Two sources. The Nigeria Handbook, fourth issue, 1922 (archive.org item nigeriahandbookc00nigeria, pages 218 to 220) and The Handbook of Nyasaland, second edition, 1910 (archive.org item handbookofnyasal00unse, pages 227 to 232). Both open without borrowing. Neither details page shows a rights or licence line. Every figure was read on the page image, and the title pages were opened.
- Both title pages say the books are not official publications.
- The fares and rates are undated, so year is empty. The game notes' decades rest on the edition years.
- Batches 059 and 266 hold the same kind of Nigerian rows from an earlier issue of the handbook (item nigeriahandbookc00nige). This batch gives the 1922 issue's own table. Meal prices (2s 6d, 3s 6d, 1s, 5s) and the 5s bed linen are the same as in those batches, so they were not added again.
- Three cotton and tin rates (Ibadan and Oshogbo cotton, and tin at £11 1s) match the amounts in batch 059. They were kept because the terminal charge printed beside them is now 5s, not 3s 6d.
- rate_kind is empty: the handbooks do not say whether the rates are published, paid or average.
- Checks: each Nigerian first class fare equals its printed miles at 4d a mile. The Nyasaland freight table prints each figure twice, once per direction, and both readings agree.
- The Nigerian luggage table has a small star above "per cwt." No matching footnote was seen on page 219.
- Nyasaland freight: only the note on class A names a ton. Classes B and C say "by weight only", so per_unit is empty for them. Amounts are printed as 63/5 with no money heading; they are read as shillings and pence, and the currency quote cites the facing page 229, where the same railway's fares are headed £ s. d.
- Left out: the other second and third class fares in Nyasaland, freight between inland stations, machila (hammock) rates, and the transport companies' table on page 231, which mixes river, road and rail.
- No site refused.

## After the check
- 110 records kept, none removed; 29 wording edits. Nyasaland amounts printed like 63/5 are read as shillings and pence from the facing page and page 227, not from a printed heading. `tools/build.py` must not be rerun for this batch (facts were re-cited by hand).
